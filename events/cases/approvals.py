events = [
    {"person": 2, "role": "design", "v": 4},
    {"person": 2, "role": "copy", "v": 4},
    {"person": 3, "role": "copy", "v": 3},
    {"person": 8, "role": "copy", "v": 4},
    {"person": 3, "role": "copy", "v": 4},
    {"person": 3, "role": "copy", "v": 4}
]
answers = ["need:copy", "same-person", "old", "role", "ready", "recorded"]


def review(event, state):
    allowed = {"design": {1, 2}, "copy": {2, 3}}
    person = event["person"]
    role = event["role"]
    if event["v"] != 4:
        return "old"
    if person not in allowed.get(role, set()):
        return "role"
    if role in state:
        return "recorded"
    if person in state.values():
        return "same-person"
    state[role] = person
    missing = allowed.keys() - state.keys()
    return "need:" + ",".join(sorted(missing)) if missing else "ready"
