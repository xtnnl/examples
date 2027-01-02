events = [
    {"line": 7, "sku": "A", "units": 1},
    {"line": 7, "sku": "C", "units": 2},
    {"line": 7, "sku": "B", "units": 3},
    {"line": 7, "sku": "B", "units": 2},
    {"line": 8, "sku": "B", "units": 1}
]
answers = ["7:A=1 B=0 open=2", "ask", "over", "7:A=1 B=2 open=0", "8:A=0 B=1 open=0"]


def review(event, state):
    requested = {7: 3, 8: 1}
    line, sku, n = event["line"], event["sku"], event["units"]
    allowed = {7: ("A", "B"), 8: ("B",)}
    if sku not in allowed[line]:
        return "ask"
    items = state.setdefault(line, {"A": 0, "B": 0})
    left = requested[line] - sum(items.values())
    if n > left or n < 1:
        return "over"
    items[sku] += n
    return f"{line}:A={items['A']} B={items['B']} open={left-n}"
