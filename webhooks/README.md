# Как проверить вебхук на Python

Выберите задачу в списке. Каждая инструкция открывается в браузере вместе с образцами запросов, кодом обработчика и ответами, по которым можно проверить свою реализацию. Для всех 25 примеров достаточно Python 3.10+ без сторонних пакетов.

## Первый запуск

Возьмём два снимка из альбома Telegram. Первый снимок приходит дважды, и мы хотим убедиться, что он попадёт в заявку один раз.

```sh
git clone --depth 1 https://github.com/xtnnl/examples.git
cd examples/webhooks
python3 lab.py album
```

Оставьте приёмник запущенным. Во втором окне откройте ту же папку `examples/webhooks` и выполните

```sh
python3 probe.py album
```

В строках 2 и 3 должно быть одинаковое содержимое альбома `7/m:41,42`. Перед сменой примера остановите сервер сочетанием Ctrl+C. В Windows вместо `python3` можно использовать `py -3`.

## Как устроен стенд

* [Приёмник](lab.py) слушает `127.0.0.1:18631` и обслуживает один сценарий за раз.
* [Отправитель](probe.py) посылает события `SAMPLES` по очереди и сравнивает каждую строку с `EXPECT`. У каждого запуска собственная метка `X-Lab-Run`. Это идентификатор серии, он не подтверждает личность отправителя.
* В [файлах примеров](cases/) функция `review` принимает одно событие и текущее состояние. Все данные хранятся в памяти. Если изменили образцы, синхронизируйте обе копии и перезапустите приёмник. Ответ HTTP 409 означает, что пришло другое тело запроса или нарушен порядок шагов.

Локальные проверки работают без регистрации. Для проверки с другой машины [xTunnel](https://xtunnel.ru/?utm_source=github&utm_medium=referral&utm_campaign=external_01&utm_content=examples) открывает временный HTTPS-адрес на порт приёмника. В каждой инструкции указан точный путь. Используйте только вымышленные данные. Стенд не предназначен для приёма рабочих вебхуков.

## Примеры по задачам

### Мессенджеры

| Инструкция | Код |
| --- | --- |
| [Как собрать альбом Telegram без повторных фотографий](telegram-album/) | [`album.py`](cases/album.py) |
| [Как направить сообщение из темы Telegram в нужный отдел](telegram-forum-routing/) | [`topic.py`](cases/topic.py) |
| [Как пересчитать голоса после изменения ответа в опросе Telegram](telegram-poll-answer/) | [`poll.py`](cases/poll.py) |
| [Как разобрать команду склада из вебхука Mattermost](mattermost-trigger-word/) | [`chat.py`](cases/chat.py) |

### Разработка и мониторинг

| Инструкция | Код |
| --- | --- |
| [GitHub Actions и запоздалый результат первой попытки](actions-run-attempt/) | [`attempt.py`](cases/attempt.py) |
| [Когда запускать проверку задачи по метке GitHub Issues](github-issue-label/) | [`labels.py`](cases/labels.py) |
| [Как распознать новую целевую ветку merge request в GitLab](gitlab-mr-target-change/) | [`target.py`](cases/target.py) |
| [Как обновлять объявление о релизе Gitea при смене тега](gitea-release-events/) | [`release.py`](cases/release.py) |
| [Как читать неполную группу оповещений Alertmanager](alertmanager-truncated-alerts/) | [`alerts.py`](cases/alerts.py) |

### Заявки и CRM

| Инструкция | Код |
| --- | --- |
| [Как отличить повтор вебхука Трекера от нового запроса по задаче](tracker-webhook-variables/) | [`tracker.py`](cases/tracker.py) |
| [Что делать с работой при удалении сделки в Битрикс24](bitrix24-deleted-deal/) | [`deletion.py`](cases/deletion.py) |
| [Почему из четырёх успешных вебхуков в CRM видна одна заявка](webhook-lead-stages/) | [`stages.py`](cases/stages.py) |
| [Как перенести запись и сохранить старое время при отказе](webhook-appointment-move/) | [`move.py`](cases/move.py) |

### Поля и порядок событий

| Инструкция | Код |
| --- | --- |
| [Как различить пропущенное поле, пустую строку и null в вебхуке](webhook-missing-null/) | [`patch.py`](cases/patch.py) |
| [Как обнаружить пропуск в очереди вебхуков](webhook-sequence-gap/) | [`gap.py`](cases/gap.py) |

### Заказы и склад

| Инструкция | Код |
| --- | --- |
| [Как повторить пакет заказов после ошибки в одной строке](webhook-batch-orders/) | [`batch.py`](cases/batch.py) |
| [Как отличить новый остаток от изменения количества на складе](webhook-stock-delta/) | [`stock.py`](cases/stock.py) |
| [Сколько единиц товара собрать по вебхуку с двумя наборами](webhook-bundle-quantity/) | [`bundle.py`](cases/bundle.py) |
| [Как понять, доставлен ли заказ из двух коробок](webhook-parcel-count/) | [`boxes.py`](cases/boxes.py) |
| [Как различить заказы с одинаковым номером в двух магазинах](webhook-store-order-key/) | [`stores.py`](cases/stores.py) |

### Платежи, чеки и отчёты

| Инструкция | Код |
| --- | --- |
| [Частичный возврат ЮKassa и повторное уведомление](yookassa-partial-refund/) | [`refund.py`](cases/refund.py) |
| [Как принимать чеки двух версий через один вебхук](webhook-receipt-versions/) | [`receipts.py`](cases/receipts.py) |
| [В какой день попадёт заказ на границе полуночи магазина](webhook-shop-day/) | [`shift.py`](cases/shift.py) |

### Почтовые уведомления

| Инструкция | Код |
| --- | --- |
| [Как проверить копии письма при тестировании вебхука заказа](webhook-preview-recipients/) | [`preview.py`](cases/preview.py) |
| [Как учесть отписку, пока письмо ждёт в очереди](webhook-queued-optout/) | [`optout.py`](cases/optout.py) |
