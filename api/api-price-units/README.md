# Как перевести цену из младших единиц без ошибки в сто раз

Поставщик передал целое число 1250. Уточните валюту и масштаб, затем проверьте расчёт с помощью `Decimal`.

[Обработчик в xt-lab.py](../xt-lab.py#L107-L108) · [Все проверки API](../)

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
curl -sS "$BASE/price"
printf '\n'
curl -sS "$BASE/price" | python3 -c 'import json,sys,decimal; p=json.load(sys.stdin); n=decimal.Decimal(p["amount_minor"]).scaleb(-p["scale"]); print(n, p["currency"])'
```

В ответе `amount_minor` равно 1250, `scale` равно 2, валюта `RUB`. Команда напечатает `12.50 RUB`. Масштаб из этого ответа нельзя переносить на все валюты.

## На другом устройстве

[xTunnel](https://xtunnel.ru/?utm_source=github&utm_medium=referral&utm_campaign=external_01&utm_content=examples) даёт публичный HTTPS-адрес локальному серверу. В отдельном терминале с активированным клиентом выполните `xtunnel http 18790`. Используйте выданный адрес без завершающего слеша вместо `http://127.0.0.1:18790`.

Подайте внешнюю ссылку тестовой витрине. Сравните цену в карточке и корзине. Если в одной точке показано 1250 рублей, проверьте, где клиент впервые преобразует целое число в сумму.

Используйте только учебные данные. После опыта остановите туннель и сервер сочетанием Ctrl+C.

[Подробный разбор на сайте xTunnel](https://xtunnel.ru/blog/api-price-units?utm_source=github&utm_medium=referral&utm_campaign=external_01&utm_content=examples)
