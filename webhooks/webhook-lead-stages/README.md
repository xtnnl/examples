# Почему из четырёх успешных вебхуков в CRM видна одна заявка

Отправитель получил четыре ответа HTTP 200. Выясните, для какой заявки пропало соответствие источника, какая ещё в очереди и по какой CRM вернула отказ.

[События и обработчик на Python](../cases/stages.py) · [Подробный разбор на сайте xTunnel](https://xtunnel.ru/blog/webhook-lead-stages?utm_source=github&utm_medium=referral&utm_campaign=external_01&utm_content=examples)

## Как воспроизвести

Понадобятся Git и Python 3.10 или новее. Используется стандартная библиотека. В Windows команду `python3` можно заменить на `py -3`.

Если локальной копии ещё нет, клонируйте репозиторий

```sh
git clone --depth 1 https://github.com/xtnnl/examples.git
```

Откройте папку `examples/webhooks` в двух терминалах. В первом запустите [приёмник](../lab.py) и дождитесь строки `POST http://127.0.0.1:18631/stages`.

```sh
python3 lab.py stages
```

Во втором запустите [скрипт отправки](../probe.py). Он сверяет каждый ответ с ожидаемым значением.

```sh
python3 probe.py stages
```

### Ожидаемый результат

```text
1 HTTP 200 L1 received queued sent saved
2 HTTP 200 L2 received unmapped
3 HTTP 200 L3 received queued
4 HTTP 200 L4 received queued sent rejected
```

Смотрите на последнюю отметку каждой заявки. Только L1 дошла до `saved`. Для L2 проверьте настройки источника, для L3 — очередь, для L4 — причину отказа. В этом опыте ответы CRM заданы в коде.

## Проверьте ещё один случай

На какой стадии остановится заявка с неизвестным источником? В той же папке вызовите функцию `review` отдельно от сервера.

```sh
python3 -c "from cases.stages import *; print(review({'lead': 'L5', 'source': 'showroom'}, {}))"
```

Ожидаемый ответ — `L5 received unmapped`.

## Как повторить проверку с другого компьютера

[xTunnel](https://xtunnel.ru/?utm_source=github&utm_medium=referral&utm_campaign=external_01&utm_content=examples) даёт публичный HTTPS-адрес локальному серверу. Если хотите проверить доставку через интернет, оставьте приёмник запущенным. После установки и активации клиента откройте на том же компьютере отдельный терминал.

```sh
xtunnel http 18631 --inspect off
```

На втором компьютере из той же версии `examples/webhooks` выполните команду ниже. Замените `example.com` на выданный домен и сохраните путь `/stages`. Ответы должны совпасть с локальной серией.

```sh
python3 probe.py stages https://example.com/stages
```

Здесь принимаются только учебные сообщения в заданном порядке. Не подключайте к стенду рабочие сервисы и не передавайте личные данные. Остановите туннель и приёмник сочетанием Ctrl+C в каждом окне.

[Другие примеры вебхуков](../)
