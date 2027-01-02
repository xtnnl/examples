# Почему XML-импорт не находит ни одной отгрузки

Отделите отгрузку `Q7` от архива `X`, хотя у обоих элементов одно локальное имя `Item`.

[Проверка](check.sh) · [Данные в feeds.py](../feeds.py#L38) · [Все примеры обмена](../)

## Локальная проверка

Нужны Python 3.10 или новее, Bash и curl. В первом терминале из [корня репозитория](../../README.md#local) запустите общий сервер. Если он уже работает на порту 18764, вторую копию запускать не нужно.

```sh
cd feeds
python3 feeds.py
```

Во втором терминале из корня репозитория выполните

```sh
cd feeds
bash xml-namespace-shipping/check.sh
```

[Подготовка](../prepare.sh) создаёт пустую временную папку и выводит её путь. Проверка использует только данные учебного сервера.

## Что должно получиться

Поиск `findall("Item")` даёт `[]`. После выбора пространства `urn:demo:ship:2` видна одна строка `Q7 8`. Запись `X` остаётся в пространстве архива.

Замените `ship:2` на `ship:3` в скачанном `shipping.xml`. В папке с файлом повторите второй блок Python из `check.sh`. Проверка должна остановиться на `unexpected batch` ещё до записи данных.

## На другом устройстве

[xTunnel](https://xtunnel.ru/?utm_source=github&utm_medium=referral&utm_campaign=external_01&utm_content=examples) даёт учебному серверу публичный HTTPS-адрес. В третьем терминале с [установленным и активированным клиентом](https://xtunnel.ru/download?utm_source=github&utm_medium=referral&utm_campaign=external_01&utm_content=examples) выполните

```sh
xtunnel http 18764
```

Остановите только Python в первом терминале через Ctrl+C. Подставьте адрес из клиента вместо `https://demo.example` без завершающего слеша.

```sh
python3 feeds.py https://demo.example
```

Во втором терминале из `feeds/` запустите проверку с тем же адресом. Можете повторить эту команду на другом компьютере с копией репозитория.

```sh
bash xml-namespace-shipping/check.sh https://demo.example
```

По ссылке доступны все учебные ответы. Используйте только вымышленные данные. Отключите тестовые подписки и импорты, если они были подключены. Остановите туннель и сервер через Ctrl+C в их терминалах. Удалите только временную папку, путь к которой напечатал скрипт.

[Подробный разбор на сайте xTunnel](https://xtunnel.ru/blog/xml-namespace-shipping?utm_source=github&utm_medium=referral&utm_campaign=external_01&utm_content=examples)
