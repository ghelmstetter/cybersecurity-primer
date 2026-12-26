"""Voice short replacement passages (video/patch.json: [{"id","text"}]) with the course's exact TTS settings,
for splicing a fix into a published lecture. Writes video/patch/<id>.wav; skips ids that already have one."""
import json, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import build
ROOT = build.ROOT
out = os.path.join(ROOT, "video", "patch"); os.makedirs(out, exist_ok=True)
for p in json.load(open(os.path.join(ROOT, "video", "patch.json"))):
    path = os.path.join(out, p["id"] + ".wav")
    if os.path.exists(path):
        continue
    build.log("voicing", p["id"])
    open(path, "wb").write(build.tts(build.apply_pronunciation(p["text"])))
