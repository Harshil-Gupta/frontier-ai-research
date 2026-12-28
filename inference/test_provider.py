"""No live traffic: injected transport and mocked direct HTTP connection."""
import json
import unittest
from dataclasses import replace
from unittest.mock import Mock, patch

from .experiment import run_trial
from .provider import Config, FreeLLMProvider, _transport


MODEL = "example:synthetic-model"
ROUTE = "example/synthetic-model"
MESSAGES = [{"role": "user", "content": "synthetic prompt: 2 + 2"}]
CATALOG = (200, {}, {"data": [{"id": MODEL}]})
BODY = {"choices": [{"message": {"content": "4"}}], "model": "synthetic-model",
        "usage": {"prompt_tokens": 7, "completion_tokens": 1, "total_tokens": 8}}


def response(status=200, headers=None, body=None):
    return status, {"X-Routed-Via": ROUTE} if headers is None else headers, BODY if body is None else body


class Fake:
    def __init__(self, *responses):
        self.responses = iter(responses)
        self.calls = []

    def __call__(self, config, method, path, payload, headers):
        self.calls.append((method, path, json.loads(payload) if payload else None, headers))
        result = next(self.responses)
        if isinstance(result, Exception):
            raise result
        status, headers, body = result
        return status, headers, json.dumps(body).encode()


class ProviderTests(unittest.TestCase):
    def setUp(self):
        self.cfg = Config(enabled=True, api_key="mock-secret-key", model=MODEL)
        self.sleeps = []

    def make(self, *responses, config=None):
        fake = Fake(*responses)
        return FreeLLMProvider(config or self.cfg, transport=fake, sleep=self.sleeps.append), fake

    def test_default_disabled(self):
        p, f = self.make(config=Config.from_env({}))
        self.assertEqual(p.complete(MESSAGES, origin="synthetic").status, "disabled")
        self.assertEqual(p.health().status, "disabled")
        self.assertEqual(f.calls, [])

    def test_config(self):
        c = Config.from_env({"LLM_ENABLED": "true", "LLM_API_KEY": "secret", "LLM_MODEL": MODEL,
                             "LLM_TIMEOUT_SECONDS": "2", "LLM_MAX_RETRIES": "1", "LLM_ALLOW_FALLBACK": "true"})
        self.assertTrue(c.enabled and c.allow_fallback)
        self.assertEqual((c.timeout, c.max_retries), (2, 1))
        self.assertNotIn("secret", repr(c))
        for url in ("https://example.com/v1", "http://localhost/v1?key=x", "http://a:b@localhost/v1"):
            with self.assertRaises(ValueError):
                replace(c, base_url=url)
        with self.assertRaises(ValueError):
            Config.from_env({"LLM_ENABLED": "yes"})

    def test_approval_boundary(self):
        p, f = self.make()
        for origin in (None, "private", "employer"):
            self.assertEqual(p.complete(MESSAGES, origin=origin).status, "input_not_approved")
        self.assertEqual(p.complete([{"role": "user", "content": self.cfg.api_key}], origin="synthetic").status, "input_not_approved")
        self.assertEqual(p.complete([{"role": "user", "content": ["attachment"]}], origin="public").status, "invalid_input")
        self.assertEqual(f.calls, [])

    def test_missing_key(self):
        p, f = self.make(config=replace(self.cfg, api_key=""))
        self.assertEqual(p.health().status, "missing_api_key")
        self.assertEqual(f.calls, [])

    def test_discovery_and_health(self):
        p, f = self.make(CATALOG, CATALOG)
        self.assertEqual(p.discover().models, (MODEL,))
        self.assertTrue(p.health().ok)
        self.assertEqual(f.calls[0][:2], ("GET", "/models?provider_qualified=true"))
        self.assertEqual(f.calls[0][3]["Authorization"], "Bearer " + self.cfg.api_key)

    def test_mixed_gateway_catalog_does_not_poison_pinned_model(self):
        # Synthetic reproduction of a structurally valid heterogeneous catalog.
        catalog = (200, {"Content-Type": "application/json; charset=utf-8"}, {
            "object": "list", "data": [
                {"id": "ovh:gpt-oss-120b", "object": "model", "owned_by": "ovh",
                 "supports_tools": True, "context_window": 131072, "execution_status": "ready"},
                {"id": "gpt-oss-120b", "created": None},
                {"id": "@cf/example/model"}, {"id": "cloudflare:@cf/example/model"},
                {"id": "custom:Example Model"}, {"id": "custom:模型"},
                {"id": "gpt-oss-120b", "optional": {"nested": [None]}},
            ]})
        config = replace(self.cfg, model="ovh:gpt-oss-120b")
        p, f = self.make(catalog, catalog,
                         response(headers={"X-Routed-Via": "ovh/gpt-oss-120b"},
                                  body={**BODY, "model": "gpt-oss-120b"}), config=config)
        r = p.discover()
        self.assertTrue(r.ok)
        self.assertEqual(r.models, ("@cf/example/model", "cloudflare:@cf/example/model",
                                   "gpt-oss-120b", "ovh:gpt-oss-120b"))
        self.assertEqual(r.metadata["catalog"], dict(row_count=7, unsupported_id_count=2,
                                                     legacy_id_rejection_count=3, object_is_list=True,
                                                     data_type="list", validation_error=None))
        self.assertEqual(r.metadata["attempts"][0]["content_type"], "application/json")
        self.assertEqual(r.metadata["request_url"], "http://127.0.0.1:3001/v1/models?provider_qualified=true")
        self.assertNotIn("Example Model", json.dumps(r.metadata))
        result = p.complete(MESSAGES, origin="synthetic")
        self.assertTrue(result.ok)
        self.assertEqual(result.metadata["routed_via"], "ovh/gpt-oss-120b")
        self.assertEqual(f.calls[-1][2]["model"], "ovh:gpt-oss-120b")

    def test_malformed_catalog_fails_closed_even_with_valid_pin(self):
        for body, reason in [
            ({"object": "error", "data": []}, "invalid_object_type"),
            ({"object": "list", "data": {}}, "data_not_list"),
            ({"data": [{"id": MODEL}, None]}, "row_not_object"),
            ({"data": [{"id": MODEL}, {}]}, "invalid_id"),
            ({"data": [{"id": MODEL}, {"id": 7}]}, "invalid_id"),
            ({"data": [{"id": MODEL}, {"id": " "}]}, "invalid_id"),
            ({"data": [{"id": MODEL}, {"id": "bad\nmodel"}]}, "invalid_id"),
            ({"data": [{"id": MODEL}, {"id": self.cfg.api_key}]}, "credential_in_id"),
        ]:
            with self.subTest(reason=reason):
                p, f = self.make((200, {}, body))
                result = p.complete(MESSAGES, origin="synthetic")
                self.assertEqual(result.status, "invalid_response")
                self.assertEqual(result.metadata["discovery"]["catalog"]["validation_error"], reason)
                self.assertEqual(len(f.calls), 1)
                self.assertNotIn(self.cfg.api_key, json.dumps(result.metadata))

    def test_unsupported_catalog_ids_are_not_selectable(self):
        p, f = self.make((200, {}, {"object": "list", "data": [{"id": "custom:Example Model"}]}))
        result = p.complete(MESSAGES, origin="synthetic")
        self.assertEqual(result.status, "qualified_model_not_discovered")
        self.assertEqual(len(f.calls), 1)

    def test_controlled_completion(self):
        p, f = self.make(CATALOG, response())
        r = p.complete(MESSAGES, origin="synthetic", seed=23, max_tokens=16)
        self.assertTrue(r.ok)
        self.assertEqual(r.text, "4")
        self.assertEqual(r.metadata["routed_via"], ROUTE)
        self.assertEqual(r.metadata["usage"]["total_tokens"], 8)
        self.assertEqual(f.calls[1][2], dict(model=MODEL, messages=MESSAGES, temperature=0.0,
                                            max_tokens=16, seed=23, stream=False))
        self.assertEqual(f.calls[1][3]["X-FreeLLM-Cache"], "off")

    def test_qualified_required_and_discovered(self):
        p, f = self.make((200, {}, {"data": [{"id": "auto"}]}))
        self.assertEqual(p.complete(MESSAGES, origin="public", model="auto").status, "qualified_model_required")
        self.assertEqual(p.complete(MESSAGES, origin="public").status, "qualified_model_not_discovered")
        self.assertEqual(len(f.calls), 1)

    def test_reject_route_substitution(self):
        for headers in ({}, {"X-Routed-Via": "other/synthetic-model"},
                        {"X-Routed-Via": ROUTE, "X-Fallback-Attempts": "1"},
                        {"X-Routed-Via": ROUTE, "X-Fallback-Trail": "hidden"},
                        {"X-Routed-Via": ROUTE, "X-Fallback-Attempts": "bad"}):
            with self.subTest(headers=headers):
                p, f = self.make(CATALOG, response(headers=headers))
                r = p.complete(MESSAGES, origin="public")
                self.assertEqual(r.status, "routing_mismatch")
                self.assertIsNone(r.text)
                self.assertEqual(len(f.calls), 2)
        p, _ = self.make(CATALOG, response(body={**BODY, "model": "different"}))
        self.assertEqual(p.complete(MESSAGES, origin="public").status, "routing_mismatch")

    def test_strict_no_retry(self):
        p, f = self.make(CATALOG, (429, {}, {}))
        self.assertEqual(p.complete(MESSAGES, origin="synthetic").status, "rate_limited")
        self.assertEqual(len(f.calls), 2)
        self.assertEqual(self.sleeps, [])

    def test_optional_fallback_and_backoff(self):
        cfg = replace(self.cfg, model="auto", allow_fallback=True)
        p, f = self.make(TimeoutError(), (429, {"Retry-After": "2"}, {}),
                         response(headers={"X-Routed-Via": "other/model", "X-Fallback-Attempts": "1"}), config=cfg)
        r = p.complete(MESSAGES, origin="synthetic")
        self.assertTrue(r.ok)
        self.assertEqual(self.sleeps, [0.5, 2])
        self.assertEqual(len(f.calls), 3)
        self.assertEqual(r.metadata["routed_via"], "other/model")
        self.assertEqual([x["status"] for x in r.metadata["attempts"]], ["timeout", "rate_limited", "ok"])

    def test_retry_limit_and_retry_after(self):
        cfg = replace(self.cfg, allow_fallback=True, max_retries=1)
        p, f = self.make(OSError(), OSError(), config=cfg)
        self.assertEqual(p.complete(MESSAGES, origin="synthetic").status, "connection_error")
        self.assertEqual(len(f.calls), 2)
        p, f = self.make((429, {"Retry-After": "120"}, {}), config=cfg)
        self.assertEqual(p.complete(MESSAGES, origin="public").status, "rate_limited")
        self.assertEqual(len(f.calls), 1)

    def test_nonretryable_quota_and_auth(self):
        cfg = replace(self.cfg, allow_fallback=True)
        for status, body, expected in [(429, {"error": {"code": "insufficient_quota"}}, "quota_exhausted"),
                                       (402, {}, "quota_exhausted"), (401, {}, "auth_error"),
                                       (302, {}, "http_error")]:
            p, f = self.make((status, {}, body), config=cfg)
            self.assertEqual(p.complete(MESSAGES, origin="public").status, expected)
            self.assertEqual(len(f.calls), 1)

    def test_invalid_responses(self):
        p, _ = self.make((200, {}, {"data": "wrong"}))
        self.assertEqual(p.health().status, "invalid_response")
        p, _ = self.make(CATALOG, response(body={"choices": []}))
        self.assertEqual(p.complete(MESSAGES, origin="synthetic").status, "invalid_response")

    def test_trial_ledger_and_privacy(self):
        p, _ = self.make(CATALOG, response())
        args = dict(origin="synthetic", run_id="r1", case_id="c1", fixture_revision="v1", method="candidate", trial=1)
        row = run_trial(p, MESSAGES, **args, scorer=lambda text: (1, "pass"), seed=5)
        self.assertEqual((row["reward"], row["outcome"], row["seed"]), (1, "pass", 5))
        self.assertIn("input_sha256", row)
        encoded = json.dumps(row, allow_nan=False)
        self.assertNotIn(MESSAGES[0]["content"], encoded)
        self.assertNotIn(self.cfg.api_key, encoded)
        p, _ = self.make(CATALOG, response(headers={"X-Routed-Via": "other/model"}))
        scorer = Mock()
        row = run_trial(p, MESSAGES, **args, scorer=scorer)
        scorer.assert_not_called()
        self.assertIsNone(row["reward"])
        self.assertEqual(row["outcome"], "routing_mismatch")
        p, _ = self.make(config=replace(self.cfg, allow_fallback=True))
        with self.assertRaises(ValueError):
            run_trial(p, MESSAGES, **args, scorer=scorer)

    def test_unknown_usage_and_scorer_failure(self):
        p, _ = self.make(CATALOG, response(body={"choices": BODY["choices"]}))
        args = dict(origin="synthetic", run_id="r1", case_id="c1", fixture_revision="v1", method="candidate", trial=1)
        row = run_trial(p, MESSAGES, **args, scorer=lambda _: (float("nan"), "pass"))
        self.assertEqual(row["outcome"], "scorer_error")
        self.assertIsNone(row["reward"])
        self.assertIsNone(row["usage"]["total_tokens"])
        self.assertEqual(row["input_origin"], "synthetic")
        json.dumps(row, allow_nan=False)

    def test_transport_direct_and_timeout(self):
        with patch("inference.provider.http.client.HTTPConnection") as constructor:
            conn = constructor.return_value
            reply = conn.getresponse.return_value
            reply.status, reply.getheaders.return_value, reply.read.return_value = 302, [], b"{}"
            status, _, _ = _transport(self.cfg, "GET", "/models", None, {})
            self.assertEqual(status, 302)
            constructor.assert_called_once_with("127.0.0.1", 3001, timeout=30.0)
            conn.request.assert_called_once_with("GET", "/v1/models", body=None, headers={})
            conn.close.assert_called_once()


if __name__ == "__main__":
    unittest.main()
