# TCP и доступность сайта

Пять локальных опытов с сокетами и один скрипт для проверки HTTP. В каждой папке лежат один файл и инструкция с результатом проверки.

- [Где заканчивается запись в потоке TCP](tcp-length-prefix/) · [`frames64.py`](tcp-length-prefix/frames64.py)
- [Какой символ ждёт TCP-сканер в конце строки](scanner-tcp-terminator/) · [`endings65.py`](scanner-tcp-terminator/endings65.py)
- [Почему чтение из TCP занимает дольше заданной секунды](tcp-reading-deadline/) · [`deadline66.py`](tcp-reading-deadline/deadline66.py)
- [Два TCP-соединения открылись сразу. Почему второй ответ задержался](tcp-serial-queue/) · [`queue67.py`](tcp-serial-queue/queue67.py)
- [Как проверить порядок байтов в показаниях TCP-счётчика](tcp-meter-byte-order/) · [`meter68.py`](tcp-meter-byte-order/meter68.py)
- [Как сравнить доступность локального сайта из двух сетей](tunnel-availability-samples/) · [`sample74.sh`](tunnel-availability-samples/sample74.sh)
