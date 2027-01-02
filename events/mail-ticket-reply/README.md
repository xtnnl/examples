# Как связать ответ на письмо с заявкой по Message-ID

Два клиента ответили с темой «Re: Срок». Найдите в `In-Reply-To` и `References` известные идентификаторы отправленных писем и определите, с какой заявкой сверить каждый ответ.

[Образцы событий и ответы](../cases/mail.py) · [Обработчик review](../cases/mail.py#L12) · [Разбор на сайте xTunnel](https://xtunnel.ru/blog/mail-ticket-reply?utm_source=github&utm_medium=referral&utm_campaign=external_01&utm_content=examples)

## Локальная проверка

Нужен Python 3.10 или новее. Используется стандартная библиотека. В Windows вместо `python3` можно вызвать `py -3`.

Если ещё нет локальной копии, склонируйте репозиторий.

```sh
git clone --depth 1 https://github.com/xtnnl/examples.git
```

В двух терминалах откройте каталог `examples/events`, где лежит [lab.py](../lab.py). В первом запустите приёмник.

```sh
python3 lab.py mail
```

Дождитесь строки `POST http://127.0.0.1:18731/mail`. Во втором окне запустите [отправитель](../send.py). Он имитирует источник событий и сверяет ответы по порядку.

```sh
python3 send.py mail
```

```text
1 HTTP 200 candidate:21
2 HTTP 200 candidate:21
3 HTTP 200 candidate:32
4 HTTP 200 conflict
5 HTTP 200 unmatched
```

Третье письмо связано с заявкой 32 через историю. В четвёртом найдены сразу две заявки. В пятом совпадает только тема. Даже при единственном совпадении отдельно проверяйте права отправителя.

## Устраните противоречие между заголовками

Сделайте отдельную копию папки `events`. В ней откройте [cases/mail.py](../cases/mail.py). У четвёртого сообщения замените `"references": [b]` на `"references": [a]`.

Из корня этой копии запустите [проверку без сети](../local.py).

```sh
python3 local.py mail
```

Вместо `conflict` четвёртая строка покажет `candidate:21`. Обе ссылки указывают на одну отправку.

## Проверка с другого компьютера

[xTunnel](https://xtunnel.ru/?utm_source=github&utm_medium=referral&utm_campaign=external_01&utm_content=examples) даёт временному стенду публичный HTTPS-адрес. Оставьте приёмник запущенным в исходной папке. На той же машине после [установки и активации клиента](https://xtunnel.ru/download?utm_source=github&utm_medium=referral&utm_campaign=external_01&utm_content=examples) выполните в отдельном терминале команду

```sh
xtunnel http 18731 --inspect off
```

На втором компьютере откройте ту же исходную версию `examples/events`. Замените `example.com` доменом из терминала, сохранив путь `/mail`. Сравните результат с локальной серией.

```sh
python3 send.py mail https://example.com/mail
```

Стенд принимает только учебную последовательность. Не подключайте рабочие сервисы. По окончании нажмите Ctrl+C в окнах туннеля и приёмника. Состояние хранится в памяти и сбрасывается при остановке. Изменённую копию для проверки без сети можно удалить.

[Другие сценарии обработки событий](../)
