set -e
bash compile
for v in C A D; do
./ray $v 1512 5
done
