import sys; sys.path.insert(0, "..")
from scenekit import *
title("s01", P[1], 13, "The Cryptographic Reckoning: Quantum & AI-Discovered Math")
compare("s02", P[2], "BACK TO LECTURE 3", "Public-key crypto rests on a belief",
        [["certain math problems are too hard to solve", "The belief", "some math is too hard", "teal"], ["two known threats", "Two threats", "", "coral",
          [["One is quantum computing", "Quantum computing"], ["cleverer mathematical method", "A cleverer method, human or machine"]]]])
take("s03", P[3], "DECEMBER 2, 2026 · NSA ADVISORY", [["Immediately accelerate the move", "text"], ["to post-quantum cryptography.", "amber"]],
     [["frontier AI companies", "Citing quantum, and AI discoveries"]])
take("s04", P[4], "TODAY", [["Quantum, AI, the new algorithms,", "text"], ["and what a business should do.", "teal"]], [["separate signal from noise", "Signal, separated from noise"]])
sec("s05", j(P[5], P[6]), "PART ONE", "Two Weeks in November", "", [["instructive", "How the advisory came about"]], size=120)
flow("s06", sp(7, 0, 6), "JULY 28, 2026", "AI cryptanalysis, first results",
     [["Claude Mythos Preview", "Mythos Preview", "unreleased model"], ["called HAWK", "HAWK", "signature candidate"], ["cut its security in half", "Security halved", "keys must double"], ["reduced-strength version of AES", "Reduced AES", "modest improvement"]])
take("s07", j(sp(7, 6), P[8]), "THE CAVEAT, AND THE SIGNAL", [["No production system affected.", "teal"], ["But AI can now do real cryptanalysis.", "amber"]],
     [["stress-test the candidates", "That's how it's supposed to work"]])
flow("s08", P[9], "MID-NOVEMBER", "Something bigger",
     [["rumors began circulating", "Rumors", "mid-November"], ["November sixteenth", "Nov 16", "shared privately"], ["November thirtieth", "Nov 30", "experts' assessment"], ["four mathematical papers", "Four papers", "AI-found, AI-proved"]])
flow("s09", P[10], "THE HEADLINE PAPER", "A new line of attack on lattices",
     [["a quantum algorithm", "Quantum algorithm", "for a future machine"], ["structured lattice problems", "Structured lattices", ""], ["ML-KEM and ML-DSA", "ML-KEM, ML-DSA", "the new standards"]])
take("s10", P[11], "THE CRUCIAL CAVEATS", [["\"Galactic\" at real key sizes.", "teal"], ["But confidence in lattices dipped.", "amber"]],
     [["much slower than existing attacks", "Slower than existing attacks at real sizes"], ["over-hyped", "Some called it over-hyped"], ["expected the attack to be improved upon", "Reviewers expect improvements"]])
cards("s11", P[12], "DECEMBER 2", "The government responds",
      [["National Security Agency, together with CISA", "NSA, CISA, ONCD", "Not an immediate threat, but accelerate now.", "amber"], ["Financial markets reacted", "Markets reacted", "", "muted"],
       ["cryptocurrency world", "Crypto alarmed", "", "coral"], ["\"post-AI cryptography.\"", "\"Post-AI cryptography\"", "", "teal"]])
compare("s12", P[13], "TWO CLOCKS", "The shift",
        [["a future machine", "Clock 1", "a quantum computer", "teal"], ["the pace of mathematical discovery", "Clock 2", "AI-accelerated math", "coral", [["nobody can schedule", "Nobody can schedule it"]]]])
sec("s13", j(P[14], P[15]), "PART TWO", "Back to the Hard Problems", "", [["refresh the foundation", "Refreshing the foundation"]], size=120)
compare("s14", j(P[16], P[17]), "TWO KINDS OF ENCRYPTION", "Symmetric vs. public-key",
        [["Symmetric encryption, like AES", "Symmetric", "one shared key; strong", "teal"], ["Public-key cryptography uses a key pair", "Public-key", "key pairs: exchange, signatures", "amber",
          [["every secure web connection", "Web, updates, VPNs, email, crypto"]]]])
rows("s15", P[18], "THE HARD PROBLEMS", "What public-key rests on", ["Algorithm", "Hard problem", ""],
     [["RSA rests on", ["RSA", "Factoring huge numbers", ""], "teal"], ["Diffie-Hellman and elliptic-curve", ["DH, elliptic curves", "Discrete logarithm", ""], "teal"],
      ["effectively impossible", ["Today", "Effectively impossible", ""], "teal"]])
take("s16", P[19], "IF THOSE PROBLEMS BECOME EASY", [["The public-key layer fails:", "coral"], ["recorded traffic read, signatures forged.", "text"]])
sec("s17", j(P[20], P[21]), "PART THREE", "What Is a Quantum Computer?", "", [["plain language", "In plain language"]], size=120)
compare("s18", j(P[22], P[23]), "BITS AND QUBITS", "A different kind of information",
        [["stores information in bits", "Bits", "0 or 1", "muted"], ["quantum bits, or qubits", "Qubits", "superposition, entanglement", "teal"]])
flow("s19", P[24], "\"ALL ANSWERS AT ONCE\" IS MISLEADING", "The real power: interference",
     [["you get one random answer", "Just look", "one random answer"], ["comes from interference", "Interference", "wrong paths cancel"], ["the right answer is very likely", "Measure", "right answer likely"], ["special mathematical structure", "Only some problems", "incl. public-key's"]])
cards("s20", P[25], "THE BIG CATCH", "Qubits are fragile",
      [["decoherence", "Decoherence", "Heat, vibration and stray fields destroy quantum states.", "coral"], ["frequent errors", "Frequent errors", "", "coral"],
       ["quantum error correction", "Error correction", "", "teal"], ["hasn't been done yet", "Not done yet", "", "amber"]])
cards("s21", P[26], "CRQC", "A cryptographically relevant quantum computer",
      [["no such machine is publicly known to exist", "None known yet", "", "teal"], ["early twenty-thirties to much later", "Early 2030s or later", "", "amber"],
       ["a few doubt it will ever be practical", "Some doubt it", "", "muted"], ["by twenty twenty-nine", "Google: migrate by 2029", "", "coral"]], cols=4)
sec("s22", j(P[27], P[28]), "PART FOUR", "Shor, Grover, and What Breaks", "", [["Two quantum algorithms", "Two algorithms define the threat"]], size=120)
compare("s23", j(P[29], P[30]), "TWO ALGORITHMS", "Break vs. weaken",
        [["Shor's algorithm", "Shor (1994)", "breaks RSA, DH, elliptic curves", "coral", [["Not weaken. Break.", "Not weaken. Break."]]],
         ["Grover's algorithm", "Grover (1996)", "halves symmetric key strength", "amber", [["simply to use longer keys", "Fix: AES-256, longer keys"]]]])
take("s24", P[31], "REMEMBER THIS", [["Public-key: catastrophic.", "coral"], ["Symmetric: mild. Use longer keys.", "teal"]])
sec("s25", j(P[32], P[33]), "PART FIVE", "Harvest Now, Decrypt Later", "", [["why is the NSA saying \"immediately\"", "Why \"immediately\"?"]], size=110)
flow("s26", j(P[34], P[35]), "HARVEST NOW, DECRYPT LATER", "Record today, read later",
     [["records encrypted data today", "Record", "traffic, stolen files"], ["simply stores it", "Store", "storage is cheap"], ["decrypt it all, retroactively", "Decrypt", "once crypto breaks"]],
     footer=[["remain valuable for decades", "Some secrets stay valuable for decades", "amber"]])
rows("s27", P[36], "MOSCA'S INEQUALITY", "Three numbers", ["Number", "Question", ""],
     [["Call that its shelf life", ["Shelf life", "Years data must stay secret", ""], "teal"], ["migrate your systems", ["Migration", "Years to migrate", ""], "teal"],
      ["or an equivalent mathematical break", ["Threat", "Years until it arrives", ""], "coral"], ["you're already too late", ["If 1 + 2 > 3", "Already too late", ""], "coral"]])
take("s28", P[37], "EXAMPLE", [["10 years secret + 5 to migrate = 15.", "text"], ["Threat in under 15? At risk.", "coral"]])
take("s29", P[38], "THE NUANCE", [["Mostly confidentiality, long-lived data,", "text"], ["sophisticated adversaries.", "amber"]],
     [["defense supply chains", "Defense, health, finance, legal, tech: act now"]])
flow("s30", P[39], "SIGNATURES", "A forward-looking danger",
     [["signatures can be forged", "Forged signatures", ""], ["fifteen or twenty years", "Long-lived device", "15–20 years"], ["push malicious firmware", "Malicious firmware", ""], ["costly hardware replacement", "Can't upgrade", "replace hardware"]])
sec("s31", P[40], "PART SIX", "The New Algorithms", "", [], size=140)
take("s32", P[41], "POST-QUANTUM CRYPTOGRAPHY (PQC)", [["New math, on ordinary computers,", "text"], ["that resists quantum attack.", "teal"]], [["It's not quantum technology", "Not quantum technology"]])
flow("s33", P[42], "NIST'S COMPETITION", "Attack each other's designs",
     [["In twenty sixteen", "2016", "open competition"], ["Dozens were submitted", "Dozens", "submitted"], ["weakened or broken outright", "Many broken", "over several rounds"], ["about an hour", "One laptop, an hour", "a finalist, 2022"]])
rows("s34", j(P[43], P[44], P[45], P[46]), "AUGUST 2024", "The first three standards", ["Standard", "Replaces", ""],
     [["ML-KEM, which stands", ["ML-KEM (Kyber)", "Key exchange", ""], "teal"], ["ML-DSA, Module-Lattice", ["ML-DSA (Dilithium)", "Signatures", ""], "teal"],
      ["And SLH-DSA", ["SLH-DSA", "Hash-based backup signatures", ""], "amber"]])
cards("s35", P[47], "MORE ON THE WAY", "Diversity by design",
      [["called Falcon", "Falcon-based", "signatures", "teal"], ["called HQC", "HQC", "non-lattice key backup", "teal"], ["the competition in which HAWK was a candidate", "More signatures", "where HAWK was", "amber"]], cols=3)
flow("s36", P[48], "WHAT'S A LATTICE?", "A grid in hundreds of dimensions",
     [["a sheet of graph paper", "Graph paper", "in 2D: easy"], ["hundreds of dimensions", "Hundreds of dims", "skewed grid"], ["find the nearest point", "Nearest point", "extraordinarily hard"], ["particular structured kind of lattice", "\"Module\" structure", "what the attack targets"]])
bullets("s37", P[49], "TRADE-OFFS", "Not free",
        [["much larger than elliptic-curve ones", "Keys and signatures 10x+ larger", "amber"], ["smart cards", "Strains small devices, protocols", "amber"],
         ["Performance is generally good", "Performance generally good", "teal"], ["Remember Heartbleed", "Newer: implementations still maturing", "coral"]])
sec("s38", j(P[50], P[51]), "PART SEVEN", "Already in Your Pocket: Hybrids", "", [["already protecting", "Already protecting you"]], size=110)
cards("s39", P[52], "ALREADY DEPLOYED", "Post-quantum in daily use",
      [["Signal added post-quantum protection", "Signal", "2023", "teal"], ["iMessage", "iMessage", "2024", "teal"], ["Chrome browser", "Chrome", "by default", "teal"], ["Cloudflare", "Cloudflare", "broadly enabled", "teal"]], cols=4)
compare("s40", P[53], "HYBRID CRYPTOGRAPHY", "Break both, or read nothing",
        [["a classic algorithm", "Classic", "covers a new-algorithm flaw", "teal"], ["a post-quantum algorithm", "Post-quantum", "covers a quantum computer", "teal"]],
        footer=[["unless both fail", "Covered unless both fail", "amber"]])
take("s41", P[54], "CRYPTO-AGILITY", [["Not just \"which algorithm is safe?\"", "text"], ["\"How fast can we change?\"", "amber"]],
     [["diverse designs", "Highest levels, diverse designs, fast swaps"]])
sec("s42", j(P[55], P[56]), "PART EIGHT", "The Second Clock: AI and Cryptanalysis", "", [], size=96)
compare("s43", j(P[57], P[58]), "TWO KINDS OF THREAT", "Visible vs. sudden",
        [["The threat has a trajectory", "Quantum hardware", "visible progress", "teal"], ["Mathematical breakthroughs are different", "Math breakthroughs", "sudden, no warning", "coral"]])
take("s44", P[59], "WHAT CHANGED IN 2026", [["AI contributes to cryptanalysis", "text"], ["at a pace no human community matches.", "coral"]], [["not all of them will publish", "Not every AI lab will publish"]])
take("s45", P[60], "THE BALANCED READING", [["Nothing deployed is broken.", "teal"], ["Keep migrating.", "text"]], [["CNSA two point oh", "CNSA 2.0 includes ML-KEM and ML-DSA"]])
num("s46", P[61], "THE RATIONAL RESPONSE", "Not panic, not paralysis", "Response",
    [["move off the algorithms we know are vulnerable", "Move off quantum-vulnerable algorithms"], ["use hybrids and diversity", "Hybrids and diversity"], ["build the agility", "Agility to change again"]])
take("s47", P[62], "THE HOPEFUL FLIP SIDE", [["AI can vet new algorithms", "teal"], ["before the world depends on them.", "text"]])
sec("s48", j(P[63], P[64]), "PART NINE", "The Policy Landscape", "", [["set the timeline", "What sets the timeline"]], size=130)
rows("s49", j(P[65], P[66], P[67]), "2022 TO 2024", "The foundations", ["Year", "Action", ""],
     [["national security memorandum", ["2022", "Memo + law: inventory, 2035 goal", ""], "teal"], ["Commercial National Security Algorithm Suite", ["2022", "CNSA 2.0: NSS quantum-safe by 2035", ""], "teal"],
      ["transition roadmap", ["2024", "NIST: retire vulnerable algorithms by 2035", ""], "teal"]])
rows("s50", P[68], "2026", "The pace accelerates", ["Who", "Deadline", ""],
     [["Department of War", ["Defense", "High-impact 2030; all by 2031", ""], "amber"], ["Executive Order fourteen four twelve", ["EO 14412", "Keys by 2030, signatures by 2031", ""], "amber"],
      ["Office of Management and Budget", ["OMB", "Operational requirements", ""], "amber"], ["contractor requirements", ["Contracts", "Rule proposed December 2026", ""], "coral"]])
bullets("s51", P[69], "THE NSA'S DEC 2 ACTIONS", "What it urged",
        [["inventorying cryptographic dependencies", "Inventory cryptography", "teal"], ["TLS one point three", "TLS 1.3, no classical fallback", "teal"],
         ["hardware roots of trust", "Quantum-safe firmware signing", "teal"], ["building CNSA two point oh requirements into acquisitions", "Build it into acquisitions", "amber"]])
take("s52", P[70], "NOT A FEDERAL CONTRACTOR?", [["The deadlines still reach you:", "text"], ["through your vendors and customers.", "amber"]])
sec("s53", j(P[71], P[72]), "PART TEN", "What a Small or Medium-Sized Business Should Do", "", [], size=86)
take("s54", P[73], "THE REASSURING PART", [["You won't implement it yourself.", "teal"], ["It arrives through vendors.", "text"]], [["can't be upgraded", "Your job: avoid un-upgradable equipment"]])
take("s55", j(P[74], P[75]), "THE TIMELINE FOR YOU", [["Anything in service in the early 2030s", "text"], ["should support post-quantum.", "amber"]])
rows("s56", P[76], "STEP 1", "Start a cryptographic inventory", ["Category", "Examples", ""],
     [["Your website and customer portals", ["Web", "Website, portals", ""], "teal"], ["Your VPN and remote access", ["Access", "VPN, email, cloud, SaaS", ""], "teal"],
      ["Certificates your company issues", ["Signing", "Certificates, firmware, payments", ""], "teal"], ["Long-lived devices and equipment", ["Long-lived", "Equipment lasting 10+ years", ""], "amber"]])
take("s57", P[77], "STEP 2", [["Classify data by shelf life.", "text"], ["Still harmful in 10–15 years?", "amber"]], [["consider whether you need to keep it at all", "Or don't keep it at all"]])
bullets("s58", P[78], "STEP 3", "Ask vendors for roadmaps",
        [["ML-KEM and ML-DSA, today", "ML-KEM and ML-DSA: today or when?", "teal"], ["Do you use hybrid approaches", "Hybrid approaches?", "teal"], ["Are your products crypto-agile", "Crypto-agile?", "teal"],
         ["can't answer these questions clearly", "Unclear answers: worry", "coral"]])
rows("s59", j(P[79], P[80]), "STEPS 4 AND 5", "Procurement and basics", ["Step", "Do", ""],
     [["put it in your procurement standards", ["4 · Procurement", "Require PQC or an upgrade path", ""], "teal"], ["Upgrade to TLS one point three", ["5 · Basics", "TLS 1.3, AES-256", ""], "teal"],
      ["retire end-of-life equipment", ["5 · Basics", "Update; retire end of life", ""], "teal"]])
take("s60", P[81], "STEP 6", [["Don't panic.", "text"], ["Don't buy snake oil.", "coral"]], [["quantum key distribution", "Quantum key distribution: not for most"]])
take("s61", P[82], "PERSPECTIVE", [["Your biggest risks are still", "text"], ["credentials, patches, ransomware, fraud.", "amber"]], [["run in the background", "Run PQC in the background"]])
sec("s62", j(P[83], P[84]), "PART ELEVEN", "Questions Business Leaders Ask", "", [], size=110)
rows("s63", j(P[85], P[86], P[87]), "FAQ", "Data, archives, gear", ["Question", "Short answer", ""],
     [["Is my data being decrypted right now", ["Decrypted now?", "Almost certainly not", ""], "teal"], ["re-encrypt my old backups", ["Re-encrypt backups?", "AES-256 is fine; fix short keys", ""], "teal"],
      ["replace my VPN or firewall", ["Replace VPN?", "Not yet; buy PQC next time", ""], "teal"]])
rows("s64", j(P[88], P[89], P[90]), "FAQ", "Web, logins, crypto", ["Question", "Short answer", ""],
     [["What about our website", ["Website?", "Ask your host; TLS 1.3", ""], "teal"], ["Are passwords and multi-factor authentication affected", ["Passwords, MFA?", "Fine; keep using passkeys", ""], "teal"],
      ["What about cryptocurrency", ["Cryptocurrency?", "A risk to monitor", ""], "amber"]])
rows("s65", j(P[91], P[92]), "FAQ", "QKD and cost", ["Question", "Short answer", ""],
     [["Is quantum key distribution the answer", ["QKD?", "No, for almost everyone", ""], "teal"], ["Will this cost a lot", ["Cost?", "Modest via normal cycles", ""], "teal"],
      ["custom software", ["Expensive cases", "Un-upgradable gear, custom code", ""], "amber"]])
sec("s66", j(P[93], P[94]), "PART TWELVE", "A Post-Quantum Timeline for a Company Your Size", "", [], size=80)
flow("s67", j(P[95], P[96], P[97]), "THE TIMELINE", "Spread over a few years",
     [["first half of twenty twenty-seven", "H1 2027", "owner, inventory, vendors"], ["into twenty twenty-eight", "2027–28", "enable PQC, replace gear"], ["From twenty twenty-eight to twenty thirty", "2028–30", "long tail, archives"]])
take("s68", P[98], "THROUGHOUT", [["With an inventory and an owner,", "text"], ["respond in weeks, not from scratch.", "teal"]])
sec("s69", j(P[99], P[100]), "PART THIRTEEN", "In the Boardroom", "", [["bring this home", "Bringing it home"]], size=150)
take("s70", P[101], "THE CENTRAL LESSON", [["Two clocks: quantum and AI math.", "coral"], ["A steady, agile migration.", "teal"]])
take("s71", j(P[102], P[103]), "QUESTION 1 OF 7", [["Who owns post-quantum readiness", "text"], ["in our company?", "text"]])
take("s72", P[104], "QUESTION 2 OF 7", [["A rough inventory of where we", "text"], ["depend on public-key cryptography?", "text"]])
take("s73", P[105], "QUESTION 3 OF 7", [["Which data must stay secret 10+ years,", "text"], ["and how is it protected?", "text"]])
take("s74", P[106], "QUESTION 4 OF 7", [["Have we asked critical vendors", "text"], ["for post-quantum roadmaps?", "text"]])
take("s75", P[107], "QUESTION 5 OF 7", [["Do procurement standards require", "text"], ["post-quantum support?", "text"]])
take("s76", P[108], "QUESTION 6 OF 7", [["Federal contractor or supply chain?", "text"], ["What do the rules require, and when?", "text"]])
take("s77", P[109], "QUESTION 7 OF 7", [["TLS 1.3 and strong symmetric encryption,", "text"], ["and retiring un-upgradable gear?", "text"]])
sec("s78", j(P[110], P[111]), "PART FOURTEEN", "Lecture in Review", "", [["five big ideas", "Five big ideas"]], size=130)
num("s79", j(P[112], P[113], P[114], P[115], P[116]), "LECTURE IN REVIEW", "Five big ideas", "Idea",
    [["First, quantum computers", "Quantum breaks public-key, not AES-256"], ["Second, the threat matters now", "Harvest now, decrypt later: act now"],
     ["Third, the replacements exist", "ML-KEM, ML-DSA exist, often hybrid"], ["Fourth, AI has added", "AI adds a second clock: agility matters"],
     ["And fifth, for a small", "Owner, inventory, vendors, procurement"]])
take("s80", P[117], "DO ONE THING THIS WEEK", [["Ask your top three vendors", "amber"], ["for their post-quantum roadmaps.", "amber"]])
sec("s81", j(P[118], P[119]), "PART FIFTEEN", "Words to Know", "", [["today's vocabulary", "Today's vocabulary"]], size=150)
words_to_know("v", list(range(120, 139)))
bullets("s82", P[139], "NEXT: THE FINAL LECTURE", "Where is this arms race going?",
        [["favor attackers or defenders", "Attackers or defenders?", "teal"], ["secure by default", "Secure by default?", "teal"], ["permanent instability", "Or permanent instability?", "coral"],
         ["where things might stabilize", "Where things might stabilize", "amber"]])
take("s83", P[140], "THANK YOU FOR LISTENING", [["See you in Lecture 14.", "teal"]])
finish()
import json as _j
_c = _j.load(open("course.json"))
for _s in _c["scenes"] if isinstance(_c, dict) else _c:
    if _s.get("term") == "CNSA two point oh": _s["term"] = "CNSA 2.0"
_j.dump(_c, open("course.json", "w"), indent=1)
