set -eu
cd "$(dirname "$0")"
mkdir -p svg preview renders
python draw.py
python kitchen.py
for a in svg/*.svg;do
 n=$(basename "$a" .svg)-podorys
 inkscape "$a" -w 3200 -o "$PWD/$n.png" 2>/dev/null
 convert "$n.png" -resize 440 -quality 90 "preview/$n.jpg"
 convert "$n.png" -dither None -colors 240 "PNG8:renders/$n.png"
done
