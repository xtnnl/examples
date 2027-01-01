# Как передать C++ и два значения одного фильтра

Поиск курса C++ ничего не находит. Посмотрите, какую строку и сколько меток получил обработчик после разбора параметров.

[Обработчик в xt-lab.py](../xt-lab.py#L102-L103) · [Все проверки API](../)

## Локальный запуск

Нужны Python 3.9 или новее, curl и Bash или zsh. Если репозиторий уже есть, перейдите в его папку `api` и выполните только последнюю команду. Если сервер уже запущен, переходите к запросам.

```sh
git clone --depth 1 https://github.com/xtnnl/examples.git
cd examples/api
python3 xt-lab.py
```

## Проверка

Откройте второй терминал в пустой папке.

```sh
BASE=http://127.0.0.1:18790
curl -sS "$BASE/search?q=C++&tag=online&tag=evening"
printf '\n'
curl -sS -G --data-urlencode 'q=C++' --data-urlencode 'tag=online' --data-urlencode 'tag=evening' "$BASE/search"
printf '\n'
```

Первая строка поиска превращается в `"C  "` с двумя пробелами. Во втором ответе `q` содержит `"C++"`, а массив `tag` содержит `"online"` и `"evening"`.

## На другом устройстве

[xTunnel](https://xtunnel.ru/?utm_source=github&utm_medium=referral&utm_campaign=external_01&utm_content=examples) даёт публичный HTTPS-адрес локальному серверу. В отдельном терминале с активированным клиентом выполните `xtunnel http 18790`. Используйте выданный адрес без завершающего слеша вместо `http://127.0.0.1:18790`.

Повторите поиск из приложения на другом устройстве. В ответе проверьте оба плюса и обе метки. Кодируйте значение параметра один раз и добавляйте каждый `tag` отдельно.

Используйте только учебные данные. После опыта остановите туннель и сервер сочетанием Ctrl+C.

[Подробный разбор на сайте xTunnel](https://xtunnel.ru/blog/api-filter-plus?utm_source=github&utm_medium=referral&utm_campaign=external_01&utm_content=examples)
