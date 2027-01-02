old, new = -71, -1000000000071
events = [
    {"message": {"chat": {"id": old}, "migrate_to_chat_id": new}},
    {"message": {"chat": {"id": new}, "migrate_from_chat_id": old}},
    {"message": {"chat": {"id": new}}},
    {"message": {"chat": {"id": old}}},
    {"message": {"chat": {"id": -81}, "migrate_to_chat_id": new}},
]
answers = ["move:repair", "known:repair", "route:repair", "hold", "conflict"]


def review(event, state):
    routes = state.setdefault("routes", {-71: "repair", -81: "sales"})
    history = state.setdefault("moved", {})
    msg = event["message"]
    chat = msg["chat"]["id"]
    if "migrate_to_chat_id" in msg:
        source, dest = chat, msg["migrate_to_chat_id"]
    elif "migrate_from_chat_id" in msg:
        source, dest = msg["migrate_from_chat_id"], chat
    else:
        return "route:" + routes[chat] if chat in routes else "hold"
    if history.get(source) == dest and dest in routes:
        return "known:" + routes[dest]
    if source not in routes or dest in routes or dest in history:
        return "conflict"
    routes[dest] = routes.pop(source)
    history[source] = dest
    return "move:" + routes[dest]
