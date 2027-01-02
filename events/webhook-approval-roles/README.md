# Как проверить два согласования одной версии макета по вебхукам

Сотрудник 2 вправе проверить и текст, и дизайн. Для печати четвёртой редакции буклета нужны решения двух разных людей. Найдите шаг, после которого можно передавать макет дальше.

[Образцы событий и ответы](../cases/approvals.py) · [Обработчик review](../cases/approvals.py#L12) · [Разбор на сайте xTunnel](https://xtunnel.ru/blog/webhook-approval-roles?utm_source=github&utm_medium=referral&utm_campaign=external_01&utm_content=examples)

## Локальная проверка

Нужен Python 3.10 или новее. Используется стандартная библиотека. В Windows вместо `python3` можно вызвать `py -3`.

Если ещё нет локальной копии, склонируйте репозиторий.

```sh
git clone --depth 1 https://github.com/xtnnl/examples.git
```

В двух терминалах откройте каталог `examples/events`, где лежит [lab.py](../lab.py). В первом запустите приёмник.

```sh
python3 lab.py approvals
```

Дождитесь строки `POST http://127.0.0.1:18731/approvals`. Во втором окне запустите [отправитель](../send.py). Он имитирует источник событий и сверяет ответы по порядку.

```sh
python3 send.py approvals
```

```text
1 HTTP 200 need:copy
2 HTTP 200 same-person
3 HTTP 200 old
4 HTTP 200 role
5 HTTP 200 ready
6 HTTP 200 recorded
```

Первое согласование оставляет текст открытым. Вторую подпись того же сотрудника отклоняем, согласование старой версии пропускаем. Только пятое событие даёт `ready`.

## Попросите другого редактора проверить текст

Сделайте отдельную копию папки `events`. В ней откройте [cases/approvals.py](../cases/approvals.py). Только во втором событии замените номер сотрудника 2 на 3.

Из корня этой копии запустите [проверку без сети](../local.py).

```sh
python3 local.py approvals
```

Готовность наступит на втором шаге. Ещё одна подпись по этой роли даст `recorded`.

## Проверка с другого компьютера

[xTunnel](https://xtunnel.ru/?utm_source=github&utm_medium=referral&utm_campaign=external_01&utm_content=examples) даёт временному стенду публичный HTTPS-адрес. Оставьте приёмник запущенным в исходной папке. На той же машине после [установки и активации клиента](https://xtunnel.ru/download?utm_source=github&utm_medium=referral&utm_campaign=external_01&utm_content=examples) выполните в отдельном терминале команду

```sh
xtunnel http 18731 --inspect off
```

На втором компьютере откройте ту же исходную версию `examples/events`. Замените `example.com` доменом из терминала, сохранив путь `/approvals`. Сравните результат с локальной серией.

```sh
python3 send.py approvals https://example.com/approvals
```

Стенд принимает только учебную последовательность. Не подключайте рабочие сервисы. По окончании нажмите Ctrl+C в окнах туннеля и приёмника. Состояние хранится в памяти и сбрасывается при остановке. Изменённую копию для проверки без сети можно удалить.

[Другие сценарии обработки событий](../)
