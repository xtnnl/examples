def edit(mid, text, field="edited_message"):
    return {field: {"chat": {"id": 8}, "message_id": mid, "text": text}}


events = [edit(61, "подъезд 1", "message"), edit(61, "подъезд 2"),
          edit(61, "подъезд 2"), edit(62, "подъезд 3")]
answers = ["new:61", "update:61", "same:61", "orphan:62"]


def review(event, state):
    edited = "edited_message" in event
    msg = event["edited_message" if edited else "message"]
    mid = msg["message_id"]
    key = msg["chat"]["id"], mid
    if key not in state:
        if edited:
            return f"orphan:{mid}"
        state[key] = msg["text"]
        return f"new:{mid}"
    if state[key] == msg["text"]:
        return f"same:{mid}"
    if not edited:
        return f"check:{mid}"
    state[key] = msg["text"]
    return f"update:{mid}"
