set -e
export MAGICK_THREAD_LIMIT=1
for i in 1 2 3; do
case $i in
1) title='01     OD DVERÍ';;
2) title='02     ZO STREDU MIESTNOSTI';;
3) title='03     ZO STREDU K BOJLERU';;
esac
convert -size 2328x1050 xc:'#f6f5f0' -font DejaVu-Sans -fill '#20483e' -pointsize 31 -annotate +18+45 "$title" -pointsize 33 -annotate +18+107 'A    Veža vľavo' -annotate +786+107 'C    Veža v strede' -annotate +1554+107 'D    Vedľa seba' preview/A$i.png -geometry +18+130 -composite preview/C$i.png -geometry +786+130 -composite preview/D$i.png -geometry +1554+130 -composite row$i.png
done
convert row1.png row2.png row3.png -append -quality 95 Technicka-rendery.jpg
convert Technicka-rendery.jpg -resize 800x mini.jpg
