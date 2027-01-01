FORM = True

def deleted(portal, deal):
    return {"event": "ONCRMDEALDELETE",
            "auth[member_id]": portal, "data[FIELDS][ID]": deal}

SAMPLES = [deleted("P", "81"), deleted("P", "81"), deleted("Q", "81"), deleted("P", "82")]
EXPECT = ["archive:work-3", "archived:work-3", "unmapped", "archive:work-8"]

def review(event, state):
    links = {("P", "81"): "work-3", ("P", "82"): "work-8"}
    if event["event"] != "ONCRMDEALDELETE":
        return "ignore"
    pair = event["auth[member_id]"], event["data[FIELDS][ID]"]
    if pair not in links:
        return "unmapped"
    verb = "archived" if pair in state else "archive"
    state[pair] = True
    return f"{verb}:{links[pair]}"
