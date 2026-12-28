"""Text-only, opt-in FreeLLMAPI adapter (Python standard library)."""
import hashlib
import http.client
import json
import math
import os
import re
import time
from dataclasses import dataclass, field
from datetime import datetime, timezone
from email.utils import parsedate_to_datetime
from urllib.parse import unquote, urlsplit

_ID = re.compile(r"[A-Za-z0-9@][A-Za-z0-9._:/@+#-]{0,255}\Z")
_QUALIFIED = re.compile(r"([a-z][a-z0-9_-]*):([A-Za-z0-9@][A-Za-z0-9._/@:+-]*)\Z")
_ORIGINS = {"public", "synthetic", "approved_non_sensitive"}
_MAX_RESPONSE = 2 * 1024 * 1024


def _bool(value):
    if value.lower() not in ("true", "false"):
        raise ValueError("Boolean LLM settings must be true or false")
    return value.lower() == "true"


@dataclass(frozen=True)
class Config:
    enabled: bool = False
    base_url: str = "http://127.0.0.1:3001/v1"
    api_key: str = field(default="", repr=False)
    model: str = ""
    timeout: float = 30.0
    max_retries: int = 2
    allow_fallback: bool = False
    max_backoff: float = 10.0

    def __post_init__(self):
        url = urlsplit(self.base_url)
        if (url.scheme not in {"http", "https"} or url.hostname not in
                {"127.0.0.1", "localhost", "::1"} or url.username or url.password
                or url.path.rstrip("/") != "/v1" or url.query or url.fragment):
            raise ValueError("LLM_BASE_URL must be a loopback /v1 gateway")
        if not (0 < self.timeout <= 300 and 0 <= self.max_retries <= 5
                and 0 < self.max_backoff <= 60):
            raise ValueError("Invalid timeout/retry bounds")
        if self.model and not _ID.fullmatch(self.model):
            raise ValueError("Invalid model identifier")
        if "\r" in self.api_key or "\n" in self.api_key:
            raise ValueError("Invalid API key format")

    @classmethod
    def from_env(cls, env=None):
        env = os.environ if env is None else env
        return cls(enabled=_bool(env.get("LLM_ENABLED", "false")),
                   base_url=env.get("LLM_BASE_URL", cls.base_url),
                   api_key=env.get("LLM_API_KEY", ""), model=env.get("LLM_MODEL", ""),
                   timeout=float(env.get("LLM_TIMEOUT_SECONDS", "30")),
                   max_retries=int(env.get("LLM_MAX_RETRIES", "2")),
                   allow_fallback=_bool(env.get("LLM_ALLOW_FALLBACK", "false")),
                   max_backoff=float(env.get("LLM_MAX_BACKOFF_SECONDS", "10")))


def _transport(config, method, path, payload, headers):
    """Direct loopback socket: no environment proxies or redirect following."""
    url = urlsplit(config.base_url)
    cls = http.client.HTTPSConnection if url.scheme == "https" else http.client.HTTPConnection
    conn = cls(url.hostname, url.port, timeout=config.timeout)
    try:
        conn.request(method, url.path.rstrip("/") + path, body=payload, headers=headers)
        response = conn.getresponse()
        raw = response.read(_MAX_RESPONSE + 1)
        if len(raw) > _MAX_RESPONSE:
            raise ValueError("Response too large")
        headers_out = {}
        for name, value in response.getheaders():
            name = name.lower()
            if name in headers_out and name in {"x-routed-via", "x-fallback-attempts"}:
                raise ValueError("Ambiguous routing headers")
            headers_out[name] = value
        return response.status, headers_out, raw
    finally:
        conn.close()


def _retry_after(value):
    if value is None:
        return 0.0
    try:
        seconds = float(value)
        return max(0.0, seconds) if math.isfinite(seconds) else math.inf
    except ValueError:
        try:
            return max(0.0, (parsedate_to_datetime(value) - datetime.now(timezone.utc)).total_seconds())
        except (ValueError, TypeError, OverflowError):
            return math.inf  # malformed guidance: do not hammer the gateway


def _usage(body):
    usage = body.get("usage")
    usage = usage if isinstance(usage, dict) else {}
    details = usage.get("completion_tokens_details")
    if isinstance(details, dict) and "reasoning_tokens" in details:
        usage = {**usage, "reasoning_tokens": details["reasoning_tokens"]}
    return {k: usage[k] if type(usage.get(k)) is int and usage[k] >= 0 else None
            for k in ("prompt_tokens", "completion_tokens", "total_tokens", "reasoning_tokens")}


@dataclass
class Result:
    status: str
    text: str | None = field(default=None, repr=False)
    models: tuple = ()
    metadata: dict = field(default_factory=dict)

    @property
    def ok(self):
        return self.status == "ok"


class FreeLLMProvider:
    def __init__(self, config=None, *, transport=_transport, sleep=time.sleep):
        self.config = config if config is not None else Config.from_env()
        self._transport, self._sleep = transport, sleep

    def _safe_id(self, value):
        if not isinstance(value, str) or not _ID.fullmatch(value):
            return None
        if self.config.api_key and self.config.api_key in value:
            return None
        return value

    def _parse_catalog(self, body):
        """Validate the wire shape independently of IDs we can safely select/log.

        Optional metadata is opaque. A structurally valid but unsupported ID
        must not poison the other catalog entries or be used for completion.
        """
        items = body.get("data")
        info = dict(row_count=None, unsupported_id_count=0, legacy_id_rejection_count=0,
                    object_is_list=body.get("object") == "list", data_type=type(items).__name__,
                    validation_error=None)
        if "object" in body and body["object"] != "list":
            info["validation_error"] = "invalid_object_type"
        elif not isinstance(items, list):
            info["validation_error"] = "data_not_list"
        else:
            info["row_count"] = len(items)
            models = set()
            for item in items:
                if not isinstance(item, dict):
                    info["validation_error"] = "row_not_object"
                    break
                value = item.get("id")
                if not isinstance(value, str) or not value.strip() or not value.isprintable():
                    info["validation_error"] = "invalid_id"
                    break
                if self.config.api_key and self.config.api_key in value:
                    info["validation_error"] = "credential_in_id"
                    break
                if self._safe_id(value) is None:
                    info["unsupported_id_count"] += 1
                    info["legacy_id_rejection_count"] += 1
                else:
                    if value.startswith("@"):
                        info["legacy_id_rejection_count"] += 1
                    models.add(value)
            if info["validation_error"] is None:
                return "ok", tuple(sorted(models)), info
        return "invalid_response", (), info

    def _request(self, method, path, payload=None, *, strict=False):
        c = self.config
        started = time.perf_counter()
        attempts = []
        data = {}
        if not c.enabled:
            return "disabled", {}, [], 0.0
        if not c.api_key:
            return "missing_api_key", {}, [], 0.0
        headers = {"Authorization": "Bearer " + c.api_key, "Accept": "application/json",
                   "Content-Type": "application/json", "X-FreeLLM-Cache": "off",
                   "X-FreeLLM-Compress": "off"}
        encoded = json.dumps(payload).encode() if payload is not None else None
        # A controlled request has exactly one client attempt, to avoid hidden rerolls.
        for index in range(1 if strict else c.max_retries + 1):
            begin = time.perf_counter()
            status_code, h, data, code = None, {}, {}, None
            try:
                status_code, response_headers, raw = self._transport(c, method, path, encoded, headers)
                h = {k.lower(): v for k, v in response_headers.items()}
                try:
                    decoded = json.loads(raw)
                    data = decoded if isinstance(decoded, dict) else {}
                except (ValueError, UnicodeError):
                    pass
                err = data.get("error")
                code = err.get("code") if isinstance(err, dict) else None
                if code in ("insufficient_quota", "quota_exceeded", "billing_hard_limit_reached") or status_code == 402:
                    status = "quota_exhausted"
                elif status_code == 429:
                    status = "rate_limited"
                elif status_code in (401, 403):
                    status = "auth_error"
                elif status_code in (408, 500, 502, 503, 504):
                    status = "upstream_unavailable"
                elif not 200 <= status_code < 300:
                    status = "http_error"
                elif not data or err:
                    status = "invalid_response"
                else:
                    status = "ok"
            except TimeoutError:
                status = "timeout"
            except (OSError, http.client.HTTPException):
                status = "connection_error"
            except ValueError:
                status = "invalid_response"
            route = self._safe_id(unquote(h.get("x-routed-via", "")))
            raw_fallback = h.get("x-fallback-attempts", "0")
            fallback = int(raw_fallback) if raw_fallback.isascii() and raw_fallback.isdecimal() and len(raw_fallback) <= 6 else None
            raw_id = (h.get("x-execution-id") or h.get("x-request-id") or
                      data.get("execution_id") or data.get("id"))
            attempts.append(dict(api_error_code=self._safe_id(code),
                                 execution_id=self._safe_id(raw_id),
                                 fallback_header_present="x-fallback-attempts" in h,
                                 fallback_detail_present="x-fallback-detail" in h,
                                 attempt=index + 1, status=status, http_status=status_code,
                                 latency_ms=round((time.perf_counter()-begin)*1000, 3),
                                 routed_via=route, response_model=self._safe_id(data.get("model")),
                                 fallback_attempts=fallback, fallback_trail_present="x-fallback-trail" in h,
                                 usage=_usage(data)))
            if method == "GET":
                media_type = h.get("content-type", "").split(";", 1)[0].strip().lower()
                attempts[-1]["content_type"] = (media_type if media_type in
                                                  {"application/json", "text/plain", "text/html", "application/problem+json"}
                                                  else "other" if media_type else None)
            if strict or status not in {"rate_limited", "timeout", "connection_error", "upstream_unavailable"} or index == c.max_retries:
                break
            delay = max(0.5 * 2**index, _retry_after(h.get("retry-after")))
            if delay > c.max_backoff:
                break
            self._sleep(delay)
        return status, data, attempts, round((time.perf_counter()-started)*1000, 3)

    def discover(self):
        path = "/models?provider_qualified=true"
        status, body, attempts, elapsed = self._request("GET", path)
        models = ()
        info = dict(row_count=None, unsupported_id_count=None, legacy_id_rejection_count=None,
                    object_is_list=None, data_type=None, validation_error=None)
        if status == "ok":
            status, models, info = self._parse_catalog(body)
        elif status == "invalid_response":
            info["validation_error"] = "invalid_json_or_http_payload"
        return Result(status, models=models, metadata={"latency_ms": elapsed, "attempts": attempts,
                      "catalog": info, "request_url": self.config.base_url.rstrip("/") + path})

    def health(self):
        """Authenticated catalog reachability, not proof of upstream inference."""
        return self.discover()

    def complete(self, messages, *, origin=None, model=None, temperature=0.0, max_tokens=256, seed=None,
                 token_parameter="max_tokens"):
        c = self.config
        requested = model if model is not None else c.model
        strict = not c.allow_fallback
        safe_model = self._safe_id(requested)
        valid_generation = (token_parameter in ("max_tokens", "max_completion_tokens")
                            and (temperature is None or (type(temperature) in (int, float) and 0 <= temperature <= 2))
                            and type(max_tokens) is int and 1 <= max_tokens <= 32768
                            and (seed is None or type(seed) is int))
        meta = dict(adapter_version="3", token_parameter=token_parameter if valid_generation else None,
                    output_sha256=None, routing_verified=False, input_origin=origin if isinstance(origin, str) and origin in _ORIGINS else None,
                    input_sha256=None, requested_model=safe_model, routed_via=None, response_model=None,
                    fallback_allowed=c.allow_fallback, temperature=temperature if valid_generation else None,
                    max_tokens=max_tokens if valid_generation else None, seed=seed if valid_generation else None,
                    timeout_seconds=c.timeout, max_retries=0 if strict else c.max_retries,
                    max_backoff_seconds=c.max_backoff, latency_ms=0.0, attempts=[], usage=_usage({}))
        def fail(status):
            return Result(status, metadata=meta)
        if not c.enabled:
            return fail("disabled")
        if not isinstance(origin, str) or origin not in _ORIGINS:
            return fail("input_not_approved")
        if (not isinstance(messages, (list, tuple)) or not messages or any(
                not isinstance(m, dict) or set(m) != {"role", "content"} or
                m["role"] not in ("system", "user", "assistant") or not isinstance(m["content"], str)
                for m in messages)):
            return fail("invalid_input")
        if c.api_key and any(c.api_key in m["content"] for m in messages):
            return fail("input_not_approved")
        meta["input_sha256"] = hashlib.sha256(json.dumps(messages, sort_keys=True,
                                                         ensure_ascii=True).encode()).hexdigest()
        if not safe_model or not valid_generation:
            return fail("invalid_settings")
        match = _QUALIFIED.fullmatch(requested)
        if strict and (not match or match[1] in {"auto", "fusion", "custom"}):
            return fail("qualified_model_required")
        if strict:
            catalog = self.discover()
            meta["discovery"] = catalog.metadata
            if not catalog.ok:
                return fail(catalog.status)
            if requested not in catalog.models:
                return fail("qualified_model_not_discovered")
        payload = dict(model=requested, messages=list(messages), stream=False)
        payload[token_parameter] = max_tokens
        if temperature is not None:
            payload["temperature"] = temperature
        if seed is not None:
            payload["seed"] = seed
        status, body, attempts, elapsed = self._request("POST", "/chat/completions", payload, strict=strict)
        meta.update(attempts=attempts, latency_ms=elapsed)
        if attempts:
            last = attempts[-1]
            meta.update({k: last[k] for k in ("routed_via", "response_model", "usage")})
        if status != "ok":
            return fail(status)
        if strict and (meta["routed_via"] != f"{match[1]}/{match[2]}" or
                       meta["response_model"] not in (None, match[2], requested, meta["routed_via"]) or
                       last["fallback_attempts"] != 0 or last["fallback_trail_present"]
                       or last["fallback_detail_present"] or
                       ("model" in body and not meta["response_model"])):
            return fail("routing_mismatch")
        try:
            answer = body["choices"][0]["message"]["content"]
        except (KeyError, IndexError, TypeError):
            return fail("invalid_response")
        if not isinstance(answer, str) or not answer.strip():
            return fail("invalid_response")
        meta["routing_verified"] = strict
        meta["output_sha256"] = hashlib.sha256(answer.encode("utf8", "surrogatepass")).hexdigest()
        return Result("ok", text=answer, metadata=meta)
