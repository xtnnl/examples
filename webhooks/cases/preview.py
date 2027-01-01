SAMPLES = [{"to":["buyer"],"cc":["manager"],"bcc":["archive"]}, {"to":["buyer"],"reply_to":"store"}, {"to":[]}, {"to":["buyer"],"extra_recipients":["test"]}]
EXPECT = ["preview:lab count=3", "preview:lab count=1", "blocked:empty", "blocked:fields"]

def review(event, state):
    allowed = {"to", "cc", "bcc", "reply_to"}
    if event.keys() - allowed:
        return "blocked:fields"
    if not event.get("to"):
        return "blocked:empty"
    recipients = sum(len(event.get(k, [])) for k in ("to", "cc", "bcc"))
    envelope = {"to": ["lab"], "cc": [], "bcc": []}
    state.setdefault("outbox", []).append(envelope)
    return "preview:" + envelope["to"][0] + f" count={recipients}"
