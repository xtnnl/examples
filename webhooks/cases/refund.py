from decimal import Decimal

def refund(rid, pid, value):
    return {"event": "refund.succeeded", "object": {
        "id": rid, "payment_id": pid, "status": "succeeded",
        "amount": {"currency": "RUB", "value": value}}}

SAMPLES = [refund("a", "p", "250.00"), refund("a", "p", "250.00"), refund("b", "q", "250.00"), refund("c", "p", "250.00"), refund("d", "p", "700.00")]
EXPECT = ["left=750.00", "repeat", "check-payment", "left=500.00", "check-limit"]

def review(event, state):
    item = event["object"]
    if event["event"] != "refund.succeeded" or item["status"] != "succeeded":
        return "check-status"
    amount = item["amount"]
    if item["payment_id"] != "p" or amount["currency"] != "RUB":
        return "check-payment"
    rid, value = item["id"], Decimal(amount["value"])
    if rid in state:
        return "repeat" if state[rid] == value else "check-value"
    left = Decimal("1000.00") - sum(state.values())
    if not 0 < value <= left:
        return "check-limit"
    state[rid] = value
    return f"left={left - value:.2f}"
