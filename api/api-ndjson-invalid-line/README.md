# Как найти повреждённую строку в NDJSON

Сохраните демонстрационные записи в `demo.ndjson` в пустой папке. Разбирайте их по одной, чтобы ошибка в середине не скрыла последнюю запись.

[Обработчик в xt-lab.py](../xt-lab.py#L129-L130) · [Все проверки API](../)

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
curl -fsS "$BASE/batch" -o demo.ndjson
python3 - <<'PY'
import json
with open("demo.ndjson", encoding="utf-8") as rows:
    for n, line in enumerate(rows, 1):
        try:
            print(n, "id", json.loads(line)["id"])
        except json.JSONDecodeError as err:
            print(n, "invalid, column", err.colno)
PY
```

Получите `1 id 7`, `2 invalid, column 7` и `3 id 9`. Две записи прочитаны, во второй после двоеточия отсутствует значение.

## На другом устройстве

[xTunnel](https://xtunnel.ru/?utm_source=github&utm_medium=referral&utm_campaign=external_01&utm_content=examples) даёт публичный HTTPS-адрес локальному серверу. В отдельном терминале с активированным клиентом выполните `xtunnel http 18790`. Используйте выданный адрес без завершающего слеша вместо `http://127.0.0.1:18790`.

Передайте внешнюю ссылку на `/batch` тестовому загрузчику. Проверьте, что ошибка попадает в отчёт с номером строки. Решение о продолжении загрузки зависит от требований к целостности партии.

Используйте только учебные данные. После опыта остановите туннель и сервер сочетанием Ctrl+C.

[Подробный разбор на сайте xTunnel](https://xtunnel.ru/blog/api-ndjson-invalid-line?utm_source=github&utm_medium=referral&utm_campaign=external_01&utm_content=examples)
