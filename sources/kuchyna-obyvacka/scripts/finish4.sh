for name in View-Sink View-Hob View-Entry View-Peninsula; do
until [ -s "$name.png" ]; do sleep 3; done
sleep 1
ffmpeg -filter_threads 4 -loglevel error -y -i "$name.png" -vf 'format=gbrp,nlmeans=s=17:p=5:r=13,format=rgb24' -threads 3 "$name-nl.png"
magick "$name-nl.png" "$name.png" -compose blend -define compose:args=13,87 -composite -level 3%,93%,1.04 -unsharp 0x0.72+0.32+0.03 "$name-render.png"
magick "$name-render.png" -resize 800 "$name-v.jpg"
done
