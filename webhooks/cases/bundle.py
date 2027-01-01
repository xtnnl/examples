package = {"sku":"gift", "qty":2, "parts":[{"sku":"tea","qty":3}, {"sku":"cup","qty":1}]}
SAMPLES = [{"lines":[package]}, {"lines":[package,{"sku":"tea","qty":1}]}, {"lines":[{"sku":"gift","qty":2,"parts":[]}]}]
EXPECT = ["cup=2 tea=6", "cup=2 tea=7", "check-kit"]

def review(event, state):
    counts = {}
    for line in event["lines"]:
        if "parts" in line and not line["parts"]:
            return "check-kit"
        for item in line.get("parts", [line]):
            sku = item["sku"]
            factor = line["qty"] if "parts" in line else 1
            counts[sku] = counts.get(sku, 0) + factor * item["qty"]
    return " ".join(f"{k}={counts[k]}" for k in sorted(counts))
