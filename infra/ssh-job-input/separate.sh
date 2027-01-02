while IFS= read -r label
do
  echo "step=$label"
  cat < /dev/null > /dev/null
done < steps.txt
