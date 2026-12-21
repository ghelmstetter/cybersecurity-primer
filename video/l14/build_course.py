import sys; sys.path.insert(0, "..")
from scenekit import *
title("t01", P[1], 14, "Where the Arms Race Settles, If It Ever Does")
take("t02", j(P[2], P[3]), "THE FINAL LECTURE", [["Where is this going?", "amber"]], [["a worm loose on the early internet", "From a worm to AI espionage"], ["the biggest question", "The biggest question of all"]])
compare("t03", P[4], "A CONTEST, ACCELERATED", "AI arms both sides",
        [["Attackers find a weakness", "Attack", "find flaws, exploit, scam", "coral", [["exploit them at machine speed", "Exploits at machine speed"], ["write flawless scams", "Flawless scams"]]],
         ["defenders close it", "Defense", "close, detect, rebuild", "teal", [["machines detect them", "Detection by machines"], ["stronger cryptography", "Stronger cryptography"]]]])
bullets("t04", P[5], "THE QUESTIONS", "Does it ever settle?",
        [["Does this arms race ever settle", "Does it ever settle?", "text"], ["favor attackers or defenders", "Attackers or defenders?", "text"], ["Is there a stable future", "A stable future?", "teal"],
         ["years in between", "What it means for you, meanwhile", "amber"]])
num("t05", P[6], "TODAY'S PLAN", "A little different", "Step",
    [["strongest arguments on each side", "The strongest arguments, both sides"], ["several possible futures", "Several possible futures"], ["my own vision", "My vision: a judgment, not a bet"], ["principles", "Principles to carry forward"]])
sec("t06", j(P[7], P[8]), "PART ONE", "A Morning in 2036", "", [["imagination, not forecast", "Imagination, not forecast"]], size=140)
take("t07", P[9], "TUESDAY, 2036", [["No password.", "teal"], ["A passkey that can't be phished.", "text"]], [["as quaint as the fax-machine scams", "Password phishing: quaint"]])
cards("t08", P[10], "OVERNIGHT", "340 events, handled",
      [["patched seventeen systems", "17 systems patched", "Each within hours of the fix being published.", "teal"], ["prompt injection", "Injection quarantined", "", "teal"],
       ["requires a call to a known number", "Payment change: call back", "", "amber"], ["can't be upgraded", "Old gear: replace", "", "coral"]])
bullets("t09", P[11], "THE SOFTWARE", "Dramatically more secure",
        [["memory-safe languages", "Memory-safe languages", "teal"], ["checked by AI reviewers", "AI-reviewed before shipping", "teal"], ["mathematically proven correct", "Critical parts proven correct", "teal"],
         ["swapped twice", "Algorithms swapped; nobody noticed", "amber"]])
take("t10", P[12], "ATTACKS HAVEN'T STOPPED", [["Most fail quietly, automatically.", "teal"], ["What gets through: people and trust.", "amber"]],
     [["its supply chain, its legacy equipment", "Risk: supply chain, legacy, AI agents"]])
take("t11", P[13], "IS THAT REALISTIC?", [["Parts exist. Parts are coming.", "text"], ["Parts depend on choices.", "amber"]])
sec("t12", j(P[14], P[15]), "PART TWO", "What Stability Looks Like in Other Arms Races", "", [], size=84)
cards("t13", j(P[16], P[17], P[18], P[19]), "LONG-RUNNING ARMS RACES", "None ended. All stabilized.",
      [["Consider counterfeiting", "Counterfeiting", "Pushed to a small fraction.", "teal"], ["Consider spam", "Spam", "Moved below the surface.", "teal"],
       ["Consider payment card fraud", "Card fraud", "A managed cost.", "teal"], ["your immune system", "Immune system", "A dynamic equilibrium.", "amber"]], cols=4)
num("t14", j(P[20], P[21]), "WHAT THEY HAVE IN COMMON", "Four features", "Feature",
    [["none of these arms races ended", "Attacks held at a tolerable level"], ["structural and automatic", "Defense built in, automatic"], ["the burden shifted", "Burden on those best able to bear it"], ["continually maintained", "Never \"done\""]])
sec("t15", j(P[22], P[23]), "PART THREE", "The Case That Attackers Have the Edge", "", [["the case for pessimism", "The case for pessimism"]], size=96)
take("t16", P[24], "2026 · NATIONAL ACADEMIES", [["Near term, AI likely", "text"], ["advantages attackers.", "coral"]], [["A widely cited academic analysis", "Academic analysis agrees"]])
rows("t17", j(P[25], P[26], P[27], P[28]), "PESSIMISM, 1 TO 4", "Why attackers gain", ["Reason", "Why", ""],
     [["the old asymmetry", ["Asymmetry", "Cheaper to find the one way in", ""], "coral"], ["Second, speed", ["Speed", "Weeks become hours", ""], "coral"],
      ["the patch bottleneck", ["Patch gap", "Found faster than fixed", ""], "coral"], ["the long tail of legacy", ["Legacy", "Old gear, easy to find", ""], "coral"]])
rows("t18", j(P[29], P[30], P[31]), "PESSIMISM, 5 TO 7", "Why attackers gain", ["Reason", "Why", ""],
     [["the falling skill floor", ["Skill floor", "Less skill, more capability", ""], "coral"], ["Sixth, diffusion", ["Diffusion", "Capabilities spread, unmonitored", ""], "coral"],
      ["expands the attack surface", ["Attack surface", "Every agent a new identity", ""], "coral"]])
take("t19", P[32], "PUT TOGETHER", [["A sobering case:", "text"], ["dangerous years ahead.", "coral"]])
sec("t20", j(P[33], P[34]), "PART FOUR", "The Case That Defenders Can Win", "", [["shift the balance toward defenders", "Balance can shift to defenders"]], size=100)
take("t21", P[35], "OPTIMISM 1 · TERRAIN", [["Defenders choose the terrain.", "teal"], ["AI makes better terrain cheap.", "text"]])
take("t22", P[36], "OPTIMISM 2 · PERMANENCE", [["An exploit is one-time.", "text"], ["A fix is forever, for everyone.", "teal"]], [["ten thousand doors permanently closed", "Glasswing: 10,000 doors closed"]])
flow("t23", P[37], "OPTIMISM 3 · SECURE BY CONSTRUCTION", "The most important argument",
     [["a few categories of human error", "Few bug classes", "memory, injection…"], ["Memory-safe languages", "Memory-safe", "AI translates old code"], ["AI code review", "AI review", "before shipping"], ["formal verification", "Proofs", "AI-written"]])
bullets("t24", j(P[38], P[39]), "OPTIMISM 4 AND 5", "Retire classes; defend at machine speed",
        [["Passkeys are already eliminating", "Passkeys end password phishing", "teal"], ["out-of-band verification and dual control", "Verification ends most BEC", "teal"],
         ["crypto-agile", "Agility tames crypto breaks", "teal"], ["delivered through platforms", "Machine-speed defense via platforms", "amber"]])
compare("t25", j(P[40], P[41]), "OPTIMISM 6 AND 7", "Incentives and numbers",
        [["the incentives are shifting", "Incentives", "insurers, governments, customers", "teal"], ["more defenders than attackers", "Numbers", "far more resources", "teal", [["coordinated way", "If coordinated"]]]])
sec("t26", P[42], "PART FIVE", "The Real Variable: The Transition", "", [], size=110)
compare("t27", P[43], "SIDE BY SIDE", "Not really contradictory",
        [["The pessimistic case", "Pessimists", "near term, existing systems", "coral"], ["The optimistic case", "Optimists", "long term, new systems", "teal"]],
        footer=[["how we get from one to the other", "The question: getting from one to the other", "amber"]])
compare("t28", j(P[44], P[45]), "TWO POPULATIONS", "New and old technology",
        [["everything built from now on", "New", "secure by default", "teal"], ["everything already out there", "Old", "searched by AI, unready", "coral"]])
take("t29", P[46], "THE DANGEROUS DECADE", [["Old population dominant,", "text"], ["attackers armed with AI.", "coral"]], [["replaces, patches, isolates, or retires", "Length: how fast legacy goes"]])
compare("t30", P[47], "YOUR RISK", "Which world do you live in?",
        [["living mostly in the new world", "New world", "cloud, passkeys, monitoring", "teal"], ["living in the old world", "Old world", "old servers, passwords", "coral", [["exactly where AI-enabled attackers will hunt", "Where attackers hunt"]]]])
sec("t31", j(P[48], P[49]), "PART SIX", "Four Possible Futures", "", [["not mutually exclusive", "Not mutually exclusive"]], size=140)
cards("t32", j(P[50], P[51], P[52], P[53]), "FOUR FUTURES", "What's at stake",
      [["the Immune System", "Immune System", "Attacks fail silently.", "teal"], ["Two Tiers", "Two Tiers", "Stragglers hunted.", "amber"],
       ["Punctuated Equilibrium", "Punctuated", "Shocks, then adapt.", "violet"], ["Offense Dominance", "Offense Dominance", "Trust erodes.", "coral"]], cols=4)
sec("t33", j(P[54], P[55]), "PART SEVEN", "My Vision: A Managed Equilibrium", "at a higher altitude", [["one informed judgment", "One judgment, not a forecast"]], size=110)
take("t34", j(P[56], P[57]), "WHERE IT SETTLES", [["It never ends. It stabilizes:", "text"], ["Immune System, via Two Tiers.", "teal"]], [["periodic punctuations", "With periodic punctuations"]])
rows("t35", j(P[58], P[59], P[60], P[61], P[62]), "THE VISION", "In five parts", ["Part", "What I expect", ""],
     [["at the technical layer", ["Machines", "Balance favors defenders", ""], "teal"], ["moves up and out", ["Trust", "Contest moves to people, agents", ""], "amber"],
      ["stay agile", ["Foundations", "Crypto maintained like fire codes", ""], "teal"], ["burden shifts", ["Burden", "On platforms and makers", ""], "teal"],
      ["will need to be maintained", ["Maintenance", "Resilience matters most", ""], "amber"]])
take("t36", P[63], "WHEN?", [["Nobody knows.", "text"], ["Choices decide how long.", "amber"]], [["including yours", "Including yours"]])
sec("t37", j(P[64], P[65]), "PART EIGHT", "Signposts: Which Future Are We In?", "", [["what to watch", "What to watch"]], size=100)
rows("t38", j(P[66], P[67], P[68], P[69]), "SIGNPOSTS 1 TO 4", "What to watch", ["Watch", "Good sign", ""],
     [["Watch the patch gap", ["Patch gap", "Shrinks to days or hours", ""], "teal"], ["vulnerability rate in new software", ["New-code bugs", "Critical flaws per year fall", ""], "teal"],
      ["phishing-resistant identity adoption", ["Passkeys", "Become the default", ""], "teal"], ["Watch the ransomware economy", ["Ransomware", "Payments keep falling", ""], "teal"]])
rows("t39", j(P[70], P[71], P[72], P[73]), "SIGNPOSTS 5 TO 8", "What to watch", ["Watch", "Good sign", ""],
     [["how AI capabilities are released", ["AI release", "Defenders get access first", ""], "teal"], ["Watch cryptographic surprises", ["Crypto", "Results stay theoretical", ""], "teal"],
      ["Watch liability and insurance", ["Liability", "Burden shifts to makers", ""], "teal"], ["watch the long tail", ["Long tail", "Exposed old devices fall", ""], "teal"]])
take("t40", P[74], "NO NEED TO OBSESS", [["Several moving together?", "text"], ["You'll know which way it tilts.", "teal"]])
sec("t41", j(P[75], P[76]), "PART NINE", "The Small Business in the Stable Future", "", [["more hopeful", "More hopeful than it seems"]], size=90)
compare("t42", j(P[77], P[78]), "THEN AND NOW", "Protection, delivered",
        [["structural disadvantage", "2010s", "build it yourself, from parts", "coral"], ["changes that", "Stable future", "built into platforms", "teal",
          [["Phishing-resistant identity comes built", "Identity, patching, detection"], ["Immutable backups are a setting", "Backups: a setting"]]]])
take("t43", P[79], "THE BIGGEST DECISION", [["Which platforms you build on,", "teal"], ["and how fast you leave legacy.", "amber"]])
bullets("t44", P[80], "WHAT REMAINS YOURS", "Leadership, not technical",
        [["governing who and what can act", "Govern who and what can act", "teal"], ["verifying trust", "Verify trust when it matters", "teal"], ["overseeing your vendors", "Choose and oversee vendors", "teal"],
         ["staying resilient", "People supported; stay resilient", "amber"]])
sec("t45", j(P[81], P[82]), "PART TEN", "What Optimists and Pessimists Get Wrong", "", [["blind spot", "Each has a blind spot"]], size=90)
take("t46", P[83], "THE OPTIMISTS' BLIND SPOT", [["Time.", "amber"], ["The old is where the damage happens.", "text"]], [["complacency about the journey", "Destination ≠ journey"]])
take("t47", P[84], "THE PESSIMISTS' BLIND SPOT", [["Adaptation.", "amber"], ["Defenders adapt too.", "teal"]], [["ransom payment rates fell", "Spam, card fraud, ransomware: all adapted"]])
take("t48", j(P[85], P[86]), "A SHARED BLIND SPOT", [["Technology sets the range.", "text"], ["Choices pick the outcome.", "amber"]])
sec("t49", j(P[87], P[88]), "PART ELEVEN", "What Won't Change", "", [["anchors", "Anchors for your strategy"]], size=140)
num("t50", j(P[89], P[90], P[91], P[92], P[93]), "WHAT WON'T CHANGE", "Five anchors", "Anchor",
    [["economically rational", "Attackers stay economically rational"], ["Trust will remain the ultimate target", "Trust stays the target"], ["Fundamentals will keep working", "Fundamentals keep working"],
     ["weakest and the strongest link", "People: weakest and strongest"], ["accountability will remain human", "Accountability stays human: you"]])
sec("t51", j(P[94], P[95]), "PART TWELVE", "Leading Through the Transition", "", [["seven principles", "Seven principles"]], size=110)
rows("t52", j(P[96], P[97], P[98], P[99]), "PRINCIPLES 1 TO 4", "For the dangerous decade", ["#", "Principle", ""],
     [["Move to the new world deliberately", ["1", "Move to the new world", ""], "teal"], ["Retire legacy relentlessly", ["2", "Retire legacy relentlessly", ""], "teal"],
      ["Make identity phishing-proof", ["3", "Make identity phishing-proof", ""], "teal"], ["Build trust into process", ["4", "Trust in process, not perception", ""], "teal"]])
rows("t53", j(P[100], P[101], P[102]), "PRINCIPLES 5 TO 7", "For the dangerous decade", ["#", "Principle", ""],
     [["Design AI for containment", ["5", "Design AI for containment", ""], "teal"], ["Invest in resilience", ["6", "Resilience as much as prevention", ""], "teal"],
      ["Stay agile and stay informed", ["7", "Stay agile and informed", ""], "teal"]])
sec("t54", j(P[103], P[104]), "PART THIRTEEN", "The Course in Fourteen Sentences", "", [], size=110)
rows("t55", j(P[105], P[106], P[107], P[108], P[109]), "THE COURSE, 1 TO 5", "In one sentence each", ["Lecture", "Sentence", ""],
     [["One. Security means", ["1", "CIA; think like attackers", ""], "teal"], ["Two. The internet", ["2", "Add verification where trust was", ""], "teal"],
      ["Three. Cryptography", ["3", "Math holds; implementations fail", ""], "teal"], ["Four. Identity", ["4", "Identity is the new perimeter", ""], "teal"],
      ["Five. Most damage", ["5", "Patch and retire known flaws", ""], "teal"]])
rows("t56", j(P[110], P[111], P[112], P[113], P[114]), "THE COURSE, 6 TO 10", "In one sentence each", ["Lecture", "Sentence", ""],
     [["Six. Ransomware", ["6", "Monitoring, safe backups, a decision", ""], "teal"], ["Seven. People", ["7", "Processes beat flawless fakes", ""], "teal"],
      ["Eight. Nation-states", ["8", "You are a supply chain", ""], "teal"], ["Nine. A security program", ["9", "Owner, framework, plan, metrics", ""], "teal"],
      ["Ten. You don't know", ["10", "Test, then fix", ""], "teal"]])
rows("t57", j(P[115], P[116], P[117], P[118]), "THE COURSE, 11 TO 14", "In one sentence each", ["Lecture", "Sentence", ""],
     [["Eleven. AI makes", ["11", "AI speeds attacks; adds surface", ""], "coral"], ["Twelve. AI is also", ["12", "AI defends, if governed", ""], "teal"],
      ["Thirteen. Quantum", ["13", "Migrate to agile post-quantum", ""], "teal"], ["And fourteen", ["14", "Leave the old, govern trust, recover", ""], "amber"]])
sec("t58", j(P[119], P[120]), "PART FOURTEEN", "Questions to Keep Asking", "", [["stay useful for many years", "Useful for years"]], size=120)
take("t59", P[121], "KEEP ASKING", [["What are our crown jewels,", "text"], ["and where do they live today?", "text"]])
take("t60", P[122], "KEEP ASKING", [["A stolen password this afternoon:", "text"], ["what could it reach? Who'd notice?", "text"]])
take("t61", P[123], "KEEP ASKING", [["Systems down tomorrow:", "text"], ["how long to recover? Proven when?", "text"]])
take("t62", P[124], "KEEP ASKING", [["Who can move our money,", "text"], ["and what stops an impostor?", "text"]])
take("t63", P[125], "KEEP ASKING", [["Which outsiders and AI agents act inside,", "text"], ["and what's the worst each could do?", "text"]])
take("t64", P[126], "KEEP ASKING", [["What's still running", "text"], ["without security updates?", "text"]])
take("t65", P[127], "KEEP ASKING", [["The first hour of an incident:", "text"], ["what would we do? Whom would we call?", "text"]])
take("t66", P[128], "KEEP ASKING", [["What have we learned", "text"], ["from our near misses?", "text"]], [["free lessons", "Treat them as free lessons"]])
take("t67", P[129], "KEEP ASKING", [["Who knows these risks best,", "text"], ["and are they heard?", "text"]])
take("t68", P[130], "KEEP ASKING", [["What are we assuming", "text"], ["that we haven't checked?", "text"]])
take("t69", j(P[131], P[132]), "THE QUESTION UNDERNEATH", [["Deliberate decisions,", "teal"], ["or defaults and inattention?", "coral"]])
sec("t70", j(P[133], P[134]), "PART FIFTEEN", "A Last Word", "", [["fluency", "Not fear. Fluency."]], size=150)
take("t71", P[135], "YOU KNOW THE LANGUAGE", [["Know which questions to ask,", "teal"], ["and what a good answer sounds like.", "text"]])
take("t72", P[136], "CONFIDENCE, TOO", [["A handful of disciplines", "text"], ["stop most attacks.", "teal"]])
bullets("t73", P[137], "MY FINAL REQUEST", "Small, concrete steps",
        [["Take one thing into your next leadership meeting", "Take one thing to your next meeting", "amber"], ["Schedule the tabletop exercise", "Schedule the tabletop exercise", "teal"],
         ["multi-factor authentication exceptions", "Ask IT about MFA exceptions", "teal"], ["post-quantum roadmap", "Ask a vendor for its PQC roadmap", "teal"]])
sec("t74", j(P[138], P[139]), "PART SIXTEEN", "Words to Know", "", [["final vocabulary", "Our final vocabulary"]], size=150)
words_to_know("v", list(range(140, 148)))
take("t75", P[148], "THANK YOU", [["Lead well. Stay curious.", "teal"], ["Verify through a trusted channel.", "amber"]])
take("t76", P[149], "LOCKS, KEYS, AND MACHINES THAT THINK", [["Goodbye.", "text"]])
finish()
