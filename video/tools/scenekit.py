import json, re
import sys, os
LEC = sys.argv[1] if len(sys.argv) > 1 else os.path.basename(os.getcwd())[1:]   # e.g. "02"
P = [None] + [l for l in open(f"lecture{LEC}.txt").read().split("\n") if l.strip() and l.strip() != "* * *"]
def sents(i): return re.split(r"(?<=[.!?])\s+(?=[A-Z\"])", P[i])
def sp(i, a=None, b=None): return " ".join(sents(i)[a:b])
def j(*xs): return " ".join(xs)
S = []
def add(id, type, text, **kw): S.append(dict(id=id, type=type, text=text, part=1, **kw))
def sec(id, text, kicker, title, subtitle="", chips=(), size=100): add(id, "section", text, kicker=kicker, title=title, subtitle=subtitle, chips=[list(c) for c in chips], size=size)
def cards(id, text, kicker, title, cs, cols=None, footer=()):
    kw = dict(kicker=kicker, title=title, cards=[list(c) for c in cs], footer=[list(f) for f in footer])
    if cols: kw["cols"] = cols
    add(id, "cards", text, **kw)
def bullets(id, text, kicker, title, items, footer=()): add(id, "bullets", text, kicker=kicker, title=title, items=[list(x) for x in items], footer=[list(f) for f in footer])
def flow(id, text, kicker, title, nodes, footer=()): add(id, "flow", text, kicker=kicker, title=title, nodes=[list(n) for n in nodes], footer=[list(f) for f in footer])
def rows(id, text, kicker, title, headers, rs, numcol=False, footer=()):
    add(id, "rows", text, kicker=kicker, title=title, headers=headers, rows=[[ph, cells, c] for ph, cells, c in rs], numcol=numcol, footer=[list(f) for f in footer])
def num(id, text, kicker, title, head, items, color="teal", footer=()):
    rows(id, text, kicker, title, ["#", head, ""], [[ph, [str(k + 1), lab, ""], c if c else color] for k, (ph, lab, *cc) in enumerate(items) for c in [cc[0] if cc else None]], numcol=True, footer=footer)
def compare(id, text, kicker, title, cols, footer=()):
    add(id, "compare", text, kicker=kicker, title=title, cols=[dict(phrase=c[0], title=c[1], sub=c[2], color=c[3], items=[list(x) for x in (c[4] if len(c) > 4 else [])]) for c in cols], footer=[list(f) for f in footer])
def take(id, text, kicker, lines, bl=()): add(id, "takeaway", text, kicker=kicker, lines=[["@0", s, c] for s, c in lines], bullets=[list(b) for b in bl])
def term(id, text, n, total):
    ss = re.split(r"(?<=\.)\s+", text, 1)
    add(id, "term", text, kicker=f"WORDS TO KNOW · {n} OF {total}", term=ss[0].rstrip("."), definition=ss[1] if len(ss) > 1 else "")
def title(id, text, lec, name):
    spoken = "Locks, Keys, and Machines That Think" in text
    g = (["Locks,", "Keys,", "and Machines That Think"] if spoken else ["@0.3", "@0.8", "@1.3"])
    add(id, "title", text, kicker=f"LECTURE {lec}" if not spoken else f"LECTURE {lec} · {name.upper()}",
        groups=[[g[0], "Locks,", 0], [g[1], "Keys,", 0], [g[2], "and Machines That Think", 1]],
        subtitle=name if not spoken else "A course in cybersecurity for people who run businesses")
def words_to_know(prefix, paras):
    """paras: list of paragraph indices or (index, sentence_start, sentence_end) for paragraphs holding 2 terms"""
    items = []
    for p in paras:
        if isinstance(p, tuple):
            ss = sents(p[0]); items.append(" ".join(ss[p[1]:p[2]]))
        else:
            items.append(P[p])
    for k, t in enumerate(items, 1):
        term(f"{prefix}{k:02d}", t, k, len(items))
def finish():
    assert " ".join(s["text"] for s in S) == " ".join(P[1:]), "scenes don't cover the script exactly"
    bad = []
    def chk(sid, ph, t):
        if ph and not ph.startswith("@") and ph not in t: bad.append((sid, ph))
    for s in S:
        for key in ("groups", "chips", "items", "cards", "footer", "nodes", "rows", "bullets", "lines"):
            for it in s.get(key, []): chk(s["id"], it[0], s["text"])
        for c in s.get("cols", []) if isinstance(s.get("cols"), list) else []:
            chk(s["id"], c["phrase"], s["text"]); [chk(s["id"], it[0], s["text"]) for it in c["items"]]
    ids = [s["id"] for s in S]; assert len(ids) == len(set(ids)), "duplicate scene ids"
    json.dump({"scenes": S}, open("course.json", "w"), indent=1)
    print(len(S), "scenes; missing phrases:", bad)

