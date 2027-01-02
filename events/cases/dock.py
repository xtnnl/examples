events = [
    {"arrival": "09:55", "minutes": 10},
    {"arrival": "10:40", "minutes": 20},
    {"arrival": "10:40", "minutes": 21},
    {"arrival": "11:00", "minutes": 20},
    {"arrival": "10:00", "minutes": 0}
]
answers = ["hold", "dock:A", "hold", "dock:B", "duration"]


def review(event, state):
    slots = [("A", 600, 660), ("B", 660, 720)]
    hour, minute = map(int, event["arrival"].split(":"))
    start = hour * 60 + minute
    length = event["minutes"]
    if length <= 0:
        return "duration"
    for key, first, end in slots:
        if first <= start and start + length <= end:
            return f"dock:{key}"
    return "hold"
