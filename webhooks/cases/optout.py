SAMPLES = [{"action":"queue","id":"a"}, {"action":"queue","id":"b"}, {"action":"stop","id":"a"}, {"action":"take","id":"a"}, {"action":"take","id":"b"}]
EXPECT = ["queued:a", "queued:b", "stopped:a", "skip:a", "preview:b"]

def review(event, state):
    queue = state.setdefault("queue", set())
    allowed = state.setdefault("allowed", {"a", "b"})
    key = event["id"]
    if event["action"] == "stop":
        allowed.discard(key)
        return "stopped:" + key
    if event["action"] == "queue" and key in allowed:
        queue.add(key)
        return "queued:" + key
    if event["action"] == "take" and key in queue:
        queue.remove(key)
        if key in allowed:
            return "preview:" + key
    return "skip:" + key
