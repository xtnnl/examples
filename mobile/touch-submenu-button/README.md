# Меню открывается только при наведении. Как разделить ссылку и раскрытие на телефоне

[Открыть HTML и JavaScript](touch-submenu-button.html) · [Разбор с объяснением](https://xtunnel.ru/blog/touch-submenu-button?utm_source=github&utm_medium=referral&utm_campaign=external_01&utm_content=examples)

## Как воспроизвести

Раскройте список и закройте его вторым касанием. Откройте снова, выберите «Чашки», затем отдельно «Посуда».

«Посуда» ведёт на #dishes. Кнопка раскрывает список без перехода, а «Чашки» открывают #cups.

## Запуск

Нужны браузер и Python 3.11 или новее. Из [копии репозитория](../../#local) перейдите в `mobile/touch-submenu-button`. В папке находятся только учебная страница и этот README.

```sh
python3 -m http.server 8240 --bind 127.0.0.1
```

Откройте [страницу на компьютере](http://127.0.0.1:8240/touch-submenu-button.html). Чтобы повторить на телефоне через мобильную сеть, во втором терминале запустите [xTunnel](https://xtunnel.ru/?utm_source=github&utm_medium=referral&utm_campaign=external_01&utm_content=examples). Клиент должен быть активирован.

```sh
xtunnel http 8240
```

Добавьте `/touch-submenu-button.html` к выданному HTTPS-адресу и откройте на телефоне. Доступна вся папка сервера, поэтому не добавляйте личных файлов. После проверки остановите туннель и сервер сочетанием Ctrl+C в каждом окне. Обновите страницу для нового прогона.
