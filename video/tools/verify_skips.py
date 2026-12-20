"""For each possible skip, re-transcribe the surrounding audio with a larger Whisper model
and check whether the 'missing' words are actually there.
usage: python3 verify_skips.py lecture.txt lecture.words.json lecture.mp3"""
import json, re, sys, difflib, subprocess
import numpy as np
from faster_whisper import WhisperModel
script, words, mp3 = sys.argv[1:4]
NUM = {"0":"zero","1":"one","2":"two","3":"three","4":"four","5":"five","6":"six","7":"seven","8":"eight","9":"nine"}
def toks(s):
    out = []
    for t in re.findall(r"[a-z0-9']+", s.lower().replace("’", "'")):
        t = t.strip("'")
        if t.isdigit() and len(t) == 1: t = NUM[t]
        if t: out.append(t)
    return out
txt = " ".join(l for l in open(script).read().split("\n") if l.strip() and l.strip() != "* * *")
want = toks(txt); w = json.load(open(words))
heard, idx = [], []
for k, x in enumerate(w):
    for t in toks(x["w"]):
        heard.append(t); idx.append(k)
pcm = np.frombuffer(subprocess.run(["ffmpeg", "-v", "error", "-i", mp3, "-ac", "1", "-ar", "16000", "-f", "s16le", "-"],
                                   capture_output=True).stdout, np.int16).astype(np.float32) / 32768
m = WhisperModel("small.en", compute_type="int8")
bad = 0
for op, i1, i2, j1, j2 in difflib.SequenceMatcher(None, want, heard, autojunk=False).get_opcodes():
    if op in ("delete", "replace") and i2 - i1 >= 8 and (j2 - j1) <= (i2 - i1) / 4:
        t0 = w[idx[max(j1 - 3, 0)]]["s"]; t1 = w[idx[min(j2 + 3, len(idx) - 1)]]["e"]
        seg = pcm[int(max(t0 - 1, 0) * 16000): int((t1 + 1) * 16000)]
        got = toks(" ".join(s.text for s in m.transcribe(seg, beam_size=5)[0]))
        miss = want[i1:i2]
        sm = difflib.SequenceMatcher(None, miss, got, autojunk=False)
        cov = sum(b.size for b in sm.get_matching_blocks()) / len(miss)
        verdict = "OK (present)" if cov >= 0.7 else "REAL SKIP"
        if cov < 0.7: bad += 1
        print(f"{verdict} {cov:.0%} @{t0:.0f}-{t1:.0f}s: {' '.join(miss)[:90]}")
print("real skips:", bad)
