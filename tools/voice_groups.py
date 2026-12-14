"""Voice video/groups.json: one Gemini TTS request per group of scenes (scenes joined by blank lines),
then faster-whisper word timestamps so scenes can be cut apart later. Writes video/groups/<id>.wav and <id>.words.json.
Groups that already have a wav are skipped. Not part of the course build."""
import json, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import build

ROOT = build.ROOT
groups = json.load(open(os.path.join(ROOT, "video", "groups.json")))["groups"]
out = os.path.join(ROOT, "video", "groups")
os.makedirs(out, exist_ok=True)
made = 0
for g in groups:
    wav = os.path.join(out, g["id"] + ".wav")
    if not os.path.exists(wav):
        build.log("voicing", g["id"], g["scenes"])
        open(wav, "wb").write(build.tts("\n\n".join(g["texts"])))
        made += 1
    wj = os.path.join(out, g["id"] + ".words.json")
    if not os.path.exists(wj):
        from faster_whisper import WhisperModel
        m = WhisperModel("base.en", device="cpu", compute_type="int8")
        import subprocess, numpy as np
        raw = subprocess.run(["ffmpeg", "-loglevel", "error", "-i", wav, "-f", "f32le", "-ac", "1", "-ar", "16000", "-"],
                             capture_output=True, check=True).stdout
        segs, _ = m.transcribe(np.frombuffer(raw, np.float32), word_timestamps=True, language="en")
        words = [{"w": w.word.strip(), "s": round(w.start, 3), "e": round(w.end, 3)} for s in segs for w in s.words]
        json.dump(words, open(wj, "w"))
build.log("requests made this run:", made)
