test -r public/index.html || exit 125
grep -Fq 'id="pick"' public/index.html
case $? in
  0) exit 0 ;;
  1) exit 1 ;;
  *) exit 125 ;;
esac
