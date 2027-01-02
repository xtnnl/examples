# Код филиала виден в форме, но исчезает при отправке. Как проверить disabled

[Открыть HTML и JavaScript](disabled-branch-field.html) · [Разбор с объяснением](https://xtunnel.ru/blog/disabled-branch-field?utm_source=github&utm_medium=referral&utm_campaign=external_01&utm_content=examples)

## Как воспроизвести

Сделайте снимок формы при блокировке поля B07. Повторите с readonly и поищите B07 после блокировки.

Отключение поля до создания FormData исключает branch из данных. С readonly код B07 попадает в оба снимка.

## Запуск

Нужны браузер и Python 3.11 или новее. Из [копии репозитория](../../#local) перейдите в `mobile/disabled-branch-field`. В папке находятся только учебная страница и этот README.

```sh
python3 -m http.server 8227 --bind 127.0.0.1
```

Откройте [страницу на компьютере](http://127.0.0.1:8227/disabled-branch-field.html). Чтобы повторить на телефоне через мобильную сеть, во втором терминале запустите [xTunnel](https://xtunnel.ru/?utm_source=github&utm_medium=referral&utm_campaign=external_01&utm_content=examples). Клиент должен быть активирован.

```sh
xtunnel http 8227
```

Добавьте `/disabled-branch-field.html` к выданному HTTPS-адресу и откройте на телефоне. Доступна вся папка сервера, поэтому не добавляйте личных файлов. После проверки остановите туннель и сервер сочетанием Ctrl+C в каждом окне. Обновите страницу для нового прогона.
