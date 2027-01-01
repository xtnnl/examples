# Как заголовок Accept меняет структуру каталога

Один путь обслуживает два варианта клиента. Проверьте, умеет ли ваш парсер различать массив товаров и объект с полем `items`.

[Обработчик в xt-lab.py](../xt-lab.py#L138-L142) · [Все проверки API](../)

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
curl -sS -i -H 'Accept: application/json' "$BASE/catalog"
printf '\n'
curl -sS -i -H 'Accept: application/vnd.demo.v2+json' "$BASE/catalog"
printf '\n'
curl -sS -i -H 'Accept: application/xml' "$BASE/catalog"
printf '\n'
```

Для `application/json` придёт `["A7"]`, для `application/vnd.demo.v2+json` — `{"items":["A7"]}`. В обоих ответах есть `Vary: Accept`. При запросе XML увидите `406`.

## На другом устройстве

[xTunnel](https://xtunnel.ru/?utm_source=github&utm_medium=referral&utm_campaign=external_01&utm_content=examples) даёт публичный HTTPS-адрес локальному серверу. В отдельном терминале с активированным клиентом выполните `xtunnel http 18790`. Используйте выданный адрес без завершающего слеша вместо `http://127.0.0.1:18790`.

Направьте две сборки клиента на один внешний `/catalog`. Если одна перестала показывать товары, сравните отправленный `Accept`, полученный `Content-Type` и форму JSON перед разбором.

Используйте только учебные данные. После опыта остановите туннель и сервер сочетанием Ctrl+C.

[Подробный разбор на сайте xTunnel](https://xtunnel.ru/blog/api-accept-version?utm_source=github&utm_medium=referral&utm_campaign=external_01&utm_content=examples)
