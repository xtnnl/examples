events = [{"label": v} for v in ("00027", "27", 27, "０００２７", "027", "00027\r")]
answers = ["tray:blue", "tray:red", "type", "format", "unknown", "format"]


def review(event, state):
    trays = {"00027": "blue", "27": "red"}
    value = event["label"]
    if not isinstance(value, str):
        return "type"
    if not value.isascii() or not value.isdecimal():
        return "format"
    return "tray:" + trays[value] if value in trays else "unknown"
