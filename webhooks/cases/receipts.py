SAMPLES = [{"v":1,"desk":"A","ticket":"007"}, {"v":2,"pos":{"desk":"B","ticket":"007"}}, {"v":3,"desk":"C","ticket":"008"}, {"v":2,"desk":"D","ticket":"009"}, {"v":1,"desk":"A","ticket":10}]
EXPECT = ["A/007", "B/007", "version", "shape", "shape"]

def review(event, state):
    version = event.get("v")
    if type(version) is not int or version not in (1, 2):
        return "version"
    data = event if version == 1 else event.get("pos")
    if not isinstance(data, dict):
        return "shape"
    keys = [data.get("desk"), data.get("ticket")]
    if not all(type(v) is str and v for v in keys):
        return "shape"
    return "/".join(keys)
