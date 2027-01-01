# Как распознать новую целевую ветку merge request в GitLab

Для ветки `release` нужен дополнительный тест обновления. Сравните переименование merge request со сменой ветки назначения.

[События и обработчик на Python](../cases/target.py) · [Подробный разбор на сайте xTunnel](https://xtunnel.ru/blog/gitlab-mr-target-change?utm_source=github&utm_medium=referral&utm_campaign=external_01&utm_content=examples)

## Как воспроизвести

Понадобятся Git и Python 3.10 или новее. Используется стандартная библиотека. В Windows команду `python3` можно заменить на `py -3`.

Если локальной копии ещё нет, клонируйте репозиторий

```sh
git clone --depth 1 https://github.com/xtnnl/examples.git
```

Откройте папку `examples/webhooks` в двух терминалах. В первом запустите [приёмник](../lab.py) и дождитесь строки `POST http://127.0.0.1:18631/target`.

```sh
python3 lab.py target
```

Во втором запустите [скрипт отправки](../probe.py). Он сверяет каждый ответ с ожидаемым значением.

```sh
python3 probe.py target
```

### Ожидаемый результат

```text
1 HTTP 200 keep
2 HTTP 200 replace:main->release
3 HTTP 200 keep
4 HTTP 200 replace:release->main
```

Пара `previous` и `current` берётся из `changes.target_branch`. В первой и третьей строках пересобирать план проверок незачем. На шагах 2 и 4 видно направление смены ветки.

## Проверьте ещё один случай

Что делать, когда ветка в описании изменения расходится с текущей веткой в карточке? В той же папке вызовите функцию `review` отдельно от сервера.

```sh
python3 -c "from cases.target import *; print(review(update('main', {'target_branch': {'previous': 'main', 'current': 'release'}}), {}))"
```

Ожидаемый ответ — `inspect`.

## Как повторить проверку с другого компьютера

[xTunnel](https://xtunnel.ru/?utm_source=github&utm_medium=referral&utm_campaign=external_01&utm_content=examples) даёт публичный HTTPS-адрес локальному серверу. Если хотите проверить доставку через интернет, оставьте приёмник запущенным. После установки и активации клиента откройте на том же компьютере отдельный терминал.

```sh
xtunnel http 18631 --inspect off
```

На втором компьютере из той же версии `examples/webhooks` выполните команду ниже. Замените `example.com` на выданный домен и сохраните путь `/target`. Ответы должны совпасть с локальной серией.

```sh
python3 probe.py target https://example.com/target
```

Здесь принимаются только учебные сообщения в заданном порядке. Не подключайте к стенду рабочие сервисы и не передавайте личные данные. Остановите туннель и приёмник сочетанием Ctrl+C в каждом окне.

[Другие примеры вебхуков](../)
