# Как найти коммит, удаливший кнопку Pick

У пяти версий страницы общий тест. Найдите первую версию без кнопки, затем верните кнопку в последний вариант макета.

[history.sh](history.sh) · [check.sh](check.sh) · [Все стенды](../)

[Разбор на сайте xTunnel](https://xtunnel.ru/blog/git-bisect-ui?utm_source=github&utm_medium=referral&utm_campaign=external_01&utm_content=examples)

## Локальная проверка

Linux или macOS, Bash, Git 2.33+, Python 3.11+, curl 8. [Получите репозиторий](../../#local) и откройте его корень. Рабочая папка примера — `infra/git-bisect-ui`. Для запуска скопируйте её содержимое в новый каталог на локальном диске.

```sh
trial=$(mktemp -d) && cp -R infra/git-bisect-ui/. "$trial/" && cd "$trial" && pwd
```

Продолжайте, только если напечатан путь новой папки. В других терминалах откройте этот же путь.

Создайте учебную историю в новой папке `booking`. Скрипт задаёт автора только для этих коммитов.

```sh
bash history.sh
cd booking
git show HEAD~4:public/index.html
bash ../check.sh || echo "code=$?"
```

В первом коммите есть `id="pick"`. На вершине ветки проверка завершается с `code=1`. Если тест не может прочитать файл, код 125 сообщает Git, что версию надо пропустить.

```sh
git bisect start HEAD HEAD~4
git bisect run bash ../check.sh
git bisect reset
git log -1 --format=%s
```

Найдите `Layout` под сообщением `first bad commit`. После выхода из поиска последняя команда выводит `Color`. Верните кнопку в эту версию и запустите сервер.

```sh
echo '<button id="pick">Pick</button>' >> public/index.html
bash ../check.sh && python3 -m http.server 19554 --bind 127.0.0.1 --directory public
```

Во втором окне проверьте ответ.

```sh
curl -q -fsS http://127.0.0.1:19554/
```

В одном ответе должны быть `Color` и `Pick`. Здесь тестируется наличие кнопки в HTML, обработчика нажатия нет.

## Проверка с другого устройства

[xTunnel](https://xtunnel.ru/?utm_source=github&utm_medium=referral&utm_campaign=external_01&utm_content=examples) даёт публичный HTTPS-адрес локальному серверу. Любой, у кого есть ссылка, сможет открыть стенд. Оставьте на порту только учебный пример. В отдельном окне с активированным клиентом выполните команду.

```sh
xtunnel http 19554 --inspect off
```

К адресу из клиента добавьте `/`. Откройте страницу и найдите кнопку под заголовком Color.

Остановите туннель и запущенные для опыта серверы через Ctrl+C. Правка останется только в учебном репозитории booking. Удалить можно только временную копию, путь которой вы записали в начале.
