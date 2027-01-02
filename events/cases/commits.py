def push(total, shown):
    return {"object_kind": "push", "total_commits_count": total,
            "commits": [{"id": f"{n:040x}"} for n in range(total, total - shown, -1)]}


events = [push(20, 20), push(23, 20), push(0, 0), push(2, 3)]
headers = [{"X-Gitlab-Event": "Push Hook"}] * len(events)
answers = ["complete:20", "missing:3", "empty", "check"]


def review(event, state):
    total = event["total_commits_count"]
    shown = len(event["commits"])
    if shown > total:
        return "check"
    if total == 0:
        return "empty"
    if shown < total:
        return f"missing:{total - shown}"
    return f"complete:{total}"
