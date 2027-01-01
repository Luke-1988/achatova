for f in C1 C2 C3 D1 D2 D3 A1 A2 A3; do
until grep -q "Saved: '.*$f.png'" run.log; do sleep 3; done
ffmpeg -loglevel error -threads 1 -filter_threads 1 -y -i $f.png -vf "format=gbrp,bilateral=sigmaS=2:sigmaR=0.075:planes=7,format=rgb24" -frames:v 1 views/$f.png || exit 1
done
