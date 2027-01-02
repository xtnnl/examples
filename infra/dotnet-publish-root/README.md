# Почему после dotnet publish работает API, а CSS даёт 404

Сравните один файл DLL в двух рабочих папках. Путь к статике изменится без новой сборки.

[Counter/Program.cs](../counter-dotnet/Counter/Program.cs) · [Counter/wwwroot/menu.css](../counter-dotnet/Counter/wwwroot/menu.css) · [Counter/Counter.csproj](../counter-dotnet/Counter/Counter.csproj) · [Все стенды](../)

[Разбор на сайте xTunnel](https://xtunnel.ru/blog/dotnet-publish-root?utm_source=github&utm_medium=referral&utm_campaign=external_01&utm_content=examples)

## Локальная проверка

Linux или macOS, Bash, .NET SDK 10.0, curl 8. [Получите репозиторий](../../#local) и откройте его корень. Рабочая папка примера — `infra/counter-dotnet`. Для запуска скопируйте её содержимое в новый каталог на локальном диске.

```sh
trial=$(mktemp -d) && cp -R infra/counter-dotnet/. "$trial/" && cd "$trial" && pwd
```

Продолжайте, только если напечатан путь новой папки. В других терминалах откройте этот же путь.

Выведите содержимое CSS и запустите DLL из пустой папки runner.

```sh
dotnet publish Counter -c Release -o ./out
cat out/wwwroot/menu.css
mkdir runner
cd runner
dotnet ../out/Counter.dll --urls http://127.0.0.1:19559
```

Дождитесь запуска. Сверьте `Content root path` с папкой runner. Во втором терминале проверьте маршрут и статику.

```sh
curl -q -sS -i http://127.0.0.1:19559/counter
curl -q -sS -i http://127.0.0.1:19559/menu.css
```

В обычном окружении примера `/counter` даёт 200, а `/menu.css` — 404. При другом результате проверьте явные настройки корня. В первом терминале нажмите Ctrl+C и перейдите из runner в out.

```sh
cd ../out
dotnet Counter.dll --urls http://127.0.0.1:19559
```

Повторите оба запроса во втором терминале. Теперь нужны два ответа 200. В теле CSS ищите `color: purple`. Каталог wwwroot уже служит корнем статики.

## Проверка с другого устройства

[xTunnel](https://xtunnel.ru/?utm_source=github&utm_medium=referral&utm_campaign=external_01&utm_content=examples) даёт публичный HTTPS-адрес локальному серверу. Любой, у кого есть ссылка, сможет открыть стенд. Оставьте на порту только учебный пример. В отдельном окне с активированным клиентом выполните команду.

```sh
xtunnel http 19559 --inspect off
```

К адресу из клиента добавьте `/menu.css`. Проверьте фиолетовый цвет в правиле h1.

Остановите туннель и запущенные для опыта серверы через Ctrl+C. Папки out и runner созданы только для опыта. Удалить можно только временную копию, путь которой вы записали в начале.
