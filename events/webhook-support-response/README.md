# Как посчитать время первого ответа оператора в чате с ботом

Бот поздоровался на первой минуте. Клиент дополнил вопрос на четвёртой, оператор оставил заметку на шестой. Проверьте, почему отчёт должен показать семь минут ожидания.

[Образцы событий и ответы](../cases/support.py) · [Обработчик review](../cases/support.py#L11) · [Разбор на сайте xTunnel](https://xtunnel.ru/blog/webhook-support-response?utm_source=github&utm_medium=referral&utm_campaign=external_01&utm_content=examples)

## Локальная проверка

Нужен Python 3.10 или новее. Используется стандартная библиотека. В Windows вместо `python3` можно вызвать `py -3`.

Если ещё нет локальной копии, склонируйте репозиторий.

```sh
git clone --depth 1 https://github.com/xtnnl/examples.git
```

В двух терминалах откройте каталог `examples/events`, где лежит [lab.py](../lab.py). В первом запустите приёмник.

```sh
python3 lab.py support
```

Дождитесь строки `POST http://127.0.0.1:18731/support`. Во втором окне запустите [отправитель](../send.py). Он имитирует источник событий и сверяет ответы по порядку.

```sh
python3 send.py support
```

```text
1 HTTP 200 waiting:0
2 HTTP 200 waiting:1
3 HTTP 200 waiting:4
4 HTTP 200 waiting:6
5 HTTP 200 answered:7
6 HTTP 200 idle
7 HTTP 200 waiting:0
```

Таймер начинается с нулевой минуты. Только видимый клиенту ответ закрывает ожидание. Уточнение оператора даёт `idle`, новый вопрос запускает следующий интервал.

## Покажите клиенту реплику на шестой минуте

Сделайте отдельную копию папки `events`. В ней откройте [cases/support.py](../cases/support.py). В событии на шестой минуте смените `internal` с `True` на `False`.

Из корня этой копии запустите [проверку без сети](../local.py).

```sh
python3 local.py support
```

Четвёртая строка покажет `answered:6`, пятая уже `idle`. Изменился только признак видимости.

## Проверка с другого компьютера

[xTunnel](https://xtunnel.ru/?utm_source=github&utm_medium=referral&utm_campaign=external_01&utm_content=examples) даёт временному стенду публичный HTTPS-адрес. Оставьте приёмник запущенным в исходной папке. На той же машине после [установки и активации клиента](https://xtunnel.ru/download?utm_source=github&utm_medium=referral&utm_campaign=external_01&utm_content=examples) выполните в отдельном терминале команду

```sh
xtunnel http 18731 --inspect off
```

На втором компьютере откройте ту же исходную версию `examples/events`. Замените `example.com` доменом из терминала, сохранив путь `/support`. Сравните результат с локальной серией.

```sh
python3 send.py support https://example.com/support
```

Стенд принимает только учебную последовательность. Не подключайте рабочие сервисы. По окончании нажмите Ctrl+C в окнах туннеля и приёмника. Состояние хранится в памяти и сбрасывается при остановке. Изменённую копию для проверки без сети можно удалить.

[Другие сценарии обработки событий](../)
