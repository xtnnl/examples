SAMPLES = [{"seq":41}, {"seq":43}, {"seq":44}, {"seq":42}, {"seq":42}]
EXPECT = ["through=41 wait=-", "through=41 wait=42", "through=41 wait=42", "through=44 wait=-", "through=44 wait=-"]

def review(event, state):
    cursor = state.setdefault("cursor", 40)
    pending = state.setdefault("pending", set())
    if event["seq"] > cursor:
        pending.add(event["seq"])
    while cursor + 1 in pending:
        cursor += 1
        pending.remove(cursor)
    state["cursor"] = cursor
    need = str(cursor + 1) if pending else "-"
    return f"through={cursor} wait={need}"
