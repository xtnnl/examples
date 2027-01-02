def note(n, kind, action, private=False):
    return {"project_id": 3, "object_kind": "note", "object_attributes": {
        "id": n, "noteable_type": kind, "action": action, "internal": private}}


events = [note(4, "MergeRequest", "create"), note(4, "MergeRequest", "update"),
          note(5, "Issue", "create", True), note(6, "Commit", "create"),
          note(7, "Issue", "update")]
headers = [{"X-Gitlab-Event": "Note Hook"}] * len(events)
answers = ["new:review/4", "revise:review/4", "internal", "skip", "lookup:7"]


def review(event, state):
    a = event["object_attributes"]
    if a.get("internal") is not False:
        return "internal"
    queue = {"Issue": "tasks", "MergeRequest": "review"}.get(a["noteable_type"])
    if queue is None:
        return "skip"
    n = a["id"]
    key = event["project_id"], n
    if key in state:
        return f"revise:{state[key]}/{n}"
    if a["action"] != "create":
        return f"lookup:{n}"
    state[key] = queue
    return f"new:{queue}/{n}"
