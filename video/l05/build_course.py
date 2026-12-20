import sys; sys.path.insert(0, "..")
from scenekit import *
title("g01", j(P[1], sp(2, 0, 1)), 5, "How Software Breaks")
bullets("g02", sp(2, 1), "TODAY", "The thing everything depends on: software",
        [["The programs on your computers", "Computers and phones", "teal"], ["the code inside your firewall", "Firewalls, printers", "teal"],
         ["your website", "Your website", "teal"], ["the cloud services you rent", "Cloud services you rent", "teal"]])
take("g03", P[3], "THE HEADLINE", [["All software has flaws.", "text"], ["The fix is the least glamorous:", "amber"], ["update, know, replace.", "amber"]],
     [["Keep things updated", "Keep things updated"], ["Know what you have", "Know what you have"], ["Replace what's no longer supported", "Replace what's unsupported"]])
take("g04", P[4], "WHERE WE BEGIN", [["A message typed", "text"], ["into a video game.", "teal"]])
sec("g05", P[5], "PART ONE", "A Chat Message That Shook the Internet", "", [], size=90)
flow("g06", P[6], "DECEMBER 2021", "Minecraft's chat window",
     [["typed a particular string", "Typed text", "into the chat"], ["reach out to a server you controlled", "Reaches out", "to the attacker's server"], ["run code of your choosing", "Runs code", "of the attacker's choosing"]])
cards("g07", P[7], "THE REAL CULPRIT", "Log4j: a boring building block",
      [["called Log4j", "Log4j", "Free, open-source logging. Writes records like \"user logged in.\"", "teal"], ["maintained by volunteers", "Volunteers", "", "muted"],
       ["business applications, cloud services", "Business apps, cloud", "", "amber"], ["thousands of commercial products", "Thousands of products", "", "amber"]])
flow("g08", P[8], "LOG4SHELL", "Text in a log becomes an order",
     [["any piece of text they controlled", "Attacker text", "chat, username, web header"], ["would follow that instruction", "Log4j obeys", "fetches remote code"], ["ten out of ten for severity", "10 / 10", "maximum severity"]])
flow("g09", P[9], "WITHIN HOURS", "Everyone attacked at once",
     [["scanning the entire internet", "Internet-wide scans", "within hours"], ["millions of exploitation attempts", "Millions of attempts", "within days"], ["ransomware gangs", "Miners, ransomware, spies", "all piled in"]],
     footer=[["among the most serious vulnerabilities", "CISA's director: among the most serious of her career", "coral"]])
bullets("g10", P[10], "THE LESSON FOR LEADERS", "The fix was easy. Finding it wasn't.",
        [["The fix for Log4j itself came out quickly", "The fix came out quickly", "teal"], ["several layers deep", "Buried several layers deep", "amber"],
         ["Is Log4j in your product?", "Weeks asking every vendor", "amber"], ["didn't have an accurate list", "No accurate software list", "coral"]])
take("g11", P[11], "HOLD ONTO THAT", [["You can't patch", "text"], ["what you don't know you have.", "amber"]])
sec("g12", j(P[12], P[13]), "PART TWO", "Why All Software Has Bugs", "", [], size=120)
cards("g13", P[14], "REASON 1 · SCALE", "Millions of lines, thousands of bugs",
      [["operating system", "Operating system", "tens of millions of lines", "teal"], ["A web browser", "Web browser", "tens of millions", "teal"], ["A typical business application", "Business app", "hundreds of thousands+", "teal"],
       ["thousands of bugs", "Thousands of bugs", "defects per 1,000 lines × millions", "coral"]], cols=4)
take("g14", P[15], "REASON 2 · COMPLEXITY", [["Most bugs live in", "text"], ["how pieces fit together.", "amber"]], [["never imagined", "Safe code, used in ways nobody imagined"]])
flow("g15", P[16], "REASON 3 · DEPENDENCIES", "Assembled more than written",
     [["a few thousand lines of their own code", "Your code", "a few thousand lines"], ["hundreds of components", "Components", "hundreds, from others"], ["components of its own", "Their components", "and theirs"]],
     footer=[["ripple through thousands of products", "One small flaw ripples through thousands of products", "coral"]])
compare("g16", P[17], "REASON 4 · INCENTIVES", "Who paid for insecurity",
        [["shipping features quickly", "Rewarded", "shipping features fast", "teal"], ["the costs of insecurity fell on customers", "Costs", "fell on customers", "coral"]],
        footer=[["slowly changing", "Slowly changing: Lecture 14", "muted"]])
take("g17", P[18], "THE STARTING ASSUMPTION", [["Every piece of software", "text"], ["has undiscovered flaws.", "coral"]], [["how quickly they're fixed", "Found how fast, by whom, fixed how fast?"]])
sec("g18", j(P[19], P[20]), "PART THREE", "Bug, Vulnerability, Exploit", "", [["used interchangeably", "Three words, often blurred"]], size=120)
flow("g19", j(P[21], P[22], P[23]), "THREE WORDS", "From mistake to weapon",
     [["A bug is any mistake", "Bug", "any mistake"], ["A vulnerability is a bug", "Vulnerability", "with security consequences"], ["An exploit is the code", "Exploit", "the tool that opens the lock"]],
     footer=[["weaponization", "Proof of concept → weaponization", "amber"]])
take("g20", P[24], "FOR PRIORITIZING", [["Not \"how bad in theory?\"", "text"], ["\"Is anyone actually exploiting it?\"", "amber"]], [["tens of thousands of new vulnerabilities", "Tens of thousands published a year"]])
sec("g21", j(P[25], P[26]), "PART FOUR", "A Field Guide to Software Flaws", "", [["security advisories", "Names you'll see in advisories"]], size=110)
flow("g22", sp(27, 0, 5), "1 · MEMORY BUGS", "The buffer overflow",
     [["like a glass set aside to hold water", "A buffer", "a glass for data"], ["pours more data into a buffer", "Overflow", "spills into neighbors"], ["overwrites those instructions", "Overwrite", "the next instructions"], ["running the attacker's code", "Attacker's code", "now running"]])
take("g23", j(sp(27, 5), P[28]), "MEMORY SAFETY", [["~70% of serious bugs", "coral"], ["at Microsoft and Google: memory safety.", "text"]],
     [["Heartbleed", "Heartbleed was a cousin (Lecture 3)"], ["memory-safe programming languages", "Fix: memory-safe languages (NSA, CISA)"]])
flow("g24", sp(29, 0, 6), "2 · INJECTION", "SQL injection",
     [["a search box", "Search box", "you type a product"], ["builds a database command", "Command built", "with your text pasted in"], ["show me the entire customer table", "Attacker text", "a command fragment"], ["the database obeys", "Database obeys", ""]])
take("g25", sp(29, 6), "THE LESSON", [["Never trust", "text"], ["input from users.", "amber"]], [["entirely preventable", "Old, entirely preventable, still found"], ["deleted all the student records", "The cartoon kid whose name deleted the school's records"]])
flow("g26", P[30], "3 · CROSS-SITE SCRIPTING (XSS)", "Code hiding in a comment",
     [["a comment or a profile name", "Comment", "with code in it"], ["their browsers run that code", "Visitor's browser", "runs it as trusted"], ["steal session tokens", "Stolen tokens", "or actions as the victim"]])
rows("g27", P[31], "4 · BROKEN ACCESS CONTROL", "Change one number", ["Web address", "What you see", ""],
     [["one thousand forty-two", ["…/invoice/1042", "Your invoice", ""], "teal"], ["one thousand forty-three", ["…/invoice/1043", "Someone else's invoice", ""], "coral"]],
     footer=[["tops lists", "Regularly tops the most-common lists", "amber"]])
cards("g28", P[32], "5 · MISCONFIGURATION", "Setting errors, not coding errors",
      [["cloud storage folder set to public", "Public cloud folder", "", "coral"], ["no password", "Database, no password", "", "coral"], ["default administrator password", "Default admin password", "", "coral"],
       ["debugging feature left switched on", "Debug mode left on", "", "coral"]], cols=4, footer=[["Lecture Eight", "Top cause of cloud breaches: Lecture 8", "muted"]])
compare("g29", j(P[33], P[34], P[35]), "HOW BAD IS IT?", "What the attacker gains",
        [["Remote code execution", "RCE", "run commands from afar", "coral", [["drop everything", "In an advisory: drop everything"]]],
         ["Privilege escalation means", "Privilege escalation", "user → administrator", "amber", [["chain these together", "Chained: one to get in, one to climb"]]]])
sec("g30", j(P[36], P[37]), "PART FIVE", "Zero-Days and the Market for Flaws", "", [], size=96)
take("g31", P[38], "ZERO-DAY", [["Zero days to fix it.", "text"], ["Even fully updated systems are exposed.", "coral"]])
compare("g32", P[39], "THE MARKET", "Who pays for flaws",
        [["bug bounty programs", "Bug bounties", "pay to get flaws fixed", "teal"], ["brokers who buy zero-days", "Brokers", "resell, often to governments", "coral", [["millions of dollars", "Top phone chains: millions"]]]])
flow("g33", P[40], "THE TOP TIER", "Zero-click spyware",
     [["commercial spyware companies", "Spyware firms", "sell to governments"], ["journalists, activists, and politicians", "Targets", "journalists, activists"], ["zero-click attacks", "Zero-click", "no tap, no open"]])
compare("g34", j(P[41], P[42]), "PERSPECTIVE FOR YOUR BUSINESS", "What actually hurts you",
        [["You are very unlikely", "Zero-days", "reserved for spy targets", "muted"], ["the term n-day", "N-days", "fix exists, not installed", "coral", [["most of the damage", "Where most damage is done"]]]])
sec("g35", j(P[43], P[44]), "PART SIX", "The Language of Vulnerability Announcements", "", [["decode them", "Decoding the advisories"]], size=82)
rows("g36", j(P[45], P[46]), "CVE AND CVSS", "A name and a score", ["Term", "What it is", ""],
     [["called a CVE", ["CVE", "Catalog number: CVE-year-number", ""], "teal"], ["called CVSS", ["CVSS", "Severity 0–10; 9+ is critical", ""], "amber"],
      ["not how likely it is to be exploited", ["Catch", "Theory, not likelihood", ""], "coral"]])
cards("g37", P[47], "CISA'S KEV CATALOG", "Fix these first",
      [["Known Exploited Vulnerabilities catalog", "Known Exploited Vulnerabilities", "Flaws CISA knows are being exploited right now. Much shorter than all CVEs.", "teal"],
       ["federal agencies are required", "Federal deadline", "", "amber"], ["Many private companies use it", "Companies use it too", "", "teal"], ["ask them why not", "Not using it? Ask why", "", "coral"]])
sec("g38", j(P[48], P[49]), "PART SEVEN", "The Shrinking Window", "", [["changes the math of patching", "The math of patching"]], size=130)
flow("g39", P[50], "THE RACE", "A patch is also an announcement",
     [["releases a security fix", "Fix released", "flaw announced"], ["examine the fix", "Attackers study it", "what changed?"], ["haven't installed it yet", "Unpatched hit", "the race is on"]])
compare("g40", j(P[51], P[52]), "THE WINDOW", "Weeks became hours",
        [["weeks or months", "Then", "weeks or months", "muted"], ["often to days", "Now", "days, sometimes hours", "coral", [["nearly a third of breaches", "Verizon 2026: #1 way in, ~1/3"], ["VPNs, firewalls, and file transfer systems", "Edge devices: VPNs, firewalls"]]]])
flow("g41", P[53], "MOVEIT, 2023", "One flaw, thousands of victims",
     [["called Cl0p", "Cl0p", "found a zero-day"], ["called MOVEit", "MOVEit", "file transfer product"], ["thousands of organizations", "Thousands of orgs", "tens of millions of people"], ["never heard of MOVEit", "Hit via partners", "never heard of it"]])
take("g42", P[54], "AI ACCELERATES BOTH SIDES", [["10,000+ high and critical flaws", "amber"], ["found in about a month.", "text"]],
     [["Project Glasswing", "Project Glasswing, April 2026"], ["verifying, disclosing, and patching", "The bottleneck: verifying and patching"]])
take("g43", P[55], "FOR YOU", [["The time to install critical updates", "text"], ["is shrinking toward zero.", "coral"]], [["leisurely monthly schedule", "Monthly patching isn't enough for exposed systems"]])
sec("g44", j(P[56], P[57]), "PART EIGHT", "Equifax: The Patch That Wasn't", "", [], size=110)
flow("g45", P[58], "MARCH 2017", "A fix, released the same day",
     [["Apache Struts", "Apache Struts", "critical flaw announced"], ["A fix was released the same day", "Fix released", "same day"], ["internal alert", "Internal alert", "\"apply the patch\""]])
flow("g46", P[59], "IT WASN'T APPLIED", "147 million Americans",
     [["It wasn't applied", "Not patched", "dispute portal"], ["didn't catch it", "Scan missed it", ""], ["two and a half months", "2½ months inside", "moving between databases"], ["one hundred forty-seven million", "147M people", "SSNs, birth dates"]])
flow("g47", P[60], "WHY NOBODY NOTICED", "An expired certificate",
     [["expired digital certificate", "Certificate expired", "months earlier"], ["stopped inspecting the traffic", "Inspection stopped", "nobody noticed"], ["renewed the certificate", "Renewed in July", "breach found at once"]])
cards("g48", P[61], "THE CONSEQUENCES", "Enormous",
      [["chief executive", "CEO, CIO, CSO out", "", "coral"], ["seven hundred million dollars", "Up to $700M settlement", "", "coral"], ["well over a billion dollars", "$1B+ cleanup", "", "coral"],
       ["Chinese military", "Chinese military charged", "", "amber"]], cols=4)
bullets("g49", P[62], "HOW ORDINARY THE FAILURES WERE", "Routine maintenance that didn't happen",
        [["A patch not applied", "A patch not applied", "coral"], ["An inventory scan that missed a system", "A scan that missed a system", "coral"],
         ["A certificate that expired", "A certificate that expired", "coral"], ["No zero-days", "No zero-days, no movie hacking", "teal"]])
sec("g50", j(P[63], P[64], P[65]), "PART NINE", "Patch Management for the Real World", "", [["several hard parts", "Four hard parts"]], size=96)
cards("g51", P[66], "HARD PART 1", "Know what you have",
      [["asset inventory", "Asset inventory", "Every device, system, application, and the components inside them.", "teal"], ["firewalls, VPN devices", "Network gear", "", "muted"],
       ["printers, cameras, phones", "Printers, cameras", "", "muted"], ["your first priority", "No list? Priority one", "", "coral"]])
rows("g52", P[67], "HARD PART 2", "Prioritize", ["When", "What", ""],
     [["patched in days, sometimes hours", ["Days, hours", "KEV or critical RCE, internet-facing", ""], "coral"], ["critical issues on internal systems", ["Next", "Critical, internal", ""], "amber"],
      ["everything else on a regular schedule", ["Then", "Everything else, on schedule", ""], "teal"]])
flow("g53", P[68], "HARD PART 3", "The fear of breaking things",
     [["test critical updates quickly", "Test", "a few machines"], ["roll out broadly", "Roll out", "broadly"], ["roll back", "Roll back", "if needed"]],
     footer=[["turning on automatic updates", "For most computers: just turn on automatic updates", "teal"]])
take("g54", P[69], "IN FAIRNESS · CROWDSTRIKE, JULY 2024", [["8.5 million PCs crashed", "coral"], ["by a faulty update.", "text"]],
     [["The lesson isn't \"don't update.\"", "Not \"don't update\": be able to recover"]])
cards("g55", P[70], "HARD PART 4", "The long tail",
      [["Firmware on network equipment", "Network firmware", "", "amber"], ["factory equipment", "Factory equipment", "", "amber"], ["someone who has since left", "Orphaned apps", "", "amber"],
       ["Plugins on your website", "Website plugins", "", "amber"]], cols=4, footer=[["oldest, most dangerous", "Where the oldest flaws live", "coral"]])
sec("g56", j(P[71], P[72]), "PART TEN", "How Flaws Get Found", "", [["Who actually finds", "Who finds them, and how?"]], size=120)
cards("g57", j(P[73], P[74], P[75]), "THE FINDERS", "Three groups",
      [["found by the software makers", "Makers", "review and testing", "teal"], ["independent security researchers", "Researchers", "often via bug bounties", "teal"], ["found first by attackers", "Attackers", "zero-days in the wild", "coral"]], cols=3)
flow("g58", P[76], "HOW RESEARCHERS LOOK", "Fuzzing",
     [["careful reading", "Read", "code, reverse engineering"], ["fuzzing", "Fuzz", "millions of weird inputs"], ["watching for crashes", "Crash", "often a memory bug"]])
flow("g59", P[77], "THE THIRD WAY", "AI finds flaws",
     [["Since about twenty twenty-four", "2024", "AI reads code, writes exploits"], ["AI Cyber Challenge", "2025", "DARPA's AI Cyber Challenge"], ["Mythos Preview", "2026", "flaws missed for decades"], ["twenty-seven years", "27 years", "unnoticed in OpenBSD"]])
compare("g60", P[78], "WHAT IT MEANS", "The human limit is disappearing",
        [["In the long run", "Long run", "flaws fixed before shipping", "teal"], ["In the short run", "Short run", "a flood of flaws and patches", "coral"]],
        footer=[["Lectures Eleven, Twelve, and Fourteen", "The race: Lectures 11, 12 and 14", "muted"]])
sec("g61", j(P[79], P[80]), "PART ELEVEN", "From Inbox to Fixed: One Critical Advisory", "", [["picture what a good response looks like", "What good looks like"]], size=86)
rows("g62", P[81], "TUESDAY AFTERNOON", "A critical VPN advisory", ["Fact", "Detail", ""],
     [["remote code execution without logging in", ["Flaw", "RCE, no login needed", ""], "coral"], ["nine point eight", ["Score", "9.8 / 10", ""], "coral"],
      ["limited exploitation in the wild", ["Status", "Already exploited", ""], "coral"], ["Known Exploited Vulnerabilities list", ["By evening", "On CISA's KEV list", ""], "amber"]])
flow("g63", j(P[82], P[83], P[84]), "GOOD PRACTICE", "Hours, not weeks",
     [["someone notices", "Noticed", "alerts or monitoring"], ["they know within minutes", "Inventory", "two devices, versions known"], ["schedule installation", "Patch", "or vendor workaround"]])
flow("g64", j(P[85], P[86]), "THEN", "Check for compromise",
     [["already compromised", "Already in?", "check indicators"], ["review the device logs", "Logs", "exist, go back far enough"], ["a short note", "A short note", "what happened, what was done"]])
flow("g65", P[87], "THE ALTERNATIVE", "Found out from a ransom note",
     [["Nobody subscribes", "No alerts", ""], ["Nobody has a current inventory", "No inventory", ""], ["The advisory sits unread", "Unread", "three weeks"], ["a ransom note", "Ransom note", ""]])
take("g66", P[88], "THE DIFFERENCE", [["Not money or genius.", "text"], ["Process.", "amber"]],
     [["subscriptions to alerts", "Alerts, inventory, an owner, logs"], ["walk you through", "Ask your provider to walk this scenario"]])
sec("g67", j(P[89], P[90]), "PART TWELVE", "End of Life: When the Fixes Stop", "", [], size=110)
take("g68", P[91], "END OF LIFE (EOL)", [["No more security updates.", "text"], ["A permanent, growing liability.", "coral"]])
cards("g69", P[92], "WINDOWS 10 · OCTOBER 2025", "Three choices",
      [["upgrade", "Upgrade", "the real fix", "teal"], ["pay for a limited period of extended security updates", "Pay for updates", "buys time", "amber"],
       ["accept running an operating system that no longer gets fixes", "Run unpatched", "a growing risk", "coral"]], cols=3)
take("g70", P[93], "WHY IT'S SNEAKY", [["It keeps working perfectly.", "text"], ["Budget for replacement before the date.", "amber"]], [["still works fine", "The closet server that \"still works fine\""]])
sec("g71", j(P[94], P[95]), "PART THIRTEEN", "The Software You Buy and Build", "", [], size=110)
bullets("g72", P[96], "IF YOU BUILD SOFTWARE", "You're a producer too",
        [["secure coding practices", "Secure coding, check input", "teal"], ["keep the components they use updated", "Keep components updated", "teal"],
         ["AI-written code can contain vulnerabilities too", "Review AI-written code too", "amber"], ["OWASP Top Ten", "Start with the OWASP Top Ten", "teal"]])
bullets("g73", P[97], "IF YOU BUY SOFTWARE", "Questions for vendors",
        [["How do you find and fix vulnerabilities", "How fast do you fix flaws?", "teal"], ["How will you notify us", "How will you notify us?", "teal"],
         ["How long will this version be supported", "How long is it supported?", "teal"], ["third-party components", "What components are inside?", "amber"]])
take("g74", P[98], "SBOM · SOFTWARE BILL OF MATERIALS", [["An ingredients list", "text"], ["for software.", "teal"]], [["frantic search", "Would have made Log4Shell far easier"]])
compare("g75", P[99], "WHO BEARS RESPONSIBILITY", "Secure by design",
        [["left it to customers to lock them down", "Old way", "customers lock it down", "muted"], ["Secure by Design pledge", "Secure by Design", "CISA pledge, 2024", "teal", [["eliminating default passwords", "No default passwords"], ["multi-factor authentication the default", "MFA by default"]]]])
sec("g76", j(P[100], P[101]), "PART FOURTEEN", "The Hidden Software in Your Building", "", [["devices nobody thinks of as computers", "Devices nobody calls computers"]], size=90)
cards("g77", P[102], "WALK THROUGH YOUR OFFICE", "All of it runs software",
      [["multifunction printer", "Printer", "", "teal"], ["conference room display", "Meeting-room display", "", "teal"], ["badge readers", "Badge readers", "", "teal"],
       ["security cameras", "Cameras, recorder", "", "teal"], ["smart thermostat", "Thermostat, UPS", "", "teal"], ["programmable controllers", "Factory controllers", "", "amber"]], cols=3)
bullets("g78", P[103], "THREE SHARED PROBLEMS", "Why these devices stay unpatched",
        [["they rarely update themselves", "They rarely update themselves", "coral"], ["run for many years", "They outlive their support", "coral"], ["nobody owns them", "Nobody owns them", "coral"]])
cards("g79", P[104], "ATTACKERS KNOW", "Real break-ins",
      [["small-office routers", "Hijacked routers", "Chinese state group", "coral"], ["internet-exposed cameras", "Cameras, storage", "ransomware entry", "coral"], ["an old printer", "An old printer", "the keys in an afternoon", "coral"]], cols=3)
bullets("g80", P[105], "THE FIXES", "Unglamorous, effective",
        [["with an owner for each", "Inventory, with an owner each", "teal"], ["Change every default password", "Change default passwords day one", "teal"],
         ["their own network segment", "Own network segment", "teal"], ["how long will you provide security updates", "Ask: how long will updates last?", "amber"]],
        footer=[["is not actually cheap", "A cheap camera with no updates isn't cheap", "coral"]])
sec("g81", j(P[106], P[107]), "PART FIFTEEN", "In the Boardroom", "", [["bring this home", "Bringing it home"]], size=150)
take("g82", j(P[108], P[109]), "THE CENTRAL LESSON", [["Patching is not an IT chore.", "text"], ["It's a core risk control.", "amber"]], [["already have fixes", "Most damage: flaws that already have fixes"]])
take("g83", P[110], "QUESTION 1 OF 8", [["A complete, current inventory", "text"], ["of devices, software, cloud?", "text"]])
take("g84", P[111], "QUESTION 2 OF 8", [["How fast are critical updates", "text"], ["installed on internet-facing systems?", "text"]], [["measured in days", "Right answer: days, not weeks"]])
take("g85", P[112], "QUESTION 3 OF 8", [["Do we use the KEV list", "text"], ["to prioritize?", "text"]])
take("g86", P[113], "QUESTION 4 OF 8", [["Automatic updates on", "text"], ["computers, phones, browsers, apps?", "text"]])
take("g87", P[114], "QUESTION 5 OF 8", [["What's past end of life,", "text"], ["or will be within 18 months?", "text"]], [["replacement plan and budget", "Replacement plan and budget?"]])
take("g88", P[115], "QUESTION 6 OF 8", [["Who updates the things", "text"], ["that don't update themselves?", "text"]])
take("g89", P[116], "QUESTION 7 OF 8", [["Next Log4Shell: how long", "text"], ["to know if we're affected?", "text"]])
take("g90", P[117], "QUESTION 8 OF 8", [["Vendors: practices, lifetimes, components?", "text"], ["Our own code: who reviews it?", "text"]])
take("g91", P[118], "A FINAL THOUGHT ON CULTURE", [["Patching is invisible when it works.", "text"], ["What gets measured gets done.", "amber"]], [["patching metrics", "Review patching metrics like receivables"]])
sec("g92", j(P[119], P[120]), "PART SIXTEEN", "Lecture in Review", "", [["five big ideas", "Five big ideas"]], size=130)
num("g93", j(P[121], P[122], P[123], P[124], P[125]), "LECTURE IN REVIEW", "Five big ideas", "Idea",
    [["First, all software", "All software has flaws"], ["Second, the damage", "Damage comes from known, fixable flaws"],
     ["Third, the window", "The window is shrinking toward zero"], ["Fourth, you can't patch", "You can't patch what you don't know"],
     ["And fifth, end-of-life", "End-of-life systems are growing liabilities"]])
take("g94", P[126], "DO ONE THING THIS WEEK", [["Ask your IT provider to walk through", "amber"], ["a critical VPN advisory, tomorrow afternoon.", "amber"]])
sec("g95", j(P[127], P[128]), "PART SEVENTEEN", "Words to Know", "", [["today's vocabulary", "Today's vocabulary"]], size=150)
words_to_know("v", list(range(129, 148)))
bullets("g96", P[148], "NEXT: LECTURE 6", "The ransomware economy",
        [["from viruses and worms to modern ransomware", "From worms to ransomware", "teal"], ["a franchise industry", "A franchise industry", "amber"],
         ["over a thousand businesses", "1,000+ businesses in an afternoon", "coral"], ["whether to pay", "Whether to pay", "coral"]])
take("g97", P[149], "THANK YOU FOR LISTENING", [["See you in Lecture 6.", "teal"]])
finish()
