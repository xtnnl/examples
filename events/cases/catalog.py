events = [
    {"kind": "changes", "items": ["A", "B"]},
    {"kind": "full", "items": ["A", "B", "B"], "total": 3},
    {"kind": "full", "items": ["A", "B"], "total": 3},
    {"kind": "full", "items": ["A", "B"], "total": 2},
    {"kind": "full", "items": [], "total": 0}
]
answers = ["update-only", "duplicate", "incomplete", "review:C", "empty-hold"]


def review(event, state):
    live = {"A", "B", "C"}
    if event["kind"] != "full":
        return "update-only"
    keys = set(event["items"])
    if len(keys) != len(event["items"]):
        return "duplicate"
    if len(keys) != event["total"]:
        return "incomplete"
    if not keys:
        return "empty-hold"
    return "review:" + (",".join(sorted(live - keys)) or "none")
