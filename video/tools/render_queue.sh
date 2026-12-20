cd /home/claude/video
while pgrep -f "render2.py video" >/dev/null; do sleep 15; done
while read -r d name; do
  [ -z "$d" ] && continue
  if [ -f "$d/out2/$name" ] && grep -q '^done' "$d/render.log" 2>/dev/null; then continue; fi
  (cd "$d" && python3 render2.py video "$name" >> render.log 2>&1 < /dev/null)
done < queue.txt
