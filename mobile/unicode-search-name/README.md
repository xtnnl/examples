# Поиск не находит скопированное слово. Как проверить букву «й» в Unicode

[Открыть HTML и JavaScript](unicode-search-name.html) · [Разбор с объяснением](https://xtunnel.ru/blog/unicode-search-name?utm_source=github&utm_medium=referral&utm_campaign=external_01&utm_content=examples)

## Как воспроизвести

Сравните коды букв. Нажмите «Собрать из частей», затем уберите знак над буквой и повторите поиск.

В слове «Чай» последняя буква может состоять из одной или двух кодовых точек. NFC приводит обе записи к одной форме.

## Запуск

Нужны браузер и Python 3.11 или новее. Из [копии репозитория](../../#local) перейдите в `mobile/unicode-search-name`. В папке находятся только учебная страница и этот README.

```sh
python3 -m http.server 8232 --bind 127.0.0.1
```

Откройте [страницу на компьютере](http://127.0.0.1:8232/unicode-search-name.html). Чтобы повторить на телефоне через мобильную сеть, во втором терминале запустите [xTunnel](https://xtunnel.ru/?utm_source=github&utm_medium=referral&utm_campaign=external_01&utm_content=examples). Клиент должен быть активирован.

```sh
xtunnel http 8232
```

Добавьте `/unicode-search-name.html` к выданному HTTPS-адресу и откройте на телефоне. Доступна вся папка сервера, поэтому не добавляйте личных файлов. После проверки остановите туннель и сервер сочетанием Ctrl+C в каждом окне. Обновите страницу для нового прогона.
