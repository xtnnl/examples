# После перехода в супергруппу Telegram-бот потерял настройки чата

Бот связывает отдел ремонта с чатом −71. При переходе в супергруппу прежний и новый чаты сообщают о переезде с разных сторон. Маршрут должен измениться один раз.

[Образцы событий и ответы](../cases/migrate.py) · [Обработчик review](../cases/migrate.py#L12) · [Разбор на сайте xTunnel](https://xtunnel.ru/blog/telegram-group-migration?utm_source=github&utm_medium=referral&utm_campaign=external_01&utm_content=examples)

## Локальная проверка

Нужен Python 3.10 или новее. Используется стандартная библиотека. В Windows вместо `python3` можно вызвать `py -3`.

Если ещё нет локальной копии, склонируйте репозиторий.

```sh
git clone --depth 1 https://github.com/xtnnl/examples.git
```

В двух терминалах откройте каталог `examples/events`, где лежит [lab.py](../lab.py). В первом запустите приёмник.

```sh
python3 lab.py migrate
```

Дождитесь строки `POST http://127.0.0.1:18731/migrate`. Во втором окне запустите [отправитель](../send.py). Он имитирует источник событий и сверяет ответы по порядку.

```sh
python3 send.py migrate
```

```text
1 HTTP 200 move:repair
2 HTTP 200 known:repair
3 HTTP 200 route:repair
4 HTTP 200 hold
5 HTTP 200 conflict
```

Вторая доставка узнаёт уже выполненный перенос. Сообщение в новой группе уходит в отдел ремонта, старый адрес даёт `hold`, а попытка перенести туда же отдел продаж вызывает `conflict`.

## Поменяйте порядок уведомлений

Сделайте отдельную копию папки `events`. В ней откройте [cases/migrate.py](../cases/migrate.py). В списке `events` переставьте первые две записи местами. Оставьте остальные сообщения без изменений.

Из корня этой копии запустите [проверку без сети](../local.py).

```sh
python3 local.py migrate
```

Вторая строка останется `known:repair`, третья останется `route:repair`. Теперь первым известил о переезде новый чат.

## Проверка с другого компьютера

[xTunnel](https://xtunnel.ru/?utm_source=github&utm_medium=referral&utm_campaign=external_01&utm_content=examples) даёт временному стенду публичный HTTPS-адрес. Оставьте приёмник запущенным в исходной папке. На той же машине после [установки и активации клиента](https://xtunnel.ru/download?utm_source=github&utm_medium=referral&utm_campaign=external_01&utm_content=examples) выполните в отдельном терминале команду

```sh
xtunnel http 18731 --inspect off
```

На втором компьютере откройте ту же исходную версию `examples/events`. Замените `example.com` доменом из терминала, сохранив путь `/migrate`. Сравните результат с локальной серией.

```sh
python3 send.py migrate https://example.com/migrate
```

Стенд принимает только учебную последовательность. Не подключайте рабочие сервисы. По окончании нажмите Ctrl+C в окнах туннеля и приёмника. Состояние хранится в памяти и сбрасывается при остановке. Изменённую копию для проверки без сети можно удалить.

[Другие сценарии обработки событий](../)
