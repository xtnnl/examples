"""Посылает только учебный набор на локальный или заданный HTTPS-адрес."""
import http.client
from urllib.parse import urlsplit
from uuid import uuid4
from lab import PORT, sample, select


def run(case, name, target=None):
    if target:
        url = urlsplit(target)
        if (url.scheme != "https" or not url.hostname or url.username is not None
                or url.port not in (None, 443) or url.path != "/" + name
                or url.query or url.fragment):
            raise SystemExit(f"Ожидается https://ваш-адрес/{name}")
    run_id = uuid4().hex
    for i in range(len(case.events)):
        if target:
            conn = http.client.HTTPSConnection(url.hostname, timeout=12)
        else:
            conn = http.client.HTTPConnection("127.0.0.1", PORT, timeout=5)
        headers, body = sample(case, i)
        try:
            conn.request("POST", "/" + name, body, {**headers, "X-Test-Run": run_id})
            reply = conn.getresponse()
            text = reply.read(1024).decode("utf-8", "replace")
            if reply.status != 200:
                raise SystemExit(f"Шаг {i + 1}, HTTP {reply.status}")
            if text != case.answers[i]:
                raise SystemExit(f"Шаг {i + 1}, неожиданный ответ")
            print(f"{i + 1} HTTP {reply.status} {text}")
        finally:
            conn.close()


if __name__ == "__main__":
    args, mod = select(remote=True)
    run(mod, args.case, args.target)
