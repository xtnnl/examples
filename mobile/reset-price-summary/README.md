# После сброса формы цена доставки осталась прежней. Когда пересчитать итог

[Открыть HTML и JavaScript](reset-price-summary.html) · [Разбор с объяснением](https://xtunnel.ru/blog/reset-price-summary?utm_source=github&utm_medium=referral&utm_campaign=external_01&utm_content=examples)

## Как воспроизвести

Выберите курьера и сбросьте форму. Сравните два итога сразу после сброса, когда флажок снят.

Чтение внутри reset ещё даёт 1100 рублей с доставкой. Отложенный пересчёт после сброса возвращает 800 рублей.

## Запуск

Нужны браузер и Python 3.11 или новее. Из [копии репозитория](../../#local) перейдите в `mobile/reset-price-summary`. В папке находятся только учебная страница и этот README.

```sh
python3 -m http.server 8229 --bind 127.0.0.1
```

Откройте [страницу на компьютере](http://127.0.0.1:8229/reset-price-summary.html). Чтобы повторить на телефоне через мобильную сеть, во втором терминале запустите [xTunnel](https://xtunnel.ru/?utm_source=github&utm_medium=referral&utm_campaign=external_01&utm_content=examples). Клиент должен быть активирован.

```sh
xtunnel http 8229
```

Добавьте `/reset-price-summary.html` к выданному HTTPS-адресу и откройте на телефоне. Доступна вся папка сервера, поэтому не добавляйте личных файлов. После проверки остановите туннель и сервер сочетанием Ctrl+C в каждом окне. Обновите страницу для нового прогона.
