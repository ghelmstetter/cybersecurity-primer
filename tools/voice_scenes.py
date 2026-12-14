"""Voice video/scenes.json one scene per Gemini TTS request (same key, model and voice as the course).
Writes video/audio/<id>.wav. Scenes that already have a wav are skipped. Not part of the course build."""
import json, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import build

ROOT = build.ROOT
scenes = json.load(open(os.path.join(ROOT, "video", "scenes.json")))["scenes"]
out = os.path.join(ROOT, "video", "audio")
os.makedirs(out, exist_ok=True)
for s in scenes:
    path = os.path.join(out, s["id"] + ".wav")
    if os.path.exists(path):
        continue
    build.log("voicing", s["id"])
    open(path, "wb").write(build.tts(s["tts"]))
build.log("done:", len(scenes), "scenes")
