events = [
    {"cost": {"A": 100, "B": 100, "C": 100}, "off": 2},
    {"cost": {"C": 100, "B": 100, "A": 100}, "off": 2},
    {"cost": {"A": 100, "B": 200, "C": 300}, "off": 5},
    {"cost": {"A": 100}, "off": 101}
]
answers = ["A=1 B=1 C=0", "A=1 B=1 C=0", "A=1 B=2 C=2", "check"]


def review(event, state):
    price, amount = event["cost"], event["off"]
    if any(type(x) is not int or x < 0 for x in [*price.values(), amount]):
        return "check"
    total = sum(price.values())
    if not total or amount > total:
        return "check"
    share = {k: divmod(amount * v, total) for k, v in price.items()}
    parts = {k: q for k, (q, r) in share.items()}
    order = sorted(price, key=lambda k: (-share[k][1], k))
    for k in order[:amount - sum(parts.values())]:
        parts[k] += 1
    return " ".join(f"{k}={parts[k]}" for k in sorted(price))
