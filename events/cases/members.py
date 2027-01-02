active = {"status": "member"}
muted = {"status": "restricted", "is_member": True}
out = {"status": "restricted", "is_member": False}
left = {"status": "left"}


def change(before, after):
    return {"chat_member": {"old_chat_member": before, "new_chat_member": after}}


events = [change(active, muted), change(muted, out), change(out, left),
          change(left, active), change(active, {"status": "restricted"})]
answers = ["keep", "leave", "keep", "join", "check"]


def present(row):
    if row["status"] == "restricted":
        value = row.get("is_member")
        return value if type(value) is bool else None
    if row["status"] in {"member", "creator", "administrator"}:
        return True
    if row["status"] in {"left", "kicked"}:
        return False


def review(event, state):
    e = event["chat_member"]
    a = present(e["old_chat_member"])
    b = present(e["new_chat_member"])
    if None in (a, b):
        return "check"
    if a == b:
        return "keep"
    return "join" if b else "leave"
