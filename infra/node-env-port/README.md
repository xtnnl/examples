# Почему Node.js выбрал порт из окружения вместо файла

На одном табло сопоставьте значение в board.env с фактическим портом открытого сокета.

[board.mjs](board.mjs) · [board.env](board.env) · [Все стенды](../)

[Разбор на сайте xTunnel](https://xtunnel.ru/blog/node-env-port?utm_source=github&utm_medium=referral&utm_campaign=external_01&utm_content=examples)

## Локальная проверка

Linux или macOS, Bash, Node.js 24+, curl 8. [Получите репозиторий](../../#local) и откройте его корень. Рабочая папка примера — `infra/node-env-port`. Для запуска скопируйте её содержимое в новый каталог на локальном диске.

```sh
trial=$(mktemp -d) && cp -R infra/node-env-port/. "$trial/" && cd "$trial" && pwd
```

Продолжайте, только если напечатан путь новой папки. В других терминалах откройте этот же путь.

В первом окне задайте значение только для этого запуска.

```sh
cat board.env
BOARD_PORT=19657 node --env-file=board.env board.mjs
```

В файле указан 19557, а сервер слушает 19657. Проверьте во втором окне.

```sh
curl -q -fsS http://127.0.0.1:19657/board
```

Ждите `board 19657`. В первом окне остановите процесс через Ctrl+C. На следующем запуске исключите из окружения только BOARD_PORT.

```sh
env -u BOARD_PORT node --env-file=board.env -p 'process.env.BOARD_PORT'
env -u BOARD_PORT node --env-file=board.env board.mjs
```

Если выбрано `listening 19557`, повторите запрос во втором окне с новым номером.

```sh
curl -q -fsS http://127.0.0.1:19557/board
```

В ответе будет `board 19557`. Правка файла сама по себе не переключает уже работающий сервер.

## Проверка с другого устройства

[xTunnel](https://xtunnel.ru/?utm_source=github&utm_medium=referral&utm_campaign=external_01&utm_content=examples) даёт публичный HTTPS-адрес локальному серверу. Любой, у кого есть ссылка, сможет открыть стенд. Оставьте на порту только учебный пример. В отдельном окне с активированным клиентом выполните команду.

```sh
xtunnel http 19557 --inspect off
```

К адресу из клиента добавьте `/board`. В ответе сверьте `board 19557`. Номер локального порта к HTTPS-адресу добавлять не нужно.

Остановите туннель и запущенные для опыта серверы через Ctrl+C. Удалить можно только временную копию, путь которой вы записали в начале.
