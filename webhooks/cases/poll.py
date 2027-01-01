def answer(user, choices):
    return {"poll_answer": {"poll_id": "p", "user": {"id": user},
                            "option_ids": choices}}

SAMPLES = [answer(10, [0, 1]), answer(20, [1]), answer(10, [0]), answer(20, [])]
EXPECT = ["1,1", "1,2", "1,1", "1,0"]

def review(event, state):
    vote = event["poll_answer"]
    poll = state.setdefault(vote["poll_id"], {})
    user = vote["user"]["id"]
    choices = set(vote["option_ids"])
    if choices:
        poll[user] = choices
    else:
        poll.pop(user, None)
    return ",".join(str(sum(i in a for a in poll.values()))
                    for i in (0, 1))
