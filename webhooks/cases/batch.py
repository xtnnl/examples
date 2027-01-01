first = {"orders": [{"id":"A","qty":2}, {"id":"B","qty":0}, {"id":"C","qty":1}]}
SAMPLES = [first, first, {"orders": [{"id":"B","qty":3}]}, {"orders": [{"id":"C","qty":4}]}]
EXPECT = ["A:new B:qty C:new total=3", "A:seen B:qty C:seen total=3", "B:new total=6", "C:conflict total=6"]

def review(event, state):
    report = []
    for order in event["orders"]:
        key, qty = order["id"], order.get("qty")
        if type(qty) is not int or qty <= 0:
            status = "qty"
        elif key in state:
            status = "seen" if state[key] == qty else "conflict"
        else:
            state[key] = qty
            status = "new"
        report.append(f"{key}:{status}")
    return " ".join(report) + f" total={sum(state.values())}"
