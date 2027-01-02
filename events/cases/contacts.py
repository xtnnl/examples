events = [
    {"merge": [9, 14]}, {"merge": [14, 23]}, {"contact": 9},
    {"merge": [23, 9]}, {"merge": [9, 42]}, {"contact": 42}
]
answers = ["alias:9>14", "alias:14>23", "link:23", "cycle", "conflict", "link:42"]


def review(event, state):
    def canonical(number):
        while number in state:
            number = state[number]
        return number

    if "contact" in event:
        return f"link:{canonical(event['contact'])}"
    old, new = event["merge"]
    if canonical(new) == old:
        return "cycle"
    if old in state:
        return "known" if canonical(old) == canonical(new) else "conflict"
    state[old] = new
    return f"alias:{old}>{new}"
