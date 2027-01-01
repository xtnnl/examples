SAMPLES = [{"branch":"east","order":"15"}, {"branch":"west","order":"15"}, {"branch":"east","order":"16"}, {"branch":"trial","order":"15"}]
EXPECT = ["pick:E-2", "pick:W-5", "unknown-order", "unknown-store"]

def review(event, state):
    bindings = {"east": "E", "west": "W"}
    orders = {("E","15"): "E-2", ("W","15"): "W-5"}
    tenant = bindings.get(event["branch"])
    if tenant is None:
        return "unknown-store"
    shelf = orders.get((tenant, event["order"]))
    return "unknown-order" if shelf is None else "pick:" + shelf
