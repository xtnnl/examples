# Клавиатура предлагает запятую, а сайт принимает только точку. Как вводить вес

[Открыть HTML и JavaScript](decimal-weight-input.html) · [Разбор с объяснением](https://xtunnel.ru/blog/decimal-weight-input?utm_source=github&utm_medium=referral&utm_campaign=external_01&utm_content=examples)

## Как воспроизвести

Введите 1,25 и сравните разбор числа с результатом в граммах. Удалите последние две цифры, оставив запятую.

Запись «1,25» разделяется на один килограмм и 250 граммов. В корзину попадает 1250 граммов.

## Запуск

Нужны браузер и Python 3.11 или новее. Из [копии репозитория](../../#local) перейдите в `mobile/decimal-weight-input`. В папке находятся только учебная страница и этот README.

```sh
python3 -m http.server 8230 --bind 127.0.0.1
```

Откройте [страницу на компьютере](http://127.0.0.1:8230/decimal-weight-input.html). Чтобы повторить на телефоне через мобильную сеть, во втором терминале запустите [xTunnel](https://xtunnel.ru/?utm_source=github&utm_medium=referral&utm_campaign=external_01&utm_content=examples). Клиент должен быть активирован.

```sh
xtunnel http 8230
```

Добавьте `/decimal-weight-input.html` к выданному HTTPS-адресу и откройте на телефоне. Доступна вся папка сервера, поэтому не добавляйте личных файлов. После проверки остановите туннель и сервер сочетанием Ctrl+C в каждом окне. Обновите страницу для нового прогона.
