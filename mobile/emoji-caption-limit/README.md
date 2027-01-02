# Эмодзи занял половину лимита. Как считать знаки в мобильной форме

[Открыть HTML и JavaScript](emoji-caption-limit.html) · [Разбор с объяснением](https://xtunnel.ru/blog/emoji-caption-limit?utm_source=github&utm_medium=referral&utm_campaign=external_01&utm_content=examples)

## Как воспроизвести

Сверьте три длины исходной подписи с эмодзи. Допишите восклицательный знак и удалите его.

Одна подпись занимает 9 единиц UTF-16 и 7 кодовых точек. По графемам это ровно 5 знаков.

## Запуск

Нужны браузер и Python 3.11 или новее. Из [копии репозитория](../../#local) перейдите в `mobile/emoji-caption-limit`. В папке находятся только учебная страница и этот README.

```sh
python3 -m http.server 8233 --bind 127.0.0.1
```

Откройте [страницу на компьютере](http://127.0.0.1:8233/emoji-caption-limit.html). Чтобы повторить на телефоне через мобильную сеть, во втором терминале запустите [xTunnel](https://xtunnel.ru/?utm_source=github&utm_medium=referral&utm_campaign=external_01&utm_content=examples). Клиент должен быть активирован.

```sh
xtunnel http 8233
```

Добавьте `/emoji-caption-limit.html` к выданному HTTPS-адресу и откройте на телефоне. Доступна вся папка сервера, поэтому не добавляйте личных файлов. После проверки остановите туннель и сервер сочетанием Ctrl+C в каждом окне. Обновите страницу для нового прогона.
