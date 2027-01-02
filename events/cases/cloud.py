attributes = {"id": "m7", "type": "demo.picked", "source": "/desk", "specversion": "1.0"}
item = {"bin": 12}
events = [{**attributes, "data": item}, item, item]
headers = [
    {"Content-Type": "application/cloudevents+json"},
    {"ce-" + k: v for k, v in attributes.items()},
    {"ce-" + k: v for k, v in attributes.items() if k != "source"},
]
answers = ["structured:/desk/m7/12", "binary:/desk/m7/12", "missing:source"]


def review(event, state, headers):
    mime = headers["Content-Type"].split(";")[0].strip().lower()
    if mime == "application/cloudevents+json":
        mode, attrs, data = "structured", event, event["data"]
    elif mime == "application/json":
        mode, data = "binary", event
        attrs = {k: headers.get("ce-" + k) for k in attributes}
    else:
        return "unsupported"
    for key in attributes:
        if not attrs.get(key):
            return "missing:" + key
    return f"{mode}:{attrs['source']}/{attrs['id']}/{data['bin']}"
