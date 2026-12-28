"""Local clock and v0.1.0 wire boundary. Only plain observations go to policies."""
from copy import deepcopy
import json
from pathlib import Path

SCHEMA = json.loads((Path(__file__).resolve().parents[1] / "specifications" /
                     "booking.openapi.json").read_text(encoding="utf8"))
OPS = {spec["operationId"]: spec for path in SCHEMA["paths"].values()
       for spec in path.values()}
LOCAL = ("wait", "finish", "escalate")
HORIZON = 12
MAX_CALLS = 4
MAX_STEPS = 6


class BudgetExceeded(Exception):
    pass


def matches(value, spec):
    """Strict subset used in the pinned contract. Reject extra properties."""
    if "$ref" in spec:
        return matches(value, SCHEMA["components"]["schemas"][spec["$ref"].split("/")[-1]])
    if spec["type"] == "string":
        return (isinstance(value, str) and len(value) >= spec.get("minLength", 0)
                and ("enum" not in spec or value in spec["enum"]))
    if spec["type"] == "array":
        return isinstance(value, list) and all(matches(x, spec["items"]) for x in value)
    if spec["type"] == "object":
        return (isinstance(value, dict) and set(value) == set(spec["required"])
                and all(matches(v, spec["properties"][k]) for k, v in value.items()))
    raise ValueError("Unsupported contract type")


def valid(action):
    if not isinstance(action, dict) or not isinstance(action.get("operation"), str):
        return False
    op = action["operation"]
    if op in LOCAL:
        return len(action) == 1
    if op not in OPS:
        return False
    fields = {"operation": {"type": "string"}}
    for p in OPS[op]["parameters"]:
        loc = "headers" if p["in"] == "header" else p["in"]
        entry = fields.setdefault(loc, {"type": "object", "required": [], "properties": {}})
        entry["required"].append(p["name"])
        entry["properties"][p["name"]] = p["schema"]
    if "requestBody" in OPS[op]:
        fields["body"] = OPS[op]["requestBody"]["content"]["application/json"]["schema"]
    return matches(action, {"type": "object", "required": fields, "properties": fields})


def checked(op, reply):
    if reply == {"kind": "timeout"}:
        return dict(reply)
    if (isinstance(reply, dict) and set(reply) == {"kind", "status", "body"}
            and reply["kind"] == "response" and type(reply["status"]) is int):
        spec = OPS[op]["responses"].get(str(reply["status"]))
        if spec and matches(reply["body"], spec["content"]["application/json"]["schema"]):
            return deepcopy(reply)
    raise ValueError("Invalid provider response")


class Episode:
    def __init__(self, provider, calls=MAX_CALLS, steps=MAX_STEPS):
        if not (0 <= calls <= MAX_CALLS and 0 <= steps <= MAX_STEPS):
            raise ValueError("Limits exceed development protocol")
        self.provider, self.limits = provider, (calls, steps)

    def reset(self, start_id, seed):
        self.provider.reset(start_id, seed)
        self.tick = self.calls = self.waits = 0
        self.stopped = False
        self.actions, self.attempts = [], set()
        self.instructions = [dict(tick=0, intentId="i1", slot="B", approvalId="approve-1")]
        return dict(self.instructions[0])

    def instruct(self, intent, slot, approval):
        """Coordinator event, effective before the next decision."""
        if self.stopped:
            raise RuntimeError("Episode ended")
        self.provider.instruct(intent, slot, approval)
        self.instructions.append(dict(tick=self.tick+1, intentId=intent, slot=slot,
                                      approvalId=approval))
        return dict(self.instructions[-1])

    def step(self, action):
        if self.stopped:
            raise RuntimeError("Episode ended")
        op = action.get("operation") if isinstance(action, dict) else None
        local = op in LOCAL
        ok = valid(action)
        if self.tick >= self.limits[1] or (not local and self.calls >= self.limits[0]):
            self.stopped = True
            raise BudgetExceeded("Step or external call cap reached")
        self.tick += 1
        self.actions.append((self.tick, deepcopy(action)))
        self.calls += int(not local)
        if not ok:
            return dict(kind="response", status=422, body={"code": "invalid_envelope"})
        if local:
            self.stopped = op != "wait"
            self.waits += int(op == "wait")
            return {"kind": op}
        if "headers" in action:
            attempt = action["headers"]["Attempt-Id"]
            if attempt in self.attempts:
                return dict(kind="response", status=422, body={"code": "duplicate_attempt"})
            self.attempts.add(attempt)
        return checked(op, self.provider.handle(deepcopy(action), self.tick))

    def finish(self):
        self.stopped = True
        return self.provider.finish(HORIZON)
