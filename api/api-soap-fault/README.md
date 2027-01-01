# Как прочитать причину ошибки SOAP при HTTP 500

Сохраните заголовки и тело в `demo-head.txt` и `demo-fault.xml` в пустой папке. Важно получить XML даже при ошибке HTTP.

[Обработчик в xt-lab.py](../xt-lab.py#L134-L137) · [Все проверки API](../)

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
curl -sS -D demo-head.txt -o demo-fault.xml -H 'Content-Type: text/xml; charset=utf-8' --data-binary '<demo/>' "$BASE/soap"
head -n 1 demo-head.txt
cat demo-fault.xml
```

Первая строка содержит `500`. Внутри `s:Fault` вы увидите `faultcode` со значением `s:Client` и `faultstring` со значением `SKU required`.

## На другом устройстве

[xTunnel](https://xtunnel.ru/?utm_source=github&utm_medium=referral&utm_campaign=external_01&utm_content=examples) даёт публичный HTTPS-адрес локальному серверу. В отдельном терминале с активированным клиентом выполните `xtunnel http 18790`. Используйте выданный адрес без завершающего слеша вместо `http://127.0.0.1:18790`.

Отправьте запрос с тестового узла интеграции на внешний `/soap`. Проверьте, что клиент выводит причину и не повторяет тот же запрос бесконечно. Сервер возвращает фиксированный Fault даже для изменённого тела.

Используйте только учебные данные. После опыта остановите туннель и сервер сочетанием Ctrl+C.

[Подробный разбор на сайте xTunnel](https://xtunnel.ru/blog/api-soap-fault?utm_source=github&utm_medium=referral&utm_campaign=external_01&utm_content=examples)
