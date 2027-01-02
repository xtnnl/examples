# Как показать кассу из npm workspaces и не перепутать её с кухней

Скрипт один, а настройки двух экранов лежат в разных пакетах. Отличить их можно по подписи перед номером заказа.

[preview.mjs](preview.mjs) · [package.json](package.json) · [apps/cashier/package.json](apps/cashier/package.json) · [apps/kitchen/package.json](apps/kitchen/package.json) · [Все стенды](../)

[Разбор на сайте xTunnel](https://xtunnel.ru/blog/npm-workspace-preview?utm_source=github&utm_medium=referral&utm_campaign=external_01&utm_content=examples)

## Локальная проверка

Linux или macOS, Bash, Node.js 24+, npm 11, curl 8. [Получите репозиторий](../../#local) и откройте его корень. Рабочая папка примера — `infra/npm-workspace-preview`. Для запуска скопируйте её содержимое в новый каталог на локальном диске.

```sh
trial=$(mktemp -d) && cp -R infra/npm-workspace-preview/. "$trial/" && cd "$trial" && pwd
```

Продолжайте, только если напечатан путь новой папки. В других терминалах откройте этот же путь.

В первом терминале проверьте пакеты. Установка зависимостей не требуется.

```sh
npm pkg get workspaces
npm pkg get name scripts.preview demoPort --workspaces
```

В `apps/*` у кухни задан порт 19656, у кассы — 19556. Запустите кухню.

```sh
npm run preview --workspace=kitchen
```

Во втором терминале запустите кассу.

```sh
npm run preview --workspace=cashier
```

В третьем сравните экраны.

```sh
curl -q -fsS http://127.0.0.1:19656/screen
curl -q -fsS http://127.0.0.1:19556/screen
```

Нужны строки `kitchen #18` и `cashier #18`. Прямой вызов `node preview.mjs` в корне завершится с `Select workspace`. Остановите только кухню через Ctrl+C и ещё раз проверьте кассу.

## Проверка с другого устройства

[xTunnel](https://xtunnel.ru/?utm_source=github&utm_medium=referral&utm_campaign=external_01&utm_content=examples) даёт публичный HTTPS-адрес локальному серверу. Любой, у кого есть ссылка, сможет открыть стенд. Оставьте на порту только учебный пример. В отдельном окне с активированным клиентом выполните команду.

```sh
xtunnel http 19556 --inspect off
```

К адресу из клиента добавьте `/screen`. Нужна строка `cashier #18`, одного номера заказа недостаточно.

Остановите туннель и запущенные для опыта серверы через Ctrl+C. Удалить можно только временную копию, путь которой вы записали в начале.
