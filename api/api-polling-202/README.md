# Как забрать CSV после ответа 202 на запуск экспорта

У выгрузки есть три адреса. Проследите путь от создания задания до статуса и готового файла.

[Обработчик в xt-lab.py](../xt-lab.py#L81-L83) · [Все проверки API](../)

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
curl -sS -i -X POST "$BASE/exports"
printf '\n'
curl -sS -i "$BASE/jobs/E7"
printf '\n'
curl -sS -i "$BASE/files/E7.csv"
printf '\n'
```

Первый ответ — `202` с `Location: /jobs/E7`. Второй — `200` с `state` равным `ready` и путём `/files/E7.csv`. Только третий запрос возвращает `text/csv`.

## На другом устройстве

[xTunnel](https://xtunnel.ru/?utm_source=github&utm_medium=referral&utm_campaign=external_01&utm_content=examples) даёт публичный HTTPS-адрес локальному серверу. В отдельном терминале с активированным клиентом выполните `xtunnel http 18790`. Используйте выданный адрес без завершающего слеша вместо `http://127.0.0.1:18790`.

Проверьте выгрузку с другого компьютера. Клиент должен разрешить оба относительных адреса на внешнем хосте. Здесь задача сразу готова. Для реального опроса отдельно согласуйте интервал и предельное время ожидания.

Используйте только учебные данные. После опыта остановите туннель и сервер сочетанием Ctrl+C.

[Подробный разбор на сайте xTunnel](https://xtunnel.ru/blog/api-polling-202?utm_source=github&utm_medium=referral&utm_campaign=external_01&utm_content=examples)
