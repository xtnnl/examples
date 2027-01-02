# Как определить активный профиль ASP.NET Core по ответу сервера

Запустите один сервис с профилем Bench, без профиля и с Review. Два запуска займут один порт по очереди, но дадут разные ответы.

[Counter/Properties/launchSettings.json](../counter-dotnet/Counter/Properties/launchSettings.json) · [Counter/Program.cs](../counter-dotnet/Counter/Program.cs) · [Counter/Counter.csproj](../counter-dotnet/Counter/Counter.csproj) · [Все стенды](../)

[Разбор на сайте xTunnel](https://xtunnel.ru/blog/dotnet-launch-profile?utm_source=github&utm_medium=referral&utm_campaign=external_01&utm_content=examples)

## Локальная проверка

Linux или macOS, Bash, .NET SDK 10.0, curl 8. [Получите репозиторий](../../#local) и откройте его корень. Рабочая папка примера — `infra/counter-dotnet`. Для запуска скопируйте её содержимое в новый каталог на локальном диске.

```sh
trial=$(mktemp -d) && cp -R infra/counter-dotnet/. "$trial/" && cd "$trial" && pwd
```

Продолжайте, только если напечатан путь новой папки. В других терминалах откройте этот же путь.

В первом окне запустите Bench.

```sh
cat Counter/Properties/launchSettings.json
dotnet run --project Counter --launch-profile Bench
```

Дождитесь `Now listening on`. Во втором окне выполните запрос.

```sh
curl -q -fsS http://127.0.0.1:19658/counter
```

Ждите `counter Bench`. Завершайте каждый запуск в первом окне через Ctrl+C перед следующим. Теперь задайте адрес явно.

```sh
env -u DEMO_LABEL dotnet run --project Counter --no-launch-profile -- --urls http://127.0.0.1:19658
```

Повторите запрос на 19658. При отключённом профиле и без DEMO_LABEL будет `counter direct`. Остановите его, затем укажите другой профиль.

```sh
dotnet run --project Counter --launch-profile Review
```

Во втором окне смените порт.

```sh
curl -q -fsS http://127.0.0.1:19558/counter
```

Ожидается `counter Review`. При ответе `direct` проверьте предупреждение о выборе профиля.

## Проверка с другого устройства

[xTunnel](https://xtunnel.ru/?utm_source=github&utm_medium=referral&utm_campaign=external_01&utm_content=examples) даёт публичный HTTPS-адрес локальному серверу. Любой, у кого есть ссылка, сможет открыть стенд. Оставьте на порту только учебный пример. В отдельном окне с активированным клиентом выполните команду.

```sh
xtunnel http 19558 --inspect off
```

К адресу из клиента добавьте `/counter`. Нужна метка `counter Review`. В корне у примера нет обработчика.

Остановите туннель и запущенные для опыта серверы через Ctrl+C. Удалить можно только временную копию, путь которой вы записали в начале.
