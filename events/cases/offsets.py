def bold(text, offset, length):
    entity = {"type": "bold", "offset": offset, "length": length}
    return {"message": {"text": text, "entities": [entity]}}


events = [bold("Код АБ7!", 4, 3), bold("📦 АБ7!", 3, 3),
          bold("📦 АБ7!", 1, 3), bold("Код АБ7!", 4, 12)]
answers = ["АБ7", "АБ7", "broken", "broken"]


def review(event, state):
    msg = event["message"]
    item = msg["entities"][0]
    start, size = item["offset"], item["length"]
    buf = msg["text"].encode("utf-16-le")
    end = 2 * (start + size)
    if start < 0 or size <= 0 or end > len(buf):
        return "broken"
    try:
        return buf[2 * start:end].decode("utf-16-le")
    except UnicodeDecodeError:
        return "broken"
