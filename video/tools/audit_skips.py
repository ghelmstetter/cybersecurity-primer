import json, re, sys, difflib
script, words = sys.argv[1], sys.argv[2]
NUM = {"0":"zero","1":"one","2":"two","3":"three","4":"four","5":"five","6":"six","7":"seven","8":"eight","9":"nine"}
def toks(s):
    out = []
    for t in re.findall(r"[a-z0-9']+", s.lower().replace("’", "'")):
        t = t.strip("'")
        if t.isdigit() and len(t) == 1: t = NUM[t]
        if t: out.append(t)
    return out
txt = " ".join(l for l in open(script).read().split("\n") if l.strip() and l.strip() != "* * *")
want = toks(txt); w = json.load(open(words)); heard = toks(" ".join(x["w"] for x in w))
found = 0
for op, i1, i2, j1, j2 in difflib.SequenceMatcher(None, want, heard, autojunk=False).get_opcodes():
    if op in ("delete", "replace") and i2 - i1 >= 8 and (j2 - j1) <= (i2 - i1) / 4:
        found += 1; print("SKIPPED?", " ".join(want[i1:i2])[:200], "| heard:", " ".join(heard[j1:j2]))
print("possible skips:", found)
