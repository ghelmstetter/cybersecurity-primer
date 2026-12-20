import sys; sys.path.insert(0, "..")
from scenekit import *
title("n01", j(P[1], sp(2, 0, 1)), 9, "Defense in Depth: Running a Security Program")
take("n02", sp(2, 1), "AFTER EIGHT LECTURES OF ATTACKS", [["So many ways in.", "coral"], ["How can a small company cover them all?", "text"]])
take("n03", P[3], "TODAY'S ANSWER", [["The most practical lecture.", "text"], ["Take this one to your leadership.", "amber"]],
     [["the frameworks that organize the work", "Frameworks, layers, zero trust"], ["backups that actually survive ransomware", "Backups, detection, incident plans"], ["how cyber insurance works", "Insurance, compliance, budget, metrics"]])
take("n04", P[4], "WHERE WE BEGIN", [["A tale of two companies.", "teal"]])
sec("n05", j(P[5], P[6]), "PART ONE", "Same Night, Different Mornings", "", [["composite", "A composite of real incidents"]], size=110)
cards("n06", P[7], "TWO DISTRIBUTORS", "Same city, same attack",
      [["family-owned distributors", "Two distributors", "Family-owned, ~200 employees, similar revenue.", "teal"], ["same kind of remote access system", "Same remote access", "", "muted"],
       ["same ransomware affiliate", "Same affiliate", "", "coral"], ["same vulnerability", "Same vulnerability", "", "coral"]])
flow("n07", sp(8, 0, 4), "COMPANY ONE", "Someone was watching",
     [["log into the backup server", "3 a.m.", "admin hits backups"], ["flags the unusual behavior", "EDR flags it", ""], ["sees the alert within minutes", "Analyst", "within minutes"], ["isolate the affected computers", "Isolated", "spread stopped"]])
take("n08", sp(8, 4), "COMPANY ONE · MONDAY", [["Running normally.", "teal"], ["Cost: a weekend and some fees.", "text"]], [["rehearsed six months earlier", "A rehearsed plan, activated"]])
flow("n09", sp(9, 0, 7), "COMPANY TWO", "Nobody was watching",
     [["nobody is watching", "All weekend", "unwatched"], ["they wipe it", "Backups wiped", "same password"], ["two hundred gigabytes", "200 GB stolen", ""], ["launch the ransomware", "Monday 4 a.m.", "ransomware"]])
flow("n10", sp(9, 7), "COMPANY TWO · AFTERMATH", "Sold at a discount",
     [["It takes a day", "No plan", "a day to find help"], ["one point two million dollars", "$1.2M demand", ""], ["only partly true", "Insurance doubt", "MFA \"partly true\""], ["sold at a steep discount", "Sold", "18 months later"]])
take("n11", P[10], "THE DIFFERENCE", [["Not luck. Not money.", "text"], ["A program.", "amber"]], [["a rehearsal", "Right controls, watching, backups, plan, rehearsal"]])
sec("n12", j(P[11], P[12]), "PART TWO", "Security Is a Business Risk with an Owner", "", [["governance", "Governance"]], size=90)
compare("n13", P[13], "WHO DECIDES WHAT", "Technical work vs. business decisions",
        [["running much of the technical work", "IT runs", "the technical work", "teal"], ["Those are business decisions", "Leadership decides", "risk, spend, disruption", "amber"]])
bullets("n14", P[14], "OWNERSHIP", "What good looks like",
        [["someone on your leadership team should own", "An executive owner", "teal"], ["at least quarterly", "A quarterly report", "teal"], ["agenda of leadership meetings", "On the agenda", "teal"],
         ["plain-language policy", "A short written policy", "teal"]])
take("n15", P[15], "VIRTUAL CISO (vCISO)", [["Rent part of a security chief.", "text"], ["One of the highest-value investments.", "amber"]], [["fifty to five hundred employees", "Especially at 50–500 employees"]])
sec("n16", j(P[16], P[17]), "PART THREE", "Frameworks: Organizing the Work", "", [["You don't need to invent", "Don't start from scratch"]], size=110)
take("n17", P[18], "NIST CYBERSECURITY FRAMEWORK 2.0", [["Six functions.", "text"], ["Worth memorizing.", "teal"]])
rows("n18", j(P[19], P[20], P[21], P[22], P[23], P[24]), "THE SIX FUNCTIONS", "Govern to Recover", ["Function", "Means", ""],
     [["Govern:", ["Govern", "Strategy, roles, oversight", ""], "violet"], ["Identify:", ["Identify", "Inventory and risks", ""], "teal"], ["Protect:", ["Protect", "MFA, patching, backups", ""], "teal"],
      ["Detect:", ["Detect", "Logging and monitoring", ""], "amber"], ["Respond:", ["Respond", "The incident plan", ""], "amber"], ["And Recover:", ["Recover", "Restore and improve", ""], "amber"]])
take("n19", P[25], "RATE YOURSELF 1 TO 5", [["Most small businesses are weakest in", "text"], ["Detect, Respond, Recover.", "amber"]])
take("n20", P[26], "CIS CONTROLS", [["A prioritized to-do list.", "text"], ["Start with Implementation Group 1.", "teal"]], [["essential cyber hygiene", "IG1: \"essential cyber hygiene\""]])
sec("n21", j(P[27], P[28]), "PART FOUR", "Risk Management in Practice", "", [], size=120)
rows("n22", P[29], "RISK REGISTER", "A short spreadsheet", ["Risk", "Likelihood / impact", ""],
     [["ransomware disrupts operations", ["Ransomware", "Medium / high", ""], "coral"], ["vendor payment fraud", ["Payment fraud", "High / medium", ""], "coral"],
      ["cloud misconfiguration", ["Cloud exposure", "Low / high", ""], "amber"], ["reduce, transfer, avoid, or accept", ["Decision", "Reduce, transfer, avoid, accept", ""], "teal"]])
take("n23", P[30], "ITS VALUE", [["Not precision:", "text"], ["explicit, documented decisions.", "teal"]], [["four hundred thousand dollars", "\"Accept, and isolate it\" beats \"never knew\""]])
take("n24", P[31], "RISK APPETITE", [["How much risk will we accept?", "text"], ["Leadership should say.", "amber"]])
sec("n25", j(P[32], P[33], P[34]), "PART FIVE", "Defense in Depth", "", [["one will fail", "One will fail"]], size=140)
rows("n26", j(P[35], P[36], P[37], P[38]), "ONE PHISHING EMAIL", "Layers 1 to 4", ["Layer", "Catches it", ""],
     [["Layer one", ["1", "Email filtering", ""], "teal"], ["Layer two", ["2", "Trained people report it", ""], "teal"], ["Layer three", ["3", "Phishing-resistant MFA", ""], "teal"],
      ["Layer four", ["4", "Conditional access", ""], "teal"]])
rows("n27", j(P[39], P[40], P[41], P[42]), "ONE PHISHING EMAIL", "Layers 5 to 8", ["Layer", "Catches it", ""],
     [["Layer five", ["5", "EDR isolates the laptop", ""], "teal"], ["Layer six", ["6", "Least privilege, segmentation", ""], "teal"], ["Layer seven", ["7", "SOC monitoring", ""], "teal"],
      ["Layer eight", ["8", "Immutable backups", ""], "amber"]])
take("n28", P[43], "MANY IMPERFECT WALLS", [["To succeed, an attack must beat", "text"], ["every layer.", "amber"]])
sec("n29", j(P[44], P[45]), "PART SIX", "Zero Trust", "", [["design philosophy", "A philosophy, not a product"]], size=160)
compare("n30", j(P[46], P[47]), "NEVER TRUST, ALWAYS VERIFY", "Castle vs. zero trust",
        [["castle-and-moat model", "Castle and moat", "inside = trusted", "muted"], ["never trust, always verify", "Zero trust", "every request verified", "teal"]])
rows("n31", j(P[48], P[49], P[50]), "THREE PRINCIPLES", "Zero trust", ["Principle", "In practice", ""],
     [["verify explicitly", ["Verify explicitly", "User, device, location, oddities", ""], "teal"], ["use least privilege access", ["Least privilege", "Only what's needed, only as long", ""], "teal"],
      ["assume breach", ["Assume breach", "Segment, encrypt, monitor", ""], "amber"]])
compare("n32", P[51], "FOR YOUR SIZE", "A direction, not a project",
        [["traditional VPNs", "VPN", "puts you on the whole network", "muted"], ["zero trust network access", "ZTNA", "only specific apps", "teal",
          [["Identity becomes the main control point", "Identity is the control point"], ["Device health", "Device health counts"]]]],
        footer=[["pronounced \"sassy,\"", "SASE (\"sassy\"): ZTNA bundled with more", "muted"]])
take("n33", P[52], "THE QUESTION TO ASK", [["\"If this account were compromised,", "text"], ["what could the attacker reach?\"", "amber"]])
sec("n34", j(P[53], P[54]), "PART SEVEN", "Backups That Survive", "", [["most important control", "The most important control"]], size=130)
take("n35", P[55], "DESIGN FOR AN ATTACKER", [["Not just hardware failure:", "text"], ["attackers target backups.", "coral"]])
rows("n36", j(P[56], P[57]), "3-2-1-1-0", "The modern backup rule", ["Number", "Means", ""],
     [["at least three copies", ["3", "Copies of important data", ""], "teal"], ["two different types of storage", ["2", "Types of storage", ""], "teal"], ["one copy offsite", ["1", "Copy offsite", ""], "teal"],
      ["offline or immutable", ["1", "Offline or immutable copy", ""], "amber"], ["zero errors", ["0", "Errors on test restore", ""], "amber"]])
take("n37", j(P[58], P[59]), "IMMUTABLE", [["Can't be changed or deleted,", "text"], ["even by an administrator.", "amber"]], [["separate from your normal administrator credentials", "Separate backup credentials, strong MFA"]])
take("n38", P[60], "TESTING", [["A backup you haven't restored from", "text"], ["is a hope, not a plan.", "coral"]], [["test restoring a complete critical system", "Yearly: restore a whole system, and time it"]])
compare("n39", P[61], "RTO AND RPO", "Two numbers leadership should set",
        [["recovery time objective", "RTO", "how fast it must be back", "teal"], ["recovery point objective", "RPO", "how much data you can lose", "teal"]],
        footer=[["three days", "\"Four hours\" assumed; three days actual", "coral"]])
take("n40", j(P[62], P[63]), "THE SAAS TRAP", [["Cloud email and files", "text"], ["aren't automatically backed up for you.", "amber"]], [["third-party backup service", "Consider a separate SaaS backup"]])
sec("n41", j(P[64], P[65], P[66]), "PART EIGHT", "Detection: Who's Watching?", "", [["was anyone watching", "Was anyone watching?"]], size=120)
rows("n42", j(P[67], P[68], P[69]), "THE VOCABULARY", "Tools that see", ["Term", "What it does", ""],
     [["logging", ["Logging", "Records events", ""], "teal"], ["EDR, which", ["EDR", "Watches each device", ""], "teal"], ["XDR", ["XDR", "Connects endpoints, email, cloud", ""], "teal"],
      ["called a SIEM", ["SIEM", "Correlates logs; needs experts", ""], "amber"]])
rows("n43", P[70], "THE SOC", "People who watch", ["Term", "What it means", ""],
     [["security operations center", ["SOC", "Team watching around the clock", ""], "teal"], ["indicators of compromise", ["IOCs", "Clues of a breach", ""], "amber"],
      ["threat intelligence", ["Threat intel", "Who's attacking, how", ""], "teal"], ["threat hunting", ["Threat hunting", "Searching for hidden attackers", ""], "teal"]])
compare("n44", j(P[71], P[72]), "YOU CAN'T BUILD ONE", "So rent one",
        [["five or six skilled analysts", "Build", "5–6 analysts, 24/7", "muted"], ["Managed detection and response", "MDR", "a rented SOC, per device", "teal",
          [["managed security service provider", "MSSP: broader security services"]]]])
take("n45", P[73], "A CRUCIAL DISTINCTION", [["Your IT provider isn't necessarily", "text"], ["a security provider.", "amber"]], [["our tools send us emails", "Not \"our tools send us emails\""]])
take("n46", P[74], "THE BIGGEST GAP", [["Many have protection.", "text"], ["Very few have anyone watching.", "coral"]], [["EDR with an MDR service", "After MFA and backups: EDR + MDR"]])
sec("n47", j(P[75], P[76]), "PART NINE", "Incident Response: The Plan", "", [], size=120)
bullets("n48", j(P[77], P[78], P[79]), "THE PLAN", "Short, read, rehearsed",
        [["Who's on the response team", "The team, with personal phone numbers", "teal"], ["Who has authority", "Who decides what", "teal"]])
bullets("n49", j(P[80], P[81], P[82], P[83]), "THE PLAN, CONTINUED", "Calls, channels, scenarios",
        [["Who to call outside the company", "Outside calls: IR firm, insurer, lawyer, FBI", "teal"], ["incident response retainer", "An incident response retainer", "amber"],
         ["How you'll communicate", "A backup communication channel", "teal"], ["breach notification laws", "Lawyer early for notification laws", "teal"]])
flow("n50", P[84], "THE PHASES", "From preparation to lessons",
     [["Preparation", "Prepare", "before"], ["Detection and analysis", "Detect", "understand"], ["Containment, eradication, and recovery", "Contain", "remove, restore"], ["post-incident activity", "Learn", "don't skip it"]])
take("n51", P[85], "DIGITAL FORENSICS", [["What was accessed, and when?", "text"], ["Preserve the evidence.", "amber"]])
sec("n52", j(P[86], P[87]), "PART TEN", "Tabletop Exercises", "", [["most cost-effective preparation", "The most cost-effective preparation"]], size=140)
flow("n53", P[88], "HOW IT WORKS", "A scenario, then injects",
     [["presents a scenario", "Scenario", "\"Monday, 6 a.m....\""], ["The team discusses", "Discuss", ""], ["called injects", "Injects", "leak, reporter, backups"], ["forces decisions", "Decisions", ""]])
bullets("n54", P[89], "TWO TO THREE HOURS", "Gaps it reliably uncovers",
        [["nobody has the incident response firm's phone number", "Nobody has the IR firm's number", "coral"], ["the plan assumes email works", "The plan assumes email works", "coral"],
         ["shutting down the production line", "Unclear authority to shut down", "coral"], ["far longer than the business can tolerate", "Restores take far too long", "coral"]])
take("n55", P[90], "EVERY YEAR", [["Run a tabletop with your leaders,", "text"], ["and take part yourself.", "teal"]])
sec("n56", j(P[91], P[92]), "PART ELEVEN", "Cyber Insurance", "", [["widely misunderstood", "Widely misunderstood"]], size=150)
compare("n57", P[93], "WHAT IT COVERS", "First-party and third-party",
        [["First-party coverage", "First-party", "your own losses", "teal", [["business interruption", "Response, restoration, downtime"]]],
         ["Third-party coverage", "Third-party", "claims against you", "teal", [["sublimit", "Watch the fraud sublimit"]]]])
bullets("n58", P[94], "INSURERS NOW REQUIRE", "Common conditions",
        [["multi-factor authentication for email", "MFA on email, remote, admin", "teal"], ["endpoint detection and response", "EDR", "teal"], ["protected, tested backups", "Protected, tested backups", "teal"],
         ["security awareness training", "Patching and training", "teal"]])
take("n59", P[95], "THE CRITICAL WARNING", [["Answer applications accurately.", "coral"], ["Have IT review them first.", "text"]])
take("n60", j(P[96], P[97]), "EXCLUSIONS AND EXTRAS", [["Ask how state-backed attacks are treated.", "text"], ["Use the insurer's free services.", "teal"]], [["Merck fought its insurers", "Merck vs. insurers over NotPetya"]])
sec("n61", j(P[98], P[99]), "PART TWELVE", "Compliance: Necessary but Not Sufficient", "", [], size=96)
rows("n62", j(P[100], P[101], P[102], P[103]), "COMMON REQUIREMENTS", "Which apply to you?", ["Rule", "If you...", ""],
     [["PCI DSS", ["PCI DSS", "Accept payment cards", ""], "teal"], ["HIPAA", ["HIPAA", "Handle health information", ""], "teal"], ["SOC two report", ["SOC 2", "Sell to businesses", ""], "teal"],
      ["CMMC certification", ["CMMC", "Work with the DoD", ""], "teal"]])
rows("n63", j(P[104], P[105], P[106]), "MORE REQUIREMENTS", "And these", ["Rule", "If you...", ""],
     [["Safeguards Rule", ["FTC Safeguards", "Offer \"financial services\"", ""], "amber"], ["Securities and Exchange Commission", ["SEC", "Are public: 4 business days", ""], "amber"],
      ["state breach notification laws", ["State laws, GDPR", "Hold personal data", ""], "amber"]])
take("n64", P[107], "THE ESSENTIAL POINT", [["Compliance is necessary,", "text"], ["but it is not security.", "coral"]], [["a floor and a forcing function", "Use it as a floor"]])
sec("n65", j(P[108], P[109]), "PART THIRTEEN", "People, Partners, and Budget", "", [], size=120)
cards("n66", P[110], "THE REALISTIC MODEL", "A combination",
      [["An internal owner", "Internal owner", "", "teal"], ["An IT provider", "IT provider", "", "teal"], ["managed detection and response service", "MDR", "", "teal"],
       ["A virtual CISO", "Virtual CISO", "", "teal"], ["incident response firm on retainer", "IR retainer", "", "teal"], ["periodic outside testing", "Outside testing", "", "amber"]], cols=3)
take("n67", P[111], "HOW MUCH TO SPEND?", [["Start from your risk register.", "text"], ["A few controls cover most risk.", "teal"]], [["ten percent of their IT budget", "Surveys: often ~10% of IT budget"]])
rows("n68", sp(112, 0, 6), "PRIORITY ORDER", "Starting from little: 1 to 5", ["#", "Control", ""],
     [["First, multi-factor", ["1", "MFA everywhere", ""], "teal"], ["Second, protected", ["2", "Protected, tested backups", ""], "teal"],
      ["Third, payment", ["3", "Payment verification, dual control", ""], "teal"], ["Fourth, prompt patching", ["4", "Patching; replace end of life", ""], "teal"],
      ["Fifth, endpoint", ["5", "EDR with 24/7 monitoring", ""], "teal"]])
rows("n69", sp(112, 6), "PRIORITY ORDER", "6 to 10", ["#", "Control", ""],
     [["Sixth, an incident", ["6", "IR plan, retainer, tabletop", ""], "teal"], ["Seventh, security", ["7", "Training focused on reporting", ""], "teal"],
      ["Eighth, least", ["8", "Least privilege, offboarding", ""], "teal"], ["Ninth, segmentation", ["9", "Segmentation", ""], "teal"],
      ["And tenth", ["10", "Vendor list and contract terms", ""], "teal"]],
     footer=[["ahead of the great majority", "All ten done well: ahead of most", "amber"]])
sec("n70", j(P[113], P[114]), "PART FOURTEEN", "Measuring What Matters", "", [["quarterly security report", "A quarterly dashboard"]], size=130)
rows("n71", j(P[115], P[116], P[117], P[118], P[119]), "THE DASHBOARD", "Part one", ["Metric", "Goal", ""],
     [["protected by multi-factor", ["MFA coverage", "100%, exceptions tracked", ""], "teal"], ["covered by endpoint detection", ["EDR coverage", "Every device", ""], "teal"],
      ["Patch latency", ["Patch latency", "Days on internet-facing", ""], "teal"], ["end of life", ["End-of-life count", "With replacement dates", ""], "amber"],
      ["last successful test restore", ["Last full restore", "Vs. recovery time objective", ""], "amber"]])
rows("n72", j(P[120], P[121], P[122], P[123], P[124]), "THE DASHBOARD", "Part two", ["Metric", "Goal", ""],
     [["phishing report rate", ["Report rate", "Rising", ""], "teal"], ["people who've left", ["Leftover accounts", "Zero", ""], "teal"], ["Incidents in the period", ["Incidents", "And lessons", ""], "teal"],
      ["risk register", ["Risk register", "Progress on top items", ""], "teal"]], footer=[["one-page report", "One page, quarterly", "amber"]])
sec("n73", j(P[125], P[126]), "PART FIFTEEN", "Seven Common Mistakes", "", [["Avoiding them", "Avoid these first"]], size=140)
num("n74", j(P[127], P[128], P[129], P[130]), "MISTAKES 1 TO 4", "Seen again and again", "Mistake",
    [["assuming the IT provider handles security", "Assuming the IT provider handles security", "coral"], ["buying tools without anyone to run them", "Tools nobody watches", "coral"],
     ["exceptions that become permanent", "Exceptions that never expire", "coral"], ["backups that share fate with production", "Backups that share fate", "coral"]])
rows("n75", j(P[131], P[132], P[133], P[134]), "MISTAKES 5 TO 7", "And the last three", ["#", "Mistake", ""],
     [["treating compliance as the finish line", ["5", "Compliance as the finish line", ""], "coral"], ["no plan for the first hour", ["6", "No plan for the first hour", ""], "coral"],
      ["security as a project instead of a habit", ["7", "A project, not a habit", ""], "coral"], ["fix them one at a time", ["Fix", "One at a time", ""], "teal"]])
sec("n76", j(P[135], P[136]), "PART SIXTEEN", "In the Boardroom: A Ninety-Day Plan", "", [["start on Monday", "Start Monday"]], size=110)
bullets("n77", P[137], "DAYS 1 TO 30", "Decide and confirm",
        [["Designate an executive owner", "Name an executive owner", "teal"], ["dashboard numbers", "Get the dashboard numbers", "teal"], ["close the exceptions", "MFA confirmed; exceptions closed", "teal"],
         ["Read your cyber insurance policy", "Payment rule; read the insurance", "amber"]])
bullets("n78", P[138], "DAYS 30 TO 60", "Backups, watching, access",
        [["immutable or offline", "Immutable, separate, test-restored backups", "teal"], ["round-the-clock monitoring", "EDR with 24/7 monitoring", "teal"],
         ["access review", "Access review", "teal"], ["end-of-life systems", "End-of-life list; critical vendors", "amber"]])
bullets("n79", j(P[139], P[140]), "DAYS 60 TO 90", "Plan and rehearse",
        [["short incident response plan", "IR plan and retainer", "teal"], ["run a tabletop exercise", "A tabletop exercise", "teal"], ["simple risk register", "A risk register", "teal"],
         ["first quarterly security review", "First quarterly review", "amber"]])
sec("n80", j(P[141], P[142]), "PART SEVENTEEN", "Lecture in Review", "", [["five big ideas", "Five big ideas"]], size=130)
num("n81", j(P[143], P[144], P[145], P[146], P[147]), "LECTURE IN REVIEW", "Five big ideas", "Idea",
    [["First, security", "Security needs an executive owner"], ["Second, frameworks", "Frameworks show where you're weak"],
     ["Third, defense in depth", "Layers and zero trust assume failure"], ["Fourth, the two capabilities", "Untouchable backups and 24/7 watching"],
     ["And fifth, preparation", "Preparation is cheap; improvisation isn't"]])
take("n82", P[148], "DO ONE THING THIS WEEK", [["Ask for the dashboard numbers.", "amber"], ["Then start the ninety-day plan.", "amber"]])
sec("n83", j(P[149], P[150]), "PART EIGHTEEN", "Words to Know", "", [["today's vocabulary", "Today's vocabulary"]], size=150)
words_to_know("v", list(range(151, 175)))
bullets("n84", P[175], "NEXT: LECTURE 10", "Ethical hacking",
        [["hiring ethical hackers to attack you", "Hiring hackers to attack you", "teal"], ["red teams, blue teams, and purple teams", "Red, blue, and purple teams", "amber"],
         ["what to do with the report", "Buying a test; using the report", "teal"], ["changing the economics of testing", "AI and the economics of testing", "amber"]])
take("n85", P[176], "THANK YOU FOR LISTENING", [["See you in Lecture 10.", "teal"]])
finish()
