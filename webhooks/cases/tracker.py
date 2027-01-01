SAMPLES = [{"issue":"LAB-17","request":"x"}, {"issue":"LAB-17","request":"x"}, {"issue":"LAB-17","request":"y"}, {"issue":"LAB-18","request":"x"}, {"issue":"{{issue.key}}","request":"z"}]
EXPECT = ["new:LAB-17", "retry", "new:LAB-17", "conflict", "template"]

def review(event, state):
    issue, key = event["issue"], event["request"]
    if not issue or not key or "{" in issue + key:
        return "template"
    if key in state:
        return "retry" if issue == state[key] else "conflict"
    state[key] = issue
    return "new:" + issue
