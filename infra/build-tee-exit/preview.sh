set -o pipefail
target=$(mktemp -d ./run.XXXXXX) || exit 1
echo "$target"
bash build.sh "$target" 2>&1 | tee build.log || exit $?
test -s "$target/index.html" || exit 2
exec python3 -m http.server 19555 --bind 127.0.0.1 --directory "$target"
