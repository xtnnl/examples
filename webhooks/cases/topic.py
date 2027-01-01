def message(chat, topic):
    msg = {"chat": {"id": chat}, "text": "test"}
    if topic is not None:
        msg.update(is_topic_message=True, message_thread_id=topic)
    return {"message": msg}

SAMPLES = [message(-7, 12), message(-7, 23), message(-8, 12), message(-7, None)]
EXPECT = ["repair:-7/12", "sales:-7/23", "manual", "manual"]

def review(event, state):
    routes = {(-7, 12): "repair", (-7, 23): "sales"}
    msg = event["message"]
    chat = msg["chat"]["id"]
    topic = msg.get("message_thread_id")
    if not msg.get("is_topic_message") or (chat, topic) not in routes:
        return "manual"
    return f"{routes[chat, topic]}:{chat}/{topic}"
