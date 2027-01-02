# Почему одна сумма выглядит по-разному на двух телефонах. Как проверить Intl.NumberFormat

[Открыть HTML и JavaScript](receipt-locale-format.html) · [Разбор с объяснением](https://xtunnel.ru/blog/receipt-locale-format?utm_source=github&utm_medium=referral&utm_campaign=external_01&utm_content=examples)

## Как воспроизвести

Переключите язык с русского на английский. Сравните дробную часть цены и символы вокруг знака валюты.

Сумма в рублях одинакова. Русский формат отделяет копейки запятой, американский — точкой.

## Запуск

Нужны браузер и Python 3.11 или новее. Из [копии репозитория](../../#local) перейдите в `mobile/receipt-locale-format`. В папке находятся только учебная страница и этот README.

```sh
python3 -m http.server 8245 --bind 127.0.0.1
```

Откройте [страницу на компьютере](http://127.0.0.1:8245/receipt-locale-format.html). Чтобы повторить на телефоне через мобильную сеть, во втором терминале запустите [xTunnel](https://xtunnel.ru/?utm_source=github&utm_medium=referral&utm_campaign=external_01&utm_content=examples). Клиент должен быть активирован.

```sh
xtunnel http 8245
```

Добавьте `/receipt-locale-format.html` к выданному HTTPS-адресу и откройте на телефоне. Доступна вся папка сервера, поэтому не добавляйте личных файлов. После проверки остановите туннель и сервер сочетанием Ctrl+C в каждом окне. Обновите страницу для нового прогона.
