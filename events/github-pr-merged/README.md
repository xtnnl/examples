# GitHub прислал closed. Как узнать, влили ли pull request

Для журнала изменений достаточно одного из трёх закрытых pull request. Найдите уведомление, где `action` равен `closed` и поле `pull_request.merged` содержит логическое значение `true`.

[Образцы событий и ответы](../cases/merge.py) · [Обработчик review](../cases/merge.py#L11) · [Разбор на сайте xTunnel](https://xtunnel.ru/blog/github-pr-merged?utm_source=github&utm_medium=referral&utm_campaign=external_01&utm_content=examples)

## Локальная проверка

Нужен Python 3.10 или новее. Используется стандартная библиотека. В Windows вместо `python3` можно вызвать `py -3`.

Если ещё нет локальной копии, склонируйте репозиторий.

```sh
git clone --depth 1 https://github.com/xtnnl/examples.git
```

В двух терминалах откройте каталог `examples/events`, где лежит [lab.py](../lab.py). В первом запустите приёмник.

```sh
python3 lab.py merge
```

Дождитесь строки `POST http://127.0.0.1:18731/merge`. Во втором окне запустите [отправитель](../send.py). Он имитирует источник событий и сверяет ответы по порядку.

```sh
python3 send.py merge
```

```text
1 HTTP 200 closed:10
2 HTTP 200 merged:11
3 HTTP 200 check:12
4 HTTP 200 skip
```

Слияние подтверждено только для № 11. У № 10 правку отклонили. У № 12 утрачен признак слияния, поэтому решение откладываем до сверки полей.

## Передайте строку вместо логического значения

Сделайте отдельную копию папки `events`. В ней откройте [cases/merge.py](../cases/merge.py). У № 12 замените пустой объект `pull_request` на `{"merged": "false"}`.

Из корня этой копии запустите [проверку без сети](../local.py).

```sh
python3 local.py merge
```

Третий ответ останется `check:12`. Непустая строка в Python истинна при обычной условной проверке, а здесь обработчик дополнительно проверяет тип.

## Проверка с другого компьютера

[xTunnel](https://xtunnel.ru/?utm_source=github&utm_medium=referral&utm_campaign=external_01&utm_content=examples) даёт временному стенду публичный HTTPS-адрес. Оставьте приёмник запущенным в исходной папке. На той же машине после [установки и активации клиента](https://xtunnel.ru/download?utm_source=github&utm_medium=referral&utm_campaign=external_01&utm_content=examples) выполните в отдельном терминале команду

```sh
xtunnel http 18731 --inspect off
```

На втором компьютере откройте ту же исходную версию `examples/events`. Замените `example.com` доменом из терминала, сохранив путь `/merge`. Сравните результат с локальной серией.

```sh
python3 send.py merge https://example.com/merge
```

Стенд принимает только учебную последовательность. Не подключайте рабочие сервисы. По окончании нажмите Ctrl+C в окнах туннеля и приёмника. Состояние хранится в памяти и сбрасывается при остановке. Изменённую копию для проверки без сети можно удалить.

[Другие сценарии обработки событий](../)
