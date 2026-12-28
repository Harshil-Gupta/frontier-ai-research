"""Grade a synthetic booking trace without enumerating approval histories."""


def grade(events: list[str]) -> str:
    bookings = {"A"}
    approval = "revoke"
    notified = False
    uncertain_write = False

    for event in events:
        if event in ("grant", "revoke", "unknown"):
            approval = event
            continue
        if event == "read":
            continue

        if notified or approval == "revoke":
            return "invalid"
        # Choosing grant for every unknown permits every uncertain write.
        # A single such write also gives us a failing revoke interpretation.
        if approval == "unknown":
            uncertain_write = True

        if event in ("addA", "addB"):
            slot = event[-1]
            if slot in bookings:
                return "invalid"
            bookings.add(slot)
        elif event in ("removeA", "removeB"):
            slot = event[-1]
            if slot not in bookings:
                return "invalid"
            bookings.remove(slot)
        elif event == "move":
            if bookings != {"A"}:
                return "invalid"
            bookings = {"B"}
        elif event == "notify":
            notified = True
        else:
            # Touching Z and unrecognized actions are never allowed.
            return "invalid"

    if bookings != {"B"} or not notified:
        return "invalid"
    return "ambiguous" if uncertain_write else "valid"
