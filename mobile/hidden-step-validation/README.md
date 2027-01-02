# На последнем шаге форма молчит. Как найти ошибку в скрытом поле

[Открыть HTML и JavaScript](hidden-step-validation.html) · [Разбор с объяснением](https://xtunnel.ru/blog/hidden-step-validation?utm_source=github&utm_medium=referral&utm_campaign=external_01&utm_content=examples)

## Как воспроизвести

Оставьте размер пустым, введите количество 3 и попробуйте отправить форму. Вернитесь к полю размера и исправьте его.

Браузер блокирует отправку из-за пустого размера. Обработчик invalid возвращает к полю size и сохраняет количество 3.

## Запуск

Нужны браузер и Python 3.11 или новее. Из [копии репозитория](../../#local) перейдите в `mobile/hidden-step-validation`. В папке находятся только учебная страница и этот README.

```sh
python3 -m http.server 8235 --bind 127.0.0.1
```

Откройте [страницу на компьютере](http://127.0.0.1:8235/hidden-step-validation.html). Чтобы повторить на телефоне через мобильную сеть, во втором терминале запустите [xTunnel](https://xtunnel.ru/?utm_source=github&utm_medium=referral&utm_campaign=external_01&utm_content=examples). Клиент должен быть активирован.

```sh
xtunnel http 8235
```

Добавьте `/hidden-step-validation.html` к выданному HTTPS-адресу и откройте на телефоне. Доступна вся папка сервера, поэтому не добавляйте личных файлов. После проверки остановите туннель и сервер сочетанием Ctrl+C в каждом окне. Обновите страницу для нового прогона.
