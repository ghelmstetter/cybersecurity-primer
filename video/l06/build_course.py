import sys; sys.path.insert(0, "..")
from scenekit import *
title("h01", j(P[1], sp(2, 0, 1)), 6, "Malware and the Ransomware Economy")
take("h02", sp(2, 1), "TODAY", [["The people who turn weaknesses", "text"], ["into money.", "amber"]])
take("h03", P[3], "THE MOST SERIOUS THREAT YOU FACE", [["Ransomware remains dominant", "coral"], ["for small and mid-sized businesses.", "text"]],
     [["the different kinds of malware", "The kinds of malware"], ["step by step", "How an attack unfolds"], ["criminal economy", "The economy behind it"], ["whether to pay", "Whether to pay"]])
take("h04", P[4], "WHERE WE BEGIN", [["The Friday before", "text"], ["a holiday weekend.", "teal"]])
sec("h05", P[5], "PART ONE", "The Friday Before the Fourth of July", "", [], size=96)
take("h06", P[6], "JULY 2, 2021", [["REvil launches one of the most", "text"], ["efficient attacks in cybercrime history.", "coral"]])
cards("h07", P[7], "THE TARGET", "Kaseya VSA",
      [["called VSA", "VSA", "Remote management for IT providers: one console for all their clients' computers.", "teal"], ["installing updates", "Updates", "", "muted"],
       ["deploying software", "Software", "", "muted"], ["administrator control over thousands of computers", "Admin over thousands", "", "coral"]])
flow("h08", P[8], "THE ATTACK", "The tool did its job",
     [["a zero-day vulnerability in VSA", "Zero-day", "in VSA"], ["dozens of managed service providers", "Providers hit", "dozens of servers"], ["push software out", "Pushed to clients", ""], ["disguised it as a routine update", "Ransomware", "dressed as an update"]])
cards("h09", P[9], "BY MONDAY", "800 to 1,500 businesses",
      [["Dental practices", "Dental, accounting", "", "coral"], ["local governments, schools", "Towns, schools", "", "coral"], ["several hundred stores", "Swedish grocery closed", "", "coral"],
       ["seventy million dollars", "$70M demand", "", "amber"]], cols=4)
take("h10", P[10], "THE AFTERMATH", [["A universal key, weeks later.", "teal"], ["The lost days were already lost.", "coral"]])
num("h11", P[11], "THREE LESSONS", "Hold onto these", "Lesson",
    [["strike when you're not watching", "They strike nights, weekends, holidays", "coral"], ["your IT provider's tools", "Your IT provider's tools are attack surface", "amber"],
     ["It's an industry", "Ransomware is an industry, built for scale", "coral"]])
sec("h12", j(P[12], P[13]), "PART TWO", "A Field Guide to Malware", "", [["functions rather than strict species", "Behaviors, not species"]], size=120)
rows("h13", j(P[14], P[15], P[16]), "HOW IT SPREADS", "Virus, worm, Trojan", ["Type", "Behavior", ""],
     [["A virus", ["Virus", "Rides legitimate files", ""], "teal"], ["A worm spreads by itself", ["Worm", "Spreads itself at machine speed", ""], "coral"],
      ["A Trojan horse", ["Trojan", "Disguised as something useful", ""], "amber"]])
rows("h14", j(P[17], P[18]), "WHAT IT STEALS", "Spies and stealers", ["Type", "Behavior", ""],
     [["Spyware secretly watches", ["Spyware", "Watches and reports", ""], "teal"], ["A keylogger", ["Keylogger", "Records every keystroke", ""], "teal"],
      ["An infostealer", ["Infostealer", "Sweeps passwords, cookies, wallets", ""], "coral"], ["personal or family computers", ["Where", "Often a family computer", ""], "amber"]])
rows("h15", j(P[19], P[20], P[21]), "HOW IT HIDES AND PHONES HOME", "Rootkits, backdoors, C2", ["Type", "Behavior", ""],
     [["A rootkit hides", ["Rootkit", "Hides deep in the OS", ""], "violet"], ["A backdoor is a hidden way", ["Backdoor", "A way back in", ""], "violet"],
      ["called command and control", ["C2", "Command and control server", ""], "coral"], ["A botnet is essentially", ["Botnet", "Many machines taking C2 orders", ""], "amber"]])
rows("h16", j(P[22], P[23], P[24], P[25]), "AND THE REST", "Destroy, mine, scare, drive by", ["Type", "Behavior", ""],
     [["A wiper", ["Wiper", "Destroys data permanently", ""], "coral"], ["Cryptojacking", ["Cryptojacking", "Mines crypto on your bill", ""], "amber"],
      ["Scareware", ["Scareware", "Fake alerts: \"call now\"", ""], "amber"], ["a drive-by download", ["Drive-by", "Infects on a visit; rarer now", ""], "teal"]])
sec("h17", j(P[26], P[27]), "PART THREE", "How Malware Gets In", "", [["a handful of main routes", "A handful of routes"]], size=130)
cards("h18", P[28], "ROUTE 1 · EMAIL", "Attachments and links",
      [["A malicious attachment", "Attachments", "Fake invoices, shipping notices, résumés.", "coral"], ["password-protected archives", "Locked archives", "", "amber"],
       ["legitimate cloud file-sharing services", "Trusted file shares", "", "amber"], ["calendar invites", "Invites, chat, texts", "", "amber"]])
flow("h19", P[29], "ROUTE 2 · FAKE DOWNLOADS", "Malvertising",
     [["search engine advertisements", "Search ad", "for free software"], ["convincing fake download site", "Fake site", "looks real"], ["along with a Trojan", "Installs + Trojan", "infostealer or foothold"]])
flow("h20", P[30], "A COMMON TRICK", "Fake update, fake \"verify you're human\"",
     [["legitimate website that's been compromised", "Real site", "compromised"], ["your browser is out of date", "Pop-up", "update, or paste a command"], ["download and run malware", "Malware runs", ""]])
cards("h21", j(P[31], P[32], P[33], P[34]), "ROUTES 3 TO 6", "And the others",
      [["exploiting vulnerabilities", "Unpatched systems", "the #1 way in", "coral"], ["stolen credentials", "Stolen logins", "they just log in", "coral"], ["the supply chain", "Supply chain", "Kaseya, SolarWinds", "amber"],
       ["never plug in a found USB drive", "Found USB drives", "never plug one in", "amber"]])
sec("h22", j(P[35], P[36]), "PART FOUR", "A Short History of Ransomware", "", [["older than you might think", "Older than you think"]], size=110)
flow("h23", j(P[37], P[38]), "THE ORIGINS", "Floppy disks to Bitcoin",
     [["nineteen eighty-nine", "1989", "floppies, mail to Panama"], ["strong encryption became easy", "Easy encryption", ""], ["cryptocurrency made it possible", "Cryptocurrency", "cross-border payment"], ["CryptoLocker", "CryptoLocker", "~2013: model proven"]])
flow("h24", sp(39, 0, 6), "MAY 2017 · WANNACRY", "A ransomware worm",
     [["EternalBlue", "EternalBlue", "NSA exploit, leaked"], ["two months earlier", "Patch existed", "two months earlier"], ["hundreds of thousands of computers", "150 countries", "within days"]])
take("h25", sp(39, 6), "WANNACRY", [["NHS surgeries canceled,", "coral"], ["ambulances diverted.", "coral"]],
     [["a kill switch", "Slowed by a researcher's kill-switch domain"], ["North Korea", "Attributed to North Korea"]])
flow("h26", sp(40, 0, 6), "JUNE 2017 · NOTPETYA", "Ransomware that wasn't",
     [["poisoned update", "Poisoned update", "Ukrainian tax software"], ["displayed a ransom note", "Ransom note", "but..."], ["really a wiper", "A wiper", "no way back"], ["Russia's military intelligence", "Russia's GRU", "aimed at Ukraine"]])
cards("h27", sp(40, 6), "IT DIDN'T STAY IN UKRAINE", "~$10 billion in damage",
      [["Maersk", "Maersk", "", "coral"], ["Merck", "Merck", "", "coral"], ["FedEx", "FedEx / TNT", "", "coral"], ["ten billion dollars", "~$10B", "costliest attack yet", "amber"]], cols=4)
flow("h28", P[41], "THE MAERSK FOOTNOTE", "Saved by a power outage",
     [["Every copy had been wiped", "All wiped", "every copy"], ["an office in Ghana", "Ghana office", "offline: power outage"], ["flew the hard drive", "Flown out", "via Nigeria to Britain"], ["survival should never depend on luck", "Lesson", "never depend on luck"]])
sec("h29", j(P[42], P[43]), "PART FIVE", "Anatomy of a Modern Ransomware Attack", "", [["each step is an opportunity", "Each step is a chance to catch them"]], size=86)
rows("h30", j(P[44], P[45], P[46]), "STEPS 1 TO 3", "Get in, dig in, look around", ["Step", "What happens", ""],
     [["Step one", ["1 · Access", "Phishing, stolen login, unpatched VPN", ""], "coral"], ["Step two", ["2 · Persist", "C2 plus legit remote tools", ""], "coral"],
      ["Step three", ["3 · Recon", "Servers, backups, admins, revenue", ""], "coral"], ["cyber insurance policy", ["Even", "They read your insurance policy", ""], "amber"]])
rows("h31", j(P[47], P[48], P[49]), "STEPS 4 TO 6", "Climb, spread, disarm", ["Step", "What happens", ""],
     [["Step four", ["4 · Escalate", "Ordinary → administrator", ""], "coral"], ["Step five", ["5 · Move", "Lateral movement across machines", ""], "coral"],
      ["Step six", ["6 · Disarm", "Kill security, backups, logs", ""], "coral"]])
rows("h32", j(P[50], P[51]), "STEPS 7 AND 8", "Steal, then strike", ["Step", "What happens", ""],
     [["Step seven", ["7 · Exfiltrate", "Copy data out", ""], "coral"], ["Step eight", ["8 · Encrypt", "Nights, weekends, holidays", ""], "coral"],
      ["Within an hour", ["Speed", "Everything encrypted within an hour", ""], "amber"]])
take("h33", P[52], "THE WINDOW", [["Between break-in and encryption,", "text"], ["someone watching can catch it.", "teal"]], [["three in the morning", "An admin logging into every server at 3 a.m."]])
sec("h34", j(P[53], P[54]), "PART SIX", "The Ransomware Industry", "", [["organized like an industry", "Organized like an industry"]], size=120)
flow("h35", P[55], "RANSOMWARE-AS-A-SERVICE (RAAS)", "A criminal franchise",
     [["A core group of developers", "Developers", "software, portals, leak sites"], ["recruit affiliates", "Affiliates", "break in, deploy"], ["seventy to eighty percent", "70–80%", "affiliates' share"]])
cards("h36", j(P[56], P[57]), "THE SUPPLY CHAIN", "A whole economy",
      [["Initial access brokers", "Access brokers", "", "coral"], ["Infostealer operators", "Infostealer operators", "", "coral"], ["money launderers", "Launderers", "", "amber"],
       ["negotiators", "Negotiators", "", "amber"], ["help desks", "Victim help desks", "", "amber"], ["dark web", "Dark-web markets", "", "violet"]], cols=3)
flow("h37", P[58], "ESCALATING PRESSURE", "Single, double, triple extortion",
     [["simply encrypted data", "Encrypt", "early days"], ["double extortion", "Double", "steal + threaten to publish"], ["triple extortion", "Triple", "DDoS, call your customers"]])
take("h38", P[59], "AND NOW", [["Some skip encryption entirely:", "text"], ["steal, then demand payment.", "coral"]], [["The MOVEit campaign", "Like the MOVEit campaign"]])
sec("h39", P[60], "PART SEVEN", "To Pay or Not to Pay", "", [], size=130)
take("h40", j(P[61], P[62]), "THE HARDEST QUESTION", [["Encrypted. Backups gone. Data stolen.", "coral"], ["Should you pay?", "text"]], [["I'm not a lawyer", "Not legal advice: involve counsel, insurer, police"]])
num("h41", j(P[63], P[64], P[65]), "CONSIDERATIONS", "Before that day comes", "Consideration",
    [["First, the official position", "FBI and governments discourage paying", "amber"], ["Second, sanctions", "OFAC: paying a sanctioned group can be illegal", "coral"],
     ["Third, paying doesn't guarantee", "Decryptors are slow, buggy, incomplete", "coral"]])
num("h42", j(P[66], P[67], P[68]), "CONSIDERATIONS", "And on the other side", "Consideration",
    [["Fourth, paying for deletion", "\"Deletion\" is a criminal's promise", "coral"], ["Fifth, paying can make you a target", "Payers get hit again", "coral"],
     ["real business pressures", "But survival is a real pressure", "amber"]])
take("h43", P[69], "THE ENCOURAGING TREND", [["Payments are shrinking.", "teal"], ["Untouchable backups let you say no.", "text"]])
bullets("h44", P[70], "MY STRONGEST RECOMMENDATION", "Decide your ransomware policy now",
        [["Who has authority", "Who decides?", "teal"], ["consider paying, if any", "When would we consider paying?", "teal"], ["Who would negotiate", "Who negotiates? Which firm?", "teal"],
         ["Write it down", "Write it down", "amber"]])
sec("h45", j(P[71], P[72]), "PART EIGHT", "The Good Guys Strike Back", "", [["why reporting matters", "Why reporting matters"]], size=120)
cards("h46", j(P[73], P[74], P[75]), "VICTORIES", "Law enforcement hits back",
      [["called Hive", "Hive, 2023", "FBI inside 7 months; 300+ victims got keys", "teal"], ["LockBit", "LockBit, 2024", "Leak site taken over; leader named", "teal"],
       ["seizing botnets", "The supply chain", "botnets, stealers, launderers", "teal"]], cols=3)
compare("h47", j(P[76], P[77]), "HONESTLY", "Disruption, not an ending",
        [["won't extradite them", "The limit", "safe havens, rebrands", "muted"], ["report incidents to law enforcement", "For you", "report to the FBI", "teal", [["Internet Crime Complaint Center", "Field office or IC3"], ["especially if you report quickly", "Keys, intel, fund recovery"]]]])
sec("h48", j(P[78], P[79]), "PART NINE", "Defending Against Malware and Ransomware", "", [["So what actually works", "What actually works"]], size=86)
compare("h49", j(P[80], P[81]), "DETECTION", "Antivirus vs. EDR",
        [["Traditional antivirus", "Antivirus", "known signatures only", "muted"], ["endpoint detection and response", "EDR", "watches behavior", "teal",
          [["A program trying to delete backup copies", "Spots mass deletion, encryption"], ["isolate the affected computer", "Isolates the device automatically"]]]])
take("h50", P[82], "EDR'S LIMIT", [["An alert at 3 a.m. Saturday", "text"], ["needs someone to respond.", "amber"]])
rows("h51", j(P[83], P[84], P[85], P[86], P[87]), "THE DEFENSIVE STACK", "Mapped to the attack", ["Goal", "Defenses", ""],
     [["To stop initial access", ["Stop entry", "MFA, patching, filtering, allowlisting", ""], "teal"], ["To limit escalation", ["Limit spread", "Least privilege, segmentation", ""], "teal"],
      ["To detect the attack in progress", ["Detect", "EDR + 24/7 eyes + logs", ""], "teal"], ["backups that the attackers can't reach", ["Survive", "Offline/immutable backups, tested", ""], "amber"]])
sec("h52", j(P[88], P[89]), "PART TEN", "Watch Your IT Provider's Keys", "", [], size=120)
take("h53", P[90], "YOUR MANAGED SERVICE PROVIDER", [["Their security is your security.", "text"], ["Their tools are your attack surface.", "amber"]],
     [["dozens or hundreds of small businesses", "One provider breached = hundreds of clients"]])
bullets("h54", P[91], "ASK GOOD QUESTIONS", "A good provider welcomes them",
        [["protect your own accounts", "How do you protect your tools?", "teal"], ["phishing-resistant multi-factor", "Phishing-resistant MFA for techs?", "teal"],
         ["didn't spread to us", "How would you contain a breach?", "teal"], ["becomes defensive", "Defensive? That tells you something", "coral"]])
sec("h55", j(P[92], P[93]), "PART ELEVEN", "The First Six Hours", "", [["from the chief executive's chair", "From the CEO's chair"]], size=130)
take("h56", P[94], "HOUR ZERO · 5:30 A.M.", [["Staff can't log in.", "text"], ["Your files have been encrypted.", "coral"]])
bullets("h57", P[95], "CONTAIN, DON'T DESTROY", "Resist the urge to wipe",
        [["Disconnect affected systems", "Disconnect, don't power off", "teal"], ["Disable remote access", "Disable remote access", "teal"], ["Protect the backups", "Protect the backups", "teal"],
         ["Don't wipe and rebuild anything yet", "Don't wipe yet: find the door first", "amber"]])
bullets("h58", P[96], "HOUR ONE", "Make the calls",
        [["Your incident response firm", "Incident response firm", "teal"], ["Your cyber insurance carrier", "Insurer, before anyone else hired", "amber"], ["Your outside lawyer", "Breach lawyer (privilege)", "teal"],
         ["the FBI", "The FBI", "teal"]])
take("h59", P[97], "HOUR TWO", [["They may be reading your email.", "coral"], ["Move to a separate channel.", "teal"]])
bullets("h60", P[98], "HOURS THREE AND FOUR", "Assess",
        [["Which systems are affected", "Which systems?", "teal"], ["Are the backups intact", "Backups intact?", "teal"], ["Was data stolen", "Data stolen?", "coral"], ["are they still inside", "Still inside?", "coral"]])
bullets("h61", P[99], "HOURS FOUR TO SIX", "Keep the business running",
        [["take orders by phone and paper", "Orders by phone and paper", "teal"], ["Pay employees", "Payroll via provider", "teal"], ["reduced mode", "Serve in reduced mode", "teal"],
         ["paper forms", "Prepared paper forms and contacts", "amber"]])
take("h62", P[100], "COMMUNICATIONS", [["Be honest. Don't speculate.", "text"], ["Don't promise what you can't know.", "amber"]], [["no customer data was affected", "Beware early \"no customer data was affected\""]])
take("h63", P[101], "NOTICE", [["From your seat, it's decisions,", "text"], ["coordination, and calm.", "teal"]], [["tabletop exercise", "Rehearse it: tabletop exercise (Lecture 9)"]])
sec("h64", j(P[102], P[103]), "PART TWELVE", "Infostealers and the Home Computer Problem", "", [["the line between work and home", "Between work and home"]], size=84)
flow("h65", P[104], "A TYPICAL STORY", "A game cheat on the family PC",
     [["from the family computer", "Family PC", "work email too"], ["free cheat tool", "\"Free cheat\"", "actually an infostealer"], ["every password saved in every browser", "Swept", "passwords, cookies"], ["Nobody notices anything", "Gone", "nobody notices"]])
flow("h66", j(P[105], P[106]), "THE LOG'S JOURNEY", "From a family PC to your network",
     [["for a few dollars", "Sold", "a few dollars"], ["initial access broker buys", "Bought", "by a broker or affiliate"], ["without a password or multi-factor prompt", "Logs in", "cookie: no MFA prompt"]],
     footer=[["Snowflake customer breaches", "How many Snowflake breaches began", "coral"]])
rows("h67", P[107], "WHAT YOU CAN DO", "Computers you don't own", ["#", "Action", ""],
     [["personal computers at all", ["1", "Decide if personal PCs are allowed", ""], "teal"], ["conditional access", ["2", "Managed, healthy devices only", ""], "teal"],
      ["keep sessions reasonably short", ["3", "Short sessions, re-auth", ""], "teal"], ["sessions bound to a specific device", ["4", "Phishing-resistant, device-bound", ""], "teal"],
      ["discourage saving work passwords", ["5", "No work passwords in home browsers", ""], "teal"], ["monitoring service", ["6", "Watch criminal markets for your domain", ""], "amber"]])
take("h68", P[108], "TELL YOUR EMPLOYEES", [["A game cheat at home", "text"], ["can become a breach at work.", "coral"]])
sec("h69", j(P[109], P[110]), "PART THIRTEEN", "In the Boardroom", "", [["bring this home", "Bringing it home"]], size=150)
take("h70", j(P[111], P[112]), "THE CENTRAL LESSON", [["Ransomware is a business.", "text"], ["Easy entry, weak monitoring, no recovery:", "coral"], ["each can be fixed.", "teal"]])
take("h71", P[113], "QUESTION 1 OF 8", [["2 a.m., holiday weekend:", "text"], ["who would know, and how fast?", "text"]], [["monitoring its alerts around the clock", "EDR everywhere, watched 24/7?"]])
take("h72", P[114], "QUESTION 2 OF 8", [["Could an admin-level attacker", "text"], ["delete our backups?", "text"]], [["last test restoring", "When did we last test a full restore?"]])
take("h73", P[115], "QUESTION 3 OF 8", [["Have we decided in advance", "text"], ["how we'd handle a ransom demand?", "text"]])
take("h74", P[116], "QUESTION 4 OF 8", [["An incident response firm,", "text"], ["identified before we need one?", "text"]], [["check your policy", "Check which firms your policy requires"]])
take("h75", P[117], "QUESTION 5 OF 8", [["Do we know how to report", "text"], ["to the FBI, and will we?", "text"]])
take("h76", P[118], "QUESTION 6 OF 8", [["Can employees install", "text"], ["any software they like?", "text"]])
take("h77", P[119], "QUESTION 7 OF 8", [["What data would hurt if published?", "text"], ["Can we hold less of it?", "text"]])
take("h78", P[120], "QUESTION 8 OF 8", [["How does our IT provider protect", "text"], ["its remote management tools?", "text"]])
take("h79", P[121], "A HUMAN POINT", [["Ransomware is traumatic.", "text"], ["Your calm matters as much as technology.", "teal"]])
sec("h80", j(P[122], P[123]), "PART FOURTEEN", "Lecture in Review", "", [["five big ideas", "Five big ideas"]], size=130)
num("h81", j(P[124], P[125], P[126], P[127], P[128]), "LECTURE IN REVIEW", "Five big ideas", "Idea",
    [["First, malware", "Infostealers and ransomware matter most"], ["Second, modern ransomware", "A human-run franchise, with a window"],
     ["Third, double extortion", "Untouchable backups are still the key"], ["Fourth, the ransom decision", "Decide the ransom policy before a crisis"],
     ["And fifth, your IT provider", "Your IT provider's security is yours"]])
take("h82", P[129], "DO ONE THING THIS WEEK", [["Find out who would notice ransomware", "amber"], ["at 2 a.m. on a holiday weekend.", "amber"]])
sec("h83", j(P[130], P[131]), "PART FIFTEEN", "Words to Know", "", [["today's vocabulary", "Today's vocabulary"]], size=150)
words_to_know("v", list(range(132, 155)))
bullets("h84", P[155], "NEXT: LECTURE 7", "The human element",
        [["the most exploited system", "The mind: most exploited system", "teal"], ["business email compromise", "Business email compromise", "amber"],
         ["took down a casino empire", "The call that downed a casino empire", "coral"], ["was fake", "A video call where everyone was fake", "coral"]])
take("h85", P[156], "THANK YOU FOR LISTENING", [["See you in Lecture 7.", "teal"]])
finish()
