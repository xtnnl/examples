def group(status, omitted, **members):
    return {"groupKey": "disk", "status": status, "truncatedAlerts": omitted,
            "alerts": [{"fingerprint": key, "status": value}
                       for key, value in members.items()]}

SAMPLES = [group("firing", 0, A="firing", B="firing"), group("firing", 0, A="resolved", B="firing"), group("firing", 1, C="firing"), group("resolved", 0, B="resolved", C="resolved")]
EXPECT = ["open=A,B omitted=0", "open=B omitted=0", "open=B,C omitted=1", "open=- omitted=0"]

def review(event, state):
    active = state.setdefault(event["groupKey"], set())
    for item in event["alerts"]:
        key = item["fingerprint"]
        if item["status"] == "resolved":
            active.discard(key)
        elif item["status"] == "firing":
            active.add(key)
    keys = ",".join(sorted(active)) or "-"
    return f'open={keys} omitted={event["truncatedAlerts"]}'
