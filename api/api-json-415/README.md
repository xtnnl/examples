# Как отличить ошибку Content-Type от ошибки в JSON

Отправьте дважды один артикул, изменив заголовок. В третьем запросе смените только артикул. Так видно, до какой проверки дошёл сервер.

[Обработчик в xt-lab.py](../xt-lab.py#L71-L79) · [Все проверки API](../)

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
curl -sS -i -d '{"sku":"A7"}' "$BASE/quote"
printf '\n'
curl -sS -i -H 'Content-Type: application/json' -d '{"sku":"A7"}' "$BASE/quote"
printf '\n'
curl -sS -i -H 'Content-Type: application/json' -d '{"sku":"X0"}' "$BASE/quote"
printf '\n'
```

Без заголовка JSON команда `curl -d` отправит данные как форму. Ответ — `415`. С `application/json` артикул `A7` даёт `200` и `"days": 2`, а `X0` — `422`. Повреждённый JSON при верном типе даст `400`.

## На другом устройстве

[xTunnel](https://xtunnel.ru/?utm_source=github&utm_medium=referral&utm_campaign=external_01&utm_content=examples) даёт публичный HTTPS-адрес локальному серверу. В отдельном терминале с активированным клиентом выполните `xtunnel http 18790`. Используйте выданный адрес без завершающего слеша вместо `http://127.0.0.1:18790`.

Откройте этот стенд для разработчика интеграции. Сравните фактический `Content-Type` и тело запроса из его клиента с вариантом для `A7`. При `422` проверяйте данные по контракту.

Используйте только учебные данные. После опыта остановите туннель и сервер сочетанием Ctrl+C.

[Подробный разбор на сайте xTunnel](https://xtunnel.ru/blog/api-json-415?utm_source=github&utm_medium=referral&utm_campaign=external_01&utm_content=examples)
