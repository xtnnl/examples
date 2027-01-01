# Как показать карточку GraphQL, когда рейтинг недоступен

Проверьте одновременно заполненную часть `data` и список `errors`. Одного статуса HTTP для решения о показе карточки недостаточно.

[Обработчик в xt-lab.py](../xt-lab.py#L131-L133) · [Все проверки API](../)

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
curl -sS -i -H 'Content-Type: application/json' -d '{"query":"{ item { name rating } }"}' "$BASE/graphql"
printf '\n'
```

Ответ `200` содержит `data.item.name` со значением `A7`, `rating` со значением `null` и ошибку `ratings offline` по пути `["item", "rating"]`.

## На другом устройстве

[xTunnel](https://xtunnel.ru/?utm_source=github&utm_medium=referral&utm_campaign=external_01&utm_content=examples) даёт публичный HTTPS-адрес локальному серверу. В отдельном терминале с активированным клиентом выполните `xtunnel http 18790`. Используйте выданный адрес без завершающего слеша вместо `http://127.0.0.1:18790`.

Подключите тестовый клиент к внешнему `/graphql`. Название товара должно остаться на месте. Для рейтинга покажите «Недоступно» вместо нуля. Стенд отдаёт готовый ответ и не выполняет произвольные GraphQL-запросы.

Используйте только учебные данные. После опыта остановите туннель и сервер сочетанием Ctrl+C.

[Подробный разбор на сайте xTunnel](https://xtunnel.ru/blog/api-graphql-partial?utm_source=github&utm_medium=referral&utm_campaign=external_01&utm_content=examples)
