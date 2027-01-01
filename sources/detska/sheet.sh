names=('1    STORÅ   /   znížené rámy' '2A    SMÅSTAD   /   skriňa medzi posteľami' '2B    SMÅSTAD   /   sedačka medzi posteľami' '3    PLATSA   /   rozťahovacie postele')
for i in 0 1 2 3; do
convert v$i.png -background '#f7f5ef' -alpha remove -alpha off -gravity North -splice 0x70 -font DejaVu-Sans-Bold -pointsize 36 -fill '#223e50' -annotate +0+30 "${names[$i]}" p$i.png
done
montage p{0,1,2,3}.png -tile 2x2 -geometry +4+4 -background white Izba-3D.png
convert Izba-3D.png -resize 800 preview.jpg
