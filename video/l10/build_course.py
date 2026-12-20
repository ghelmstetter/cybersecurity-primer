import sys; sys.path.insert(0, "..")
from scenekit import *
title("p01", j(P[1], sp(2, 0, 1)), 10, "Hiring the Burglars: Penetration Testing and Red Teams")
take("p02", sp(2, 1), "THE OBVIOUS NEXT QUESTION", [["How do you know", "text"], ["any of it actually works?", "amber"]])
take("p03", P[3], "TODAY", [["Hire ethical hackers to attack you,", "text"], ["with permission.", "teal"]],
     [["the different kinds of tests", "Kinds of tests; scoping and buying"], ["red teaming and bug bounties", "Red teams and bug bounties"], ["artificial intelligence is changing", "How AI changes the economics"]])
take("p04", P[4], "WHERE WE BEGIN", [["Two men arrested in a courthouse", "text"], ["in the middle of the night.", "coral"]])
sec("p05", P[5], "PART ONE", "Arrested for Doing Their Jobs", "", [], size=110)
flow("p06", P[6], "SEPTEMBER 11, 2019 · ADEL, IOWA", "An alarm after midnight",
     [["responding to an alarm", "Alarm", "Dallas County courthouse"], ["called Coalfire", "Two testers", "from Coalfire"], ["They had a contract", "Contract", "and a letter"]])
flow("p07", j(P[7], P[8]), "THEN THE SHERIFF ARRIVED", "Whose building?",
     [["no authority to authorize", "No authority", "county building"], ["charged with burglary", "Arrested", "felony burglary"], ["charges to be dropped", "Dropped", "months later"], ["reached a settlement", "Settlement", "with the county"]])
take("p08", j(P[9], P[10]), "THE ONLY DIFFERENCE", [["Same techniques as criminals.", "text"], ["The difference: authorization.", "amber"]],
     [["Computer Fraud and Abuse Act", "Unauthorized access: a federal crime"], ["the agreement at the beginning", "The key document: the agreement first"]])
sec("p09", j(P[11], P[12]), "PART TWO", "What Penetration Testing Is", "", [["ethical hackers", "Authorized, simulated attack"]], size=120)
compare("p10", P[13], "THE KEY WORD: DEMONSTRATE", "A finding vs. a result",
        [["is a finding", "A finding", "\"server missing an update\"", "muted"], ["is a penetration test result", "A pen test result", "\"payroll in four hours\"", "coral"]])
cards("p11", P[14], "WHY INVITE ATTACKERS IN?", "A controlled punch",
      [["automated tools and internal staff miss", "Find what tools miss", "", "teal"], ["To test assumptions", "Test assumptions", "", "teal"], ["validate that controls work", "Validate controls", "", "teal"],
       ["PCI DSS", "Meet requirements", "", "amber"], ["a reality check", "A reality check", "", "amber"], ["A pen test is a controlled punch", "A controlled punch", "", "coral"]], cols=3)
sec("p12", j(P[15], P[16]), "PART THREE", "The Spectrum: From Scans to Red Teams", "", [["buying the wrong thing", "Don't buy the wrong thing"]], size=100)
rows("p13", j(P[17], P[18], P[19], P[20]), "LIGHTEST TO MOST INTENSE", "Four kinds of testing", ["Type", "Answers", ""],
     [["vulnerability scan", ["Scan", "Broad, fast, shallow", ""], "muted"], ["vulnerability assessment", ["Assessment", "What do we have? What matters?", ""], "teal"],
      ["Then the penetration test", ["Pen test", "What could an attacker actually do?", ""], "amber"], ["red team engagement", ["Red team", "Would we notice and respond?", ""], "coral"]])
take("p14", j(P[21], P[22]), "FOR MOST SMALL BUSINESSES", [["Frequent scanning, plus", "text"], ["a human pen test at least yearly.", "amber"]], [["vulnerability management", "All feeding vulnerability management"]])
sec("p15", j(P[23], P[24]), "PART FOUR", "Kinds of Penetration Tests", "", [], size=130)
rows("p16", j(P[25], P[26], P[27]), "NETWORK AND APPS", "Outside, inside, web", ["Test", "Asks", ""],
     [["An external network test", ["External", "What's exposed to the internet?", ""], "teal"], ["An internal network test", ["Internal", "From one laptop, how far?", ""], "coral"],
      ["A web application test", ["Web app", "Injection, access control, logic", ""], "teal"]],
     footer=[["matter of hours", "Often: employee to full admin in hours", "coral"]])
rows("p17", j(P[28], P[29], P[30], P[31]), "AND MORE", "Cloud, Wi-Fi, people, AI", ["Test", "Asks", ""],
     [["cloud configuration review", ["Cloud", "Misconfigurations, permissions", ""], "teal"], ["A wireless test", ["Wireless", "Is guest Wi-Fi really separate?", ""], "teal"],
      ["Social engineering tests", ["Social / physical", "Phishing, help desk, tailgating", ""], "amber"], ["AI applications", ["AI apps", "Prompt injection", ""], "violet"]])
sec("p18", j(P[32], P[33]), "PART FIVE", "Black Box, White Box, Gray Box", "", [["how much the testers know", "How much testers know"]], size=110)
rows("p19", j(P[34], P[35], P[36]), "THREE APPROACHES", "What testers start with", ["Box", "Knowledge", ""],
     [["In black box testing", ["Black box", "None: realistic, inefficient", ""], "muted"], ["In white box testing", ["White box", "Everything: thorough", ""], "teal"],
      ["Gray box testing", ["Gray box", "Partial: usually best value", ""], "amber"]])
take("p20", P[37], "THINK OF IT THIS WAY", [["Real attackers have unlimited time.", "text"], ["Your testers don't.", "amber"]])
sec("p21", j(P[38], P[39]), "PART SIX", "Scope and Rules of Engagement", "", [["in writing", "In writing, before anything"]], size=120)
compare("p22", j(P[40], P[41]), "SCOPE", "What may be touched",
        [["exactly what testers may and may not touch", "In and out", "systems, buildings, people", "teal"], ["systems you own", "Your authority", "only what you can authorize", "amber",
          [["their published policies", "Hosts and clouds have rules"]]]])
bullets("p23", P[42], "RULES OF ENGAGEMENT", "The agreed conditions",
        [["When will testing happen", "When? Which techniques?", "teal"], ["denial of service", "Denial of service? Usually not", "teal"],
         ["emergency contacts", "24/7 emergency contacts", "teal"], ["a real attacker is already in your network", "Real attacker found: stop, respond", "coral"]])
take("p24", P[43], "THE AUTHORIZATION LETTER", [["\"Get out of jail free\":", "text"], ["signed by someone with authority.", "amber"]], [["reachable by phone at all hours", "Someone reachable at all hours"]])
sec("p25", j(P[44], P[45]), "PART SEVEN", "How a Penetration Test Unfolds", "", [["anatomy of the ransomware attack", "Mirrors a real attack"]], size=110)
rows("p26", j(P[46], P[47], P[48]), "PHASES 1 TO 3", "Plan, learn, map", ["Phase", "What happens", ""],
     [["Phase one", ["1 · Planning", "Scope, rules, authorization", ""], "teal"], ["Phase two", ["2 · Recon", "OSINT: public sources", ""], "amber"],
      ["Phase three", ["3 · Scanning", "Map systems, ports, accounts", ""], "teal"]],
     footer=[["without touching a single one", "Leaders are startled how much is public", "amber"]])
rows("p27", j(P[49], P[50], P[51], P[52]), "PHASES 4 TO 7", "Break in, go deep, report", ["Phase", "What happens", ""],
     [["Phase four", ["4 · Exploit", "Actually get in", ""], "coral"], ["Phase five", ["5 · Post-exploit", "Escalate toward crown jewels", ""], "coral"],
      ["Phase six", ["6 · Report", "Findings and fixes", ""], "teal"], ["phase seven", ["7 · Remediate", "Fix and retest", ""], "amber"]])
take("p28", P[53], "MITRE ATT&CK", [["An encyclopedia of real", "text"], ["attacker techniques.", "teal"]], [["common language", "A common language for attackers and defenders"]])
sec("p29", j(P[54], P[55]), "PART EIGHT", "Four Hours to the Kingdom: A Scenario", "", [["depressingly familiar", "Depressingly familiar"]], size=110)
take("p30", P[56], "THE SETUP", [["120-person professional services firm.", "text"], ["One ordinary laptop. Gray box.", "teal"]])
flow("p31", P[57], "HOUR ONE", "The printer",
     [["It's flat", "Flat network", "everything visible"], ["default administrator password", "Default password", "printer admin page"], ["service account's credentials", "Service account", "credentials revealed"]])
flow("p32", j(P[58], P[59], P[60]), "HOURS TWO TO FOUR", "To the kingdom",
     [["administrator rights across the network", "Over-privileged", "admin everywhere"], ["extract cached credentials", "Cached credentials", "domain admin hash"], ["control every computer and account", "Domain admin", "email, files, backups"]])
take("p33", P[61], "NOBODY NOTICED", [["Legitimate admin tools.", "text"], ["No monitoring.", "coral"]])
bullets("p34", P[62], "THE STORY TELLS THE FIXES", "In priority order",
        [["change default passwords", "Change defaults; inventory devices", "teal"], ["fix the service account's privileges", "Fix the service account", "teal"],
         ["segment the network", "Separate admins; segment", "teal"], ["endpoint detection with monitoring", "Protect backups; add EDR + monitoring", "amber"]])
sec("p35", j(P[63], P[64]), "PART NINE", "Reading the Report", "", [["predictable structure", "A predictable structure"]], size=140)
rows("p36", j(P[65], P[66], P[67], P[68]), "THE STRUCTURE", "What's in a good report", ["Section", "For", ""],
     [["an executive summary", ["Executive summary", "You: read it carefully", ""], "amber"], ["an attack narrative", ["Attack narrative", "How weaknesses chain", ""], "coral"],
      ["detailed findings", ["Findings", "Severity in your context", ""], "teal"], ["appendices", ["Appendices", "For your IT team", ""], "muted"]])
take("p37", j(P[69], P[70]), "WATCH FOR", [["Scanner output with a cover page.", "coral"], ["And guard the report: it's a map in.", "text"]], [["positive findings", "Good reports say what worked too"]])
sec("p38", j(P[71], P[72]), "PART TEN", "Remediation and Retesting", "", [["don't fix much", "Many never fix much"]], size=130)
bullets("p39", j(P[73], P[74], P[75]), "THE REPORT IS THE BEGINNING", "Fix, find root causes, retest",
        [["an owner and a deadline", "An owner and deadline for each", "teal"], ["document the decision", "Document what you accept", "teal"], ["root causes, not just symptoms", "Fix root causes, not symptoms", "amber"],
         ["Then retest", "Then retest", "teal"]])
sec("p40", j(P[76], P[77]), "PART ELEVEN", "Red, Blue, and Purple", "", [["team colors", "The team colors"]], size=150)
rows("p41", j(P[78], P[79], P[80], P[81]), "THE TEAMS", "Attack, defend, together", ["Team", "Role", ""],
     [["The red team is", ["Red", "Emulates attackers", ""], "coral"], ["The blue team is", ["Blue", "Defenders: detect, respond", ""], "teal"],
      ["A purple team", ["Purple", "Together, tuning detection live", ""], "violet"]],
     footer=[["nine days", "\"Inside nine days; you never noticed\"", "amber"]])
compare("p42", j(P[82], P[83]), "TWO MORE TOOLS", "Decoys and safe rooms",
        [["the honeypot", "Honeypot", "a decoy no one should touch", "amber", [["high-confidence alarm", "Touched = high-confidence alarm"]]], ["a sandbox", "Sandbox", "run suspicious files safely", "teal"]])
sec("p43", j(P[84], P[85]), "PART TWELVE", "Bug Bounties and Responsible Disclosure", "", [["invite the whole world", "Invite the world to look"]], size=96)
flow("p44", j(P[86], P[87]), "THE SYSTEM", "Find, report, fix, publish",
     [["bug bounty program", "Bug bounty", "rewards for reports"], ["report it privately", "Private report", "to the vendor"], ["around ninety days", "~90 days", "to fix"], ["The publication after the fix", "Publish", "everyone learns"]])
take("p45", P[88], "FOR MOST SMALL BUSINESSES", [["Skip the bounty.", "text"], ["Publish a disclosure policy.", "teal"]], [["security dot t-x-t", "Plus a security.txt file"]])
take("p46", P[89], "THE RIGHT RESPONSE", [["\"Thank you. We're looking into it.\"", "teal"], ["Then fix it.", "text"]], [["threatening legal action", "Never threaten good-faith researchers"]])
sec("p47", j(P[90], P[91]), "PART THIRTEEN", "Buying a Penetration Test", "", [], size=120)
take("p48", P[92], "COST", [["A few thousand to ~$25,000", "amber"], ["for small and mid-sized businesses.", "text"]], [["far below that range", "Far cheaper? Probably a relabeled scan"]])
bullets("p49", j(P[93], P[94]), "CHOOSING A FIRM", "Ask these",
        [["Ask for a sample report", "A sample report", "teal"], ["who will actually do the testing", "Who tests? OSCP, CREST?", "teal"], ["references", "References and insurance", "teal"],
         ["grading its own homework", "Not your own IT provider", "amber"]])
take("p50", j(P[95], P[96]), "HOW OFTEN, AND PREPARING", [["At least yearly, and after big changes.", "text"], ["Tell monitoring, or agree a verify step.", "amber"]], [["Remember Iowa", "Remember Iowa"]])
sec("p51", j(P[97], P[98]), "PART FOURTEEN", "AI Joins the Testing Team", "", [], size=130)
compare("p52", j(P[99], P[100]), "AUTONOMOUS TESTING", "From once a year to continuous",
        [["three hundred sixty-four days untested", "Before", "one test a year", "muted"], ["AI-driven penetration testing", "Now", "AI agents at machine speed", "teal",
          [["XBOW", "XBOW topped a bug bounty board"]]]])
compare("p53", j(P[101], P[102]), "THE NUANCE", "A hybrid model",
        [["automated and AI-driven testing", "Machines", "breadth, frequency", "teal"], ["human-led testing", "Humans", "depth, logic, people", "amber"]],
        footer=[["fell sharply", "Reliance on AI-only testing fell in 2026", "muted"]])
take("p54", P[103], "THE FLIP SIDE", [["Attackers use the same tools.", "coral"], ["Test yourself first.", "text"]])
sec("p55", j(P[104], P[105]), "PART FIFTEEN", "A Week of Testing, From Your Side", "", [], size=100)
flow("p56", j(P[106], P[107]), "BEFORE", "Shape the test",
     [["a scoping call", "Scoping call", "3 weeks out"], ["your crown jewels and your real fears", "Your real fears", "aim the test"], ["statement of work", "Sign the rules", "with authority"], ["decide who needs to know", "Who knows", "code word"]])
flow("p57", j(P[108], P[109]), "DURING AND AFTER", "Calls, then the readout",
     [["you may notice very little", "Test week", "quiet"], ["call you immediately", "Critical call", "act now"], ["a readout meeting", "Readout", "tech + leadership"], ["what they would do next", "Ask", "what next, what worked"]])
take("p58", j(P[110], P[111]), "THEN IT'S UP TO YOU", [["Owners and deadlines within a week.", "text"], ["Make testers work harder each year.", "amber"]])
sec("p59", P[112], "PART SIXTEEN", "The Cost of Not Knowing", "", [], size=130)
take("p60", P[113], "PERSPECTIVE", [["Attackers test you for free, constantly.", "coral"], ["See the results in a report, not a ransom note.", "text"]])
sec("p61", j(P[114], P[115]), "PART SEVENTEEN", "In the Boardroom", "", [["bring this home", "Bringing it home"]], size=150)
take("p62", j(P[116], P[117]), "THE CENTRAL LESSON", [["You don't know your security", "text"], ["until someone tries to break it.", "amber"]])
take("p63", P[118], "QUESTION 1 OF 7", [["When were we last tested", "text"], ["by an independent firm?", "text"]], [["were the fixes retested", "Findings fixed? Fixes retested?"]])
take("p64", P[119], "QUESTION 2 OF 7", [["Regular vulnerability scans,", "text"], ["and who acts on them?", "text"]])
take("p65", P[120], "QUESTION 3 OF 7", [["What's in scope", "text"], ["for our next test?", "text"]], [["focused on payments and the help desk", "External, internal, social: payments, help desk"]])
take("p66", P[121], "QUESTION 4 OF 7", [["Scope signed by someone with authority,", "text"], ["with hosting providers' permission?", "text"]])
take("p67", P[122], "QUESTION 5 OF 7", [["Test detection too?", "text"], ["A purple team exercise?", "text"]])
take("p68", P[123], "QUESTION 6 OF 7", [["A vulnerability disclosure policy,", "text"], ["and a route for reports?", "text"]])
take("p69", P[124], "QUESTION 7 OF 7", [["AI-driven continuous testing", "text"], ["alongside human testing?", "text"]])
take("p70", P[125], "AND ONE MORE", [["Read the summary and narrative yourself.", "amber"], ["The value is in what you do after.", "text"]])
sec("p71", j(P[126], P[127]), "PART EIGHTEEN", "Lecture in Review", "", [["five big ideas", "Five big ideas"]], size=130)
num("p72", j(P[128], P[129], P[130], P[131], P[132]), "LECTURE IN REVIEW", "Five big ideas", "Idea",
    [["First, the only difference", "Authorization is the only difference"], ["Second, know what you're buying", "Scan vs. pen test vs. red team"],
     ["Third, the most valuable part", "The attack narrative shows the chain"], ["Fourth, the value of testing", "Value lies in remediation"],
     ["And fifth, testing", "Continuous AI testing plus human depth"]])
take("p73", P[133], "DO ONE THING THIS WEEK", [["When were we last tested,", "amber"], ["and were critical findings fixed?", "amber"]])
sec("p74", j(P[134], P[135]), "PART NINETEEN", "Words to Know", "", [["today's vocabulary", "Today's vocabulary"]], size=150)
words_to_know("v", list(range(136, 156)))
bullets("p75", P[156], "NEXT: LECTURE 11", "AI as weapon and target",
        [["flawless phishing and deepfakes", "Flawless phishing and deepfakes", "coral"], ["AI agents that carry out multi-stage attacks", "AI agents that attack on their own", "coral"],
         ["prompt injection, data poisoning", "Prompt injection and data poisoning", "amber"], ["carried out largely by AI", "The first large AI-run attack", "coral"]])
take("p76", P[157], "THANK YOU FOR LISTENING", [["See you in Lecture 11.", "teal"]])
finish()
