# Где искать id и source в CloudEvents, если в JSON только данные

Событие `m7` из `/desk` относится к ячейке 12. В режиме structured атрибуты находятся рядом с `data`, а в режиме binary приходят с заголовками `ce-*`.

[Образцы событий и ответы](../cases/cloud.py) · [Обработчик review](../cases/cloud.py#L12) · [Разбор на сайте xTunnel](https://xtunnel.ru/blog/cloudevents-http-modes?utm_source=github&utm_medium=referral&utm_campaign=external_01&utm_content=examples)

## Локальная проверка

Нужен Python 3.10 или новее. Используется стандартная библиотека. В Windows вместо `python3` можно вызвать `py -3`.

Если ещё нет локальной копии, склонируйте репозиторий.

```sh
git clone --depth 1 https://github.com/xtnnl/examples.git
```

В двух терминалах откройте каталог `examples/events`, где лежит [lab.py](../lab.py). В первом запустите приёмник.

```sh
python3 lab.py cloud
```

Дождитесь строки `POST http://127.0.0.1:18731/cloud`. Во втором окне запустите [отправитель](../send.py). Он имитирует источник событий и сверяет ответы по порядку.

```sh
python3 send.py cloud
```

```text
1 HTTP 200 structured:/desk/m7/12
2 HTTP 200 binary:/desk/m7/12
3 HTTP 200 missing:source
```

У первых двух строк совпадает окончание `/desk/m7/12`. В третьем запросе остался номер ячейки, но потерян заголовок `ce-source`.

## Верните заголовок источника

Сделайте отдельную копию папки `events`. В ней откройте [cases/cloud.py](../cases/cloud.py). У последнего набора `headers` уберите условие `if k != "source"`.

Из корня этой копии запустите [проверку без сети](../local.py).

```sh
python3 local.py cloud
```

Теперь третья строка содержит `binary:/desk/m7/12`. Тело запроса при этом не менялось.

## Проверка с другого компьютера

[xTunnel](https://xtunnel.ru/?utm_source=github&utm_medium=referral&utm_campaign=external_01&utm_content=examples) даёт временному стенду публичный HTTPS-адрес. Оставьте приёмник запущенным в исходной папке. На той же машине после [установки и активации клиента](https://xtunnel.ru/download?utm_source=github&utm_medium=referral&utm_campaign=external_01&utm_content=examples) выполните в отдельном терминале команду

```sh
xtunnel http 18731 --inspect off
```

На втором компьютере откройте ту же исходную версию `examples/events`. Замените `example.com` доменом из терминала, сохранив путь `/cloud`. Сравните результат с локальной серией.

```sh
python3 send.py cloud https://example.com/cloud
```

Стенд принимает только учебную последовательность. Не подключайте рабочие сервисы. По окончании нажмите Ctrl+C в окнах туннеля и приёмника. Состояние хранится в памяти и сбрасывается при остановке. Изменённую копию для проверки без сети можно удалить.

[Другие сценарии обработки событий](../)
