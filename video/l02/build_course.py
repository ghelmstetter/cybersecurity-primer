import sys; sys.path.insert(0, "..")
from scenekit import *
title("c01", j(P[1], sp(2, 0, 1)), 2, "How the Internet Works, and Where It Leaks")
bullets("c02", sp(2, 1), "LAST TIME", "Thinking like an attacker",
        [["confidentiality, integrity, and availability", "Confidentiality, integrity, availability", "teal"], ["threats, vulnerabilities, and risk", "Threats, vulnerabilities, risk", "teal"],
         ["because they're easy", "Small businesses get hit because they're easy", "amber"], ["the internet itself", "Today: the battlefield itself", "violet"]])
take("c03", sp(3, 0, 5), "WHY THIS MATTERS", [["Attacks exploit places where", "teal"], ["the internet assumes trust", "amber"], ["instead of checking it.", "teal"]])
bullets("c04", j(sp(3, 5), P[4]), "QUESTIONS THIS ANSWERS", "It all comes back to the plumbing",
        [["Why should guest Wi-Fi be separate", "Why should guest Wi-Fi be separate?", "teal"], ["claim to come from anyone", "Why can email claim to come from anyone?", "teal"],
         ["internet-connected cameras", "How did cameras take down major websites?", "coral"], ["the postal system", "One analogy throughout: the postal system", "amber"]])
sec("c05", j(P[5], P[6]), "PART ONE", "The Day the Cameras Attacked", "", [["Let's start with a story", "A story"]], size=100)
cards("c06", P[7], "OCTOBER 21, 2016", "Major websites go dark",
      [["Twitter was down", "Twitter", "", "coral"], ["Netflix", "Netflix", "", "coral"], ["Reddit", "Reddit", "", "coral"], ["Spotify", "Spotify", "", "coral"],
       ["the New York Times", "The New York Times", "", "coral"], ["in waves throughout the day", "In waves, all day", "", "muted"]], cols=3)
flow("c07", P[8], "WHAT WAS ACTUALLY ATTACKED", "Not the websites: their directory",
     [["called Dyn", "Dyn", "a DNS provider"], ["flood of junk traffic", "Flooded", "can't answer real requests"], ["the websites seemed to vanish", "Sites vanish", "for millions of users"]],
     footer=[["None of those companies had been hacked", "None of those companies had been hacked", "muted"]])
flow("c08", P[9], "WHERE THE FLOOD CAME FROM", "An army of cameras",
     [["internet-connected cameras", "Devices", "cameras, recorders, routers"], ["called Mirai", "Mirai", "tried default passwords"], ["sixty common combinations", "About 60", "username-password pairs"], ["giant army", "Army", "sends traffic on command"]],
     footer=[["never had their default passwords changed", "Default passwords never changed", "coral"]])
cards("c09", P[10], "THE AUTHORS", "Started with Minecraft",
      [["young men in their early twenties", "Early twenties", "the authors of Mirai", "violet"], ["Minecraft", "Minecraft", "knocking rival servers offline", "amber"],
       ["working with the FBI", "Then: the FBI", "they pleaded guilty, then worked with it", "teal"]], cols=3)
bullets("c10", P[11], "HOLD ONTO THIS STORY", "It touches almost everything today",
        [["the directory system", "The directory system", "teal"], ["attacking what it depends on", "Attacking what a site depends on", "amber"],
         ["armies of hijacked devices", "Armies of hijacked devices", "coral"], ["everyday gadgets", "Gadgets nobody thinks of as computers", "coral"]])
# Part 2
sec("c11", j(P[12], P[13]), "PART TWO", "Packets and Addresses", "", [["what's actually happening", "What actually happens?"]], size=120)
flow("c12", P[14], "PACKETS", "Your data, as postcards",
     [["small pieces called packets", "Packets", "small chunks of data"], ["plus a label", "Label", "from, to, which piece"], ["different routes", "Different routes", "may arrive out of order"], ["puts them back together", "Reassembled", "at the other end"]])
cards("c13", P[15], "WHY PIECES?", "Resilient and efficient",
      [["packets simply go another way", "Route around damage", "congested or broken? go another way", "teal"],
       ["military-funded research network", "A military-funded ancestor", "built to keep working if parts were destroyed", "violet"]], cols=2)
cards("c14", P[16], "IP ADDRESS", "Every device has an address",
      [["called an IP address", "IP address", "Internet Protocol address: a number that works like a street address. Every packet carries the sender's and the recipient's.", "teal"],
       ["four groups of digits", "Four groups of digits", "", "muted"], ["newer, longer format", "A newer, longer format", "", "muted"], ["every packet carries both", "Sender and recipient", "", "muted"]])
flow("c15", P[17], "ROUTERS", "The post office sorting facilities",
     [["Your office has a router", "Office router", "in a closet"], ["Your internet provider has much bigger", "Provider", "bigger routers"], ["giant backbone networks", "Backbone", "between countries"], ["fifteen or twenty routers", "15–20 hops", "to a site overseas"]])
compare("c16", P[18], "NETWORK", "Two or more connected computers",
        [["Your office network", "Your networks", "office, home", "teal"], ["network of networks", "The internet", "a network of networks", "violet"]])
cards("c17", P[19], "TRUST ASSUMED · #1", "Nobody checks the return address",
      [["Faking an identity", "Spoofing", "Faking an identity. The internet wasn't originally designed to stop it.", "coral"],
       ["an IP address", "IP addresses", "", "muted"], ["an email address", "Email addresses", "", "muted"], ["a phone number", "Phone numbers", "", "muted"]])
# Part 3
sec("c18", j(P[20], P[21]), "PART THREE", "Ports and Protocols", "", [["which program should get which packet", "Which program gets which packet?"]], size=120)
rows("c19", P[22], "PORTS", "Numbered doors on a computer", ["Door", "Who listens", ""],
     [["four hundred forty-three", ["443", "Web traffic (HTTPS)", ""], "teal"], ["Email servers listen", ["Others", "Email servers", ""], "teal"],
      ["three thousand three hundred eighty-nine", ["3389", "Remote desktop", ""], "coral"], ["sixty-five thousand five hundred thirty-five", ["65,535", "Possible doors in all", ""], "muted"]])
flow("c20", P[23], "WHY PORTS MATTER", "Knocking on every door",
     [["knocking on every numbered door", "Scan", "every door of every building"], ["remote desktop door open", "Open door", "remote desktop, exposed"], ["try stolen passwords", "Stolen passwords", "until one works"]],
     footer=[["one of the most common ways ransomware gangs", "A top way ransomware gangs get into small businesses", "coral"]])
cards("c21", P[24], "PROTOCOLS", "Agreed rules, from a friendlier era",
      [["agreed set of rules", "Protocol", "An agreed set of rules for how computers talk. Most were designed decades ago to work, not to resist attack.", "teal"],
       ["one for email", "Email", "", "muted"], ["file transfers", "File transfers", "", "muted"], ["directory lookups", "Directory lookups", "", "muted"]])
compare("c22", P[25], "THE WEB'S PROTOCOL", "HTTP and HTTPS",
        [["called HTTP", "HTTP", "Hypertext Transfer Protocol", "muted"], ["The secure version is HTTPS", "HTTPS", "encrypted: the padlock", "teal"]],
        footer=[["what it doesn't", "What the padlock promises, and doesn't: Lecture 3", "amber"]])
# Part 4
sec("c23", j(P[26], P[27]), "PART FOUR", "DNS, the Internet's Phone Book", "", [["the directory system", "The directory that was attacked"]], size=100)
flow("c24", P[28], "DNS · DOMAIN NAME SYSTEM", "Names in, numbers out",
     [["People are good with names", "You type a name", "people like names"], ["Something has to translate", "DNS translates", "the phone book"], ["it gives you a number", "An IP address", "computers like numbers"]])
flow("c25", P[29], "HOW A LOOKUP WORKS", "Ask, climb, remember",
     [["asks a DNS server", "Ask", "your provider's DNS server"], ["it asks other servers", "Climb", "the hierarchy"], ["authoritative answer", "Answer", "the authoritative one"], ["called caching", "Cache", "remember it for a while"]])
compare("c26", j(P[30], P[31], P[32]), "DNS IS A TARGET", "Two ways to attack the phone book",
        [["The first is the way", "Knock it out", "everything depending on it vanishes", "coral"], ["The second is subtler", "Wrong number", "send you to the attacker's site", "coral"]])
flow("c27", P[33], "2008 · DAN KAMINSKY", "DNS cache poisoning",
     [["fundamental flaw", "A flaw", "in how DNS servers worked"], ["DNS cache poisoning", "Poisoning", "false answers cached for everyone"], ["contacted the major software vendors", "Quiet warning", "to major vendors"], ["fixes on the same day", "Same-day fixes", "responsible disclosure"]])
cards("c28", P[34], "DNSSEC", "Signed answers, uneven adoption",
      [["abbreviated DNSSEC", "DNSSEC", "Digitally signed DNS answers that can't be faked", "teal"], ["adopted unevenly", "Adopted unevenly", "not everywhere yet", "amber"],
       ["ask your IT provider", "Ask your IT provider", "does our domain use it?", "violet"]], cols=3)
bullets("c29", P[35], "YOUR DOMAIN NAME", "A critical asset",
        [["redirect your website", "Lose it: website redirected, email intercepted", "coral"], ["strong password", "A strong password at the registrar", "teal"],
         ["a second form of login verification", "Second-factor login", "teal"], ["personal account of a former employee", "Not in an ex-employee's personal account", "amber"]])
# Part 5
sec("c30", j(P[36], P[37]), "PART FIVE", "Email: A System That Believes Whatever It's Told", "", [["where a huge proportion of attacks", "Where most attacks begin"]], size=66)
cards("c31", P[38], "DESIGNED IN THE EARLY 1980s", "Email doesn't check who sent it",
      [["does not verify who sent a message", "No sender check", "The From line is like an envelope's return address: write anything.", "coral"],
       ["chief financial officer", "Your CFO", "", "muted"], ["your bank", "Your bank", "", "muted"], ["your biggest customer", "Your biggest customer", "", "muted"]])
flow("c32", P[39], "THREE PROTECTIONS", "Bolted on later",
     [["One lets a company publish", "Allowed senders", "which servers may send"], ["One adds a digital signature", "Signature", "on outgoing mail"], ["called DMARC", "DMARC", "fail? deliver, spam, or reject"]],
     footer=[["DMARC is worth remembering", "Remember DMARC: it tells the world to reject forgeries", "teal"]])
compare("c33", P[40], "WHY A CEO SHOULD CARE", "Impersonation, both directions",
        [["look like they come from your company", "As you", "to customers, vendors, staff", "coral"], ["impersonate them to you", "To you", "as your vendors and customers", "coral"]],
        footer=[["still unprotected", "Plenty of small business domains are still unprotected", "amber"]])
bullets("c34", P[41], "THE LIMITS", "Necessary, nowhere near sufficient",
        [["stop someone from forging your exact domain", "Stops forging your exact domain", "teal"], ["look-alike domain", "Doesn't stop look-alike domains", "coral"],
         ["broken into a real email account", "Doesn't stop a hijacked real account", "coral"], ["Lecture Seven", "The worst fraud: Lecture 7", "muted"]])
# Part 6
sec("c35", j(P[42], P[43]), "PART SIX", "The Middle of the Conversation", "", [["read or change the postcard", "Anyone could read or change the postcard"]], size=100)
flow("c36", P[44], "ADVERSARY-IN-THE-MIDDLE", "Secretly between two parties",
     [["@0", "You", ""], ["secretly between two parties", "Attacker", "reading, even altering"], ["@0", "The other party", ""]],
     footer=[["man-in-the-middle", "Also: man-in-the-middle", "muted"]])
flow("c37", P[45], "THE CLASSIC EXAMPLE", "\"Free Airport Wi-Fi\"",
     [["Free Airport Wi-Fi", "Fake Wi-Fi", "a few seats away"], ["passing your traffic along", "Passed along", "to the real internet"], ["could see everything", "Saw everything", "before encryption was common"]])
flow("c38", P[46], "MODERN PHISHING KITS", "A fake page in the middle",
     [["fake login page", "Fake page", "between you and the real site"], ["passes it to the real site", "Relays password", "in real time"], ["verification code", "Relays the code", "too"],
      ["digital wristband", "Session stolen", "attacker is logged in"]],
     footer=[["the vast majority of web traffic is encrypted", "HTTPS helps, but kits get around it: Lecture 4", "amber"]])
# Part 7
sec("c39", j(P[47], P[48]), "PART SEVEN", "Routing on the Honor System", "", [["Border Gateway Protocol", "BGP: Border Gateway Protocol"]], size=110)
take("c40", P[49], "THE TRUST PROBLEM", [["\"Send me the traffic.", "text"], ["I'm the best route.\"", "text"], ["Other networks believed it.", "amber"]])
flow("c41", P[50], "FEBRUARY 2008", "Pakistan Telecom blocks YouTube",
     [["block YouTube", "Block ordered", "over an offensive video"], ["announcing, inside its own network", "Announce", "\"YouTube is here\""], ["leaked out to the wider internet", "Leaked", "to the world"], ["about two hours", "~2 hours", "YouTube unreachable"]])
compare("c42", P[51], "ACCIDENT OR ATTACK", "The same trick, on purpose",
        [["used the same technique deliberately", "Deliberate", "redirect crypto traffic", "coral"], ["cryptographically verify", "Defense", "verify who can announce", "teal"]])
take("c43", P[52], "THE PATTERN", [["Systems built on trust work beautifully", "teal"], ["until someone abuses that trust.", "coral"]],
     [["slow, hard work", "Retrofitting verification is slow, hard work"]])
# Part 8
sec("c44", P[53], "PART EIGHT", "Following One Click, Start to Finish", "", [], size=90)
take("c45", P[54], "ONE ORDINARY ACTION", [["You type your bank's address", "text"], ["and press enter.", "text"]], [["where an attacker could interfere", "At each step: where an attacker could interfere"]])
compare("c46", P[55], "STEP 1 OF 5 · DNS", "Find the bank's address",
        [["Your computer needs the bank's IP address", "What happens", "ask the DNS server", "teal"], ["Attack opportunity", "Attack", "poisoned answer, stolen domain, malware", "coral"]])
compare("c47", sp(56, 0, 6), "STEP 2 OF 5 · HANDSHAKE", "Knock on door 443",
        [["knocking on door number four hundred forty-three", "What happens", "handshake + certificate", "teal"], ["Attack opportunity", "Attack", "intercept the handshake", "coral"]])
take("c48", sp(56, 6), "THE HUMAN WEAK POINT", [["A certificate warning", "text"], ["on a site you use every day", "text"], ["means stop.", "coral"]])
flow("c49", P[57], "STEP 3 OF 5 · THE JOURNEY", "Encrypted packets cross a dozen networks",
     [["from your laptop to your office router", "Your office", "laptop, router, firewall"], ["out to your internet provider", "Your provider", ""], ["a dozen or more networks", "A dozen networks", "to the bank"]],
     footer=[["they see only scrambled data", "Watchers see scrambled data, plus some metadata", "teal"]])
flow("c50", P[58], "STEP 4 OF 5 · THE BANK", "The bank's own defenses",
     [["Its own firewall", "Firewall", "let it in?"], ["denial of service protection", "Flood filter", "denial of service protection"], ["sends back the page", "Response", "encrypted, back to you"]])
take("c51", P[59], "STEP 5 OF 5 · THE PAGE", [["Encryption protects the conversation.", "teal"], ["It doesn't prove you're talking", "coral"], ["to the right party.", "coral"]],
     [["look-alike domain", "A phishing link to a look-alike domain still shows a padlock"]])
compare("c52", P[60], "WHAT YOU CONTROL", "Only a few places",
        [["Your own computers", "Yours", "computers, network, DNS, habits", "teal", [["Your own network", "Network, Wi-Fi, firewall"], ["Your employees' habits", "Your employees' habits"]]],
         ["Everything else", "Someone else's", "providers, routing, the bank", "muted", [["choosing trustworthy partners", "Choose trustworthy partners"]]]])
take("c53", P[61], "THE BIGGER POINT", [["Scale makes the internet powerful,", "teal"], ["and makes attacks cheap to attempt.", "coral"]])
# Part 9
sec("c54", j(P[62], P[63]), "PART NINE", "Floods: Denial of Service", "", [["name the attack", "Naming the attack from the story"]], size=110)
cards("c55", P[64], "DENIAL OF SERVICE · DoS", "Overwhelm it so real users can't get in",
      [["overwhelms a system", "Denial of service", "Overwhelming a system so legitimate users can't reach it. An attack on availability.", "coral"],
       ["a thousand times an hour", "1,000 calls an hour", "", "muted"], ["Real customers can't get through", "Customers stuck", "", "muted"], ["Nothing was stolen", "Nothing stolen", "", "muted"]])
flow("c56", P[65], "DDoS AND BOTNETS", "Many machines at once",
     [["distributed denial of service", "DDoS", "can't block one source"], ["From a botnet", "Botnet", "infected machines, remote-controlled"], ["bought and rented", "For rent", "\"stress testing\" for a fee"]])
cards("c57", P[66], "WHY A SMALL BUSINESS?", "Four motives",
      [["Sometimes for extortion", "Extortion", "pay, or stay down", "coral"], ["as a distraction", "Distraction", "while another attack runs", "coral"], ["for revenge", "Revenge, causes", "or a hacktivist", "violet"],
       ["a competitor", "A competitor", "in a cutthroat market", "amber"]], cols=4)
take("c58", P[67], "THE GOOD NEWS", [["Buy it, don't build it.", "teal"]],
     [["absorbing the flood", "Hosting and delivery networks absorb floods"], ["ask your provider", "Ask your provider what protection you have"]])
# Part 10
sec("c59", j(P[68], P[69]), "PART TEN", "Firewalls, VPNs, and the Castle Model", "", [["defenses at the network level", "Network-level defenses"]], size=90)
cards("c60", P[70], "FIREWALL", "A gatekeeper between networks",
      [["gatekeeper that sits between networks", "Firewall", "Allows or blocks traffic based on rules: which doors can be knocked on, and by whom.", "teal"],
       ["Allow web traffic out", "Web out: allowed", "", "muted"], ["allow email in to the mail server", "Mail in: allowed", "", "muted"], ["block everything else", "Everything else: blocked", "", "muted"]])
compare("c61", P[71], "NEXT-GENERATION FIREWALLS", "Looking inside the traffic",
        [["Older firewalls", "Older", "addresses and ports", "muted"], ["next-generation firewalls", "NGFW", "apps and known attacks too", "teal"]])
compare("c62", P[72], "TWO KINDS OF LISTS", "Allowlist vs. denylist",
        [["An allowlist says", "Allowlist", "only these are permitted", "teal", [["more secure", "More secure"], ["more work to maintain", "More work"]]],
         ["A denylist says", "Denylist", "only these are blocked", "amber", [["Denylists are easier", "Easier"], ["only block what you already know", "Only blocks known bad"]]]],
        footer=[["whitelist and blacklist", "Older terms: whitelist, blacklist", "muted"]])
flow("c63", P[73], "VPN · VIRTUAL PRIVATE NETWORK", "An encrypted tunnel to the office",
     [["remote employee's laptop", "Remote laptop", "at home, on the road"], ["encrypted tunnel", "Encrypted tunnel", "across the public internet"], ["office network", "Office network", "as if at a desk"]])
bullets("c64", P[74], "A TOP TARGET", "Your VPN faces the internet on purpose",
        [["steals a valid VPN password", "A stolen VPN password: they're inside", "coral"], ["software flaw", "A VPN software flaw: they walk through", "coral"],
         ["Colonial Pipeline", "Colonial Pipeline, 2021: one old VPN account", "coral"], ["didn't require a second form", "with no second factor (Lecture 4)", "amber"]])
compare("c65", P[75], "THE CASTLE AND MOAT", "A hard perimeter",
        [["Inside the walls is trusted", "Inside", "trusted", "teal"], ["outside is untrusted", "Outside", "untrusted", "coral"]])
bullets("c66", P[76], "WHY IT'S CRUMBLING", "The walls don't hold everything anymore",
        [["data no longer lives only inside", "Data lives in the cloud", "amber"], ["Your employees aren't inside", "Staff work from anywhere", "amber"],
         ["flat network", "Inside a flat network, attackers roam", "coral"], ["called zero trust", "Zero trust: trust nothing by default (Lecture 9)", "teal"]])
# Part 11
sec("c67", j(P[77], P[78]), "PART ELEVEN", "Segmentation, or Why the Heating Contractor Matters", "", [["instructive breaches", "One of the most instructive breaches"]], size=62)
flow("c68", P[79], "TARGET, LATE 2013", "In through the heating contractor",
     [["heating, ventilation, and air conditioning contractor", "HVAC contractor", "compromised first"], ["billing and project management", "Billing system", "a foothold"],
      ["cash registers", "Cash registers", "malware on point of sale"], ["forty million credit and debit card numbers", "~40M cards", "stolen"]])
cards("c69", P[80], "THE LESSON", "Watertight compartments",
      [["network segmentation", "Network segmentation", "Dividing a network into zones so a compromise in one can't easily spread to others.", "teal"],
       ["billing system", "Billing", "", "muted"], ["payment systems", "Payments", "", "muted"], ["watertight compartments", "Compartments", "", "muted"]])
cards("c70", P[81], "SEGMENTATION FOR A SMALLER BUSINESS", "Simple, and very effective",
      [["guest Wi-Fi should be completely separate", "Guest Wi-Fi", "fully separate", "teal"], ["security cameras", "Cameras, gadgets", "their own segment", "teal"], ["point-of-sale systems", "Card payments", "isolated", "teal"],
       ["factory floor equipment", "Factory floor", "off the office network", "teal"], ["vendors who need remote access", "Vendors", "only what they need", "amber"]], cols=3)
# Part 12
sec("c71", j(P[82], P[83]), "PART TWELVE", "Wi-Fi and the Internet of Things", "", [["Two last topics", "Two last topics"]], size=100)
bullets("c72", P[84], "WI-FI", "Anyone in range can try",
        [["current security standard", "A current security standard?", "teal"], ["password has changed since the last employee left", "Password changed since the last departure?", "amber"],
         ["guest network is truly separate", "Guest network truly separate?", "teal"], ["gets software updates", "Access points and router updated?", "teal"]])
cards("c73", P[85], "THE INTERNET OF THINGS · IoT", "Computers nobody thinks of as computers",
      [["cameras, door locks, thermostats", "Cameras, locks", "", "teal"], ["televisions in the conference room", "Meeting-room TVs", "", "teal"], ["even coffee machines", "Coffee machines", "", "teal"],
       ["shipped with default passwords", "Default passwords", "", "coral"], ["rarely updated", "Rarely updated", "", "coral"], ["recruit it into a botnet", "Botnet recruits", "", "coral"]], cols=3)
bullets("c74", P[86], "THE RULES FOR GADGETS", "Simple and practical",
        [["Change default passwords", "Change default passwords immediately", "teal"], ["their own network segment", "Their own network segment", "teal"],
         ["Keep a list", "Keep a list; update when you can", "teal"], ["defined period", "Buy from vendors that promise updates", "amber"]])
# Part 13
sec("c75", j(P[87], P[88]), "PART THIRTEEN", "What Your Network Is Telling You", "", [["constantly generating evidence", "Your network constantly generates evidence"]], size=96)
cards("c76", P[89], "LOGS", "Records of everything",
      [["called logs", "Logs", "Records your systems write automatically: who talked to whom, who logged in from where, which lookups were made.", "teal"],
       ["passes through your firewall", "Firewall", "", "muted"], ["logs into your email", "Email logins", "", "muted"], ["asks your DNS server", "DNS lookups", "", "muted"]])
bullets("c77", P[90], "ATTACKS LEAVE TRACES", "Clues, if someone is watching",
        [["country where you have no business", "Talking to a country you don't do business in", "amber"], ["two different continents within an hour", "Logins from two continents in an hour", "amber"],
         ["registered yesterday", "A lookup for a domain registered yesterday", "amber"], ["three in the morning", "Huge data flows at 3 a.m.", "coral"]])
take("c78", P[91], "THE SMALL-BUSINESS PROBLEM", [["\"Can we see the last three months of logs?\"", "text"], ["\"We don't have them.\"", "coral"]],
     [["assume the worst", "Then, legally, you may have to assume the worst"]])
bullets("c79", P[92], "THE LESSON", "Make sure the logs exist",
        [["turned on", "Important logs turned on", "teal"], ["a year or more", "Kept a year or more", "teal"], ["can't easily delete them", "Stored where attackers can't delete them", "teal"],
         ["outsourced monitoring services", "Watching them: monitoring services (Lecture 9)", "amber"]])
# Part 14
sec("c80", j(P[93], P[94]), "PART FOURTEEN", "In the Boardroom", "", [["translate today into action", "Today, in action"]], size=130)
take("c81", j(P[95], P[96]), "THE THEME", [["Find where trust is assumed.", "teal"], ["Add verification.", "amber"]], [["six questions", "Six questions for your IT lead"]])
take("c82", P[97], "QUESTION 1 OF 6", [["What do we have exposed", "text"], ["directly to the internet?", "text"]],
     [["remote desktop, in particular", "Exposed remote desktop: almost never acceptable"]])
take("c83", P[98], "QUESTION 2 OF 6", [["Who controls our domain name,", "text"], ["and how is it protected?", "text"]],
     [["belongs to the company", "The company's account, not a person's"], ["more than one trusted person", "More than one trusted person can get in"]])
take("c84", P[99], "QUESTION 3 OF 6", [["Is our email domain protected", "text"], ["against forgery?", "text"]], [["DMARC", "Ask about DMARC, set to reject"]])
take("c85", P[100], "QUESTION 4 OF 6", [["Is our network segmented?", "text"]],
     [["guest Wi-Fi separate", "Guests, gadgets, payments separated?"], ["vendor's access", "Vendor access limited to what it needs?"]])
take("c86", P[101], "QUESTION 5 OF 6", [["What if we're hit by", "text"], ["a denial of service attack?", "text"]], [["hosting provider", "Protection through our hosting provider?"]])
take("c87", P[102], "QUESTION 6 OF 6", [["Do we have an inventory", "text"], ["of every device on our network?", "text"]], [["default passwords changed", "Default passwords changed?"]])
take("c88", P[103], "ONE CULTURAL POINT", [["Your vendors are part of", "text"], ["your attack surface.", "amber"]], [["Lecture Eight", "Vendor risk: Lecture 8"]])
# Part 15
sec("c89", j(P[104], P[105]), "PART FIFTEEN", "Lecture in Review", "", [["five big ideas", "Five big ideas"]], size=130)
num("c90", j(P[106], P[107], P[108], P[109], P[110]), "LECTURE IN REVIEW", "Five big ideas", "Idea",
    [["First, the internet", "Built for trust, not verification"], ["Second, the plumbing", "Guard your domain; set DMARC to reject"],
     ["Third, anything exposed", "Anything exposed gets found: know it, update it"], ["Fourth, the castle-and-moat", "Segment: the inside matters as much as the edge"],
     ["And fifth, your network", "Keep logs, long enough, where they can't be erased"]])
take("c91", P[111], "DO ONE THING THIS WEEK", [["Ask for a list of everything", "amber"], ["you expose to the internet.", "amber"]], [["surprised", "You may be surprised"]])
# Part 16
sec("c92", j(P[112], P[113]), "PART SIXTEEN", "Words to Know", "", [["today's vocabulary", "Today's vocabulary"]], size=150)
words_to_know("v", list(range(114, 133)))
bullets("c93", P[133], "NEXT: LECTURE 3", "Cryptography, without the math",
        [["how encryption actually works", "How encryption actually works", "teal"], ["padlock matters", "What the padlock does and doesn't guarantee", "amber"],
         ["very hard math problems", "The hard math protecting the world's secrets", "violet"], ["December twenty twenty-six warning", "Setting up Lecture 13 and the NSA warning", "muted"]])
take("c94", P[134], "THANK YOU FOR LISTENING", [["See you in Lecture 3.", "teal"]])
finish()
