# Как увидеть момент блокировки записи SQLite

Один процесс пока видит неподтверждённую девятку. Второй показывает последнюю сохранённую восьмёрку и пытается добавить единицу.

[lock_seat.py](../preview-lab/lock_seat.py) · [small.py](../preview-lab/small.py) · [Все стенды](../)

[Разбор на сайте xTunnel](https://xtunnel.ru/blog/sqlite-busy-preview?utm_source=github&utm_medium=referral&utm_campaign=external_01&utm_content=examples)

## Локальная проверка

Linux или macOS, Bash, Python 3.11+ с sqlite3, curl 8. [Получите репозиторий](../../#local) и откройте его корень. Рабочая папка примера — `infra/preview-lab`. Для запуска скопируйте её содержимое в новый каталог на локальном диске.

```sh
trial=$(mktemp -d) && cp -R infra/preview-lab/. "$trial/" && cd "$trial" && pwd
```

Продолжайте, только если напечатан путь новой папки. В других терминалах откройте этот же путь.

Первый терминал удерживает транзакцию на новой учебной базе.

```sh
python3 lock_seat.py hold
```

После `pending 9` выполните проверки во втором окне.

```sh
curl -q -fsS http://127.0.0.1:19569/inside
python3 lock_seat.py read
python3 lock_seat.py add || echo "exit=$?"
```

Ожидаются `inside=9`, `committed 8`, `SQLITE_BUSY` и `exit=2`. Блокировка помешала начать вторую запись. Остановите hold через Ctrl+C и дождитесь отката. Проверьте, что осталось 8.

```sh
python3 lock_seat.py read
```

Только если видите `committed 8`, выполните прибавление один раз и запустите чтение.

```sh
python3 lock_seat.py add
python3 lock_seat.py show
```

В соседнем окне проверьте подтверждённое значение.

```sh
curl -q -fsS http://127.0.0.1:19569/value
```

Ожидается `committed=9`. Не повторяйте прибавление, если оно уже прошло.

## Проверка с другого устройства

[xTunnel](https://xtunnel.ru/?utm_source=github&utm_medium=referral&utm_campaign=external_01&utm_content=examples) даёт публичный HTTPS-адрес локальному серверу. Любой, у кого есть ссылка, сможет открыть стенд. Оставьте на порту только учебный пример. В отдельном окне с активированным клиентом выполните команду.

```sh
xtunnel http 19569 --inspect off
```

К адресу из клиента добавьте `/value`. Для показа используйте только режим show и сверьте `committed=9`.

Остановите туннель и запущенные для опыта серверы через Ctrl+C. При повторе нужна новая папка без test-lock.db. Удалить можно только временную копию, путь которой вы записали в начале.
