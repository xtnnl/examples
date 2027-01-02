events = [
    {"drop": "X"}, {"drop": "Y"}, {"decline": "A"},
    {"accept": "A"}, {"accept": "B"}, {"drop": "X"}
]
answers = ["offer:A", "unknown", "offer:B", "expired", "booked:B", "unknown"]


def review(event, state):
    confirmed = state.setdefault("booked", {"X"})
    line = state.setdefault("line", ["A", "B", "C"])
    if "drop" in event:
        if event["drop"] not in confirmed:
            return "unknown"
        confirmed.remove(event["drop"])
    else:
        who = event.get("accept") or event["decline"]
        if state.get("offer") != who:
            return "expired"
        del state["offer"]
        if "accept" in event:
            confirmed.add(who)
            return "booked:" + who
    if not line:
        return "free"
    state["offer"] = line.pop(0)
    return "offer:" + state["offer"]
