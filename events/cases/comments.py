issue = {"number": 42}
pr = {"number": 43, "pull_request": {"url": "https://example.org/pulls/43"}}
events = [
    {"action": "created", "issue": issue, "comment": {"id": 61}},
    {"action": "created", "issue": pr, "comment": {"id": 62}},
    {"action": "edited", "issue": pr, "comment": {"id": 62}},
    {"action": "deleted", "issue": issue, "comment": {"id": 61}},
]
headers = [{"X-GitHub-Event": "issue_comment"}] * len(events)
answers = ["help:42/61", "review:43/62", "skip:edited", "skip:deleted"]


def review(event, state):
    if event["action"] != "created":
        return "skip:" + event["action"]
    target = event["issue"]
    queue = "review" if "pull_request" in target else "help"
    return f"{queue}:{target['number']}/{event['comment']['id']}"
