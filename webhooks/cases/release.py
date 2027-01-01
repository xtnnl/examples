def change(action, tag, old=None):
    data = {"action": action, "release": {"id": 19, "tag_name": tag}}
    if old:
        data["changes"] = {"tag_name": {"from": old}}
    return data

SAMPLES = [change("published", "v2"), change("updated", "v2"), change("updated", "v2.1", "v2"), change("deleted", "v2.1")]
EXPECT = ["announce:v2", "edit:19", "check:v2->v2.1", "withdraw:19"]

def review(event, state):
    action = event["action"]
    key = event["release"]["id"]
    tag = event["release"]["tag_name"]
    if action == "published":
        return f"announce:{tag}"
    if action == "deleted":
        return f"withdraw:{key}"
    if action != "updated":
        return "inspect"
    old = event.get("changes", {}).get("tag_name", {}).get("from")
    return f"check:{old}->{tag}" if old and old != tag else f"edit:{key}"
