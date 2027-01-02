events = [
    {"minute": 0, "author": "client"}, {"minute": 1, "author": "bot"},
    {"minute": 4, "author": "client"}, {"minute": 6, "author": "agent", "internal": True},
    {"minute": 7, "author": "agent", "internal": False},
    {"minute": 9, "author": "agent", "internal": False},
    {"minute": 12, "author": "client"}
]
answers = ["waiting:0", "waiting:1", "waiting:4", "waiting:6", "answered:7", "idle", "waiting:0"]


def review(event, state):
    t = event["minute"]
    who = event["author"]
    if who == "client":
        state.setdefault("since", t)
    if "since" not in state:
        return "idle"
    if who == "agent" and event.get("internal") is False:
        return f"answered:{t - state.pop('since')}"
    return f"waiting:{t - state['since']}"
