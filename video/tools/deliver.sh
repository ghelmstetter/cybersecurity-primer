# usage: deliver.sh lNN "File name.mp4"
cd /home/claude/video/$1 && f="out2/$2"; d=$(ffprobe -v error -show_entries format=duration -of csv=p=0 "$f"); echo "duration $d"
for i in 1 2 3 4 5 6 7 8 9; do ffmpeg -v error -y -ss $(python3 -c "print($d*($i-0.4)/9)") -i "$f" -frames:v 1 -vf scale=640:360 /tmp/dq$i.png; done
ffmpeg -v error -y -i /tmp/dq%d.png -vf tile=3x3 /tmp/qa_$1.png
cp "$f" "/mnt/user-data/outputs/$2"
