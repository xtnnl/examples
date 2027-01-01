# Куда пропал префикс /v1 при сборке URL

Мобильный клиент запрашивает список товаров и получает 404. Первые три строки опыта показывают, как работает объединение путей в Python. Два запроса следом проверяют итоговые маршруты.

[Обработчик в xt-lab.py](../xt-lab.py#L143-L144) · [Все проверки API](../)

## Локальный запуск

Нужны Python 3.9 или новее, curl и Bash или zsh. Если репозиторий уже есть, перейдите в его папку `api` и выполните только последнюю команду. Если сервер уже запущен, переходите к запросам.

```sh
git clone --depth 1 https://github.com/xtnnl/examples.git
cd examples/api
python3 xt-lab.py
```

## Проверка

Откройте второй терминал в пустой папке.

```sh
BASE=http://127.0.0.1:18790
python3 - <<'PY'
from urllib.parse import urljoin
for base, path in [("https://demo.example/v1", "items"),
                   ("https://demo.example/v1/", "/items"),
                   ("https://demo.example/v1/", "items")]:
    print(urljoin(base, path))
PY
curl -sS -i "$BASE/items"
printf '\n'
curl -sS -i "$BASE/v1/items"
printf '\n'
```

Для первых двух пар получается `https://demo.example/items`, для третьей — `https://demo.example/v1/items`. На локальном сервере `/items` вернёт `404`, а `/v1/items` — `200` и `"version": 1`.

## На другом устройстве

[xTunnel](https://xtunnel.ru/?utm_source=github&utm_medium=referral&utm_campaign=external_01&utm_content=examples) даёт публичный HTTPS-адрес локальному серверу. В отдельном терминале с активированным клиентом выполните `xtunnel http 18790`. Используйте выданный адрес без завершающего слеша вместо `http://127.0.0.1:18790`.

Задайте в настройках клиента внешний адрес с окончанием `/v1/`, а путь передайте как `items`. Запишите полный URL перед отправкой. Начальный слеш у пути ведёт к корню хоста.

Используйте только учебные данные. После опыта остановите туннель и сервер сочетанием Ctrl+C.

[Подробный разбор на сайте xTunnel](https://xtunnel.ru/blog/api-base-path-lost?utm_source=github&utm_medium=referral&utm_campaign=external_01&utm_content=examples)
