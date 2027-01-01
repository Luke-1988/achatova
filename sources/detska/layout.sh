set -e
names=('2A    SMÅSTAD    /    Podľa priloženého návrhu' '2B    SMÅSTAD    /    Stoly celé pod posteľami' '2C    SMÅSTAD    /    Sedenie oproti sebe' '3    IKEA    /    Oba stoly na stene s dverami')
for i in 1 2 3 4; do
convert R${i}a.png R${i}b.png +append -background '#f8f6f1' -alpha remove -alpha off -gravity North -splice 0x160 -font DejaVu-Sans-Bold -pointsize 70 -fill '#233e4e' -annotate +0+42 "${names[$i-1]}" -quality 97 Izba-$i.jpg
done
montage Izba-?.jpg -tile 1x4 -geometry 1680x930+0+6 -background white -quality 95 Prehlad.jpg
convert Prehlad.jpg -resize 660 check2.jpg
zip -q Pohlady.zip R?a.png R?b.png Izba-?.jpg
