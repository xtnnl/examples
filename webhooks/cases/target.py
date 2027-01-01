def update(branch, changes):
    return {"object_kind": "merge_request",
            "object_attributes": {"action": "update", "target_branch": branch},
            "changes": changes}

SAMPLES = [
    update("main", {"title": {"previous": "A", "current": "B"}}),
    update("release", {"target_branch": {"previous": "main", "current": "release"}}),
    update("release", {}), update("main", {"target_branch": {"previous": "release", "current": "main"}})]
EXPECT = ["keep", "replace:main->release", "keep", "replace:release->main"]

def review(event, state):
    if event["object_kind"] != "merge_request":
        return "ignore"
    if event["object_attributes"]["action"] != "update":
        return "ignore"
    pair = event["changes"].get("target_branch")
    if pair is None:
        return "keep"
    old, new = pair["previous"], pair["current"]
    if new != event["object_attributes"]["target_branch"]:
        return "inspect"
    return "keep" if old == new else f"replace:{old}->{new}"
