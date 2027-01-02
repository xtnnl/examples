if test ! -f template.html
then
  echo "missing template" >&2
  exit 7
fi
cp template.html "$1/index.html"
