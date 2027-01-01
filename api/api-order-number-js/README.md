# Почему JavaScript меняет последнюю цифру номера заказа

Сравните ответ до и после `JSON.parse`. Для второго запроса нужен Node.js. Один и тот же идентификатор приходит числом и строкой.

[Обработчик в xt-lab.py](../xt-lab.py#L104-L106) · [Все проверки API](../)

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
curl -sS "$BASE/receipt"
printf '\n'
curl -sS "$BASE/receipt" | node -e 'const r=JSON.parse(require("fs").readFileSync(0,"utf8")); console.log(r.as_number, r.as_string, Number.isSafeInteger(r.as_number))'
```

В исходном ответе оба значения заканчиваются на 993. Node.js напечатает `9007199254740992 9007199254740993 false`. Превращение уже округлённого числа в строку не вернёт потерянную единицу.

## На другом устройстве

[xTunnel](https://xtunnel.ru/?utm_source=github&utm_medium=referral&utm_campaign=external_01&utm_content=examples) даёт публичный HTTPS-адрес локальному серверу. В отдельном терминале с активированным клиентом выполните `xtunnel http 18790`. Используйте выданный адрес без завершающего слеша вместо `http://127.0.0.1:18790`.

Подключите тестовую сборку и проверьте ссылку из карточки заказа. До адреса следующего запроса передавайте строковое поле `as_string`. Для регрессионной проверки полезно сравнить два соседних номера.

Используйте только учебные данные. После опыта остановите туннель и сервер сочетанием Ctrl+C.

[Подробный разбор на сайте xTunnel](https://xtunnel.ru/blog/api-order-number-js?utm_source=github&utm_medium=referral&utm_campaign=external_01&utm_content=examples)
