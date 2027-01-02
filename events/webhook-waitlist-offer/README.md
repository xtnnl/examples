# Кто получит место из листа ожидания, если первый клиент ответил поздно

A отказался, и предложение перешло к следующему клиенту B. Теперь первый клиент нажимает старую кнопку. Проверьте, у кого остаётся право прийти на занятие.

[Образцы событий и ответы](../cases/waiting.py) · [Обработчик review](../cases/waiting.py#L8) · [Разбор на сайте xTunnel](https://xtunnel.ru/blog/webhook-waitlist-offer?utm_source=github&utm_medium=referral&utm_campaign=external_01&utm_content=examples)

## Локальная проверка

Нужен Python 3.10 или новее. Используется стандартная библиотека. В Windows вместо `python3` можно вызвать `py -3`.

Если ещё нет локальной копии, склонируйте репозиторий.

```sh
git clone --depth 1 https://github.com/xtnnl/examples.git
```

В двух терминалах откройте каталог `examples/events`, где лежит [lab.py](../lab.py). В первом запустите приёмник.

```sh
python3 lab.py waiting
```

Дождитесь строки `POST http://127.0.0.1:18731/waiting`. Во втором окне запустите [отправитель](../send.py). Он имитирует источник событий и сверяет ответы по порядку.

```sh
python3 send.py waiting
```

```text
1 HTTP 200 offer:A
2 HTTP 200 unknown
3 HTTP 200 offer:B
4 HTTP 200 expired
5 HTTP 200 booked:B
6 HTTP 200 unknown
```

После `offer:B` ответ A получит `expired`. Бронь оформляется на B. Повторная отмена X не должна освобождать ещё одно место.

## Дайте первому клиенту ответить вовремя

Сделайте отдельную копию папки `events`. В ней откройте [cases/waiting.py](../cases/waiting.py). Замените `{"decline": "A"}` на `{"accept": "A"}`.

Из корня этой копии запустите [проверку без сети](../local.py).

```sh
python3 local.py waiting
```

Третья строка покажет `booked:A`. Теперь пятый ответ `expired` относится к клиенту B.

## Проверка с другого компьютера

[xTunnel](https://xtunnel.ru/?utm_source=github&utm_medium=referral&utm_campaign=external_01&utm_content=examples) даёт временному стенду публичный HTTPS-адрес. Оставьте приёмник запущенным в исходной папке. На той же машине после [установки и активации клиента](https://xtunnel.ru/download?utm_source=github&utm_medium=referral&utm_campaign=external_01&utm_content=examples) выполните в отдельном терминале команду

```sh
xtunnel http 18731 --inspect off
```

На втором компьютере откройте ту же исходную версию `examples/events`. Замените `example.com` доменом из терминала, сохранив путь `/waiting`. Сравните результат с локальной серией.

```sh
python3 send.py waiting https://example.com/waiting
```

Стенд принимает только учебную последовательность. Не подключайте рабочие сервисы. По окончании нажмите Ctrl+C в окнах туннеля и приёмника. Состояние хранится в памяти и сбрасывается при остановке. Изменённую копию для проверки без сети можно удалить.

[Другие сценарии обработки событий](../)
