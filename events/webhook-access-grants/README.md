# Как отменить один абонемент и сохранить доступ по второму

Ученик уже получил доступ к курсу по 25-е число. Отзовите пробную запись и проверьте, что она не закроет оплаченные уроки.

[Образцы событий и ответы](../cases/passes.py) · [Обработчик review](../cases/passes.py#L9) · [Разбор на сайте xTunnel](https://xtunnel.ru/blog/webhook-access-grants?utm_source=github&utm_medium=referral&utm_campaign=external_01&utm_content=examples)

## Локальная проверка

Нужен Python 3.10 или новее. Используется стандартная библиотека. В Windows вместо `python3` можно вызвать `py -3`.

Если ещё нет локальной копии, склонируйте репозиторий.

```sh
git clone --depth 1 https://github.com/xtnnl/examples.git
```

В двух терминалах откройте каталог `examples/events`, где лежит [lab.py](../lab.py). В первом запустите приёмник.

```sh
python3 lab.py passes
```

Дождитесь строки `POST http://127.0.0.1:18731/passes`. Во втором окне запустите [отправитель](../send.py). Он имитирует источник событий и сверяет ответы по порядку.

```sh
python3 send.py passes
```

```text
1 HTTP 200 through:20
2 HTTP 200 through:25
3 HTTP 200 through:25
4 HTTP 200 through:25
5 HTTP 200 off
6 HTTP 200 off
```

В третьем ответе остаётся `through:25`. Сегодня 16-е, поэтому старый бонус до 12-го не сможет сохранить доступ после отмены курса.

## Продлите бонус до сегодняшнего дня

Сделайте отдельную копию папки `events`. В ней откройте [cases/passes.py](../cases/passes.py). У `bonus` замените `"until": 12` на `"until": 16`.

Из корня этой копии запустите [проверку без сети](../local.py).

```sh
python3 local.py passes
```

В пятой строке вместо `off` ожидается `through:16`. Последний день бонуса тоже даёт доступ.

## Проверка с другого компьютера

[xTunnel](https://xtunnel.ru/?utm_source=github&utm_medium=referral&utm_campaign=external_01&utm_content=examples) даёт временному стенду публичный HTTPS-адрес. Оставьте приёмник запущенным в исходной папке. На той же машине после [установки и активации клиента](https://xtunnel.ru/download?utm_source=github&utm_medium=referral&utm_campaign=external_01&utm_content=examples) выполните в отдельном терминале команду

```sh
xtunnel http 18731 --inspect off
```

На втором компьютере откройте ту же исходную версию `examples/events`. Замените `example.com` доменом из терминала, сохранив путь `/passes`. Сравните результат с локальной серией.

```sh
python3 send.py passes https://example.com/passes
```

Стенд принимает только учебную последовательность. Не подключайте рабочие сервисы. По окончании нажмите Ctrl+C в окнах туннеля и приёмника. Состояние хранится в памяти и сбрасывается при остановке. Изменённую копию для проверки без сети можно удалить.

[Другие сценарии обработки событий](../)
