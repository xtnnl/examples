"""Воспроизведение учебной серии. Передавайте только свой адрес."""
import http.client
import secrets
import sys
from urllib.parse import urlsplit
from lab import HOST, PORT, encode, load


def probe(name, target='', port=PORT):
    spec = load(name)
    endpoint = urlsplit(target or f'http://{HOST}:{port}/{name}')
    if endpoint.path != '/' + name or endpoint.username or endpoint.query or endpoint.fragment:
        raise SystemExit('Укажите полный URL с путём /' + name + ' без дополнительных параметров')
    if target and endpoint.scheme != 'https':
        raise SystemExit('Для внешнего адреса нужен HTTPS')
    connect = http.client.HTTPSConnection if target else http.client.HTTPConnection
    run = secrets.token_hex(12)
    if len(spec.SAMPLES) != len(spec.EXPECT):
        raise SystemExit('Проверьте длину списка EXPECT')
    for num, (row, want) in enumerate(zip(spec.SAMPLES, spec.EXPECT), 1):
        conn = connect(endpoint.hostname, endpoint.port, timeout=10)
        try:
            data, mime = encode(row, getattr(spec, 'FORM', False))
            conn.request('POST', endpoint.path, data, {'Content-Type': mime, 'X-Lab-Run': run})
            response = conn.getresponse()
            result = response.read(4096).decode(errors='replace').strip()
            if response.status != 200 or result != want:
                raise SystemExit(f'Шаг {num}, HTTP {response.status}, ответ не совпал. Проверьте путь, состояние приёмника и версию примера.')
            print(f'{num} HTTP 200 {result}')
        finally:
            conn.close()


if __name__ == '__main__':
    if len(sys.argv) not in (2, 3):
        raise SystemExit('Пример: python3 probe.py album [https://ваш-адрес/album]')
    probe(*sys.argv[1:])
