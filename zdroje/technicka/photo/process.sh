set -e
export MAGICK_THREAD_LIMIT=1
mkdir -p preview
for v in C A D; do
for i in 1 2 3; do
f=$v$i
until grep -q "$f done" render.log ; do sleep 4; done
sleep 1
convert "$f.ppm" -filter Mitchell -resize 1260x1500 -unsharp 0x0.65+0.38+0.015 -sampling-factor 4:4:4 -quality 97 "views/$f.jpg"
convert "views/$f.jpg" -resize 756x900 "preview/$f.png"
done
done
