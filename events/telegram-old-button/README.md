# Старая кнопка Telegram подтверждает новый заказ. Как проверить callback_query

Клиент видит две сметы для заказа 28. Кнопка редакции 2 должна предложить обновить данные, а редакцию 3 вправе подтвердить только владелец 7.

[Образцы событий и ответы](../cases/buttons.py) · [Обработчик review](../cases/buttons.py#L10) · [Разбор на сайте xTunnel](https://xtunnel.ru/blog/telegram-old-button?utm_source=github&utm_medium=referral&utm_campaign=external_01&utm_content=examples)

## Локальная проверка

Нужен Python 3.10 или новее. Используется стандартная библиотека. В Windows вместо `python3` можно вызвать `py -3`.

Если ещё нет локальной копии, склонируйте репозиторий.

```sh
git clone --depth 1 https://github.com/xtnnl/examples.git
```

В двух терминалах откройте каталог `examples/events`, где лежит [lab.py](../lab.py). В первом запустите приёмник.

```sh
python3 lab.py buttons
```

Дождитесь строки `POST http://127.0.0.1:18731/buttons`. Во втором окне запустите [отправитель](../send.py). Он имитирует источник событий и сверяет ответы по порядку.

```sh
python3 send.py buttons
```

```text
1 HTTP 200 refresh
2 HTTP 200 wrong-user
3 HTTP 200 confirm:28
4 HTTP 200 already
```

Проверка отправителя нужна даже при правильной версии. После `confirm:28` повторное нажатие владельца уже даёт `already`.

## Подтвердите текущую смету с первой попытки

Сделайте отдельную копию папки `events`. В ней откройте [cases/buttons.py](../cases/buttons.py). У первого нажатия смените `ok:28:2` на `ok:28:3`.

Из корня этой копии запустите [проверку без сети](../local.py).

```sh
python3 local.py buttons
```

Первый ответ станет `confirm:28`, третий станет `already`. У второго пользователя по-прежнему `wrong-user`.

## Проверка с другого компьютера

[xTunnel](https://xtunnel.ru/?utm_source=github&utm_medium=referral&utm_campaign=external_01&utm_content=examples) даёт временному стенду публичный HTTPS-адрес. Оставьте приёмник запущенным в исходной папке. На той же машине после [установки и активации клиента](https://xtunnel.ru/download?utm_source=github&utm_medium=referral&utm_campaign=external_01&utm_content=examples) выполните в отдельном терминале команду

```sh
xtunnel http 18731 --inspect off
```

На втором компьютере откройте ту же исходную версию `examples/events`. Замените `example.com` доменом из терминала, сохранив путь `/buttons`. Сравните результат с локальной серией.

```sh
python3 send.py buttons https://example.com/buttons
```

Стенд принимает только учебную последовательность. Не подключайте рабочие сервисы. По окончании нажмите Ctrl+C в окнах туннеля и приёмника. Состояние хранится в памяти и сбрасывается при остановке. Изменённую копию для проверки без сети можно удалить.

[Другие сценарии обработки событий](../)
