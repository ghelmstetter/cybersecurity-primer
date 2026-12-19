import json, re
P = [l for l in open("lecture00.txt").read().split("\n") if l.strip() and l.strip() != "* * *"]
def para(i): return P[i - 1]
def sents(i, a=None, b=None):
    ss = re.split(r"(?<=[.!?])\s+", para(i)); return " ".join(ss[a:b])
S = []
S.append(dict(id="a01", type="section", text=para(1) + " " + para(2), kicker="LOCKS, KEYS, AND MACHINES THAT THINK",
  title="Lecture 0", subtitle="Welcome to the course",
  chips=[["what this course is", "What it is"], ["who it's for", "Who it's for"], ["how to get the most out of it", "How to use it"]]))
S.append(dict(id="a02", type="cards", text=sents(3, 0, 4), kicker="WHO IT'S FOR", title="The CEO without a security team", cols=2,
  cards=[["a firm of ten people", "10 to 500 people", "A small or medium-sized company", "teal"],
         ["comfortable with technology", "Fluent with technology", "You use it all day", "teal"],
         ["you're not an engineer", "Not an engineer", "And probably no security team", "amber"],
         ["one capable person on staff", "Part-time IT help", "An outside provider, or one person with five other jobs", "violet"]]))
S.append(dict(id="a03", type="bullets", text=sents(3, 4), kicker="THE GAP", title="When cybersecurity comes up",
  items=[["you know it matters", "You know it matters", "teal"], ["you're not doing enough", "You suspect you're not doing enough", "amber"],
         ["what enough looks like", "You're not sure what enough looks like", "coral"],
         ["whether the people advising you are right", "Are the people advising you right?", "coral"]]))
S.append(dict(id="a04", type="compare", text=para(4), kicker="TWO GOALS", title="What this course gives you",
  cols=[dict(phrase="The first is understanding", title="Understanding", sub="the mechanics, in plain language", color="teal",
             items=[["how attacks really work", "How attacks really work"], ["why they succeed", "Why they succeed"], ["what actually stops them", "What actually stops them"]]),
        dict(phrase="The second is fluency", title="Fluency", sub="speak the experts' code", color="amber",
             items=[["your IT provider", "Your IT provider"], ["your insurance broker", "Your insurance broker"], ["your lawyers and your board", "Your lawyers and your board"]])]))
S.append(dict(id="a05", type="section", text=para(5), kicker="THE ROAD AHEAD", title="14 lectures", subtitle="45 to 60 minutes each",
  chips=[["build on each other", "Each builds on the last"], ["best taken in order", "Best taken in order"]]))
def lec_rows(sid, i, kicker, title, rows, color):
    S.append(dict(id=sid, type="rows", text=para(i), kicker=kicker, title=title, headers=["Lecture", "Topic", ""], mono0=True,
                  rows=[[ph, [n, t, ""], color] for ph, n, t in rows]))
lec_rows("a06", 6, "PART 1 · FOUNDATIONS", "How it all works", [["Lecture One", "1", "Thinking like an attacker"], ["Lecture Two", "2", "How the internet works, and where it leaks"],
         ["Lecture Three", "3", "Cryptography: the mathematics of secrets"], ["Lecture Four", "4", "Identity: passwords and authentication"], ["Lecture Five", "5", "How software breaks"]], "teal")
lec_rows("a07", 7, "PART 2 · THE THREATS", "Who attacks, and how", [["Lecture Six", "6", "Malware and the ransomware economy"], ["Lecture Seven", "7", "The human layer: phishing, scams, social engineering"],
         ["Lecture Eight", "8", "Nation-states, supply chains and the cloud"]], "coral")
lec_rows("a08", 8, "PART 3 · DEFENSE", "Running the defense", [["Lecture Nine", "9", "Running a security program as CEO"], ["Lecture Ten", "10", "Penetration testing: hiring ethical hackers"]], "amber")
lec_rows("a09", 9, "PART 4 · THE AI ERA", "Where it's all heading", [["Lecture Eleven", "11", "AI as a weapon and as a target"], ["Lecture Twelve", "12", "AI fighting back"],
         ["Lecture Thirteen", "13", "The cryptographic reckoning: quantum and AI math"], ["Lecture Fourteen", "14", "Where the arms race settles"]], "violet")
S.append(dict(id="a10", type="flow", text=para(10), kicker="HOW EACH LECTURE WORKS", title="Every lecture has the same shape",
  nodes=[["opens with a story", "Story", "a real incident, so the ideas stick"], ["In the Boardroom", "Boardroom", "questions to ask, actions to take"],
         ["a short review", "Review", "the key ideas, once more"], ["Words to Know", "Words", "the vocabulary, one more time"]]))
S.append(dict(id="a11", type="cards", text=para(11), kicker="COMPANION GUIDES", title="A printable PDF for every lecture",
  cards=[["companion guide", "Lecture companion guide", "Key ideas, stories, boardroom questions, and every new term with its definition. The link is in each episode's description.", "teal"],
         ["full course glossary", "Course glossary", "", "muted"], ["course guide", "Course guide", "", "muted"], ["handing to a colleague", "Pass it on", "", "muted"]]))
S.append(dict(id="a12", type="bullets", text=para(12), kicker="ONE MORE NOTE", title="Educational, not advice",
  items=[["This course is educational", "This course is educational", "teal"], ["It isn't legal", "Not legal, insurance or financial advice", "amber"],
         ["I'll tell you who to ask", "When it depends on you: who to ask", "teal"]]))
S.append(dict(id="a13", type="section", text=para(13), kicker="AFTER THE COURSE", title="What's next", subtitle="the podcast keeps going",
  chips=[["doesn't stand still", "Security doesn't stand still"], ["three kinds of episodes", "Three kinds of episodes"]]))
S.append(dict(id="a14", type="cards", text=" ".join([para(14), para(15), para(16)]), kicker="THREE KINDS OF EPISODES", title="Staying current", cols=3,
  cards=[["Every Monday", "Weekly briefing", "Mondays. The few stories that matter to a business your size.", "teal"],
         ["When something big happens", "Alerts", "Rare, short and urgent: what to do right away.", "coral"],
         ["every Wednesday there's a Deep Dive", "Deep Dives", "Wednesdays. A new full-length lecture.", "violet"]],
  footer=[["written the week they air", "Written the week they air", "muted"]]))
S.append(dict(id="a15", type="takeaway", text=para(17) + " " + para(18), kicker="THE MAP",
  lines=[["@0", "Take the course at your own pace.", "teal"], ["@0", "Then stay current, every week.", "amber"]],
  bullets=[["Let's begin", "Next: Lecture 1, Thinking Like an Attacker"]]))
for s in S: s["part"] = 1
# every paragraph used exactly once, in order
joined = " ".join(s["text"] for s in S); assert joined == " ".join(P), "scenes don't cover the script"
bad = []
def chk(sid, ph, t):
    if ph and not ph.startswith("@") and ph not in t: bad.append((sid, ph))
for s in S:
    for key in ("chips", "items", "cards", "footer", "nodes", "rows", "bullets", "lines"):
        for it in s.get(key, []): chk(s["id"], it[0], s["text"])
    for c in s.get("cols", []) if isinstance(s.get("cols"), list) else []:
        chk(s["id"], c["phrase"], s["text"]); [chk(s["id"], it[0], s["text"]) for it in c["items"]]
print("missing:", bad)
json.dump({"scenes": S}, open("course.json", "w"), indent=1)
print(len(S), "scenes")
