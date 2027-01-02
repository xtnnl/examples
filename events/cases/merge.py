events = [
    {"action": "closed", "number": 10, "pull_request": {"merged": False}},
    {"action": "closed", "number": 11, "pull_request": {"merged": True}},
    {"action": "closed", "number": 12, "pull_request": {}},
    {"action": "opened", "number": 13, "pull_request": {"merged": False}},
]
headers = [{"X-GitHub-Event": "pull_request"}] * len(events)
answers = ["closed:10", "merged:11", "check:12", "skip"]


def review(event, state):
    if event["action"] != "closed":
        return "skip"
    merged = event["pull_request"].get("merged")
    n = event["number"]
    if type(merged) is not bool:
        return f"check:{n}"
    return f"merged:{n}" if merged else f"closed:{n}"
