from datetime import datetime, timedelta, timezone

SAMPLES = [{"at":"2026-03-10T18:59:59+00:00"}, {"at":"2026-03-10T19:00:00+00:00"}, {"at":"2026-03-11T00:00:00+05:00"}, {"at":"2026-03-11T00:00:00"}]
EXPECT = ["2026-03-10", "2026-03-11", "2026-03-11", "missing-offset"]

def review(event, state):
    stamp = datetime.fromisoformat(event["at"])
    if stamp.tzinfo is None:
        return "missing-offset"
    shop = timezone(timedelta(hours=5))
    return stamp.astimezone(shop).date().isoformat()
