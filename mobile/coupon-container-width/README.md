# Кнопка купона не помещается в боковой колонке. Когда нужен CSS Container Query

[Открыть HTML и JavaScript](coupon-container-width.html) · [Разбор с объяснением](https://xtunnel.ru/blog/coupon-container-width?utm_source=github&utm_medium=referral&utm_campaign=external_01&utm_content=examples)

## Как воспроизвести

Оставьте окно широким и меняйте ширину области с карточкой. Сравните размещение кнопки при 419 и 420 пикселях.

Измерение ширины купона переносит кнопку под текст при 419 пикселях и ставит справа при 420, независимо от ширины окна.

## Запуск

Нужны браузер и Python 3.11 или новее. Из [копии репозитория](../../#local) перейдите в `mobile/coupon-container-width`. В папке находятся только учебная страница и этот README.

```sh
python3 -m http.server 8249 --bind 127.0.0.1
```

Откройте [страницу на компьютере](http://127.0.0.1:8249/coupon-container-width.html). Чтобы повторить на телефоне через мобильную сеть, во втором терминале запустите [xTunnel](https://xtunnel.ru/?utm_source=github&utm_medium=referral&utm_campaign=external_01&utm_content=examples). Клиент должен быть активирован.

```sh
xtunnel http 8249
```

Добавьте `/coupon-container-width.html` к выданному HTTPS-адресу и откройте на телефоне. Доступна вся папка сервера, поэтому не добавляйте личных файлов. После проверки остановите туннель и сервер сочетанием Ctrl+C в каждом окне. Обновите страницу для нового прогона.
