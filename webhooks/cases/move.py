SAMPLES = [{"id":"r","old":"A10","new":"B11"}, {"id":"r","old":"A10","new":"B12"}, {"id":"r","old":"A10","new":"A13"}]
EXPECT = ["busy:A10=r,B11=s", "moved:B11=s,B12=r", "stale:B11=s,B12=r"]

def review(event, state):
    slots = state.setdefault("slots", {"A10":"r", "B11":"s"})
    old, new, key = event["old"], event["new"], event["id"]
    if slots.get(old) != key:
        result = "stale"
    elif new in slots:
        result = "busy"
    else:
        slots[new] = slots.pop(old)
        result = "moved"
    plan = ",".join(f"{k}={slots[k]}" for k in sorted(slots))
    return result + ":" + plan
