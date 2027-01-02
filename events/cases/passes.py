events = [
    {"grant": "trial", "until": 20}, {"grant": "course", "until": 25},
    {"revoke": "trial"}, {"grant": "bonus", "until": 12},
    {"revoke": "course"}, {"revoke": "trial"}
]
answers = ["through:20", "through:25", "through:25", "through:25", "off", "off"]


def review(event, state):
    today = 16
    if "revoke" in event:
        state.pop(event["revoke"], None)
    else:
        state[event["grant"]] = event["until"]
    last = max(state.values(), default=0)
    return f"through:{last}" if last >= today else "off"
