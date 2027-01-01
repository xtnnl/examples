def report(run, attempt, result):
    return {"repo": "demo/app", "run": run, "attempt": str(attempt), "result": result}

SAMPLES = [report("80", 1, "failed"), report("80", 2, "passed"), report("80", 2, "passed"), report("80", 1, "failed"), report("81", 1, "failed")]
EXPECT = ["80/1:failed", "80/2:passed", "same", "older", "81/1:failed"]

def review(event, state):
    key = event["repo"], event["run"]
    current = int(event["attempt"])
    last, result = state.get(key, (0, None))
    if current < last:
        return "older"
    if current == last:
        return "same" if result == event["result"] else "inspect"
    state[key] = current, event["result"]
    return f'{key[1]}/{current}:{event["result"]}'
