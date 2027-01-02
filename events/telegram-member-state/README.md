# Как узнать из chat_member, остался ли участник в группе Telegram

Статус `restricted` встречается и у оставшегося участника, и у вышедшего. Сопоставьте признак `is_member` до и после изменения, чтобы не вычесть одного человека дважды.

[Образцы событий и ответы](../cases/members.py) · [Обработчик review](../cases/members.py#L26) · [Разбор на сайте xTunnel](https://xtunnel.ru/blog/telegram-member-state?utm_source=github&utm_medium=referral&utm_campaign=external_01&utm_content=examples)

## Локальная проверка

Нужен Python 3.10 или новее. Используется стандартная библиотека. В Windows вместо `python3` можно вызвать `py -3`.

Если ещё нет локальной копии, склонируйте репозиторий.

```sh
git clone --depth 1 https://github.com/xtnnl/examples.git
```

В двух терминалах откройте каталог `examples/events`, где лежит [lab.py](../lab.py). В первом запустите приёмник.

```sh
python3 lab.py members
```

Дождитесь строки `POST http://127.0.0.1:18731/members`. Во втором окне запустите [отправитель](../send.py). Он имитирует источник событий и сверяет ответы по порядку.

```sh
python3 send.py members
```

```text
1 HTTP 200 keep
2 HTTP 200 leave
3 HTTP 200 keep
4 HTTP 200 join
5 HTTP 200 check
```

Во второй паре значение меняется с `True` на `False`. В третьей участник уже был вне группы, поэтому `left` сохраняет счётчик. Если признак отсутствует, последнее событие требует проверки.

## Сразу исключите участника

Сделайте отдельную копию папки `events`. В ней откройте [cases/members.py](../cases/members.py). В первой паре замените `change(active, muted)` на `change(active, out)`.

Из корня этой копии запустите [проверку без сети](../local.py).

```sh
python3 local.py members
```

Первым ответом станет `leave`. В файле независимые пары, по ним нельзя складывать изменения численности одной группы.

## Проверка с другого компьютера

[xTunnel](https://xtunnel.ru/?utm_source=github&utm_medium=referral&utm_campaign=external_01&utm_content=examples) даёт временному стенду публичный HTTPS-адрес. Оставьте приёмник запущенным в исходной папке. На той же машине после [установки и активации клиента](https://xtunnel.ru/download?utm_source=github&utm_medium=referral&utm_campaign=external_01&utm_content=examples) выполните в отдельном терминале команду

```sh
xtunnel http 18731 --inspect off
```

На втором компьютере откройте ту же исходную версию `examples/events`. Замените `example.com` доменом из терминала, сохранив путь `/members`. Сравните результат с локальной серией.

```sh
python3 send.py members https://example.com/members
```

Стенд принимает только учебную последовательность. Не подключайте рабочие сервисы. По окончании нажмите Ctrl+C в окнах туннеля и приёмника. Состояние хранится в памяти и сбрасывается при остановке. Изменённую копию для проверки без сети можно удалить.

[Другие сценарии обработки событий](../)
