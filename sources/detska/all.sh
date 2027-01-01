names=('Dnes   /   postele do L' '3   IKEA   /   stoly pri okne' '1   STORÅ   /   zníženie o 30 cm' '2A   /   stoly do izby' '2A   /   sedenie otočené o 180°' '2A   /   stoly pozdĺž stien' '2B   /   stoly do izby' '2B   /   sedenie otočené o 180°' '2B   /   stoly pozdĺž stien')
i=0
for f in new4 alt3 new0 new1 new5 alt5 new2 new6 alt6; do
convert $f.png -background '#f7f5ef' -alpha remove -alpha off -gravity North -splice 0x54 -font DejaVu-Sans-Bold -pointsize 40 -fill '#223e50' -annotate +0+26 "${names[$i]}" final$i.png
((i+=1))
done
montage final?.png -tile 3x3 -geometry +5+5 -background white Izba-9-pohladov.png
convert Izba-9-pohladov.png -resize 940 preview.jpg
zip -q Izba-rendery.zip final?.png
