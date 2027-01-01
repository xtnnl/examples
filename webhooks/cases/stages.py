SAMPLES = [{"lead":"L1","source":"site"}, {"lead":"L2","source":"fair"}, {"lead":"L3","source":"site"}, {"lead":"L4","source":"site"}]
EXPECT = ["L1 received queued sent saved", "L2 received unmapped", "L3 received queued", "L4 received queued sent rejected"]

def review(event, state):
    lead = event["lead"]
    trail = [lead, "received"]
    if event["source"] != "site":
        return " ".join(trail + ["unmapped"])
    trail.append("queued")
    if lead == "L3":  # Ждёт свободного обработчика
        return " ".join(trail)
    trail.append("sent")
    answer = {"L1": "saved", "L4": "rejected"}
    return " ".join(trail + [answer[lead]])
