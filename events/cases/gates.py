events = [
    {"ticket": 6, "gate": "west", "direction": "in"},
    {"ticket": 6, "gate": "east", "direction": "in"},
    {"ticket": 6, "gate": "east", "direction": "out"},
    {"ticket": 6, "gate": "west", "direction": "out"},
    {"ticket": 6, "gate": "west", "direction": "in"},
]
answers = ["enter:1", "inside:1", "exit:0", "outside:0", "enter:1"]


def review(event, state):
    inside = state.setdefault("inside", set())
    ticket = event["ticket"]
    if event["direction"] == "in":
        status = "inside" if ticket in inside else "enter"
        inside.add(ticket)
    elif event["direction"] == "out":
        status = "exit" if ticket in inside else "outside"
        inside.discard(ticket)
    else:
        return "check"
    return f"{status}:{len(inside)}"
