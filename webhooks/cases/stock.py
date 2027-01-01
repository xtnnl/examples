SAMPLES = [{"op":"change","qty":3}, {"op":"set","qty":10}, {"op":"change","qty":-2}, {"op":"set","qty":8}, {"op":"set","qty":0}, {"op":"change","qty":-1}]
EXPECT = ["need-base", "stock=10", "stock=8", "stock=8", "stock=0", "check:0"]

def review(event, state):
    op, n = event["op"], event["qty"]
    if op == "change" and "qty" not in state:
        return "need-base"
    if op not in ("set", "change") or type(n) is not int:
        return "unknown"
    value = n if op == "set" else state["qty"] + n
    if value < 0:
        return "check:" + str(state.get("qty", "?"))
    state["qty"] = value
    return f"stock={value}"
