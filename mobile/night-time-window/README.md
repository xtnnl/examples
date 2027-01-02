# Запись после полуночи недоступна. Как задать ночной интервал в input time

[Открыть HTML и JavaScript](night-time-window.html) · [Разбор с объяснением](https://xtunnel.ru/blog/night-time-window?utm_source=github&utm_medium=referral&utm_campaign=external_01&utm_content=examples)

## Как воспроизвести

Введите 00:15, затем 00:07. Проверьте ночной интервал и шаг времени по отдельности.

Ночное окно от 22:00 до 02:00 включает полночь и обе границы. В 00:07 нельзя получить заказ из-за шага 15 минут.

## Запуск

Нужны браузер и Python 3.11 или новее. Из [копии репозитория](../../#local) перейдите в `mobile/night-time-window`. В папке находятся только учебная страница и этот README.

```sh
python3 -m http.server 8231 --bind 127.0.0.1
```

Откройте [страницу на компьютере](http://127.0.0.1:8231/night-time-window.html). Чтобы повторить на телефоне через мобильную сеть, во втором терминале запустите [xTunnel](https://xtunnel.ru/?utm_source=github&utm_medium=referral&utm_campaign=external_01&utm_content=examples). Клиент должен быть активирован.

```sh
xtunnel http 8231
```

Добавьте `/night-time-window.html` к выданному HTTPS-адресу и откройте на телефоне. Доступна вся папка сервера, поэтому не добавляйте личных файлов. После проверки остановите туннель и сервер сочетанием Ctrl+C в каждом окне. Обновите страницу для нового прогона.
