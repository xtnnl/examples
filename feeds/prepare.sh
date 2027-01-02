# Общая подготовка для check.sh. Команды после неё работают в новой временной папке.
set -euo pipefail

BASE=${1:-http://127.0.0.1:18764}
BASE=${BASE%/}
if [[ "$BASE" != http://127.0.0.1:18764 && ! "$BASE" =~ ^https://[a-zA-Z0-9.-]+$ ]]; then
    echo 'Укажите HTTPS-адрес учебного сервера без пути или запустите без аргументов.' >&2
    exit 1
fi
ready=$(curl -q -fsS --max-time 12 "$BASE/ready")
if [[ "$ready" != "exchange-25 $BASE" ]]; then
    echo 'Сверьте /ready. Запустите feeds.py с тем же адресом, что и check.sh.' >&2
    exit 1
fi
work=$(mktemp -d "${TMPDIR:-/tmp}/xtunnel-feeds.XXXXXXXX")
cd "$work"
printf 'Файлы опыта: %s\n' "$PWD"
