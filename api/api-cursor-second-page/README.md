# Почему при переходе на вторую страницу API теряется курсор

Начальная выборка работает, а кнопка «Ещё» вызывает ошибку. Повторите переход, сохранив значение `next` как есть.

[Обработчик в xt-lab.py](../xt-lab.py#L84-L87) · [Все проверки API](../)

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
curl -sS "$BASE/products"
printf '\n'
curl -sS -i "$BASE/products?after=b+2/="
printf '\n'
curl -sS -i -G --data-urlencode 'after=b+2/=' "$BASE/products"
printf '\n'
```

Первая страница содержит 41 и 42, её курсор — `b+2/=`. При прямой подстановке будет `400` и `cursor`. С `--data-urlencode` ответ содержит 43 и `"next": null`.

## На другом устройстве

[xTunnel](https://xtunnel.ru/?utm_source=github&utm_medium=referral&utm_campaign=external_01&utm_content=examples) даёт публичный HTTPS-адрес локальному серверу. В отдельном терминале с активированным клиентом выполните `xtunnel http 18790`. Используйте выданный адрес без завершающего слеша вместо `http://127.0.0.1:18790`.

Откройте список из тестовой сборки по внешней ссылке. После второго запроса должны быть видны ровно три разных номера. При `next: null` клиенту пора прекратить загрузку.

Используйте только учебные данные. После опыта остановите туннель и сервер сочетанием Ctrl+C.

[Подробный разбор на сайте xTunnel](https://xtunnel.ru/blog/api-cursor-second-page?utm_source=github&utm_medium=referral&utm_campaign=external_01&utm_content=examples)
