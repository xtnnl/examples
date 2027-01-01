# Как показать ошибки API рядом с полями формы

Отправьте адрес с пустым городом и коротким индексом. Разберите обе причины, чтобы пользователь мог исправить форму за один раз.

[Обработчик в xt-lab.py](../xt-lab.py#L117-L120) · [Все проверки API](../)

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
curl -sS -i -H 'Content-Type: application/json' -d '{"city":"","zip":"12"}' "$BASE/address"
printf '\n'
```

Придёт `422` с типом `application/problem+json`. Элементы `errors` содержат пары `city / required` и `zip / length`. Этот маршрут всегда отдаёт две заготовленные ошибки.

## На другом устройстве

[xTunnel](https://xtunnel.ru/?utm_source=github&utm_medium=referral&utm_campaign=external_01&utm_content=examples) даёт публичный HTTPS-адрес локальному серверу. В отдельном терминале с активированным клиентом выполните `xtunnel http 18790`. Используйте выданный адрес без завершающего слеша вместо `http://127.0.0.1:18790`.

Откройте форму с внешним API и сверьте подсказки у города и индекса. Сопоставляйте ошибки по `field`. Порядок в массиве может отличаться от расположения полей на экране.

Используйте только учебные данные. После опыта остановите туннель и сервер сочетанием Ctrl+C.

[Подробный разбор на сайте xTunnel](https://xtunnel.ru/blog/api-field-errors?utm_source=github&utm_medium=referral&utm_campaign=external_01&utm_content=examples)
