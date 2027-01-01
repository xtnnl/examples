# Как узнать, какой метод принимает API доставки

Чтение доставки работает, а сохранение формы завершается ошибкой. Оставьте адрес неизменным и проверьте каждый метод отдельно.

[Обработчик в xt-lab.py](../xt-lab.py#L67-L70) · [Все проверки API](../)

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
curl -sS -i "$BASE/delivery/8"
printf '\n'
curl -sS -i -X POST "$BASE/delivery/8"
printf '\n'
curl -sS -i -X PUT "$BASE/delivery/8"
printf '\n'
```

`GET` даёт `200` и `draft`. На `POST` сервер отвечает `405` с заголовком `Allow: GET, PUT`. На `PUT` вернётся `200` и `preview`.

## На другом устройстве

[xTunnel](https://xtunnel.ru/?utm_source=github&utm_medium=referral&utm_campaign=external_01&utm_content=examples) даёт публичный HTTPS-адрес локальному серверу. В отдельном терминале с активированным клиентом выполните `xtunnel http 18790`. Используйте выданный адрес без завершающего слеша вместо `http://127.0.0.1:18790`.

Отправьте форму из тестовой сборки через HTTPS и сравните метод с `Allow`. Здесь `PUT` показывает пробный результат. Повторный `GET` снова вернёт `draft`, поскольку стенд не хранит изменения.

Используйте только учебные данные. После опыта остановите туннель и сервер сочетанием Ctrl+C.

[Подробный разбор на сайте xTunnel](https://xtunnel.ru/blog/api-method-405?utm_source=github&utm_medium=referral&utm_campaign=external_01&utm_content=examples)
