import json, re
P = [None] + [l for l in open("lecture01.txt").read().split("\n") if l.strip() and l.strip() != "* * *"]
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
def term(id, text, n): 
    ss = re.split(r"(?<=\.)\s+", text, 1)
    add(id, "term", text, kicker=f"WORDS TO KNOW · {n} OF 16", term=ss[0].rstrip("."), definition=ss[1] if len(ss) > 1 else "")

add("b01", "title", j(P[1], sp(2, 0, 1)), kicker="LECTURE 1 · THINKING LIKE AN ATTACKER",
    groups=[["Locks,", "Locks,", 0], ["Keys,", "Keys,", 0], ["and Machines That Think", "and Machines That Think", 1]],
    subtitle="A course in cybersecurity for people who run businesses")
cards("b02", j(sp(2, 1), P[3]), "WHO IT'S FOR", "The CEO without a security team",
      [["chief executive of a small", "Small and mid-size CEOs", "Manufacturing, dental, logistics, accounting, software", "teal"],
       ["comfortable with technology", "Comfortable with tech", "You use it every day", "teal"],
       ["not an engineer", "Not an engineer", "And no dedicated security team", "amber"],
       ["nagging feeling", "A nagging feeling", "A big risk you don't fully understand", "coral"]], cols=2)
cards("b03", P[4], "THE GOAL", "Not fear. Fluency.",
      [["how attacks actually work", "Understanding", "How attacks work, from the internet's plumbing to AI", "teal"],
       ["know the vocabulary", "Vocabulary", "Real conversations with IT, insurers, auditors, vendors", "amber"],
       ["what questions to ask", "The right questions", "The most valuable skill a leader can have", "violet"]], cols=3)
bullets("b04", P[5], "THE VOCABULARY", "Learning the experts' code",
        [["drowning in jargon", "A field drowning in jargon", "coral"], ["introduce new terms", "New terms flagged in every lecture", "teal"],
         ["at least twice", "You'll hear each one at least twice", "teal"], ["companion guide", "A companion guide to read along", "amber"]])
flow("b05", P[6], "THE ROAD AHEAD", "Fourteen lectures, four parts",
     [["how the internet works", "Foundations", "internet, encryption, identity, software"], ["malware, ransomware, scams, and spies", "Threats", "malware, ransomware, scams, spies"],
      ["run a security program", "Defense", "security programs and ethical hackers"], ["artificial intelligence as both a weapon", "The AI era", "AI, new encryption, the arms race"]])
sec("b06", P[7], "LECTURE 1", "Thinking Like an Attacker", "the most important mental shift in the course", size=110)
# Part 1
sec("b07", j(P[8], P[9]), "PART ONE", "A Worm in the Night", "", [["nineteen eighty-eight", "November 2, 1988"]], size=120)
cards("b08", P[10], "THE INTERNET IN 1988", "Small, friendly, built on trust",
      [["universities, research labs", "Universities and labs", "plus military facilities", "teal"], ["sixty thousand computers", "60,000 computers", "in total", "amber"],
       ["built on trust", "Built on trust", "computers did what they were asked", "violet"]], cols=3)
flow("b09", P[11], "NOVEMBER 2, 1988", "Robert Morris releases a program",
     [["copy itself from computer to computer", "Copy", "itself to the next computer"], ["hop to a machine", "Hop", "using known weaknesses"],
      ["check whether that machine was already infected", "Check", "already infected?"], ["move on", "Move on", "quietly"]])
bullets("b10", P[12], "THE MISTAKE", "One time in seven",
        [["He worried", "He feared admins would fake the signal", "amber"], ["one time in seven", "So: copy anyway, one time in seven", "coral"],
         ["again, and again", "Machines reinfected, again and again", "coral"], ["slowed to a crawl", "Computers crawled, then stopped", "coral"]])
cards("b11", P[13], "BY THE NEXT MORNING", "One in ten computers on the internet",
      [["six thousand machines", "About 6,000", "machines affected", "coral"], ["about one in ten", "1 in 10", "of the whole internet", "coral"],
       ["unplugged themselves", "Unplugged", "universities cut themselves off", "amber"]], cols=3,
      footer=[["clogged by his own creation", "His warning was stuck in his own traffic jam", "muted"]])
cards("b12", P[14], "THE MORRIS WORM", "Curiosity, or harm?",
      [["first person convicted", "First conviction", "under the new federal computer crime law", "coral"],
       ["respected professor at MIT", "Later, an MIT professor", "the line between curiosity and harm is blurry", "teal"]], cols=2)
num("b13", j(P[15], P[16], P[17], P[18], P[19]), "LESSONS FROM 1988", "The whole course, in miniature", "Lesson",
    [["First, the internet", "Built for trust, not for security"], ["Second, small weaknesses", "Small weaknesses compound"],
     ["Third, scale", "Scale changes everything"], ["Fourth, intent", "Intent doesn't determine damage"]])
compare("b14", P[20], "LESSON 5 · THE BIG ONE", "From builder to attacker",
        [["Before that night", "Builder", "Does this system work?", "muted"], ["After that night", "Attacker", "How could it be abused?", "amber"]])
cards("b15", P[21], "A FOOTNOTE", "The first emergency response team",
      [["first computer emergency response team", "The first CERT", "at Carnegie Mellon University", "teal"],
       ["a plan and a team ready", "Ready before the emergency", "a plan and a team (Lecture 9)", "amber"]], cols=2)
# Part 2
sec("b16", j(P[22], P[23]), "PART TWO", "What Does Secure Actually Mean?", "", [["Let's get precise", "Let's get precise"]], size=90)
cards("b17", P[24], "THE CIA TRIAD", "Three things to protect",
      [["Confidentiality", "Confidentiality", "who can see it", "teal"], ["Integrity", "Integrity", "is it accurate", "amber"], ["Availability", "Availability", "does it work", "violet"]], cols=3,
      footer=[["nothing to do with the intelligence agency", "Nothing to do with the intelligence agency", "muted"]])
cards("b18", P[25], "C · CONFIDENTIALITY", "Only the right people can see it",
      [["only authorized people", "Confidentiality", "Only authorized people can see the information. When it fails, secrets get out.", "teal"],
       ["customer list", "Customer list", "", "muted"], ["payroll", "Payroll", "", "muted"], ["medical records", "Medical records", "", "muted"]])
bullets("b19", P[26], "I · INTEGRITY", "Can you trust your own data?",
        [["accurate and hasn't been tampered", "Accurate and untampered", "amber"], ["bank account number on a vendor", "A vendor's bank number, quietly changed", "coral"],
         ["dosage in a pharmacy system", "A dosage in a pharmacy system", "coral"], ["Something was changed", "Nothing stolen. Something changed.", "amber"]])
bullets("b20", P[27], "A · AVAILABILITY", "Is it working when you need it?",
        [["working and reachable", "Working and reachable", "violet"], ["ordering system goes down", "Orders down three days: the business bleeds", "coral"],
         ["Ransomware", "Ransomware is an availability attack", "coral"], ["The Morris Worm was an availability attack", "So was the Morris Worm", "muted"]])
rows("b21", sp(28, 0, 8), "TRY IT", "Three questions for any process", ["Property", "Question", ""],
     [["What if the wrong people", ["Confidentiality", "What if the wrong people could see this?", ""], "teal"],
      ["What if someone could change", ["Integrity", "What if someone changed it unnoticed?", ""], "amber"],
      ["What if this stopped working", ["Availability", "What if it stopped for a week?", ""], "violet"]])
rows("b22", sp(28, 8), "DIFFERENT PROFILES", "Every system cares differently", ["System", "Cares most about", ""],
     [["marketing website", ["Website", "Integrity, and some availability", ""], "teal"], ["payroll system", ["Payroll", "Confidentiality and integrity", ""], "amber"]])
take("b23", P[29], "HOW SECURITY PEOPLE THINK", [["Not \"Is it secure?\"", "muted"], ["Secure against what?", "teal"], ["Which property, and how much does it matter?", "amber"]])
# Part 3
sec("b24", j(P[30], P[31]), "PART THREE", "Threats, Vulnerabilities, and Risk", "", [["three words", "Three words people mix up"]], size=84)
cards("b25", P[32], "WORD 1", "Threat",
      [["anyone or anything that could cause harm", "Threat", "Anyone or anything that could cause harm. Largely outside your control.", "coral"],
       ["criminal gang", "Criminal gangs", "", "muted"], ["foreign intelligence", "Foreign spies", "", "muted"], ["flood in your server room", "A flood", "", "muted"]])
cards("b26", P[33], "WORD 2", "Vulnerability",
      [["weakness that a threat could take advantage of", "Vulnerability", "A weakness a threat could take advantage of. Largely within your control.", "amber"],
       ["broken lock", "A broken lock", "", "muted"], ["hasn't been updated", "Unpatched software", "", "muted"], ["A password that is", "\"password\"", "", "muted"]])
compare("b27", P[34], "WORD 3", "Risk",
        [["how likely", "Likelihood", "how likely is it?", "teal"], ["how bad would it be", "Impact", "how bad would it be?", "amber"]],
        footer=[["risk equals likelihood times impact", "Risk = likelihood × impact", "text"]])
flow("b28", P[35], "AN EXAMPLE", "The back door",
     [["back door with a cheap lock", "Vulnerability", "a cheap lock on the back door"], ["Burglars exist", "Threat", "burglars in your city"], ["the risk depends", "Risk", "depends on what's inside"]],
     footer=[["very different risk", "Same threat, same weakness, very different risk", "amber"]])
cards("b29", P[36], "YOUR JOB", "Manage risk, don't eliminate it",
      [["which risks to reduce", "Reduce", "fix it", "teal"], ["which to transfer", "Transfer", "e.g. insurance", "amber"], ["which to avoid", "Avoid", "don't do the risky thing", "violet"],
       ["which to simply accept", "Accept", "when fixing costs more", "muted"]], cols=4,
      footer=[["leadership function, not a technical one", "A leadership function, not a technical one", "teal"]])
# Part 4
sec("b30", j(P[37], P[38]), "PART FOUR", "Who Is Attacking, and Why?", "", [["threat actors", "Threat actors"], ["want different things", "They want different things"]], size=100)
cards("b31", P[39], "THREAT ACTOR 1 · BY FAR THE MOST COMMON", "The cybercriminal",
      [["is the cybercriminal", "Cybercriminals", "They want money. Economically rational: highest return, lowest effort.", "coral"],
       ["specialization", "Specialization", "", "muted"], ["customer service", "Customer service", "", "muted"], ["franchise models", "Franchises", "", "muted"]])
bullets("b32", sp(40, 0, 4), "THREAT ACTOR 2", "The nation-state",
        [["China, Russia, Iran, and North Korea", "China, Russia, Iran, North Korea", "violet"], ["want secrets", "Espionage: they want secrets", "violet"],
         ["cause disruption in a future conflict", "Positioning for a future conflict", "violet"], ["North Korea is an interesting exception", "North Korea also steals money", "amber"]])
bullets("b33", sp(40, 4), "WHY A SMALL BUSINESS?", "Usually irrelevant. Not always.",
        [["supplier to a defense contractor", "A supplier to defense or utilities", "coral"], ["intellectual property in a strategic industry", "Strategic intellectual property", "coral"],
         ["convenient stepping stone", "A stepping stone to a bigger target", "coral"]])
cards("b34", P[41], "THREAT ACTOR 3", "The hacktivist",
      [["deface your website", "Deface your site", "", "coral"], ["leak your emails", "Leak your emails", "", "coral"], ["knock your site offline", "Knock you offline", "", "coral"]], cols=3,
      footer=[["political or social cause", "Driven by a political or social cause", "violet"]])
compare("b35", P[42], "THREAT ACTOR 4 · UNDERESTIMATED", "The insider threat",
        [["Some insiders are malicious", "Malicious", "intentional harm", "coral", [["downloads the entire customer list", "Takes the customer list"]]],
         ["many insider incidents are accidental", "Accidental", "honest mistakes", "amber", [["salary data to the wrong", "Salaries to the wrong John"], ["misconfigures a cloud storage", "Cloud storage left open"]]]])
cards("b36", P[43], "HACKER HATS", "Black, white, and gray",
      [["black hat hacker is a criminal", "Black hat", "criminal", "coral"], ["white hat hacker is an ethical", "White hat", "ethical, with permission", "teal"], ["gray hat is somewhere", "Gray hat", "in between", "muted"]], cols=3,
      footer=[["listen for context", "\"Hacker\" isn't always criminal: listen for context", "muted"]])
# Part 5
sec("b37", j(P[44], P[45], P[46]), "PART FIVE", "\"Why Would Anyone Target Us?\"", "We're too small to matter.", [["it is wrong", "Understandable, and wrong"]], size=90)
compare("b38", P[47], "THE MISTAKE", "Imagining attacks are personal",
        [["chooses yours", "Targeted", "occasionally", "muted"], ["They are opportunistic", "Opportunistic", "the overwhelming majority", "amber"]])
bullets("b39", P[48], "THE DOOR-HANDLE TEST", "Trying every door on the internet",
        [["tries door handles", "A burglar tries door handles", "muted"], ["scan for every computer", "Scan the internet for known weaknesses", "coral"],
         ["same phishing email to a hundred thousand", "Phish a hundred thousand inboxes at once", "coral"], ["try stolen passwords", "Try stolen passwords on every login", "coral"]])
compare("b40", sp(49, 0, 5), "BEING SMALL", "Not invisible. Easy.",
        [["Large companies have", "Large companies", "security teams, monitoring, responders", "teal"], ["Small companies often have none", "Small companies", "often none of those", "coral"]])
num("b41", sp(49, 5), "VERIZON DATA BREACH INVESTIGATIONS REPORT, 2026", "What the data says", "Finding",
    [["ransomware remains the dominant threat", "Ransomware: the dominant threat to small businesses", "coral"],
     ["large majority of ransomware victims", "Small organizations: the large majority of victims", "coral"],
     ["overtaken stolen passwords", "Unpatched software is now the top way in", "amber"],
     ["nearly half of breaches involved a third party", "Nearly half of breaches involve a third party", "amber"]])
cards("b42", P[50], "FBI INTERNET CRIME COMPLAINT CENTER, 2025", "A record year",
      [["more than a million complaints", "1 million+", "complaints, a first", "amber"], ["nearly twenty-one billion dollars", "~$21 billion", "in reported losses", "coral"],
       ["about three billion dollars", "~$3 billion", "business email compromise", "coral"]], cols=3,
      footer=[["overwhelmingly ordinary businesses", "Overwhelmingly ordinary businesses", "muted"]])
flow("b43", P[51], "THE SECOND REASON", "A doorway to someone bigger",
     [["An attacker who wants", "Attacker", "wants the big company"], ["break into you first", "You", "the easier way in"], ["supply chain attacks", "Big company", "a supply chain attack"]])
take("b44", P[52], "THE RIGHT QUESTION", [["Not \"Why would anyone target us?\"", "muted"], ["But \"When the door-checkers come,", "teal"], ["what will they find?\"", "teal"]])
# Part 6
sec("b45", j(P[53], P[54]), "PART SIX", "The Asymmetry Problem", "and why it's not hopeless", [["only has to be right once", "Defender: right every time. Attacker: right once."]], size=110)
bullets("b46", j(P[55], P[56]), "ASYMMETRY", "Why security feels like a losing game",
        [["protect every account", "You protect everything", "teal"], ["only needs one gap", "They need one gap", "coral"], ["leads to despair", "And despair leads to doing nothing", "muted"]])
flow("b47", P[57], "THE COUNTERPOINT", "Getting in is just the beginning",
     [["find what they want", "Find", "what they want"], ["take control of more systems", "Spread", "to more systems"], ["avoid being noticed", "Hide", "avoid being noticed"], ["get the data or money out", "Get out", "with data or money"]],
     footer=[["the defender only has to catch them once", "The defender only has to catch them once", "teal"]])
flow("b48", P[58], "DEFENSE IN DEPTH", "Layers, so one failure isn't fatal",
     [["There's a moat", "Moat", "the first barrier"], ["outer wall", "Walls", "outer, then inner"], ["then a keep", "Keep", "the stronghold"], ["guards at the treasury door", "Guards", "at the treasury door"]])
take("b49", P[59], "THE MOST ENCOURAGING FACT", [["You don't have to be impenetrable.", "teal"], ["Just harder than the next company.", "amber"]],
     [["A handful of basic measures", "A few basics defeat most attacks"], ["keep walking", "Make the door-checkers keep walking"]])
# Part 7
sec("b50", j(P[60], P[61]), "PART SEVEN", "Forty Years in Fifteen Minutes", "", [["Each era added a new idea", "Each era added a new idea, still with us"]], size=96)
cards("b51", P[62], "LATE 1980s AND 1990s", "The computer virus",
      [["attaches itself to a legitimate file", "Virus", "Malicious code attached to a legitimate file. It spreads when the file is opened or shared.", "teal"],
       ["floppy disks", "Floppy disks", "", "muted"], ["hobbyists showing off", "Hobbyists", "", "muted"], ["antivirus software", "Antivirus", "", "muted"]])
cards("b52", sp(63, 0, 5), "AROUND 2000", "The worm",
      [["spreads by itself across networks", "Worm", "Malware that spreads by itself across networks. No one has to open anything.", "teal"],
       ["within hours", "Hours, even minutes", "", "muted"], ["I love you", "\"I love you\"", "", "muted"], ["directly from computer to computer", "Computer to computer", "", "muted"]])
take("b53", sp(63, 5), "THE LESSON OF THE WORMS", [["The fix was already available.", "teal"], ["People hadn't installed it.", "coral"]],
     [["known, fixable problems", "Most damage comes from known, fixable problems"]])
cards("b54", P[64], "MID-2000s", "Hacking turns professional",
      [["organized crime moved in", "Organized crime", "moves in for the money", "coral"], ["quiet, persistent access", "Quiet, persistent access", "banking passwords, card numbers", "coral"],
       ["underground marketplaces", "Underground markets", "stolen data bought and sold", "amber"], ["phishing became common", "Phishing", "fake emails that work on people", "violet"]], cols=2)
cards("b55", P[65], "AROUND 2010", "Governments step out of the shadows",
      [["Stuxnet", "Stuxnet", "Malware built to sabotage Iran's nuclear centrifuges. Code that causes physical destruction.", "violet"],
       ["United States and Israel", "Attributed: US and Israel", "", "muted"], ["Chinese espionage campaigns", "Chinese espionage", "", "muted"], ["every serious organization", "Everyone's concern", "", "muted"]])
flow("b56", sp(66, 0, 4), "2013 ONWARD", "Ransomware takes over",
     [["lock up a victim's files", "Lock files", "no need to sell stolen data"], ["demand payment for the key", "Demand payment", "for the key"], ["Cryptocurrency", "Crypto", "collect across borders"]],
     footer=[["multibillion-dollar industry", "A multibillion-dollar industry", "coral"]])
rows("b57", sp(66, 4), "RANSOMWARE", "Milestones", ["Year", "Event", ""],
     [["In twenty seventeen", ["2017", "WannaCry circles the world in a day", ""], "coral"], ["In twenty twenty-one", ["2021", "Colonial Pipeline: fuel shortages", ""], "coral"],
      ["By the early twenty twenties", ["2020s", "Gangs run like franchises", ""], "amber"]])
flow("b58", P[67], "2020", "Through the side door",
     [["Russian intelligence", "Attackers", "Russian intelligence"], ["called SolarWinds", "Vendor update", "SolarWinds, poisoned"], ["thousands of organizations", "Customers", "thousands installed it"]],
     footer=[["supply chain attack", "A supply chain attack", "amber"]])
cards("b59", sp(68, 0, 2), "MID-2020s", "The AI era",
      [["convincing phishing emails", "Phishing", "convincing, in any language", "violet"], ["clone a person's voice", "Voice clones", "from seconds of audio", "violet"],
       ["create video of an executive", "Deepfake video", "of an executive", "violet"]], cols=3)
rows("b60", sp(68, 2), "THE AI ERA", "AI starts hacking", ["When", "What", ""],
     [["More recently", ["Recently", "AI runs much of a hacking campaign itself", ""], "violet"], ["In late twenty twenty-five", ["Late 2025", "First large AI-run cyberattack reported", ""], "coral"],
      ["And in twenty twenty-six", ["2026", "AI finds serious flaws by the thousands", ""], "coral"], ["in December of twenty twenty-six", ["Dec 2026", "NSA: speed up the move to new encryption", ""], "amber"]])
take("b61", P[69], "THE PATTERN", [["Each era added a layer.", "teal"], ["Nothing went away.", "amber"]],
     [["AI amplifies all of it", "AI amplifies all of it"], ["old attacks done faster", "Mostly old attacks, done faster and cheaper"]])
# Part 8
sec("b62", j(P[70], P[71]), "PART EIGHT", "The Economics of Attack", "", [["Think about attackers economically", "Think about attackers economically"]], size=110)
compare("b63", P[72], "A CRIMINAL GROUP IS A BUSINESS", "Costs and revenue",
        [["It has costs", "Costs", "", "coral", [["tools, infrastructure", "Tools and infrastructure"], ["staff", "Staff"], ["the risk of arrest", "Risk of arrest"]]],
         ["It has revenue", "Revenue", "", "teal", [["ransoms paid", "Ransoms paid"], ["money stolen", "Money stolen"], ["data sold", "Data sold"]]]])
num("b64", j(P[73], P[74], P[75]), "PREDICTABLE CHOICES", "How criminals choose", "Preference",
    [["First, criminals prefer cheap", "Cheap, repeatable attacks at scale"], ["Second, criminals prefer victims who will pay", "Victims who will pay, and fast"],
     ["Third, criminals avoid unnecessary risk", "No unnecessary risk"]], color="coral")
rows("b65", P[76], "THE PRACTICAL TAKEAWAY", "Every defense raises their cost", ["Defense", "What it breaks", ""],
     [["Multi-factor authentication", ["MFA", "A stolen password isn't enough", ""], "teal"], ["Updated software", ["Updates", "The cheap scanning attack fails", ""], "teal"],
      ["Good backups", ["Backups", "The ransom loses its power", ""], "teal"], ["Trained employees", ["Training", "Phishing gets reported, not clicked", ""], "teal"]],
     footer=[["not worth it, try the next one", "Into the \"not worth it\" pile", "amber"]])
compare("b66", P[77], "NATION-STATES ARE DIFFERENT", "Bigger budgets, more patience",
        [["@0", "Criminals", "keep them out", "teal"], ["detecting them quickly", "Nation-states", "detect fast, limit reach", "violet"]])
# Part 9
sec("b67", j(P[78], P[79]), "PART NINE", "Attack Surface and Attack Vectors", "", [["Two more terms", "Two more terms"]], size=84)
cards("b68", P[80], "ATTACK SURFACE", "Every point where they could try to get in",
      [["Every computer connected", "Online computers", "", "teal"], ["Every employee email address", "Email addresses", "", "teal"],
       ["Every account on every cloud service", "Cloud accounts", "", "teal"], ["Every vendor with access", "Vendor access", "", "teal"],
       ["every printer", "Printers, gadgets", "", "teal"], ["Every person who can be phoned", "People, by phone", "", "teal"]], cols=3)
take("b69", sp(81, 0, 5), "IT KEEPS GROWING", [["Every new tool adds surface.", "coral"]],
     [["Every new software subscription", "New subscriptions, remote staff, integrations"], ["what did this just add", "Ask: what did this add, and is it worth it?"]])
bullets("b70", sp(81, 5), "SHRINK IT", "Reduce your attack surface",
        [["Turn off services", "Turn off services you don't use", "teal"], ["Close accounts", "Close accounts of people who left", "teal"], ["Cancel the software trial", "Cancel the forgotten software trial", "teal"]])
cards("b71", P[82], "ATTACK VECTOR", "One particular ladder",
      [["specific route an attacker uses", "Attack vector", "A specific route an attacker uses to get in. Also called a threat vector.", "amber"],
       ["phishing email", "Phishing email", "", "muted"], ["unpatched server", "Unpatched server", "", "muted"], ["malicious USB drive", "USB in the parking lot", "", "muted"]])
num("b72", P[83], "THE INITIAL ATTACK VECTOR", "How did they get in?", "Top answers, year after year",
    [["stolen or guessed passwords", "Stolen or guessed passwords"], ["tricking people", "Tricking people"], ["exploiting software that wasn't updated", "Software that wasn't updated"]], color="coral")
# Part 10
sec("b73", j(P[84], P[85]), "PART TEN", "Threat Modeling for Chief Executives", "", [["a threat model", "The threat model"]], size=80)
num("b74", P[86], "A STRUCTURED CONVERSATION", "Four questions", "Question",
    [["four questions", "What do we have that's valuable?"], ["four questions", "Who would want it?"], ["four questions", "How could they get it?"], ["four questions", "What would it cost us?"]])
cards("b75", P[87], "QUESTION 1", "What do we have that's valuable?",
      [["includes money", "Money", "bank accounts, payments", "amber"], ["data about customers", "Data", "customers, patients, staff", "amber"],
       ["intellectual property", "IP", "designs, code, pricing", "amber"], ["and operations", "Operations", "systems to stay open", "amber"]], cols=4,
      footer=[["Be specific", "Be specific: not \"our data\"", "teal"]])
rows("b76", P[88], "QUESTION 2", "Who would want it?", ["Who", "Wants", ""],
     [["A criminal wants", ["Criminals", "Money, leverage, resellable data", ""], "coral"], ["competitor or a nation-state", ["Rivals, states", "Intellectual property", ""], "violet"],
      ["An insider might want", ["Insiders", "The customer list", ""], "amber"]])
bullets("b77", P[89], "QUESTION 3", "How could they get it?",
        [["steal money from this company", "Money: a fake invoice, a hacked approver", "coral"], ["lock up operations", "Operations: a bad link, an unpatched server", "coral"],
         ["customer list, who has access", "The customer list: who has access?", "coral"]])
compare("b78", P[90], "QUESTION 4", "What would it cost us?",
        [["A week of downtime", "Downtime", "could threaten the company", "coral"], ["A leaked marketing plan", "Leaked plan", "embarrassing, survivable", "muted"]],
        footer=[["reduce, transfer, avoid, or accept", "Reduce · Transfer · Avoid · Accept", "teal"]])
rows("b79", sp(91, 0, 14), "EXAMPLE", "A 40-person accounting firm", ["Question", "Answer", ""],
     [["Crown jewels:", ["Crown jewels", "Client tax records, bank accounts, tax season", ""], "teal"], ["Who wants them?", ["Who wants them", "Criminals: identity theft, fast ransoms", ""], "violet"],
      ["How could they get in?", ["How they get in", "Phishing, reused passwords, old remote access", ""], "coral"], ["What would it cost?", ["The cost", "Potentially the firm itself", ""], "amber"]])
bullets("b80", sp(91, 14), "THE FIRM DECIDES", "Four moves",
        [["strong second-factor logins", "Second-factor logins on every account", "teal"], ["back up client files", "Backups ransomware can't touch", "teal"],
         ["train staff", "Train staff before tax season", "teal"], ["buy cyber insurance", "Cyber insurance for what's left", "amber"]])
take("b81", P[92], "THAT'S A THREAT MODEL", [["No engineering degree required.", "teal"], ["Just clear thinking.", "amber"]], [["imagine the worst", "And the willingness to imagine the worst"]])
# Part 11
sec("b82", j(P[93], P[94]), "PART ELEVEN", "The Vocabulary of Incidents", "", [["sometimes legally", "The differences matter, sometimes legally"]], size=100)
compare("b83", j(P[95], sp(96, 0, 4)), "INCIDENT VS. BREACH", "Not the same thing",
        [["A cyber incident", "Incident", "harms or could harm security", "teal", [["malware infection on one laptop", "Malware on one laptop"], ["falling for a phishing email", "A clicked phishing email"]]],
         ["A data breach is more specific", "Breach", "data actually seen or taken", "coral", [["Not every incident is a breach", "Not every incident is a breach"]]]])
take("b84", sp(96, 4), "WHY IT MATTERS", [["Breaches can trigger legal deadlines.", "coral"]],
     [["notification requirements", "Notify affected people, sometimes regulators"], ["You never want to be the executive", "Let your lawyer decide if it's a breach"]])
compare("b85", P[97], "SHADES OF MEANING", "Exposure vs. leak",
        [["A data exposure", "Exposure", "left accessible, maybe not taken", "amber"], ["A data leak", "Leak", "the data actually got out", "coral"]])
# Part 12
sec("b86", j(P[98], P[99]), "PART TWELVE", "In the Boardroom", "", [["actions and questions", "Actions and questions for leaders"]], size=130)
take("b87", P[100], "SECURITY IS A BUSINESS RISK", [["It needs a business owner.", "teal"], ["That owner is you.", "amber"]],
     [["know what your crown jewels are", "Know your crown jewels"], ["who's responsible", "Know who protects them"], ["how you'd know", "Know how you'd find out"]])
take("b88", j(P[101], P[102]), "ASK YOUR IT LEAD · QUESTION 1 OF 5", [["What are our crown jewels,", "text"], ["and where exactly do they live?", "text"]],
     [["If the answer is vague", "Vague answer? That's your first project."]])
take("b89", P[103], "QUESTION 2 OF 5", [["If ransomware hit tomorrow,", "text"], ["how long to recover? How do we know?", "text"]],
     [["A backup that has never been tested", "An untested backup is a hope, not a plan"]])
take("b90", P[104], "QUESTION 3 OF 5", [["Do we require a second factor", "text"], ["for email, remote access and finance?", "text"]],
     [["one of the most effective protections", "Among the most effective protections (Lecture 4)"]])
take("b91", P[105], "QUESTION 4 OF 5", [["How quickly do we install", "text"], ["security updates?", "text"]],
     [["when someone gets around to it", "\"When someone gets around to it\" isn't enough"]])
take("b92", P[106], "QUESTION 5 OF 5", [["If someone clicks something bad,", "text"], ["who do they tell, without fear?", "text"]],
     [["A culture where mistakes get hidden", "Hidden mistakes become catastrophes"]])
add("b93", "bullets", P[107], kicker="THE SHORT LIST", title="The basics that stop most attacks", footer=[],
    items=[["multi-factor authentication", "Multi-factor authentication everywhere", "teal"], ["Keep software updated", "Updated software, especially internet-facing", "teal"],
           ["Keep backups", "Separate, tested backups", "teal"], ["Train your people", "People trained to verify payment requests", "teal"], ["know who to call", "Know who to call", "amber"]])
# Part 13
sec("b94", j(P[108], P[109]), "PART THIRTEEN", "Lecture in Review", "", [["five big ideas", "Five big ideas"]], size=130)
num("b95", j(P[110], P[111], P[112], P[113], P[114]), "LECTURE IN REVIEW", "Five big ideas", "Idea",
    [["First, security", "Protect confidentiality, integrity, availability"], ["Second, keep threat", "Keep threat, vulnerability and risk distinct"],
     ["Third, most attacks", "Most attacks are opportunistic: small means easy"], ["Fourth, attackers", "Attackers are economic: raise their cost"],
     ["And fifth, each era", "AI amplifies old attacks: foundations matter"]])
take("b96", P[115], "DO ONE THING THIS WEEK", [["Write down your crown jewels.", "amber"]],
     [["what they are", "What they are"], ["where they live", "Where they live"], ["who would want them", "Who would want them"]])
# Part 14
sec("b97", j(P[116], P[117]), "PART FOURTEEN", "Words to Know", "", [["Repeat these to yourself", "Repeat them to yourself"]], size=150)
n = 0
for i in range(118, 131):
    n += 1; term(f"w{n:02d}", P[i], n)
ss = sents(131)
n += 1; term(f"w{n:02d}", " ".join(ss[:2]), n)
n += 1; term(f"w{n:02d}", " ".join(ss[2:]), n)
n += 1; term(f"w{n:02d}", P[132], n)
bullets("b98", P[133], "NEXT: LECTURE 2", "Under the hood of the internet",
        [["How does a message actually get", "How does a message cross the world?", "teal"], ["Where along that journey is trust assumed", "Where is trust assumed, and never checked?", "amber"],
         ["how have attackers learned", "How attackers exploit those assumptions", "coral"], ["words like packet", "Packet · Port · DNS · Firewall", "violet"]])
take("b99", j(P[134], P[135]), "UNTIL THEN", [["Walk your business like a burglar.", "teal"]],
     [["Where are the doors", "Where are the doors?"], ["Which ones are locked", "Which ones are locked?"], ["assume were locked", "Which did you just assume were locked?"]])
# checks
assert " ".join(s["text"] for s in S) == " ".join(P[1:]), "scenes don't cover the script exactly"
bad = []
def chk(sid, ph, t):
    if ph and not ph.startswith("@") and ph not in t: bad.append((sid, ph))
for s in S:
    for key in ("groups", "chips", "items", "cards", "footer", "nodes", "rows", "bullets", "lines"):
        for it in s.get(key, []): chk(s["id"], it[0], s["text"])
    for c in s.get("cols", []) if isinstance(s.get("cols"), list) else []:
        chk(s["id"], c["phrase"], s["text"]); [chk(s["id"], it[0], s["text"]) for it in c["items"]]
print("missing:", bad)
# order check: phrases should be revealed in reading order within lists
json.dump({"scenes": S}, open("course.json", "w"), indent=1)
print(len(S), "scenes;", "terms", n)
