# Практикумы по обработке событий на Python

Откройте нужную задачу ниже. В каждой папке есть ожидаемые ответы на HTTP-запросы и вариант с изменёнными данными. Рядом с инструкцией стоит ссылка на обработчик и входные данные. Их можно изучать в браузере.

## Первый запуск

Возьмём два сообщения Telegram с одинаковым артикулом. Первая строка начинается со слова «Код», вторая с эмодзи. Извлечём выделенный текст в обоих случаях. Нужен Python 3.10 или новее со стандартной библиотекой. В Windows вместо `python3` можно использовать `py -3`.

Если у вас есть Git, выполните команды ниже. Также можно выбрать **Code → Download ZIP** в корне репозитория, распаковать архив и открыть каталог `events`.

```sh
git clone --depth 1 https://github.com/xtnnl/examples.git
cd examples/events
python3 lab.py offsets
```

Оставьте [приёмник](lab.py) запущенным. Во втором окне из того же каталога `examples/events` выполните команду [отправки](send.py).

```sh
python3 send.py offsets
```

В первых двух строках должен быть артикул `АБ7`. Два повреждённых фрагмента дадут `broken`. Остановите приёмник сочетанием Ctrl+C перед запуском другой серии.

## Как устроен стенд

- Один процесс обслуживает один сценарий на `127.0.0.1:18731`. Путь совпадает с именем файла из [cases](cases/) без расширения. Список можно посмотреть командой `python3 lab.py --help`.
- В каждом файле `events` задаёт тестовые данные, `review` вычисляет ответ, `answers` содержит ожидаемые результаты. Отправитель проверяет и результат, и HTTP-статус. В [примере CloudEvents](cases/cloud.py) важны ещё и заголовки.
- Заголовок `X-Test-Run` разделяет серии. Приёмник освобождает память завершённой серии и хранит не более 32 незаконченных серий до остановки процесса. Ответ 400 или 422 бывает при несовпадении версии файлов, состава заголовков или тела. Начните со сверки обеих копий примера.
- Для своих вариантов сделайте копию каталога `events` и в ней используйте [local.py](local.py). Скрипт вызывает тот же обработчик без сети и без сравнения с `answers`. После эксперимента можно удалить только эту копию.
- Для обмена между компьютерами [xTunnel](https://xtunnel.ru/?utm_source=github&utm_medium=referral&utm_campaign=external_01&utm_content=examples) даёт локальному серверу временный HTTPS-адрес. Команда и путь указаны в каждом опыте. Остановите туннель и сервер сочетанием Ctrl+C в каждом окне.

События вымышлены и передают только поля, нужные для опыта. Стенд рассчитан на фиксированный набор запросов в определённом порядке. Не подключайте к нему рабочие сервисы и не пересылайте личные данные.

## Выберите задачу


### Мессенджеры и голосовой помощник

| Инструкция | Код и данные |
| --- | --- |
| [Извлечь артикул из сообщения Telegram](telegram-utf16-offset/) | [`offsets.py`](cases/offsets.py) |
| [Применить правку адреса в Telegram](telegram-edited-ticket/) | [`edits.py`](cases/edits.py) |
| [Проверить срок действия кнопки Telegram](telegram-old-button/) | [`buttons.py`](cases/buttons.py) |
| [Перенести настройки группы Telegram](telegram-group-migration/) | [`migrate.py`](cases/migrate.py) |
| [Проверить членство в группе Telegram](telegram-member-state/) | [`members.py`](cases/members.py) |
| [Сохранить первую метку перехода в MAX](max-deeplink-source/) | [`start.py`](cases/start.py) |
| [Принять нажатие кнопки в навыке Алисы](alice-button-payload/) | [`alice.py`](cases/alice.py) |

### GitHub, GitLab и CloudEvents

| Инструкция | Код и данные |
| --- | --- |
| [Отобрать слитые pull request в GitHub](github-pr-merged/) | [`merge.py`](cases/merge.py) |
| [Распределить комментарии GitHub по очередям](github-issue-comment-route/) | [`comments.py`](cases/comments.py) |
| [Найти неполный список коммитов GitLab](gitlab-push-commits/) | [`commits.py`](cases/commits.py) |
| [Различить создание и правку заметки GitLab](gitlab-note-target/) | [`notes.py`](cases/notes.py) |
| [Разобрать два формата HTTP в CloudEvents](cloudevents-http-modes/) | [`cloud.py`](cases/cloud.py) |

### CRM, магазин и склад

| Инструкция | Код и данные |
| --- | --- |
| [Найти контакт CRM после двух объединений](webhook-contact-merge/) | [`contacts.py`](cases/contacts.py) |
| [Проверить выгрузку перед снятием товара](webhook-catalog-snapshot/) | [`catalog.py`](cases/catalog.py) |
| [Сохранить нули на складской этикетке](warehouse-label-zeros/) | [`labels.py`](cases/labels.py) |
| [Распределить скидку без потери копеек](webhook-discount-lines/) | [`discount.py`](cases/discount.py) |
| [Собрать заказ к дате выдачи](warehouse-lot-expiry/) | [`lots.py`](cases/lots.py) |
| [Учесть замену товара по строке заказа](webhook-item-swap/) | [`swap.py`](cases/swap.py) |
| [Уложить разгрузку в границы смены](webhook-dock-window/) | [`dock.py`](cases/dock.py) |

### Запись, доступ и поддержка

| Инструкция | Код и данные |
| --- | --- |
| [Защитить место в листе ожидания](webhook-waitlist-offer/) | [`waiting.py`](cases/waiting.py) |
| [Оставить уроки доступными после отмены пробного периода](webhook-access-grants/) | [`passes.py`](cases/passes.py) |
| [Сверить счётчик гостей у двух входов](webhook-ticket-reentry/) | [`gates.py`](cases/gates.py) |
| [Измерить ожидание ответа сотрудника](webhook-support-response/) | [`support.py`](cases/support.py) |
| [Проверить подписи двух сотрудников перед печатью](webhook-approval-roles/) | [`approvals.py`](cases/approvals.py) |
| [Связать письмо с заявкой поддержки](mail-ticket-reply/) | [`mail.py`](cases/mail.py) |
