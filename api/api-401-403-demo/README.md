# Как отличить 401 от 403 при загрузке отчёта

Проверьте, как клиент ведёт себя при отсутствии роли и при нехватке разрешений. Здесь три состояния имитирует заголовок `X-Lab-Role`. Настоящие токены не нужны.

[Обработчик в xt-lab.py](../xt-lab.py#L62-L66) · [Все проверки API](../)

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
curl -sS -i "$BASE/report"
printf '\n'
curl -sS -i -H 'X-Lab-Role: viewer' "$BASE/report"
printf '\n'
curl -sS -i -H 'X-Lab-Role: editor' "$BASE/report"
printf '\n'
```

Без роли вы увидите `401` и `WWW-Authenticate`, с `viewer` — `403` и `reports.read`, с `editor` — `200` и `"rows": 3`.

## На другом устройстве

[xTunnel](https://xtunnel.ru/?utm_source=github&utm_medium=referral&utm_campaign=external_01&utm_content=examples) даёт публичный HTTPS-адрес локальному серверу. В отдельном терминале с активированным клиентом выполните `xtunnel http 18790`. Используйте выданный адрес без завершающего слеша вместо `http://127.0.0.1:18790`.

Повторите три запроса из тестового клиента по HTTPS. При `403` проверьте, что клиент объясняет нехватку прав и прекращает автоматическое обновление токена. Заголовок с ролью годится только для этой демонстрации.

Используйте только учебные данные. После опыта остановите туннель и сервер сочетанием Ctrl+C.

[Подробный разбор на сайте xTunnel](https://xtunnel.ru/blog/api-401-403-demo?utm_source=github&utm_medium=referral&utm_campaign=external_01&utm_content=examples)
