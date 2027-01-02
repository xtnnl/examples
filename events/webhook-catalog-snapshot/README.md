# Товар исчез из выгрузки. Когда можно снять его с витрины

В наличии A, B и C. В новой выгрузке только A и B. Отсутствие C требует проверки лишь после получения полного набора этого склада без дублей.

[Образцы событий и ответы](../cases/catalog.py) · [Обработчик review](../cases/catalog.py#L11) · [Разбор на сайте xTunnel](https://xtunnel.ru/blog/webhook-catalog-snapshot?utm_source=github&utm_medium=referral&utm_campaign=external_01&utm_content=examples)

## Локальная проверка

Нужен Python 3.10 или новее. Используется стандартная библиотека. В Windows вместо `python3` можно вызвать `py -3`.

Если ещё нет локальной копии, склонируйте репозиторий.

```sh
git clone --depth 1 https://github.com/xtnnl/examples.git
```

В двух терминалах откройте каталог `examples/events`, где лежит [lab.py](../lab.py). В первом запустите приёмник.

```sh
python3 lab.py catalog
```

Дождитесь строки `POST http://127.0.0.1:18731/catalog`. Во втором окне запустите [отправитель](../send.py). Он имитирует источник событий и сверяет ответы по порядку.

```sh
python3 send.py catalog
```

```text
1 HTTP 200 update-only
2 HTTP 200 duplicate
3 HTTP 200 incomplete
4 HTTP 200 review:C
5 HTTP 200 empty-hold
```

Во второй выгрузке три строки, но B повторился. В третьей всего две при заявленных трёх. Только четвёртая позволяет выделить C для ручной проверки. Пустая выгрузка требует отдельной сверки.

## Верните товар в полный список

Сделайте отдельную копию папки `events`. В ней откройте [cases/catalog.py](../cases/catalog.py). В четвёртом событии добавьте `"C"` в `items` и увеличьте `total` с 2 до 3.

Из корня этой копии запустите [проверку без сети](../local.py).

```sh
python3 local.py catalog
```

Четвёртый ответ станет `review:none`. В списке кандидатов на снятие больше нет товаров.

## Проверка с другого компьютера

[xTunnel](https://xtunnel.ru/?utm_source=github&utm_medium=referral&utm_campaign=external_01&utm_content=examples) даёт временному стенду публичный HTTPS-адрес. Оставьте приёмник запущенным в исходной папке. На той же машине после [установки и активации клиента](https://xtunnel.ru/download?utm_source=github&utm_medium=referral&utm_campaign=external_01&utm_content=examples) выполните в отдельном терминале команду

```sh
xtunnel http 18731 --inspect off
```

На втором компьютере откройте ту же исходную версию `examples/events`. Замените `example.com` доменом из терминала, сохранив путь `/catalog`. Сравните результат с локальной серией.

```sh
python3 send.py catalog https://example.com/catalog
```

Стенд принимает только учебную последовательность. Не подключайте рабочие сервисы. По окончании нажмите Ctrl+C в окнах туннеля и приёмника. Состояние хранится в памяти и сбрасывается при остановке. Изменённую копию для проверки без сети можно удалить.

[Другие сценарии обработки событий](../)
