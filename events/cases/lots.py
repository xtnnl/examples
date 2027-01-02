# Код, последний день продажи в месяце, свободные штуки
lots = [("C", 26, 4), ("A", 18, 3), ("B", 21, 2)]
events = [{"day": 20, "pieces": 4}, {"day": 21, "pieces": 2},
          {"day": 22, "pieces": 5}, {"day": 27, "pieces": 1}]
answers = ["B=2 C=2", "B=2", "short:1", "short:1"]


def review(event, state):
    left = event["pieces"]
    plan = []
    for code, last, free in sorted(lots, key=lambda x: (x[1], x[0])):
        if event["day"] > last:
            continue
        take = min(free, left)
        if take:
            plan.append(f"{code}={take}")
            left -= take
        if not left:
            break
    return f"short:{left}" if left else " ".join(plan)
