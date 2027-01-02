# После сортировки открылся другой товар. Как сохранить выбор по ID

[Открыть HTML и JavaScript](sorted-card-selection.html) · [Разбор с объяснением](https://xtunnel.ru/blog/sorted-card-selection?utm_source=github&utm_medium=referral&utm_campaign=external_01&utm_content=examples)

## Как воспроизвести

Выберите лампу L7. Отсортируйте товары, откройте выбор снова, затем скройте выбранную позицию фильтром.

После сортировки первая строка ведёт к L2 за 600 рублей. По сохранённому коду открывается выбранная L7 за 900 рублей.

## Запуск

Нужны браузер и Python 3.11 или новее. Из [копии репозитория](../../#local) перейдите в `mobile/sorted-card-selection`. В папке находятся только учебная страница и этот README.

```sh
python3 -m http.server 8250 --bind 127.0.0.1
```

Откройте [страницу на компьютере](http://127.0.0.1:8250/sorted-card-selection.html). Чтобы повторить на телефоне через мобильную сеть, во втором терминале запустите [xTunnel](https://xtunnel.ru/?utm_source=github&utm_medium=referral&utm_campaign=external_01&utm_content=examples). Клиент должен быть активирован.

```sh
xtunnel http 8250
```

Добавьте `/sorted-card-selection.html` к выданному HTTPS-адресу и откройте на телефоне. Доступна вся папка сервера, поэтому не добавляйте личных файлов. После проверки остановите туннель и сервер сочетанием Ctrl+C в каждом окне. Обновите страницу для нового прогона.
