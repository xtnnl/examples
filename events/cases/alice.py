events = [
    {"request": {"type": "ButtonPressed", "payload": {"room": "B"}}},
    {"request": {"type": "SimpleUtterance", "command": "синий зал"}},
    {"request": {"type": "ButtonPressed", "payload": {"room": "C"}}},
    {"request": {"type": "SimpleUtterance", "command": ""}},
]
answers = ["room:B", "room:B", "ask", "ask"]


def review(event, state):
    req = event["request"]
    if req["type"] == "ButtonPressed":
        room = req.get("payload", {}).get("room")
    elif req["type"] == "SimpleUtterance":
        names = {"синий зал": "B", "белый зал": "A"}
        room = names.get(req.get("command", "").strip().lower())
    else:
        return "ask"
    return "room:" + room if room in ("A", "B") else "ask"
