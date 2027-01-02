# Как закрепить названия характеристик в широкой таблице на телефоне

[Открыть HTML и JavaScript](comparison-sticky-column.html) · [Разбор с объяснением](https://xtunnel.ru/blog/comparison-sticky-column?utm_source=github&utm_medium=referral&utm_campaign=external_01&utm_content=examples)

## Как воспроизвести

Прокрутите таблицу до модели D. Закрепите подписи и попробуйте определить вес и запас хода без обратной прокрутки.

У модели D закреплённые подписи позволяют сразу прочитать вес 18 кг и запас хода 42 км.

## Запуск

Нужны браузер и Python 3.11 или новее. Из [копии репозитория](../../#local) перейдите в `mobile/comparison-sticky-column`. В папке находятся только учебная страница и этот README.

```sh
python3 -m http.server 8241 --bind 127.0.0.1
```

Откройте [страницу на компьютере](http://127.0.0.1:8241/comparison-sticky-column.html). Чтобы повторить на телефоне через мобильную сеть, во втором терминале запустите [xTunnel](https://xtunnel.ru/?utm_source=github&utm_medium=referral&utm_campaign=external_01&utm_content=examples). Клиент должен быть активирован.

```sh
xtunnel http 8241
```

Добавьте `/comparison-sticky-column.html` к выданному HTTPS-адресу и откройте на телефоне. Доступна вся папка сервера, поэтому не добавляйте личных файлов. После проверки остановите туннель и сервер сочетанием Ctrl+C в каждом окне. Обновите страницу для нового прогона.
