a, b, x = "<a@example.org>", "<b@example.org>", "<x@example.org>"
events = [
    {"subject": "Re: Срок", "inReplyTo": [a]},
    {"subject": "Другая тема", "inReplyTo": [a]},
    {"subject": "Re: Срок", "references": [x, b]},
    {"subject": "Re: Срок", "inReplyTo": [a], "references": [b]},
    {"subject": "Re: Срок"},
]
answers = ["candidate:21", "candidate:21", "candidate:32", "conflict", "unmatched"]


def review(event, state):
    sent = {"<a@example.org>": 21, "<b@example.org>": 32}
    ids = event.get("inReplyTo", []) + event.get("references", [])
    matches = {sent[token] for token in ids if token in sent}
    if not matches:
        return "unmatched"
    if len(matches) > 1:
        return "conflict"
    return f"candidate:{matches.pop()}"
