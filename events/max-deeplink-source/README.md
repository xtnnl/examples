# Как передать источник заявки в бот MAX через диплинк

Один человек открыл бота без метки, со стенда и по ссылке из буклета. Для каждого запуска выбираем нужную страницу. В заявке сохраняем первый распознанный источник.

[Образцы событий и ответы](../cases/start.py) · [Обработчик review](../cases/start.py#L9) · [Разбор на сайте xTunnel](https://xtunnel.ru/blog/max-deeplink-source?utm_source=github&utm_medium=referral&utm_campaign=external_01&utm_content=examples)

## Локальная проверка

Нужен Python 3.10 или новее. Используется стандартная библиотека. В Windows вместо `python3` можно вызвать `py -3`.

Если ещё нет локальной копии, склонируйте репозиторий.

```sh
git clone --depth 1 https://github.com/xtnnl/examples.git
```

В двух терминалах откройте каталог `examples/events`, где лежит [lab.py](../lab.py). В первом запустите приёмник.

```sh
python3 lab.py start
```

Дождитесь строки `POST http://127.0.0.1:18731/start`. Во втором окне запустите [отправитель](../send.py). Он имитирует источник событий и сверяет ответы по порядку.

```sh
python3 send.py start
```

```text
1 HTTP 200 menu:first=-
2 HTTP 200 demo:first=fair
3 HTTP 200 guide:first=fair
4 HTTP 200 menu:first=fair
```

Третий запуск переводит на инструкцию `guide`, но источником остаётся `fair`. Неизвестная метка `staff` отправляет в меню и не меняет историю.

## Начните с буклета

Сделайте отдельную копию папки `events`. В ней откройте [cases/start.py](../cases/start.py). Замените `begin(None)` на `begin("flyer")`.

Из корня этой копии запустите [проверку без сети](../local.py).

```sh
python3 local.py start
```

Во второй строке увидите `demo:first=flyer`. В отчёте остался буклет, хотя демонстрацию открыла следующая ссылка.

## Проверка с другого компьютера

[xTunnel](https://xtunnel.ru/?utm_source=github&utm_medium=referral&utm_campaign=external_01&utm_content=examples) даёт временному стенду публичный HTTPS-адрес. Оставьте приёмник запущенным в исходной папке. На той же машине после [установки и активации клиента](https://xtunnel.ru/download?utm_source=github&utm_medium=referral&utm_campaign=external_01&utm_content=examples) выполните в отдельном терминале команду

```sh
xtunnel http 18731 --inspect off
```

На втором компьютере откройте ту же исходную версию `examples/events`. Замените `example.com` доменом из терминала, сохранив путь `/start`. Сравните результат с локальной серией.

```sh
python3 send.py start https://example.com/start
```

Стенд принимает только учебную последовательность. Не подключайте рабочие сервисы. По окончании нажмите Ctrl+C в окнах туннеля и приёмника. Состояние хранится в памяти и сбрасывается при остановке. Изменённую копию для проверки без сети можно удалить.

[Другие сценарии обработки событий](../)
