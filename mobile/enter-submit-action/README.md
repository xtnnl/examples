# Почему Enter на телефоне оформляет заказ вместо проверки промокода

[Открыть HTML и JavaScript](enter-submit-action.html) · [Разбор с объяснением](https://xtunnel.ru/blog/enter-submit-action?utm_source=github&utm_medium=referral&utm_campaign=external_01&utm_content=examples)

## Как воспроизвести

Сначала нажмите Enter в поле со значением TEST. Сравните с нажатием «Проверить код». Включите разделение действий, повторите оба шага и нажмите «Далее».

При неявной отправке форму запускала кнопка «Далее». После смены её типа на button и Enter, и нажатие «Проверить код» дают promo.

## Запуск

Нужны браузер и Python 3.11 или новее. Из [копии репозитория](../../#local) перейдите в `mobile/enter-submit-action`. В папке находятся только учебная страница и этот README.

```sh
python3 -m http.server 8226 --bind 127.0.0.1
```

Откройте [страницу на компьютере](http://127.0.0.1:8226/enter-submit-action.html). Чтобы повторить на телефоне через мобильную сеть, во втором терминале запустите [xTunnel](https://xtunnel.ru/?utm_source=github&utm_medium=referral&utm_campaign=external_01&utm_content=examples). Клиент должен быть активирован.

```sh
xtunnel http 8226
```

Добавьте `/enter-submit-action.html` к выданному HTTPS-адресу и откройте на телефоне. Доступна вся папка сервера, поэтому не добавляйте личных файлов. После проверки остановите туннель и сервер сочетанием Ctrl+C в каждом окне. Обновите страницу для нового прогона.
