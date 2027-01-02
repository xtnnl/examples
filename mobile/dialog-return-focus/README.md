# Куда пропадает фокус после закрытия диалога на телефоне

[Открыть HTML и JavaScript](dialog-return-focus.html) · [Разбор с объяснением](https://xtunnel.ru/blog/dialog-return-focus?utm_source=github&utm_medium=referral&utm_campaign=external_01&utm_content=examples)

## Как воспроизвести

Откройте диалог нижней кнопкой. Сравните положение фокуса после замены элемента и после отмены с верхней кнопки.

Если диалог открыли из сводки, после замены кнопки фокус должен вернуться к новому элементу summary. Для корзины нужен cart.

## Запуск

Нужны браузер и Python 3.11 или новее. Из [копии репозитория](../../#local) перейдите в `mobile/dialog-return-focus`. В папке находятся только учебная страница и этот README.

```sh
python3 -m http.server 8238 --bind 127.0.0.1
```

Откройте [страницу на компьютере](http://127.0.0.1:8238/dialog-return-focus.html). Чтобы повторить на телефоне через мобильную сеть, во втором терминале запустите [xTunnel](https://xtunnel.ru/?utm_source=github&utm_medium=referral&utm_campaign=external_01&utm_content=examples). Клиент должен быть активирован.

```sh
xtunnel http 8238
```

Добавьте `/dialog-return-focus.html` к выданному HTTPS-адресу и откройте на телефоне. Доступна вся папка сервера, поэтому не добавляйте личных файлов. После проверки остановите туннель и сервер сочетанием Ctrl+C в каждом окне. Обновите страницу для нового прогона.
