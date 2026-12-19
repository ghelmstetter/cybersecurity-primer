"""Give every content scene something on screen early: if a scene's first timed reveal comes after LIMIT
seconds, show that first element at 0.6 s. Sections, titles and takeaways already show content at once."""
import json, sys
LIMIT = float(sys.argv[1]) if len(sys.argv) > 1 else 8.0
C = json.load(open("course.json")); T = json.load(open("timing.json"))
changed = []
for s in C["scenes"]:
    if s["type"] in ("section", "title", "takeaway", "term"):
        continue
    tm = T.get(s["id"], {})
    if not tm or min(tm.values()) <= LIMIT:
        continue
    first = min(tm, key=tm.get)
    holders = []
    for key in ("items", "cards", "nodes", "rows", "bullets"):
        holders += [it for it in s.get(key, []) if it[0] == first]
    if holders:
        holders[0][0] = "@0.6"
    else:
        for c in s.get("cols", []) if isinstance(s.get("cols"), list) else []:
            if c["phrase"] == first:
                c["phrase"] = "@0.6"; break
            hit = [it for it in c["items"] if it[0] == first]
            if hit:
                c["phrase"] = "@0.6"; break
    changed.append((s["id"], round(tm[first], 1)))
json.dump(C, open("course.json", "w"), indent=1)
print(len(changed), "scenes now show their first element early:", changed)
