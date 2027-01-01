# Почему вместо JSON пришёл HTML со статусом 200

Клиент показывает ошибку разбора заказа. Сравните два почти одинаковых адреса до вызова JSON-парсера.

[Обработчик в xt-lab.py](../xt-lab.py#L58-L61) · [Все проверки API](../)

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
curl -sS -i "$BASE/orders/42"
printf '\n'
curl -sS -i "$BASE/api/orders/42"
printf '\n'
```

У обоих запросов статус `200`. Путь `/orders/42` возвращает `text/html` с заголовком `Store`, а `/api/orders/42` — `application/json` с полем `"id": "42"`.

## На другом устройстве

[xTunnel](https://xtunnel.ru/?utm_source=github&utm_medium=referral&utm_campaign=external_01&utm_content=examples) даёт публичный HTTPS-адрес локальному серверу. В отдельном терминале с активированным клиентом выполните `xtunnel http 18790`. Используйте выданный адрес без завершающего слеша вместо `http://127.0.0.1:18790`.

Подставьте общий HTTPS-адрес в тестовый клиент. Запишите итоговый путь и `Content-Type`. Если пропал префикс `/api`, проверьте сборку URL. Сохраните оба ответа как тесты обработки неожиданного формата.

Используйте только учебные данные. После опыта остановите туннель и сервер сочетанием Ctrl+C.

[Подробный разбор на сайте xTunnel](https://xtunnel.ru/blog/api-received-html?utm_source=github&utm_medium=referral&utm_campaign=external_01&utm_content=examples)
