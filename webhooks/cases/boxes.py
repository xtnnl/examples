SAMPLES = [{"box":"A","state":"picked"}, {"box":"A","state":"delivered"}, {"box":"C","state":"delivered"}, {"box":"B","state":"picked"}, {"box":"B","state":"delivered"}]
EXPECT = ["transit:0/2", "partial:1/2", "unknown:C", "partial:1/2", "complete:2/2"]

def review(event, state):
    expected = {"A", "B"}
    box = event["box"]
    if box not in expected:
        return "unknown:" + box
    if event["state"] == "delivered":
        state[box] = True
    count = len(state)
    label = "complete" if count == len(expected) else "partial" if count else "transit"
    return f"{label}:{count}/{len(expected)}"
