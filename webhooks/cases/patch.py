SAMPLES = [{"color":"red"}, {"note":""}, {"note":None}, {"note":"top"}, {"note":False}]
EXPECT = ["keep:side", "blank", "default", "set:top", "invalid:top"]

def review(event, state):
    state.setdefault("note", "side")
    if "note" not in event:
        return "keep:" + str(state["note"])
    note = event["note"]
    if note is not None and not isinstance(note, str):
        return "invalid:" + str(state["note"])
    state["note"] = note
    if note is None:
        return "default"
    return "blank" if note == "" else "set:" + note
