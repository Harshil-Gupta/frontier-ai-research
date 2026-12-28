import json
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

from .worker import execute, MODEL, FreeLLMProvider, read_env
from .test_provider import Fake

ENV = "LLM_ENABLED=true\nLLM_API_KEY=local-secret\nGROQ_API=ignored-secret\n"
CATALOG = (200, {}, {"data": [{"id": MODEL}]})
ANSWER = '["demo/alpha","demo/org/beta","mock/series/v2/test","test/a:b","demo/a-1.0"]'


class WorkerTests(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.root = Path(tmp.name)
        self.env = self.root / ".env"
        self.env.write_text(ENV)

    def invoke(self, answer=ANSWER, **headers):
        route = {"X-Routed-Via": "groq/openai/gpt-oss-120b", **headers}
        body = {"choices": [{"message": {"content": answer}}]}
        fake = Fake(CATALOG, (200, route, body))
        with patch.dict("os.environ", LLM_API_KEY="ambient", LLM_ENABLED="false"):
            row = execute(self.root, lambda cfg: FreeLLMProvider(cfg, transport=fake))
        log = next(self.root.rglob("*.jsonl")).read_text()
        for value in ("local-secret", "ignored-secret", "ambient", "demo/alpha", "demo:alpha", "PRIVATE"):
            self.assertNotIn(value, log)
        start, finish = map(json.loads, log.splitlines())
        self.assertEqual(start["id"], finish["id"])
        self.assertEqual(finish, row)
        self.calls = fake.calls
        return row

    def test_pass(self):
        self.assertNotIn("GROQ_API", read_env(self.env, inherit=False))
        row = self.invoke()
        self.assertEqual((row["decision"], row["reward"]), ("accepted", 1))
        self.assertEqual(self.calls[1][2]["model"], MODEL)
        self.assertEqual(self.calls[1][3]["Authorization"], "Bearer local-secret")

    def test_rejected(self):
        row = self.invoke("PRIVATE")
        self.assertEqual((row["decision"], row["reward"]), ("rejected", 0))

    def test_wrong_order(self):
        self.assertEqual(self.invoke(json.dumps(json.loads(ANSWER)[::-1]))["decision"], "rejected")

    def test_fallback(self):
        row = self.invoke(**{"X-Fallback-Attempts": "1"})
        self.assertEqual((row["decision"], row["reward"]), ("failed", None))

    def test_disabled(self):
        self.env.write_text("LLM_ENABLED=false")
        self.assertEqual(self.invoke()["outcome"], "disabled")
        self.assertFalse(self.calls)

    def test_no_ambient_key(self):
        self.env.write_text("LLM_ENABLED=true")
        self.assertEqual(self.invoke()["outcome"], "missing_api_key")
        self.assertFalse(self.calls)

    def test_refuse_permissive_config(self):
        self.env.write_text(ENV + "LLM_ALLOW_FALLBACK=true")
        self.assertEqual(self.invoke()["outcome"], "invalid_configuration")
        self.assertFalse(self.calls)

    def test_missing_audit(self):
        (self.root / ".local").touch()
        with self.assertRaises(OSError):
            execute(self.root, lambda cfg: self.fail("provider created before audit"))

    def test_synthetic_route_vectors_against_adapter(self):
        from .worker import IDS
        for model, route in zip(IDS, json.loads(ANSWER), strict=True):
            with self.subTest(model=model):
                transport = Fake((200, {}, {"data": [{"id": model}]}),
                                 (200, {"X-Routed-Via": route},
                                  {"choices": [{"message": {"content": "ok"}}]}))
                from .provider import Config
                provider = FreeLLMProvider(Config(enabled=True, model=model, api_key="mock-key"),
                                            transport=transport)
                result = provider.complete([{"role": "user", "content": "test"}], origin="synthetic")
                self.assertTrue(result.ok, result.status)

    def test_closed_categories(self):
        from .worker import eligible, BATCH
        self.assertTrue(all(eligible(task) for task in BATCH))
        for name in ("architecture", "plan", "security", "research", "shell",
                     "score", "batch", "extract --file", "../classify", None):
            self.assertFalse(eligible(name))
            with self.assertRaises(ValueError):
                execute(self.root, task=name)
        self.assertFalse((self.root / ".local").exists())

    def test_exact_structured_contracts(self):
        from .worker import score, BATCH, TASKS
        for task in BATCH:
            expected = TASKS[task].expected
            self.assertEqual(score(json.dumps(expected), task), (1, "pass"))
            for answer in ("[", "null", "{}", '["bad"]', json.dumps(expected[:2]),
                           json.dumps([expected[0]] * 3), json.dumps(expected + ("extra",)),
                           json.dumps([1, 2, 3]), json.dumps(expected) + " run code"):
                self.assertEqual(score(answer, task), (0, "fail"))

    def test_batch_ledger(self):
        from .worker import BATCH, TASKS
        import hashlib
        parent = "a" * 32
        for task in BATCH:
            answer = json.dumps(TASKS[task].expected, separators=(",", ":"))
            transport = Fake(CATALOG, (200, {"X-Routed-Via": "groq/openai/gpt-oss-120b"},
                {"model": "openai/gpt-oss-120b", "choices": [{"message": {"content": answer}}],
                 "usage": {"completion_tokens_details": {"reasoning_tokens": 12}}}))
            row = execute(self.root, lambda cfg: FreeLLMProvider(cfg, transport=transport),
                          task=task, parent=parent)
            self.assertEqual(row["output_sha256"], hashlib.sha256(answer.encode()).hexdigest())
            self.assertEqual(row["usage"]["reasoning_tokens"], 12)
            self.assertEqual(row["parent_task_id"], parent)
            self.assertIsNone(row["cost"])
            self.assertTrue(row["routing_verified"])
            for key in ("reason", "utc", "category", "objective_ref", "schema", "pin",
                        "max_tokens", "temperature", "timeout_seconds", "max_retries",
                        "actual_provider", "response_model", "input_sha256", "template_version",
                        "adapter_version", "latency_ms", "retry_count", "fallback_attempts",
                        "validation_result", "error_class", "decision", "escalation_reason"):
                self.assertIn(key, row)
        self.assertEqual(len(list(self.root.rglob("*.jsonl"))), 3)

        from .verify_batch import verify
        self.assertEqual(set(verify(parent, self.root)), set(BATCH))
        path = next(self.root.rglob("*.jsonl"))
        start, end = path.read_text().splitlines()
        tampered = dict(json.loads(end), output_sha256="0" * 64)
        path.write_text(start + "\n" + json.dumps(tampered))
        with self.assertRaises(ValueError):
            verify(parent, self.root)

    def test_timeout_escalation(self):
        transport = Fake(CATALOG, TimeoutError("local-secret"))
        row = execute(self.root, lambda cfg: FreeLLMProvider(cfg, transport=transport))
        self.assertEqual(row["escalation_reason"], "timeout")
        self.assertIsNone(row["reward"])
        self.assertEqual(len(transport.calls), 2)
        self.assertNotIn("local-secret", json.dumps(row))

    def test_api_error_privacy(self):
        transport = Fake(CATALOG, (502, {"X-Execution-Id": "exec-12"},
                         {"error": {"message": "local-secret", "code": "upstream_error"}}))
        row = execute(self.root, lambda cfg: FreeLLMProvider(cfg, transport=transport))
        self.assertEqual(row["attempts"][0]["execution_id"], "exec-12")
        self.assertEqual(row["attempts"][0]["api_error_code"], "upstream_error")
        self.assertNotIn("local-secret", json.dumps(row))
        self.assertEqual(row["escalation_reason"], "upstream_unavailable")

    def test_redaction_in_metadata(self):
        transport = Fake(CATALOG, (400, {"X-Execution-Id": "prefix-local-secret"},
                         {"error": {"code": "sensitive message", "message": "local-secret"}}))
        row = execute(self.root, lambda cfg: FreeLLMProvider(cfg, transport=transport))
        for key in ("api_error_code", "execution_id"):
            self.assertIsNone(row["attempts"][0][key])

    def test_detail_without_count(self):
        row = self.invoke(**{"X-Fallback-Detail": "PRIVATE"})
        self.assertEqual(row["escalation_reason"], "routing_mismatch")
        self.assertFalse(row["routing_verified"])
        self.assertIsNone(row["reward"])

    def test_batch_stops_at_rejection(self):
        from .worker import main
        with patch("sys.argv", ["worker", "batch", "--confirm-synthetic"]), patch(
                "inference.worker.execute", return_value={"decision": "rejected"}) as run, patch("builtins.print"):
            self.assertEqual(main(), 1)
            run.assert_called_once()

    def test_isolated_parameter_changes(self):
        from .provider import Config
        def payload(**kwargs):
            transport = Fake(CATALOG, (200, {"X-Routed-Via": "groq/openai/gpt-oss-120b"},
                                       {"choices": [{"message": {"content": "4"}}]}))
            provider = FreeLLMProvider(Config(enabled=True, api_key="local-secret", model=MODEL),
                                       transport=transport)
            result = provider.complete([{"role": "user", "content": "sum"}],
                                       origin="synthetic", **kwargs)
            self.assertTrue(result.ok)
            return transport.calls[-1][2]
        base = payload(max_tokens=512)
        self.assertEqual(payload(max_tokens=16), {**base, "max_tokens": 16})
        self.assertEqual(payload(max_tokens=512, temperature=None),
                         {k: v for k, v in base.items() if k != "temperature"})
        renamed = base.copy()
        renamed["max_completion_tokens"] = renamed.pop("max_tokens")
        self.assertEqual(payload(max_tokens=512, token_parameter="max_completion_tokens"), renamed)
        self.assertEqual(payload(max_tokens=512, token_parameter="max_completion_tokens", temperature=None),
                         {k: v for k, v in renamed.items() if k != "temperature"})

    def test_invalid_setting_before_network(self):
        from .provider import Config
        transport = Fake()
        provider = FreeLLMProvider(Config(enabled=True, api_key="local-secret", model=MODEL),
                                   transport=transport)
        for options in ({"token_parameter": "tools"}, {"temperature": float("nan")},
                        {"max_tokens": 0}, {"max_tokens": True}):
            result = provider.complete([{"role": "user", "content": "sum"}],
                                       origin="synthetic", **options)
            self.assertEqual(result.status, "invalid_settings")
        self.assertFalse(transport.calls)

    def test_ambiguous_headers(self):
        from .provider import Config, _transport
        with patch("inference.provider.http.client.HTTPConnection") as constructor:
            response = constructor.return_value.getresponse.return_value
            response.read.return_value = b"{}"
            for key in ("X-Routed-Via", "X-Fallback-Attempts"):
                response.getheaders.return_value = [(key, "1"), (key.lower(), "0")]
                with self.assertRaises(ValueError):
                    _transport(Config(), "GET", "/models", None, {})
