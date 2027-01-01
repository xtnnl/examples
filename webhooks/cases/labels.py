def change(action, name, labels):
    return {"action": action, "label": {"name": name},
            "issue": {"number": 18, "labels": [{"name": t} for t in labels]}}

SAMPLES = [change("labeled", "qa", ["qa"]), change("labeled", "docs", ["qa", "docs"]), change("unlabeled", "qa", ["docs"]), {"action": "edited", "issue": {"number": 18}}]
EXPECT = ["start:18", "skip:docs", "cancel:18", "ignore"]

def review(event, state):
    action = event["action"]
    if action not in ("labeled", "unlabeled"):
        return "ignore"
    label = event["label"]["name"]
    if label != "qa":
        return f"skip:{label}"
    verb = "start" if action == "labeled" else "cancel"
    return f'{verb}:{event["issue"]["number"]}'
