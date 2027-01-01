# Как проверить повторное бронирование с одним ключом

Первая попытка могла пройти, даже если телефон не получил ответ. Сравните повтор того же запроса и попытку оформить другое количество мест с прежним ключом.

[Обработчик в xt-lab.py](../xt-lab.py#L121-L128) · [Все проверки API](../)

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
curl -sS -i -H 'Idempotency-Key: test-42' -d 'qty=1' "$BASE/reserve?state=empty"
printf '\n'
curl -sS -i -H 'Idempotency-Key: test-42' -d 'qty=1' "$BASE/reserve?state=saved"
printf '\n'
curl -sS -i -H 'Idempotency-Key: test-42' -d 'qty=2' "$BASE/reserve?state=saved"
printf '\n'
```

В состоянии `empty` получите `201` и бронь `S8`. В `saved` то же количество даёт `200`, `S8` и `"replayed": true`. Изменение количества с тем же ключом приводит к `409`.

## На другом устройстве

[xTunnel](https://xtunnel.ru/?utm_source=github&utm_medium=referral&utm_campaign=external_01&utm_content=examples) даёт публичный HTTPS-адрес локальному серверу. В отдельном терминале с активированным клиентом выполните `xtunnel http 18790`. Используйте выданный адрес без завершающего слеша вместо `http://127.0.0.1:18790`.

Проверьте на телефоне, что два успешных ответа отображаются одной бронью. При конфликте предложите проверить заказ. Здесь состояние задаётся параметром URL, поэтому опыт не доказывает защиту от реальных параллельных записей.

Используйте только учебные данные. После опыта остановите туннель и сервер сочетанием Ctrl+C.

[Подробный разбор на сайте xTunnel](https://xtunnel.ru/blog/api-repeat-reservation?utm_source=github&utm_medium=referral&utm_campaign=external_01&utm_content=examples)
