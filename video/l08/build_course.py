import sys; sys.path.insert(0, "..")
from scenekit import *
title("m01", j(P[1], sp(2, 0, 1)), 8, "Nation-States, Supply Chains, and the Cloud")
take("m02", sp(2, 1), "TODAY", [["A different adversary:", "text"], ["governments.", "coral"]], [["deep patience", "Big budgets, deep patience, bigger goals"]])
take("m03", P[3], "WHY SHOULD YOU CARE?", [["They reach targets through", "text"], ["the companies that serve them.", "amber"]],
     [["you're part of someone's supply chain", "You're in someone's supply chain"], ["changes your security responsibilities", "The cloud shifts responsibility, not removes it"]])
take("m04", P[4], "WHERE WE BEGIN", [["A half-second delay.", "teal"]])
sec("m05", P[5], "PART ONE", "Half a Second", "", [], size=150)
take("m06", P[6], "MARCH 2024 · ANDRES FREUND", [["SSH logins took", "text"], ["half a second too long.", "amber"]])
flow("m07", P[7], "HE DUG IN", "A backdoor in XZ Utils",
     [["Freund didn't shrug", "Curious", "didn't shrug"], ["XZ Utils", "XZ Utils", "compression library"], ["hidden in files that looked like test data", "Hidden", "in \"test data\""], ["remotely run commands", "Backdoor", "remote commands, no login"]])
take("m08", P[8], "THE STAKES", [["Weeks from a skeleton key", "coral"], ["to a vast number of servers.", "text"]])
flow("m09", P[9], "HOW IT GOT THERE", "Two years of patient trust-building",
     [["one volunteer", "One volunteer", "burned out"], ["Jia Tan", "\"Jia Tan\"", "helpful contributor"], ["sock puppets", "Sock puppets", "pressure to hand over"], ["inserted the backdoor", "Co-maintainer", "inserts backdoor"]])
take("m10", j(P[10], P[11]), "WHO WAS JIA TAN?", [["Nobody knows.", "text"], ["Caught by one engineer's curiosity.", "teal"]], [["state intelligence service", "Many suspect a state intelligence service"]])
sec("m11", P[12], "PART TWO", "Advanced Persistent Threats", "", [], size=120)
rows("m12", j(P[13], P[14]), "APT", "Advanced persistent threat", ["Word", "Meaning", ""],
     [["Advanced, because", ["Advanced", "Sophisticated tools, even zero-days", ""], "coral"], ["Persistent, because", ["Persistent", "Patient; stay for months or years", ""], "coral"],
      ["And threat, because", ["Threat", "Organized, often government-directed", ""], "coral"]])
rows("m13", P[15], "THE NAMES", "Microsoft's weather system", ["Name", "Assessed country", ""],
     [["named Typhoon", ["Typhoon", "China", ""], "coral"], ["Russia is Blizzard", ["Blizzard", "Russia", ""], "violet"], ["Iran is Sandstorm", ["Sandstorm", "Iran", ""], "amber"],
      ["North Korea is Sleet", ["Sleet", "North Korea", ""], "teal"]], footer=[["Fancy Bear and Cozy Bear", "Also: APT29, Fancy Bear, Cozy Bear, Panda", "muted"]])
cards("m14", j(P[16], P[17], P[18], P[19], P[20], P[21]), "WHAT THEY WANT", "Five things",
      [["Espionage:", "Espionage", "secrets", "teal"], ["Intellectual property:", "Intellectual property", "designs, research", "amber"], ["Pre-positioning:", "Pre-positioning", "for a future conflict", "coral"],
       ["Disruption and sabotage:", "Sabotage", "Stuxnet, NotPetya", "coral"], ["And revenue:", "Revenue", "North Korea's crypto theft", "violet"]], cols=3)
take("m15", P[22], "ATTRIBUTION", [["Who did it? Notoriously hard.", "text"], ["Doubt instant attributions.", "amber"]], [["false clues", "Stolen infrastructure, borrowed tools, false clues"]])
sec("m16", j(P[23], P[24]), "PART THREE", "Stuxnet: Code That Broke Machines", "", [["arrival of cyberweapons", "The first cyberweapon"]], size=100)
take("m17", P[25], "2010 · BELARUS", [["Computers in Iran kept rebooting.", "text"], ["The most sophisticated malware yet.", "coral"]])
flow("m18", P[26], "NATANZ", "Breaking centrifuges, quietly",
     [["programmable logic controllers", "PLCs", "Siemens controllers"], ["a very specific configuration", "Exact target", "else: dormant"], ["changed the speed of the centrifuges", "Speed changes", "physical damage"], ["replayed recordings of normal sensor readings", "Fake readings", "screens looked fine"]])
cards("m19", j(P[27], P[28]), "HOW IT GOT IN", "Across an air gap",
      [["several zero-day vulnerabilities", "Several zero-days", "", "coral"], ["via USB drives", "USB drives", "", "amber"], ["air-gapped", "Air-gapped site", "", "teal"],
       ["United States and Israel", "Attributed: U.S. and Israel", "", "muted"]], cols=4)
num("m20", P[29], "THREE LESSONS", "What Stuxnet taught", "Lesson",
    [["cyberattacks can cause physical destruction", "Cyberattacks can destroy physical things", "coral"], ["air gaps", "Air gaps help, but can be bridged", "amber"],
     ["an integrity attack", "Integrity attacks: lying to the humans", "coral"]])
sec("m21", P[30], "PART FOUR", "When Computers Run the Physical World", "", [], size=94)
cards("m22", P[31], "OT AND ICS", "Operational technology",
      [["operational technology", "Operational technology", "Computers that run physical processes.", "teal"], ["factory production lines", "Production lines", "", "muted"],
       ["water treatment", "Water, power, pipelines", "", "muted"], ["medical devices", "Medical devices", "", "muted"]])
compare("m23", P[32], "DIFFERENT PRIORITIES", "Office IT vs. the plant floor",
        [["confidentiality often comes first", "Office IT", "confidentiality first", "teal"], ["availability and safety come first", "OT", "availability and safety first", "amber",
          [["runs for decades", "Runs for decades, rarely updated"], ["quietly become false", "\"Never connected\": no longer true"]]]])
flow("m24", P[33], "UKRAINE", "Grids taken down",
     [["December of twenty fifteen", "Dec 2015", "Sandworm: power out"], ["hundreds of thousands of people", "Hundreds of thousands", "in the dark"], ["did it again in twenty sixteen", "2016", "automated malware"]])
take("m25", P[34], "IF YOU HAVE EQUIPMENT ON A FLOOR", [["Segment OT from office and internet.", "text"], ["Lock down vendor remote access.", "amber"]], [["Colonial Pipeline", "Colonial shut down OT over office IT"]])
sec("m26", j(P[35], P[36]), "PART FIVE", "SolarWinds: Poison in the Update", "", [["supply chain risk a boardroom topic", "Supply chain hits the boardroom"]], size=110)
flow("m27", P[37], "DECEMBER 2020", "FireEye finds the source",
     [["had itself been breached", "FireEye breached", "tools stolen"], ["a routine software update", "Traced to an update", "SolarWinds Orion"], ["ran with high privileges", "High privileges", "sees everything"]])
flow("m28", P[38], "THE BUILD", "Signed, and poisoned",
     [["inserted malicious code", "Build hijacked", "code inserted"], ["properly digitally signed", "Properly signed", "after insertion"], ["the signatures checked out", "Customers install", "trusted"]],
     footer=[["not that it's good", "A signature proves who, not that it's good", "amber"]])
flow("m29", j(P[39], P[40]), "DISCIPLINED", "18,000 infected, ~100 chosen",
     [["About eighteen thousand organizations", "~18,000", "installed it"], ["dormant for about two weeks", "Dormant", "two weeks"], ["around a hundred", "~100 chosen", "Treasury, Commerce, DHS"], ["Cozy Bear", "Russia's SVR", "APT29"]])
take("m30", P[41], "HOW IT WAS CAUGHT", [["A new MFA device on an account,", "text"], ["noticed and questioned.", "teal"]])
sec("m31", j(P[42], P[43]), "PART SIX", "The Many Faces of Supply Chain Attacks", "", [["nearly half of breaches", "Nearly half of breaches involve a third party"]], size=90)
rows("m32", j(P[44], P[45], P[46], P[47]), "VARIETIES", "Ways in through trust", ["Kind", "Example", ""],
     [["Poisoned software updates", ["Poisoned updates", "SolarWinds; 3CX, a chain of two", ""], "coral"], ["Compromised open-source components", ["Open source", "XZ; look-alike packages", ""], "coral"],
      ["Managed service providers", ["IT providers", "Kaseya", ""], "coral"]])
rows("m33", j(P[48], P[49], P[50]), "VARIETIES", "And newer paths", ["Kind", "Example", ""],
     [["Software-as-a-service integrations", ["SaaS integrations", "Stolen tokens, hundreds of CRMs", ""], "coral"], ["And hardware", ["Hardware", "Components and firmware", ""], "amber"],
      ["The common thread is trust", ["Common thread", "Trust: manage it", ""], "teal"]])
sec("m34", j(P[51], P[52]), "PART SEVEN", "Living Off the Land, and Volt Typhoon", "", [], size=98)
compare("m35", P[53], "LIVING OFF THE LAND", "No malware to find",
        [["brought their own tools", "Then", "their own malware", "muted"], ["already present on the victim's systems", "Now", "your own admin tools", "coral", [["LOLBins", "LOLBins: abused built-in programs"]]]])
take("m36", P[54], "VOLT TYPHOON", [["Inside U.S. critical infrastructure,", "coral"], ["pre-positioned for a future conflict.", "text"]],
     [["communications, energy, water, and transportation", "Communications, energy, water, transport"]])
flow("m37", j(P[55], P[56]), "HIDING ITS TRACKS", "Small-business routers as cover",
     [["hijacked small office and home office routers", "Hijacked routers", "hundreds"], ["end-of-life devices", "End of life", "no updates"], ["court-authorized operation", "FBI removal", "early 2024"]],
     footer=[["someone else's weapon", "Your old equipment can be someone else's weapon", "coral"]])
take("m38", P[57], "SALT TYPHOON", [["Inside major telecom companies,", "coral"], ["even wiretap systems.", "text"]])
sec("m39", j(P[58], P[59]), "PART EIGHT", "Why Nation-States Care About Your Business", "", [], size=86)
num("m40", j(P[60], P[61], P[62], P[63], P[64]), "THE DIRECT ANSWER", "Five reasons", "Reason",
    [["you may be a stepping stone", "A stepping stone to your customers", "coral"], ["your equipment may be infrastructure", "Your equipment as their infrastructure", "coral"],
     ["valuable intellectual property", "Your intellectual property", "amber"], ["required to defend against them", "Required: CMMC for defense suppliers", "amber"],
     ["collateral damage", "Collateral damage", "coral"]])
take("m41", P[65], "THE GOOD NEWS", [["Fundamentals still work.", "teal"], ["Don't be the easy path.", "text"]], [["raise the odds of detection", "And raise the odds of detection"]])
sec("m42", j(P[66], P[67], P[68]), "PART NINE", "The Cloud: Someone Else's Computer", "", [["someone else's computer", "\"Just someone else's computer\""]], size=100)
rows("m43", P[69], "THREE FLAVORS", "Cloud computing", ["Type", "What you rent", ""],
     [["Infrastructure as a service", ["IaaS", "Raw computing: AWS, Azure, Google", ""], "teal"], ["Platform as a service", ["PaaS", "Pre-assembled building blocks", ""], "teal"],
      ["software as a service", ["SaaS", "Complete apps in a browser", ""], "amber"]])
take("m44", P[70], "IS IT MORE SECURE?", [["For most small businesses,", "text"], ["moving to the cloud is an upgrade.", "teal"]])
compare("m45", j(P[71], P[72]), "SHARED RESPONSIBILITY MODEL", "Of the cloud vs. in the cloud",
        [["security of the cloud", "Provider", "data centers, hardware, core", "teal"], ["security in the cloud", "You", "accounts, permissions, configs, data", "amber",
          [["the customer's misconfiguration", "Where most cloud breaches happen"]]]])
sec("m46", j(P[73], P[74]), "PART TEN", "What Goes Wrong in the Cloud", "", [], size=120)
cards("m47", j(P[75], P[76]), "1 · MISCONFIGURATION", "Open to anyone",
      [["A storage location set to public", "Public storage", "", "coral"], ["no authentication", "Open databases", "", "coral"], ["overly broad permissions", "Broad permissions", "", "coral"],
       ["Capital One", "Capital One, 2019", "100M+ people; $80M fine", "amber"]], cols=4)
rows("m48", j(P[77], P[78], P[79]), "2 TO 4", "Accounts, sprawl, connections", ["Failure", "What happens", ""],
     [["compromised accounts", ["Compromised accounts", "Snowflake: no second factor", ""], "coral"], ["shadow IT", ["Shadow IT / AI", "Tools IT doesn't know", ""], "amber"],
      ["over-connected integrations", ["Over-connected apps", "Broad, permanent access", ""], "amber"]])
take("m49", P[80], "5 · PROVIDERS FAIL TOO", [["A stolen Microsoft signing key", "coral"], ["opened senior officials' email.", "text"]], [["plan for the possibility", "Choose well, enable features, plan for a bad day"]])
bullets("m50", P[81], "THE CLOUD CHECKLIST", "Short and practical",
        [["multi-factor authentication on every cloud account", "MFA on every cloud account", "teal"], ["security features and logging", "Turn on security features and logs", "teal"],
         ["Review sharing settings", "Review sharing settings", "teal"], ["prune the connections", "Know your SaaS; prune connections", "amber"]])
sec("m51", j(P[82], P[83]), "PART ELEVEN", "Managing Third-Party Risk Without Drowning", "", [["proportionate approach", "A proportionate approach"]], size=84)
rows("m52", j(P[84], P[85]), "STEPS 1 AND 2", "List, then sort", ["Step", "Do", ""],
     [["make a list", ["1 · List", "Vendors with access, data, or uptime", ""], "teal"], ["sort them by risk", ["2 · Sort", "Admin access or sensitive data = top", ""], "amber"],
      ["coffee delivery service", ["Not", "The coffee delivery service", ""], "muted"]])
bullets("m53", P[86], "STEP 3", "A handful of good questions",
        [["Do you require multi-factor authentication", "Do your staff use MFA?", "teal"], ["How quickly do you patch", "How fast do you patch?", "teal"],
         ["How quickly will you notify us", "How fast will you tell us?", "teal"], ["SOC two", "Independent audit, like a SOC 2?", "amber"]])
rows("m54", j(P[87], P[88], P[89], P[90]), "STEPS 4 TO 7", "Contracts, access, exits", ["Step", "Do", ""],
     [["put it in the contract", ["4 · Contract", "Notification, security, insurance", ""], "teal"], ["control their access", ["5 · Access", "Minimal, MFA, on only when needed", ""], "teal"],
      ["offboard vendors", ["6 · Offboard", "Revoke, delete, disconnect", ""], "teal"], ["think about concentration", ["7 · Concentration", "Independent backup of critical data", ""], "amber"]])
sec("m55", j(P[91], P[92]), "PART TWELVE", "A Stepping Stone: A Scenario", "", [], size=120)
flow("m56", j(P[93], P[94]), "THE SETUP", "A machine shop in the way",
     [["a hundred and sixty employees", "Machine shop", "160 people"], ["shared file portal", "Shared portal", "and daily email"], ["aerospace manufacturer", "Aerospace customer", "the real target"]])
flow("m57", P[95], "QUIETLY", "No noise at all",
     [["missed a critical update", "Old firewall", "missed an update"], ["living off the land", "Own tools", "living off the land"], ["they read. For months", "Reading", "for months"]])
flow("m58", j(P[96], P[97]), "THE PAYLOAD", "A trusted email thread",
     [["from his real account", "Real account", "existing thread"], ["attaching an updated drawing", "\"Updated drawing\"", "with malware"], ["it gets opened", "Opened", "trusted supplier"], ["every drawing", "Plus", "every shared drawing"]])
take("m59", P[98], "THE PHONE CALL", [["\"You've been used", "coral"], ["to attack us.\"", "coral"]], [["federal investigators", "Investigators, lost revenue, legal exposure"]])
cards("m60", P[99], "WHAT WOULD HAVE HELPED", "Fundamentals",
      [["An updated firewall", "Updated firewall", "", "teal"], ["Multi-factor authentication on email", "MFA on email", "", "teal"], ["Endpoint detection", "EDR", "", "teal"],
       ["Logs, kept long enough", "Logs kept", "", "teal"], ["Segmentation", "Segmentation", "", "teal"], ["CMMC program", "Meet CMMC", "", "amber"]], cols=3)
take("m61", P[100], "THE KEY INSIGHT", [["Nobody was after them.", "text"], ["That was no protection at all.", "coral"]])
sec("m62", j(P[101], P[102]), "PART THIRTEEN", "Insiders, Revisited", "", [], size=130)
compare("m63", j(P[103], P[104]), "INSIDER THREAT", "Dramatic and everyday",
        [["recruited, coerced, or planted", "State-linked", "planted or recruited", "coral"], ["less dramatic and more common", "Everyday", "customer lists, uploads, mistakes", "amber"]])
take("m64", j(P[105], P[106]), "THE DEFENSES", [["Least privilege, fast offboarding, monitoring.", "text"], ["Controls protect honest people too.", "teal"]])
sec("m65", j(P[107], P[108]), "PART FOURTEEN", "A Vendor Contract Checklist", "", [["ask your lawyer", "For your lawyer"]], size=120)
rows("m66", j(P[109], P[110], P[111], P[112]), "CONTRACT TERMS 1 TO 4", "Ask for these", ["#", "Term", ""],
     [["security incident notification", ["1", "Notify us within 24–72 hours", ""], "teal"], ["Second, security standards", ["2", "Named controls; yearly SOC 2", ""], "teal"],
      ["Third, access limits", ["3", "Individual MFA accounts only", ""], "teal"], ["Fourth, subcontractors", ["4", "Disclose and bind subcontractors", ""], "teal"]])
rows("m67", j(P[113], P[114], P[115], P[116]), "CONTRACT TERMS 5 TO 8", "And these", ["#", "Term", ""],
     [["data location and use", ["5", "Where data lives; no AI training", ""], "teal"], ["data return and deletion", ["6", "Return and delete at the end", ""], "teal"],
      ["insurance and liability", ["7", "Insurance; know the liability cap", ""], "amber"], ["the right to ask", ["8", "The right to ask for evidence", ""], "teal"]])
take("m68", P[117], "EITHER WAY", [["Small vendors negotiate;", "text"], ["the exercise starts the right conversation.", "teal"]])
sec("m69", j(P[118], P[119]), "PART FIFTEEN", "In the Boardroom", "", [["bring this home", "Bringing it home"]], size=150)
take("m70", j(P[120], P[121]), "THE CENTRAL LESSON", [["Your security depends on others,", "text"], ["and theirs depends on you.", "amber"]])
take("m71", P[122], "QUESTION 1 OF 8", [["Are we part of a", "text"], ["sensitive supply chain?", "text"]], [["are we meeting them", "What do our contracts require? Are we meeting it?"]])
take("m72", P[123], "QUESTION 2 OF 8", [["What IP would a competitor", "text"], ["or foreign state value?", "text"]])
take("m73", P[124], "QUESTION 3 OF 8", [["Do we have OT? Is it segmented,", "text"], ["and is vendor access controlled?", "text"]])
take("m74", P[125], "QUESTION 4 OF 8", [["End-of-life routers or firewalls", "text"], ["that could be hijacked?", "text"]])
take("m75", P[126], "QUESTION 5 OF 8", [["Critical vendors listed, sorted,", "text"], ["asked, and contracted?", "text"]])
take("m76", P[127], "QUESTION 6 OF 8", [["MFA, logging, security features", "text"], ["on for every cloud service?", "text"]])
take("m77", P[128], "QUESTION 7 OF 8", [["Which SaaS apps do we", "text"], ["actually use?", "text"]])
take("m78", P[129], "QUESTION 8 OF 8", [["If our main cloud provider vanished", "text"], ["for a week, what then?", "text"]], [["independent copy", "An independent copy of critical data?"]])
sec("m79", j(P[130], P[131]), "PART SIXTEEN", "Lecture in Review", "", [["five big ideas", "Five big ideas"]], size=130)
num("m80", j(P[132], P[133], P[134], P[135], P[136]), "LECTURE IN REVIEW", "Five big ideas", "Idea",
    [["First, nation-states", "States reach targets through suppliers"], ["Second, supply chain attacks", "Supply chain attacks exploit trust"],
     ["Third, sophisticated attackers", "They live off the land and hijack old gear"], ["Fourth, the cloud", "Cloud: your configs and accounts are yours"],
     ["And fifth, third-party risk", "Manage vendor risk proportionately"]])
take("m81", P[137], "DO ONE THING THIS WEEK", [["List your ten most critical vendors", "amber"], ["and mark access and sensitive data.", "amber"]])
sec("m82", j(P[138], P[139]), "PART SEVENTEEN", "Words to Know", "", [["today's vocabulary", "Today's vocabulary"]], size=150)
words_to_know("v", list(range(140, 157)))
bullets("m83", P[157], "NEXT: LECTURE 9", "Running a security program",
        [["the frameworks that organize the work", "Frameworks and layered controls", "teal"], ["backups that actually survive ransomware", "Backups that survive ransomware", "teal"],
         ["security operations center", "An outsourced security operations center", "teal"], ["what to spend", "Insurance and what to spend", "amber"]])
take("m84", P[158], "THANK YOU FOR LISTENING", [["See you in Lecture 9.", "teal"]])
finish()
