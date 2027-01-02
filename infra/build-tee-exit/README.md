# Почему tee скрыл ошибку сборки

Сравните коды одного и того же сбоя в Bash. Разрешайте показ только после сборки в чистом каталоге.

[build.sh](build.sh) · [preview.sh](preview.sh) · [Все стенды](../)

[Разбор на сайте xTunnel](https://xtunnel.ru/blog/build-tee-exit?utm_source=github&utm_medium=referral&utm_campaign=external_01&utm_content=examples)

## Локальная проверка

Linux или macOS, Bash, Python 3.11+, curl 8. [Получите репозиторий](../../#local) и откройте его корень. Рабочая папка примера — `infra/build-tee-exit`. Для запуска скопируйте её содержимое в новый каталог на локальном диске.

```sh
trial=$(mktemp -d) && cp -R infra/build-tee-exit/. "$trial/" && cd "$trial" && pwd
```

Продолжайте, только если напечатан путь новой папки. В других терминалах откройте этот же путь.

Создайте старую страницу. Файл `template.html` пока отсутствует.

```sh
mkdir old
echo 'yesterday' > old/index.html
bash -c 'set +o pipefail
bash build.sh old 2>&1 | tee build.log
echo "pipeline=$?"'
cat old/index.html
```

Появятся `missing template`, `pipeline=0` и `yesterday`. Запись журнала удалась. Теперь включите проверку результата конвейера через готовый скрипт.

```sh
bash preview.sh || echo "stopped=$?"
```

При `stopped=7` сервер не запустился. Убедитесь, что напечатанный каталог пуст. Создайте шаблон и повторите запуск.

```sh
echo '<h1>today</h1>' > template.html
bash preview.sh
```

Во втором терминале проверьте страницу.

```sh
curl -q -fsS http://127.0.0.1:19555/
```

Ожидается `today`. Если снова видите `yesterday`, сверьте выведенный каталог с аргументом `--directory`.

## Проверка с другого устройства

[xTunnel](https://xtunnel.ru/?utm_source=github&utm_medium=referral&utm_campaign=external_01&utm_content=examples) даёт публичный HTTPS-адрес локальному серверу. Любой, у кого есть ссылка, сможет открыть стенд. Оставьте на порту только учебный пример. В отдельном окне с активированным клиентом выполните команду.

```sh
xtunnel http 19555 --inspect off
```

К адресу из клиента добавьте `/`. Проверьте, что заголовок содержит today.

Остановите туннель и запущенные для опыта серверы через Ctrl+C. Временная копия содержит run.*, old и перезаписываемый build.log. Удалить можно только временную копию, путь которой вы записали в начале.
