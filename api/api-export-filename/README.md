# Почему при выгрузке пропадает русское имя CSV

Сравните два параметра `Content-Disposition` с названием, которое предлагает сохранить браузер. Команда читает заголовки без записи файла на диск.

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
curl -sS -D - -o /dev/null "$BASE/files/E7.csv"
python3 -c 'from urllib.parse import unquote; print(unquote("%D0%9E%D1%82%D1%87%D1%91%D1%82.csv"))'
```

В `filename` указано `report.csv`, в `filename*` — имя в UTF-8 с процентным кодированием. После декодирования получится `Отчёт.csv`.

## На другом устройстве

[xTunnel](https://xtunnel.ru/?utm_source=github&utm_medium=referral&utm_campaign=external_01&utm_content=examples) даёт публичный HTTPS-адрес локальному серверу. В отдельном терминале с активированным клиентом выполните `xtunnel http 18790`. Используйте выданный адрес без завершающего слеша вместо `http://127.0.0.1:18790`.

Откройте внешний путь `/files/E7.csv` напрямую, затем через кнопку приложения. Если имя меняется только при нажатии кнопки, проверьте создание Blob и значение атрибута `download`.

Используйте только учебные данные. После опыта остановите туннель и сервер сочетанием Ctrl+C.

[Подробный разбор на сайте xTunnel](https://xtunnel.ru/blog/api-export-filename?utm_source=github&utm_medium=referral&utm_campaign=external_01&utm_content=examples)
