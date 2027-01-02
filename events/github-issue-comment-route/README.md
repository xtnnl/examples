# Почему бот GitHub отправляет комментарии к pull request в поддержку

Событие `issue_comment` приходит и для задач, и для обсуждений pull request. У второй реплики внутри `issue` есть объект `pull_request`, по которому мы выбираем очередь ревью.

[Образцы событий и ответы](../cases/comments.py) · [Обработчик review](../cases/comments.py#L13) · [Разбор на сайте xTunnel](https://xtunnel.ru/blog/github-issue-comment-route?utm_source=github&utm_medium=referral&utm_campaign=external_01&utm_content=examples)

## Локальная проверка

Нужен Python 3.10 или новее. Используется стандартная библиотека. В Windows вместо `python3` можно вызвать `py -3`.

Если ещё нет локальной копии, склонируйте репозиторий.

```sh
git clone --depth 1 https://github.com/xtnnl/examples.git
```

В двух терминалах откройте каталог `examples/events`, где лежит [lab.py](../lab.py). В первом запустите приёмник.

```sh
python3 lab.py comments
```

Дождитесь строки `POST http://127.0.0.1:18731/comments`. Во втором окне запустите [отправитель](../send.py). Он имитирует источник событий и сверяет ответы по порядку.

```sh
python3 send.py comments
```

```text
1 HTTP 200 help:42/61
2 HTTP 200 review:43/62
3 HTTP 200 skip:edited
4 HTTP 200 skip:deleted
```

В `review:43/62` число 43 обозначает обсуждение, 62 обозначает комментарий. Правка и удаление в этом опыте не создают новую заявку.

## Уберите признак pull request

Сделайте отдельную копию папки `events`. В ней откройте [cases/comments.py](../cases/comments.py). Сократите определение `pr` до `pr = {"number": 43}`.

Из корня этой копии запустите [проверку без сети](../local.py).

```sh
python3 local.py comments
```

Вторая строка станет `help:43/62`. Если это произошло в вашей системе, сравните объект `issue` до и после преобразования на шлюзе.

## Проверка с другого компьютера

[xTunnel](https://xtunnel.ru/?utm_source=github&utm_medium=referral&utm_campaign=external_01&utm_content=examples) даёт временному стенду публичный HTTPS-адрес. Оставьте приёмник запущенным в исходной папке. На той же машине после [установки и активации клиента](https://xtunnel.ru/download?utm_source=github&utm_medium=referral&utm_campaign=external_01&utm_content=examples) выполните в отдельном терминале команду

```sh
xtunnel http 18731 --inspect off
```

На втором компьютере откройте ту же исходную версию `examples/events`. Замените `example.com` доменом из терминала, сохранив путь `/comments`. Сравните результат с локальной серией.

```sh
python3 send.py comments https://example.com/comments
```

Стенд принимает только учебную последовательность. Не подключайте рабочие сервисы. По окончании нажмите Ctrl+C в окнах туннеля и приёмника. Состояние хранится в памяти и сбрасывается при остановке. Изменённую копию для проверки без сети можно удалить.

[Другие сценарии обработки событий](../)
