def tap(number, user, data):
    return {"callback_query": {"id": str(number), "from": {"id": user}, "data": data}}


events = [tap(31, 7, "ok:28:2"), tap(32, 8, "ok:28:3"),
          tap(33, 7, "ok:28:3"), tap(34, 7, "ok:28:3")]
answers = ["refresh", "wrong-user", "confirm:28", "already"]


def review(event, state):
    query = event["callback_query"]
    order, version, owner = 28, 3, 7
    if query["from"]["id"] != owner:
        return "wrong-user"
    if query.get("data") != f"ok:{order}:{version}":
        return "refresh"
    if state.get(order):
        return "already"
    state[order] = True
    return f"confirm:{order}"
