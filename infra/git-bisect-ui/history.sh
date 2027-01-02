set -e
mkdir booking
git init booking
cd booking
mkdir public
for rev in Start Text Layout Footer Color
do
  echo "<h1>$rev</h1>" > public/index.html
  case "$rev" in
    Start|Text) echo '<button id="pick">Pick</button>' >> public/index.html ;;
  esac
  git add public/index.html
  git -c user.name=Demo -c user.email=demo@example.org commit -m "$rev"
done
