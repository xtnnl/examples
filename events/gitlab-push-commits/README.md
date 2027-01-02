# Почему в вебхук GitLab попали только 20 коммитов

Два уведомления содержат по 20 элементов в `commits`. Для первой ветки это вся отправка. Во второй было 23 коммита, и три из них надо найти в истории.

[Образцы событий и ответы](../cases/commits.py) · [Обработчик review](../cases/commits.py#L11) · [Разбор на сайте xTunnel](https://xtunnel.ru/blog/gitlab-push-commits?utm_source=github&utm_medium=referral&utm_campaign=external_01&utm_content=examples)

## Локальная проверка

Нужен Python 3.10 или новее. Используется стандартная библиотека. В Windows вместо `python3` можно вызвать `py -3`.

Если ещё нет локальной копии, склонируйте репозиторий.

```sh
git clone --depth 1 https://github.com/xtnnl/examples.git
```

В двух терминалах откройте каталог `examples/events`, где лежит [lab.py](../lab.py). В первом запустите приёмник.

```sh
python3 lab.py commits
```

Дождитесь строки `POST http://127.0.0.1:18731/commits`. Во втором окне запустите [отправитель](../send.py). Он имитирует источник событий и сверяет ответы по порядку.

```sh
python3 send.py commits
```

```text
1 HTTP 200 complete:20
2 HTTP 200 missing:3
3 HTTP 200 empty
4 HTTP 200 check
```

Сравните длину массива с `total_commits_count`. В последнем образце три записи при общем числе два. Из такого сообщения отчёт собирать рано.

## Оставьте за границей один коммит

Сделайте отдельную копию папки `events`. В ней откройте [cases/commits.py](../cases/commits.py). Замените `push(23, 20)` на `push(21, 20)`.

Из корня этой копии запустите [проверку без сети](../local.py).

```sh
python3 local.py commits
```

Второй ответ будет `missing:1`. Отчёт всё ещё неполон, хотя не хватает всего одного коммита.

## Проверка с другого компьютера

[xTunnel](https://xtunnel.ru/?utm_source=github&utm_medium=referral&utm_campaign=external_01&utm_content=examples) даёт временному стенду публичный HTTPS-адрес. Оставьте приёмник запущенным в исходной папке. На той же машине после [установки и активации клиента](https://xtunnel.ru/download?utm_source=github&utm_medium=referral&utm_campaign=external_01&utm_content=examples) выполните в отдельном терминале команду

```sh
xtunnel http 18731 --inspect off
```

На втором компьютере откройте ту же исходную версию `examples/events`. Замените `example.com` доменом из терминала, сохранив путь `/commits`. Сравните результат с локальной серией.

```sh
python3 send.py commits https://example.com/commits
```

Стенд принимает только учебную последовательность. Не подключайте рабочие сервисы. По окончании нажмите Ctrl+C в окнах туннеля и приёмника. Состояние хранится в памяти и сбрасывается при остановке. Изменённую копию для проверки без сети можно удалить.

[Другие сценарии обработки событий](../)
