"""Existing-audio mode: cut a finished narration (one MP3) into per-scene WAVs at the quietest point between
scenes, using Whisper word timings, and record the exact time each reveal phrase is spoken (timing.json).
Usage: python3 align_existing.py narration.mp3 words.json"""
import json, os, re, subprocess, sys, wave, difflib
import numpy as np
HERE = os.path.dirname(os.path.abspath(__file__))
src, wj = sys.argv[1], sys.argv[2]
scenes = json.load(open(os.path.join(HERE, "course.json")))["scenes"]
words = json.load(open(wj))
AUD = os.path.join(HERE, "audio"); os.makedirs(AUD, exist_ok=True)
NUM = {"0": "zero", "1": "one", "2": "two", "3": "three", "4": "four", "5": "five", "6": "six", "7": "seven", "8": "eight", "9": "nine"}
def norm(s):
    out = []
    for t in re.findall(r"[a-z0-9']+", s.lower().replace("’", "'")):
        t = t.strip("'")
        if t.isdigit() and len(t) == 1: t = NUM[t]
        if t: out.append(t)
    return out
sr = 24000
raw = subprocess.run(["ffmpeg", "-loglevel", "error", "-i", src, "-ac", "1", "-ar", str(sr), "-f", "s16le", "-"], capture_output=True, check=True).stdout
a = np.frombuffer(raw, np.int16)
wt, wmap = [], []
for i, w in enumerate(words):
    for t in norm(w["w"]): wt.append(t); wmap.append(i)
st, smap, spos = [], [], []   # script tokens, scene index, char offset of token in scene text
for k, s in enumerate(scenes):
    for m in re.finditer(r"[A-Za-z0-9’']+", s["text"]):
        for t in norm(m.group()):
            st.append(t); smap.append(k); spos.append(m.start())
sm = difflib.SequenceMatcher(None, st, wt, autojunk=False)
s2w = {}
for b in sm.get_matching_blocks():
    for j in range(b.size): s2w[b.a + j] = b.b + j
n = len(scenes)
first, last = [None] * n, [None] * n
matched, total = [0] * n, [0] * n
for si, k in enumerate(smap):
    total[k] += 1
    if si in s2w:
        matched[k] += 1; wi = wmap[s2w[si]]
        if first[k] is None: first[k] = wi
        last[k] = wi
def quietest(t0, t1):
    i0, i1 = int(t0 * sr), int(t1 * sr)
    if i1 - i0 < int(0.06 * sr): return (t0 + t1) / 2
    win = int(0.04 * sr); seg = a[i0:i1].astype(np.float32) ** 2
    e = np.convolve(seg, np.ones(win) / win, mode="valid")
    return (i0 + int(np.argmin(e)) + win // 2) / sr
cuts = [0.0]
for k in range(1, n):
    e0, s1 = words[last[k - 1]]["e"], words[first[k]]["s"]
    if s1 < e0: s1 = e0 + 0.05
    cuts.append(quietest(e0, s1))
cuts.append(len(a) / sr)
# phrase times: first script token of the phrase -> its whisper word start, relative to the scene's cut
timing = {}
def phrases(s):
    out = []
    for key in ("groups", "chips", "items", "cards", "footer", "nodes", "rows", "bullets", "lines", "highlights", "parts"):
        out += [it[0] for it in s.get(key, [])]
    for c in s.get("cols", []) if isinstance(s.get("cols"), list) else []:
        out += [c["phrase"]] + [it[0] for it in c["items"]]
    return [p for p in out if p and not p.startswith("@")]
for k, s in enumerate(scenes):
    tm = {}
    for ph in phrases(s):
        pos = s["text"].find(ph)
        cand = [si for si in range(len(st)) if smap[si] == k and spos[si] >= pos and si in s2w]
        if cand:
            tm[ph] = round(max(0.0, words[wmap[s2w[cand[0]]]]["s"] - cuts[k]), 2)
    timing[s["id"]] = tm
    seg = a[int(cuts[k] * sr):int(cuts[k + 1] * sr)].astype(np.float32)
    f = min(len(seg) // 2, int(0.03 * sr))
    if f: seg[:f] *= np.linspace(0, 1, f); seg[-f:] *= np.linspace(1, 0, f)
    with wave.open(os.path.join(AUD, s["id"] + ".wav"), "wb") as w:
        w.setnchannels(1); w.setsampwidth(2); w.setframerate(sr); w.writeframes(seg.astype(np.int16).tobytes())
    m = matched[k] / max(1, total[k])
    print(f"{s['id']}: {'OK' if m >= 0.85 else 'CHECK'} matched {m:.0%}  {cuts[k+1]-cuts[k]:.1f}s  phrases timed {len(tm)}/{len(phrases(s))}")
json.dump(timing, open(os.path.join(HERE, "timing.json"), "w"), indent=1)
