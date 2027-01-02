# Как сбросить учебную базу SQLite перед второй группой

Обновление страницы оставляет результат на месте, а переход к другой группе создаёт три открытых задания заново.

[classroom.py](../preview-lab/classroom.py) · [small.py](../preview-lab/small.py) · [Все стенды](../)

[Разбор на сайте xTunnel](https://xtunnel.ru/blog/sqlite-demo-reset?utm_source=github&utm_medium=referral&utm_campaign=external_01&utm_content=examples)

## Локальная проверка

Linux или macOS, Bash, Python 3.11+ с sqlite3, curl 8. [Получите репозиторий](../../#local) и откройте его корень. Рабочая папка примера — `infra/preview-lab`. Для запуска скопируйте её содержимое в новый каталог на локальном диске.

```sh
trial=$(mktemp -d) && cp -R infra/preview-lab/. "$trial/" && cd "$trial" && pwd
```

Продолжайте, только если напечатан путь новой папки. В других терминалах откройте этот же путь.

Запустите занятие без practice.flag.

```sh
echo first > class.txt
python3 classroom.py
```

Во втором терминале проверьте начальное состояние.

```sh
curl -q -fsS http://127.0.0.1:19570/tray
```

После `first open=1,2,3` отметьте второе задание выполненным и удалите флаг.

```sh
touch practice.flag
curl -q -fsS http://127.0.0.1:19570/tray
rm practice.flag
curl -q -fsS http://127.0.0.1:19570/tray
```

Оба ответа покажут `first open=1,3`. Теперь смените группу. При этом состояние предыдущей будет потеряно.

```sh
echo second > class.txt
curl -q -fsS http://127.0.0.1:19570/tray
```

Ожидается `second open=1,2,3`. При `503 unknown class` сверьте написание имени в class.txt. Пример рассчитан на последовательные занятия и одно подключение к базе в памяти.

## Проверка с другого устройства

[xTunnel](https://xtunnel.ru/?utm_source=github&utm_medium=referral&utm_campaign=external_01&utm_content=examples) даёт публичный HTTPS-адрес локальному серверу. Любой, у кого есть ссылка, сможет открыть стенд. Оставьте на порту только учебный пример. В отдельном окне с активированным клиентом выполните команду.

```sh
xtunnel http 19570 --inspect off
```

К адресу из клиента добавьте `/tray`. Обновите старую вкладку и сверьте название группы second вместе со списком.

Остановите туннель и запущенные для опыта серверы через Ctrl+C. База исчезнет после остановки процесса. Удалить можно только временную копию, путь которой вы записали в начале.
