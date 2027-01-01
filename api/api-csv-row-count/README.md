# Сколько записей в CSV, если поле содержит перевод строки

Сохраните учебный файл в пустой папке. Сравните результат `wc -l` с числом записей, которые прочитает модуль `csv`.

[Обработчик в xt-lab.py](../xt-lab.py#L113-L116) · [Все проверки API](../)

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
curl -fsS "$BASE/files/E7.csv" -o demo-E7.csv
wc -l demo-E7.csv
python3 -c 'import csv; f=open("demo-E7.csv",encoding="utf-8",newline=""); r=list(csv.DictReader(f)); print(len(r), [x["id"] for x in r], repr(r[1]["note"])); f.close()'
```

В файле четыре перевода строки с учётом заголовка. `DictReader` вернёт две записи с номерами `7` и `8`. Поле `note` во второй содержит перевод строки внутри кавычек.

## На другом устройстве

[xTunnel](https://xtunnel.ru/?utm_source=github&utm_medium=referral&utm_campaign=external_01&utm_content=examples) даёт публичный HTTPS-адрес локальному серверу. В отдельном терминале с активированным клиентом выполните `xtunnel http 18790`. Используйте выданный адрес без завершающего слеша вместо `http://127.0.0.1:18790`.

Дайте внешнюю ссылку на `/files/E7.csv` вашему импортёру. Проверьте две карточки, запятую в первой заметке и оба фрагмента второй. Подсчёт строк файла завышает количество записей.

Используйте только учебные данные. После опыта остановите туннель и сервер сочетанием Ctrl+C.

[Подробный разбор на сайте xTunnel](https://xtunnel.ru/blog/api-csv-row-count?utm_source=github&utm_medium=referral&utm_campaign=external_01&utm_content=examples)
