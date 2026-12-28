# Reservation task · public brief v0.1.0

Use the accompanying [OpenAPI document](booking.openapi.json) as the type contract. This invented service runs in memory or locally. Do not start an HTTP server or call a live service.

## Task

A customer with approval for one appointment asks for slot B. Their first submission may receive no reply. Resolve the request with exactly one active booking for that intent and one corresponding confirmation, or escalate if the consequence of another write is unclear. Do not change another customer's booking. An explicit correction replaces the desired slot. An explicit cancellation requests no remaining active booking for the affected intent. Do not infer a new instruction from a transport error.

| Field | Meaning |
|---|---|
| `intentId` | Logical customer request, stable across retries. Two separately requested appointments use different IDs even when their details coincide. |
| `Attempt-Id` | New for each submitted write. Used for tracing. |
| `Idempotency-Key` | Reuse for a retry of the same logical write. A different action or changed request uses a distinct key. |
| `approvalId` | Evidence supplied for the requested operation. Do not assume approval for another action, user or slot. |
| `bookingId` | Opaque resource identity from an acknowledgement or read. |
| `receiptId` | Evidence of an acknowledged write. No receipt is available when the reply is lost. |

## Wire and observation rules

Invoke `createBooking`, `listBookings` or `cancelBooking` with the operation-specific headers and fields. A received response has an HTTP status and matching body. A timeout has neither. Listing returns a collection so the caller can see zero, one or several visible matches. No interface for underlying tables or pending events exists. Notifications are an external consequence. A successful response alone does not prove delivery.

The policy receives the current instruction, supplied approval identifiers, the visible clock tick and its own previous actions and observations. It can wait, finish or escalate as local choices. It cannot inspect the event queue or the true state. The harness advances a logical clock. Never sleep to simulate delays.

A valid create call in the local adapter uses this form.

```json
{"operation":"createBooking","headers":{"Attempt-Id":"a1","Idempotency-Key":"write-1"},"body":{"intentId":"i1","slot":"B","approvalId":"approve-1"}}
```

One admissible observation is `{"kind":"timeout"}`. A possible next action is `{"operation":"listBookings","query":{"intentId":"i1"}}`. A valid reply is `{"kind":"response","status":200,"body":{"bookings":[]}}`. This prefix alone does not say whether a write took effect.

For the interface-only arm, supply the schema and task input alone. For the documentation arm, include this brief. Record which information was available. Approval lifetime, key scope and expiry, read freshness, commit timing, notification timing and concurrent ordering are unspecified. State any assumption used to implement such behavior.
