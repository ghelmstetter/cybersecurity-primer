import sys; sys.path.insert(0, "..")
from scenekit import *
title("k01", j(P[1], sp(2, 0, 1)), 7, "The Human Layer: Social Engineering")
take("k02", sp(2, 1), "TODAY", [["The part that can't be patched:", "text"], ["people.", "amber"]])
take("k03", P[3], "REMEMBER THIS", [["People who fall for these attacks", "text"], ["are not stupid.", "teal"]],
     [["smart, conscientious, and helpful", "Attackers exploit helpfulness and care"], ["doesn't lead to disaster", "Goal: one fooled person isn't a disaster"]])
take("k04", P[4], "WHERE WE BEGIN", [["A video call.", "teal"]])
sec("k05", P[5], "PART ONE", "Everyone on the Call Was Fake", "", [], size=110)
take("k06", P[6], "EARLY 2024 · ARUP, HONG KONG", [["A message from the CFO", "text"], ["about a confidential transaction.", "amber"]])
flow("k07", j(P[7], P[8]), "THE EMPLOYEE DID THE RIGHT THING", "Suspicious, so they verified",
     [["The employee was suspicious", "Suspicious", "maybe phishing"], ["joined a video conference", "Video call", "CFO and colleagues"], ["doubts were put to rest", "Reassured", ""], ["fifteen transfers", "15 transfers", "~US$25 million"]])
take("k08", P[9], "THE TRUTH", [["None of the people on the call were real.", "coral"], ["Only the victim was human.", "text"]], [["publicly available footage", "Built from public footage"]])
take("k09", P[10], "ARUP'S CIO", [["Systems weren't breached.", "text"], ["Trust between colleagues was.", "coral"]])
take("k10", P[11], "WHAT IT MEANS", [["They verified through another channel,", "text"], ["and that channel was faked too.", "coral"]])
sec("k11", j(P[12], P[13]), "PART TWO", "Why Hacking People Works", "", [["manipulating people", "Manipulating people, not machines"]], size=130)
take("k12", P[14], "MENTAL SHORTCUTS", [["Attackers use the same principles", "text"], ["of persuasion as marketers.", "amber"]], [["Robert Cialdini", "Robert Cialdini's principles"]])
rows("k13", j(P[15], P[16], P[17]), "THE TRIGGERS", "Authority, urgency, social proof", ["Trigger", "In an attack", ""],
     [["Authority.", ["Authority", "\"From the CEO / IRS / IT\"", ""], "coral"], ["Urgency and scarcity.", ["Urgency", "\"Before the bank closes\"", ""], "coral"],
      ["Social proof.", ["Social proof", "\"Everyone's done it\"", ""], "amber"]],
     footer=[["the single most reliable red flag", "Urgency: the most reliable red flag", "coral"]])
rows("k14", j(P[18], P[19], P[20], P[21]), "THE TRIGGERS", "And the rest", ["Trigger", "In an attack", ""],
     [["Liking and familiarity.", ["Familiarity", "Shared names, inside details", ""], "amber"], ["Reciprocity.", ["Reciprocity", "A favor, then an ask", ""], "amber"],
      ["Commitment and consistency.", ["Consistency", "Small step, then escalate", ""], "amber"], ["helpfulness", ["Helpfulness", "A virtue, and attack surface", ""], "coral"]])
compare("k15", P[22], "TWO MODES OF THINKING", "Fast vs. slow",
        [["fast, automatic, intuitive mode", "Fast", "automatic, where we live", "coral"], ["slow, deliberate, analytical mode", "Slow", "careful, notices what's off", "teal",
          [["force the switch to slow mode", "Defense: force the switch for anything important"]]]])
sec("k16", j(P[23], P[24]), "PART THREE", "The Phishing Family", "", [["cast out lures", "Casting lures"]], size=130)
compare("k17", P[25], "MASS PHISHING", "Generic lures, huge scale",
        [["Your package couldn't be delivered", "The lures", "package, locked account, invoice", "muted"], ["Generative AI", "Now with AI", "flawless in any language", "coral"]])
rows("k18", j(P[26], P[27], P[28]), "TARGETED PHISHING", "Spear, whale, clone", ["Type", "What it is", ""],
     [["Spear phishing is", ["Spear", "Researched, aimed at you", ""], "coral"], ["Whaling is", ["Whaling", "Aimed at executives", ""], "coral"],
      ["Clone phishing", ["Clone", "Real email, swapped link", ""], "amber"]])
rows("k19", j(P[29], P[30], P[31], P[32], P[33]), "BEYOND EMAIL", "Text, voice, QR, chat", ["Type", "Channel", ""],
     [["Smishing", ["Smishing", "Text: bypasses filters", ""], "coral"], ["Vishing", ["Vishing", "Voice, maybe a cloned one", ""], "coral"],
      ["Quishing", ["Quishing", "QR codes, on personal phones", ""], "amber"], ["collaboration tools", ["Chat", "Workplace chat, shared docs", ""], "amber"]],
     footer=[["higher median success rate", "Mobile channels succeed more often than email", "coral"]])
sec("k20", P[34], "PART FOUR", "Pretexting, and the Ten-Minute Call", "", [], size=110)
cards("k21", j(P[35], P[36]), "PRETEXTING", "A believable story, a role",
      [["locked out on their first day", "New hire, locked out", "", "amber"], ["The auditor", "The auditor", "", "amber"], ["lost their phone", "Executive abroad", "", "amber"],
       ["past-due invoice", "Vendor clerk", "", "amber"]], cols=4)
cards("k22", P[37], "MGM RESORTS · SEPTEMBER 2023", "Ten days of disruption",
      [["digital room keys", "Room keys failed", "", "coral"], ["pen and paper", "Hours-long lines", "", "coral"], ["Slot machines went dark", "Slots dark", "", "coral"],
       ["one hundred million dollars", "~$100M hit", "", "amber"]], cols=4)
flow("k23", P[38], "THE TEN-MINUTE BREAK-IN", "A call to the help desk",
     [["on LinkedIn", "LinkedIn", "find an employee"], ["called the company's IT help desk", "Help desk call", "pose as them"], ["reset the account's credentials", "Reset", "credentials handed over"], ["deployed ransomware", "Ransomware", ""]])
take("k24", P[39], "SCATTERED SPIDER", [["Their skill wasn't malware.", "text"], ["It was talking.", "amber"]],
     [["young, native English speakers", "Young, native English speakers"], ["fifteen million dollars", "Caesars reportedly paid ~$15M"]])
take("k25", P[40], "THE LESSON IS PROCESS", [["They asked a helpful person", "text"], ["to bypass the technology.", "coral"]], [["Find them", "Every phone-call-to-access process: find them"]])
sec("k26", j(P[41], P[42]), "PART FIVE", "Business Email Compromise", "", [["hurts businesses the most", "The costliest form"]], size=120)
take("k27", j(P[43], P[44]), "BEC", [["~$3 billion reported in 2025.", "coral"], ["No malware. No links.", "text"]], [["second only to investment fraud", "Second only to investment fraud"]])
compare("k28", j(P[45], P[46]), "VARIATION 1", "CEO fraud",
        [["urgent, confidential payment", "The ask", "an urgent, secret payment", "coral"], ["buy gift cards", "Or", "gift card codes", "amber"]],
        footer=[["don't discuss this with anyone yet", "\"Don't discuss this with anyone yet\"", "coral"]])
flow("k29", P[47], "VARIATION 2 · THE MOST DANGEROUS", "Vendor invoice fraud",
     [["the supplier's real email account", "Supplier hacked", "real mailbox"], ["reading the supplier's email for weeks", "They read", "for weeks"], ["one change: the bank account number", "One change", "the bank account"]],
     footer=[["the integrity attack", "An integrity attack: something was changed", "amber"]])
cards("k30", j(P[48], P[49]), "AND MORE", "Other variations",
      [["payroll diversion", "Payroll diversion", "\"update my direct deposit\"", "coral"], ["impersonate attorneys", "Fake attorneys", "a confidential matter", "coral"],
       ["redirect closing funds", "Real estate", "closing funds redirected", "coral"]], cols=3)
take("k31", P[50], "NOBODY IS IMMUNE", [["Google and Facebook wired", "text"], ["$100M+ to a fake supplier.", "coral"]])
take("k32", P[51], "HIDDEN INBOX RULES", [["Mysterious inbox rules", "text"], ["= a serious incident.", "coral"]], [["\"bank,\" \"invoice,\" \"fraud,\" or \"payment\"", "\"bank,\" \"invoice,\" \"fraud\" → hidden folder"]])
sec("k33", j(P[52], P[53]), "PART SIX", "Anatomy of a Vendor Fraud, Week by Week", "", [["patient and professional", "Patient and professional"]], size=86)
flow("k34", P[54], "WEEK ONE", "It starts at your supplier",
     [["packaging materials", "Your supplier", "packaging"], ["a shared document notification", "Phish", "fake shared doc"], ["enters her email password", "Password", "or session captured"], ["access to her mailbox", "Mailbox", "taken"]])
bullets("k35", P[55], "WEEK TWO", "They read, quietly",
        [["invoice, payment, wire, and remittance", "Search: invoice, payment, wire", "amber"], ["which customers owe the most money", "Who owes the most", "amber"],
         ["eighty thousand dollars a month", "You: ~$80K a month", "coral"], ["hidden inbox rule", "Your emails → hidden folder", "coral"]])
flow("k36", j(P[56], P[57]), "WEEK THREE", "The perfect email",
     [["look-alike domain", "Look-alike domain", "a backup"], ["from her real mailbox", "Real mailbox", "her usual style"], ["new account details", "New bank details", "letterhead"], ["the criminals answer it themselves", "Questions?", "they answer them"]])
flow("k37", j(P[58], P[59]), "WEEKS FOUR TO SIX", "Paid, gone, discovered",
     [["Eighty thousand dollars", "$80,000", "paid"], ["moved onward within hours", "Moved on", "within hours"], ["The supplier calls", "Supplier calls", "\"when will you pay?\""]])
rows("k38", j(P[60], P[61], P[62]), "WHERE IT COULD STOP", "Two places", ["Where", "Control", ""],
     [["At the supplier", ["Supplier", "Phishing-resistant MFA; watch inbox rules", ""], "teal"],
      ["a simple, mandatory rule", ["You", "Call a number already on file", ""], "amber"], ["A hold on the first payment", ["You", "Hold first payment; second approver", ""], "teal"]])
take("k39", P[63], "AFTER THE FACT", [["Call your bank and file with IC3", "amber"], ["within a day or two.", "amber"]], [["Recovery Asset Team", "FBI's Recovery Asset Team can freeze funds"]])
take("k40", P[64], "WHO BEARS THE LOSS?", [["Check contracts and insurance now:", "text"], ["fraud coverage is often lower.", "coral"]], [["social engineering fraud", "\"Social engineering\" or funds transfer fraud"]])
sec("k41", j(P[65], P[66]), "PART SEVEN", "Look-Alikes and Imposters", "", [["technical tricks", "The technical tricks"]], size=120)
rows("k42", P[67], "TYPOSQUATTING", "Almost the right name", ["Trick", "Example", ""],
     [["Swapping two letters", ["Swap", "exmaple.com", ""], "coral"], ["Adding a hyphen", ["Hyphen", "ex-ample.com", ""], "coral"],
      ["dot co instead of dot com", ["Ending", "example.co", ""], "coral"], ["look like the letter \"m.\"", ["rn → m", "exarnple.com", ""], "coral"]], numcol=False)
compare("k43", j(P[68], P[69]), "DISPLAY NAMES", "What DMARC can't stop",
        [["Display name spoofing", "Display name", "\"Jane Smith, CEO\" from any address", "coral"], ["especially DMARC", "DMARC", "stops exact forgeries only", "teal",
          [["genuinely compromised account", "Not look-alikes or hacked accounts"]]]])
rows("k44", j(P[70], P[71], P[72]), "MORE TERMS", "Other tricks", ["Term", "What it is", ""],
     [["A tech support scam", ["Tech support scam", "Fake support wants remote access", ""], "coral"], ["A watering hole attack", ["Watering hole", "Poison a site targets visit", ""], "amber"],
      ["clickjacking", ["Clickjacking", "Invisible button over a real one", ""], "amber"]])
sec("k45", j(P[73], P[74]), "PART EIGHT", "Deepfakes and Synthetic People", "", [["growing quickly", "Growing quickly"]], size=110)
take("k46", P[75], "DEEPFAKE", [["A convincing voice clone", "text"], ["from seconds of speech.", "coral"]], [["outgoing voicemail greeting", "Interviews, videos, even your voicemail greeting"]])
flow("k47", P[76], "VOICE-CLONE FRAUD", "Better, cheaper, live",
     [["twenty nineteen", "2019", "UK energy firm: €220K"], ["Real-time voice cloning", "Real-time voice", "live conversation"], ["real-time video deepfakes", "Real-time video", "Arup"]])
take("k48", P[77], "FBI 2025 REPORT", [["20,000+ AI-related complaints,", "amber"], ["~$900M in losses.", "coral"]])
bullets("k49", P[78], "FAKE REMOTE HIRES", "North Korean IT workers",
        [["stolen or fake identities", "Stolen or fake identities", "coral"], ["real-time video deepfakes during interviews", "Deepfaked interviews", "coral"],
         ["at least one in-person meeting", "Verify: in person or checked ID", "teal"], ["reluctance to appear on camera", "Red flags: camera-shy, odd shipping", "amber"]])
take("k50", P[79], "THE HARD LESSON", [["A voice or a face", "text"], ["is no longer proof of identity.", "coral"]])
sec("k51", j(P[80], P[81]), "PART NINE", "Process Beats Perception", "", [], size=130)
take("k52", P[82], "THE MOST IMPORTANT IDEA", [["Don't rely on detecting the fake.", "text"], ["Rely on processes that work anyway.", "amber"]])
flow("k53", P[83], "OUT-OF-BAND VERIFICATION", "A channel the attacker doesn't control",
     [["asks you to change a vendor's bank details", "Request", "email, call or video"], ["you don't call the phone number in the email", "Not their number", ""], ["a phone number you already had on file", "Your number", "already on file"], ["someone you know", "Known person", "confirms"]])
rows("k54", j(P[84], P[85], P[86]), "MORE CONTROLS", "Make fooling one person not enough", ["Control", "How", ""],
     [["dual control for payments", ["Dual control", "Two people for payments and changes", ""], "teal"], ["a mandatory pause", ["Pause", "Hold first payment to a new account", ""], "teal"],
      ["code words", ["Code words", "A deepfake won't know it", ""], "teal"]])
take("k55", P[87], "PERMISSION TO SLOW DOWN", [["No one is ever penalized", "text"], ["for verifying a request, even yours.", "amber"]], [["thank them publicly", "And thank people who do"]])
cards("k56", j(P[88], P[89]), "AND TECHNICAL SUPPORT", "Each catches some",
      [["help desk procedures", "Hardened help desk", "", "teal"], ["visible banner", "External-email banner", "", "teal"], ["DMARC on your own domain", "DMARC", "", "teal"],
       ["Phishing-resistant multi-factor", "Phishing-resistant MFA", "", "teal"], ["suspicious inbox rules", "Inbox-rule alerts", "", "teal"], ["Process is the backstop", "Process: the backstop", "", "amber"]], cols=3)
sec("k57", j(P[90], P[91]), "PART TEN", "Training That Actually Works", "", [["actually works", "What the evidence says"]], size=120)
rows("k58", j(P[92], P[93], P[94]), "WHAT WORKS", "Training that sticks", ["#", "Principle", ""],
     [["frequent and short", ["1", "Frequent and short", ""], "teal"], ["relevant and current", ["2", "Real, current examples", ""], "teal"],
      ["simulated phishing, done well", ["3", "Simulations without shame", ""], "teal"], ["how many people reported", ["Measure", "Reports, not clicks", ""], "amber"]])
rows("k59", j(P[95], P[96], P[97]), "WHAT WORKS", "Reporting and roles", ["#", "Principle", ""],
     [["make reporting effortless", ["4", "One-click reporting, thanked", ""], "teal"], ["train for the roles that matter most", ["5", "Finance, assistants, HR, help desk", ""], "teal"],
      ["can't eliminate it", ["Remember", "Contain the damage when fooled", ""], "amber"]])
sec("k60", j(P[98], P[99]), "PART ELEVEN", "You Are a Target", "", [["speak directly to you", "Speaking to you directly"]], size=140)
cards("k61", P[100], "WHY YOU", "One of the most valuable targets",
      [["Your name gives authority", "Your name", "authority for fakes", "coral"], ["Your email account", "Your inbox", "perfect for BEC", "coral"], ["raw material for impersonation", "Your profile", "deepfake material", "coral"],
       ["your family", "Family, assistant", "paths to you", "amber"]], cols=4)
bullets("k62", j(P[101], P[102], P[103]), "PRACTICAL STEPS", "Protect yourself",
        [["your travel schedule", "Watch what's public: travel, family", "amber"], ["strongest available authentication", "Passkeys, password manager, SIM PIN", "teal"],
         ["Never ask for an exception for yourself", "Never ask for an exception", "coral"]])
take("k63", j(P[104], P[105]), "AND AT HOME", [["A family code word.", "teal"], ["Model the behavior.", "text"]], [["admitting to having almost fallen", "Admit when you almost fell for one"]])
sec("k64", j(P[106], P[107]), "PART TWELVE", "A Reporting Culture: Two Fridays", "", [], size=110)
flow("k65", P[108], "FRIDAY, VERSION ONE", "Rosa stays quiet",
     [["enters her password", "Rosa clicks", "enters password"], ["Something feels off", "Feels off", "4:30 Friday"], ["careless employees", "Remembers shaming", "\"careless employees\""], ["goes home", "Says nothing", ""]])
flow("k66", P[109], "THE COST", "$140,000 and a client's trust",
     [["hidden forwarding rule", "Weekend", "mailbox taken, rule set"], ["changed bank details", "Monday", "fake invoices from Rosa"], ["a hundred and forty thousand dollars", "$140K lost", "client questions trust"]])
flow("k67", P[110], "FRIDAY, VERSION TWO", "Rosa calls",
     [["click the report button", "Rosa reports", "nobody will be angry"], ["Within ten minutes", "10 minutes", "reset, revoke, check rules"], ["four other people", "Pulled", "from 4 other inboxes"], ["half an hour of IT time", "Cost", "half an hour"]])
take("k68", P[111], "THE DIFFERENCE", [["Whether reporting a mistake", "text"], ["feels safe and expected.", "teal"]])
bullets("k69", P[112], "AS A LEADER", "Behaviors that matter",
        [["Never shame people", "Never shame people", "teal"], ["Thank people who report", "Thank reporters by name", "teal"], ["works after hours", "Reporting works after hours", "teal"],
         ["how many reported it, and how fast", "Measure reports and speed", "amber"]])
sec("k70", j(P[113], P[114]), "PART THIRTEEN", "In the Boardroom", "", [["bring this home", "Bringing it home"]], size=150)
take("k71", j(P[115], P[116]), "THE CENTRAL LESSON", [["Don't depend on spotting fakes.", "text"], ["Verify, use two people, slow down.", "amber"]])
take("k72", P[117], "QUESTION 1 OF 9", [["Can one person send a big payment", "text"], ["or change bank details alone?", "text"]])
take("k73", P[118], "QUESTION 2 OF 9", [["Our exact procedure", "text"], ["for vendor bank changes?", "text"]], [["a hold on first payments", "Known number? Hold on first payments?"]])
take("k74", P[119], "QUESTION 3 OF 9", [["Have I told finance, in writing,", "text"], ["to verify requests from me?", "text"]])
take("k75", P[120], "QUESTION 4 OF 9", [["Code words for urgent", "text"], ["money or access requests?", "text"]])
take("k76", P[121], "QUESTION 5 OF 9", [["How does our help desk", "text"], ["verify identity before resets?", "text"]])
take("k77", P[122], "QUESTION 6 OF 9", [["Training: frequent, relevant,", "text"], ["focused on reporting?", "text"]], [["reporting rate", "What's our reporting rate?"]])
take("k78", P[123], "QUESTION 7 OF 9", [["Role-specific training for", "text"], ["finance, HR, assistants, help desk?", "text"]])
take("k79", P[124], "QUESTION 8 OF 9", [["Remote hires:", "text"], ["are they who they claim?", "text"]])
take("k80", P[125], "QUESTION 9 OF 9", [["Do we monitor look-alike domains,", "text"], ["inbox rules, unusual logins?", "text"]])
sec("k81", j(P[126], P[127]), "PART FOURTEEN", "Lecture in Review", "", [["five big ideas", "Five big ideas"]], size=130)
num("k82", j(P[128], P[129], P[130], P[131], P[132]), "LECTURE IN REVIEW", "Five big ideas", "Idea",
    [["First, social engineering", "Shortcuts fool smart people: fix process"], ["Second, phishing", "Phishing arrives everywhere, now flawless"],
     ["Third, business email compromise", "BEC: one call to a known number stops it"], ["Fourth, deepfakes", "A face or voice is no longer proof"],
     ["And fifth, effective training", "Train for reporting; make slowing down safe"]])
take("k83", P[133], "DO ONE THING THIS WEEK", [["Bank detail changes: call a number on file", "amber"], ["and get a second approver.", "amber"]])
sec("k84", j(P[134], P[135]), "PART FIFTEEN", "Words to Know", "", [["today's vocabulary", "Today's vocabulary"]], size=150)
words_to_know("v", list(range(136, 155)))
bullets("k85", P[155], "NEXT: LECTURE 8", "Nation-states and the cloud",
        [["destroyed centrifuges in Iran", "The weapon that broke centrifuges", "teal"], ["hid inside a trusted software update", "A poisoned software update", "coral"],
         ["half-second delay", "A half-second delay that saved the internet", "amber"], ["it's in the cloud", "\"It's in the cloud\" isn't security", "amber"]])
take("k86", P[156], "THANK YOU FOR LISTENING", [["See you in Lecture 8.", "teal"]])
finish()
