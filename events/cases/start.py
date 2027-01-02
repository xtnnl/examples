def begin(payload):
    return {"update_type": "bot_started", "user": {"user_id": 5}, "payload": payload}


events = [begin(None), begin("fair"), begin("flyer"), begin("staff")]
answers = ["menu:first=-", "demo:first=fair", "guide:first=fair", "menu:first=fair"]


def review(event, state):
    pages = {"fair": "demo", "flyer": "guide"}
    tag = event.get("payload")
    user = event["user"]["user_id"]
    if tag in pages:
        state.setdefault(user, tag)
    return pages.get(tag, "menu") + ":first=" + state.get(user, "-")
