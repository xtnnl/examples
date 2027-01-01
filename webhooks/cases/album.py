def image(chat, mid, group):
    m = {"chat": {"id": chat}, "message_id": mid,
         "photo": [{"width": 90}, {"width": 720}]}
    if group:
        m["media_group_id"] = group
    return {"message": m}

SAMPLES = [image(7, 42, "m"), image(7, 41, "m"), image(7, 42, "m"), image(9, 41, "m"), image(7, 43, None)]
EXPECT = ["7/m:42", "7/m:41,42", "7/m:41,42", "9/m:41", "single:43"]

def review(event, state):
    msg = event["message"]
    chat, mid = msg["chat"]["id"], msg["message_id"]
    group = msg.get("media_group_id")
    if group is None:
        return f"single:{mid}"
    members = state.setdefault((chat, group), set())
    members.add(mid)
    return f"{chat}/{group}:" + ",".join(map(str, sorted(members)))
