# После сворачивания браузера таймер брони показывает лишние секунды

[Открыть HTML и JavaScript](countdown-after-background.html) · [Разбор с объяснением](https://xtunnel.ru/blog/countdown-after-background?utm_source=github&utm_medium=referral&utm_campaign=external_01&utm_content=examples)

## Как воспроизвести

Сравните отсчёты после паузы обновлений. Посмотрите, какой из них по-прежнему совпадает со временем окончания.

После паузы в пять секунд счётчик вызовов всё ещё показывает около 30 секунд, а до срока осталось около 25.

## Запуск

Нужны браузер и Python 3.11 или новее. Из [копии репозитория](../../#local) перейдите в `mobile/countdown-after-background`. В папке находятся только учебная страница и этот README.

```sh
python3 -m http.server 8247 --bind 127.0.0.1
```

Откройте [страницу на компьютере](http://127.0.0.1:8247/countdown-after-background.html). Чтобы повторить на телефоне через мобильную сеть, во втором терминале запустите [xTunnel](https://xtunnel.ru/?utm_source=github&utm_medium=referral&utm_campaign=external_01&utm_content=examples). Клиент должен быть активирован.

```sh
xtunnel http 8247
```

Добавьте `/countdown-after-background.html` к выданному HTTPS-адресу и откройте на телефоне. Доступна вся папка сервера, поэтому не добавляйте личных файлов. После проверки остановите туннель и сервер сочетанием Ctrl+C в каждом окне. Обновите страницу для нового прогона.
