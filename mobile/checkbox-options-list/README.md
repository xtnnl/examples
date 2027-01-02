# Почему из трёх отмеченных чекбоксов в заказ попадает только один

[Открыть HTML и JavaScript](checkbox-options-list.html) · [Разбор с объяснением](https://xtunnel.ru/blog/checkbox-options-list?utm_source=github&utm_medium=referral&utm_campaign=external_01&utm_content=examples)

## Как воспроизвести

Выберите сначала соус, потом хлеб. Сравните объект и массив значений, снимите обе отметки и повторите.

В исходных данных три значения extra. Object.fromEntries сохраняет только соус, а getAll возвращает все дополнения.

## Запуск

Нужны браузер и Python 3.11 или новее. Из [копии репозитория](../../#local) перейдите в `mobile/checkbox-options-list`. В папке находятся только учебная страница и этот README.

```sh
python3 -m http.server 8228 --bind 127.0.0.1
```

Откройте [страницу на компьютере](http://127.0.0.1:8228/checkbox-options-list.html). Чтобы повторить на телефоне через мобильную сеть, во втором терминале запустите [xTunnel](https://xtunnel.ru/?utm_source=github&utm_medium=referral&utm_campaign=external_01&utm_content=examples). Клиент должен быть активирован.

```sh
xtunnel http 8228
```

Добавьте `/checkbox-options-list.html` к выданному HTTPS-адресу и откройте на телефоне. Доступна вся папка сервера, поэтому не добавляйте личных файлов. После проверки остановите туннель и сервер сочетанием Ctrl+C в каждом окне. Обновите страницу для нового прогона.
