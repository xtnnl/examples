# Как проверить поддержку gzip для тела запроса

Одни и те же данные отправятся обычным JSON и после сжатия. Для опыта нужен `gzip`. Команды создают файлы `demo-rows.json` и `demo-rows.json.gz` в текущей папке.

[Обработчик в xt-lab.py](../xt-lab.py#L98-L101) · [Все проверки API](../)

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
printf '%s' '{"rows":[1,2,3]}' > demo-rows.json
gzip -c demo-rows.json > demo-rows.json.gz
wc -c demo-rows.json demo-rows.json.gz
curl -sS -i -H 'Content-Type: application/json' --data-binary @demo-rows.json "$BASE/plain"
printf '\n'
curl -sS -i -H 'Content-Type: application/json' -H 'Content-Encoding: gzip' --data-binary @demo-rows.json.gz "$BASE/plain"
printf '\n'
```

Сервер принимает обычные данные с `200` и показывает число байтов. Для `Content-Encoding: gzip` вернётся `415` с `"encodings": ["identity"]`. Размер файла после сжатия зависит от утилиты.

## На другом устройстве

[xTunnel](https://xtunnel.ru/?utm_source=github&utm_medium=referral&utm_campaign=external_01&utm_content=examples) даёт публичный HTTPS-адрес локальному серверу. В отдельном терминале с активированным клиентом выполните `xtunnel http 18790`. Используйте выданный адрес без завершающего слеша вместо `http://127.0.0.1:18790`.

Повторите отправку из внешнего клиента с включённым и выключенным сжатием запроса. Для этого маршрута передавайте обычное тело. `Accept-Encoding` относится к ответу и эту ошибку не исправит.

Используйте только учебные данные. После опыта остановите туннель и сервер сочетанием Ctrl+C.

[Подробный разбор на сайте xTunnel](https://xtunnel.ru/blog/api-request-gzip?utm_source=github&utm_medium=referral&utm_campaign=external_01&utm_content=examples)
