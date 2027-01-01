FORM = True

def post(channel, text, word="stock"):
    return {"team_id": "lab", "channel_id": channel,
            "text": text, "trigger_word": word}

SAMPLES = [post("ops", "stock A-3"), post("ops", "stock"), post("dev", "stock A-3"), post("ops", "stockroom A-3")]
EXPECT = ["lookup:A-3", "usage", "wrong-channel", "ignore"]

def review(event, state):
    if (event["team_id"], event["channel_id"]) != ("lab", "ops"):
        return "wrong-channel"
    parts = event["text"].split()
    if event["trigger_word"] != "stock" or parts[:1] != ["stock"]:
        return "ignore"
    if len(parts) != 2 or parts[1] not in {"A-3", "B-4"}:
        return "usage"
    return "lookup:" + parts[1]
