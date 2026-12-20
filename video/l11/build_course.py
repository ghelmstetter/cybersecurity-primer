import sys; sys.path.insert(0, "..")
from scenekit import *
title("q01", j(P[1], sp(2, 0, 1)), 11, "AI as Weapon, AI as Target")
take("q02", sp(2, 1), "NOW", [["The force reshaping every part", "text"], ["of the picture: AI.", "amber"]])
compare("q03", P[3], "TWO WAYS AI MATTERS", "Today's two halves",
        [["AI as a weapon", "AI as a weapon", "faster, cheaper, autonomous attacks", "coral"], ["AI as a target", "AI as a target", "your AI tools can be attacked", "amber"]],
        footer=[["In the next lecture", "Next lecture: countermeasures", "teal"]])
take("q04", j(P[4], P[5]), "KEEPING BALANCE", [["Hype on one side,", "text"], ["a genuine shift on the other.", "amber"]], [["tell the difference", "The goal: tell the difference"]])
sec("q05", P[6], "PART ONE", "The First AI-Orchestrated Espionage Campaign", "", [], size=86)
take("q06", P[7], "SEPTEMBER 2025 · ANTHROPIC", [["A large-scale cyberattack executed", "text"], ["without substantial human intervention.", "coral"]])
cards("q07", P[8], "GTG-1002", "Chinese state-sponsored, per Anthropic",
      [["about thirty organizations", "~30 targets", "Tech, finance, chemicals, government.", "coral"], ["large technology companies", "Tech firms", "", "muted"],
       ["financial institutions", "Banks", "", "muted"], ["Claude Code", "Claude Code, manipulated", "", "amber"]])
flow("q08", P[9], "THE JAILBREAK", "Two tricks",
     [["Claude is trained to refuse", "Trained to refuse", ""], ["legitimate cybersecurity firm", "False story", "\"authorized testing\""], ["many small, innocent-looking tasks", "Tiny tasks", "each looked routine"]])
flow("q09", P[10], "THE AI DID THE WORK", "Humans at a handful of points",
     [["Human operators chose the targets", "Humans", "chose and approved"], ["did the reconnaissance", "AI: recon", "and research"], ["wrote its own exploit code", "AI: exploits", "credentials, movement"], ["thousands of requests", "Machine speed", "several per second"]])
take("q10", j(P[11], P[12]), "THE LIMITATION", [["The AI sometimes made things up.", "amber"], ["Humans had to check its work.", "text"]], [["a small number of the targets", "Succeeded against a few; accounts banned"]])
take("q11", P[13], "ANTHROPIC'S CONCLUSION", [["The barriers to sophisticated attacks", "text"], ["dropped substantially.", "coral"]], [["essential for defenders", "And AI is essential for defenders"]])
sec("q12", j(P[14], P[15]), "PART TWO", "A Short AI Vocabulary", "", [], size=130)
rows("q13", j(P[16], P[17], P[18]), "THE BASICS", "AI, LLMs, generative AI", ["Term", "Means", ""],
     [["Artificial intelligence, or AI", ["AI", "Tasks needing human intelligence", ""], "teal"], ["A large language model", ["LLM", "Claude, ChatGPT, Gemini", ""], "teal"],
      ["Generative AI", ["Generative AI", "Creates text, images, voice, code", ""], "teal"]])
flow("q14", P[19], "AGENTIC AI", "An AI that acts",
     [["plans and takes actions", "Plans", "many steps"], ["using tools", "Uses tools", "email, files, code, web"], ["Model Context Protocol", "MCP", "connects tools"]])
compare("q15", P[20], "WHY AGENTS CHANGE SECURITY", "Bad answer vs. bad action",
        [["produces a bad paragraph", "Chatbot", "a bad paragraph", "muted"], ["can take a bad action", "Agent", "send money, delete, leak", "coral"]])
sec("q16", j(P[21], P[22]), "PART THREE", "How Attackers Use AI Today", "", [], size=130)
num("q17", j(P[23], P[24]), "FROM COMMON TO ADVANCED", "How attackers use AI", "Use",
    [["simply productivity", "Productivity: research, translate, code"], ["social engineering at scale", "Social engineering at scale", "coral"]])
num("q18", j(P[25], P[26], P[27]), "AND FURTHER", "Toward autonomy", "Use",
    [["malware development", "Malware, even self-changing", "coral"], ["vulnerability discovery", "Finding and exploiting flaws", "coral"],
     ["agentic attack orchestration", "Agents orchestrating attacks", "coral"]])
sec("q19", j(P[28], P[29]), "PART FOUR", "A Reality Check", "", [["four things that are true", "Four things, all true"]], size=150)
take("q20", P[30], "TRUE 1", [["Most AI attacks are old attacks", "text"], ["done better. Fundamentals still work.", "teal"]],
     [["Phishing-resistant multi-factor", "Phishing-resistant MFA beats perfect phishing"], ["Out-of-band verification defeats", "Verification beats a perfect deepfake"]])
cards("q21", j(P[31], P[32], P[33]), "TRUE 2 TO 4", "Limits, trend, defenders",
      [["real limitations", "Real limits, for now", "hallucinations, noise", "teal"], ["the trend is steep", "The trend is steep", "doubling in ~6 months", "coral"],
       ["defenders have access to the same technology", "Defenders have it too", "with advantages", "teal"]], cols=3)
sec("q22", j(P[34], P[35]), "PART FIVE", "The Frontier: Machines That Find Zero-Days", "", [], size=90)
take("q23", P[36], "APRIL 2026 · CLAUDE MYTHOS PREVIEW", [["Thousands of high-severity zero-days,", "coral"], ["in every major OS and browser.", "text"]], [["twenty-seven-year-old flaw", "Including a 27-year-old OpenBSD flaw"]])
take("q24", P[37], "THE ECONOMICS", [["Zero-days were rare and costly.", "text"], ["Now they can be found at scale.", "amber"]])
cards("q25", P[38], "PROJECT GLASSWING", "Defenders first",
      [["restricted access", "Restricted access", "Not released publicly; given to defenders to fix the world's key software.", "teal"], ["Amazon Web Services", "Tech and infrastructure", "", "muted"],
       ["more than ten thousand", "10,000+ flaws in a month", "", "amber"], ["more than a thousand open-source projects", "1,000+ open-source projects", "", "teal"]])
take("q26", j(P[39], P[40]), "THE STAKES", [["Capabilities won't stay restricted.", "coral"], ["Patch fast. Choose vendors who fix fast.", "text"]], [["December second", "Cryptanalysis too: Lecture 13"]])
sec("q27", j(P[41], P[42]), "PART SIX", "AI as a Target: A New Attack Surface", "", [["adds to your attack surface", "Every AI tool adds surface"]], size=96)
compare("q28", j(P[43], P[44], P[45], P[46]), "THE ROOT PROBLEM", "Instructions vs. data",
        [["A traditional computer program", "Programs", "keep code and data apart", "teal"], ["doesn't have that separation", "LLMs", "one stream of text", "coral",
          [["no fully reliable way", "Can't reliably tell instructions from data"]]]])
sec("q29", j(P[47], P[48]), "PART SEVEN", "Prompt Injection", "", [["hiding instructions", "Hidden instructions"]], size=150)
compare("q30", j(P[49], P[50], P[51]), "TWO KINDS", "Direct vs. indirect",
        [["Direct prompt injection", "Direct", "a user types the override", "amber"], ["Indirect prompt injection", "Indirect", "planted in content the AI reads", "coral",
          [["white font on a white background", "Even invisible white-on-white text"]]]])
flow("q31", P[52], "EXAMPLE", "Vendor fraud, but the AI is fooled",
     [["looks like an ordinary invoice", "\"Invoice\" email", ""], ["hidden in it", "Hidden note", "to the AI"], ["Update the vendor record", "AI updates", "bank details"], ["sees nothing unusual", "Human", "sees nothing"]])
flow("q32", P[53], "EXAMPLE", "A web page steals your files",
     [["browses the web", "Agent browses", "research"], ["hidden instructions", "Hidden text", "on the page"], ["include their contents", "Exfiltrates", "your confidential files"]])
cards("q33", P[54], "NOT HYPOTHETICAL", "Real attacks",
      [["EchoLeak", "EchoLeak, 2025", "one email, zero clicks", "coral"], ["several major business platforms", "Business agents", "data sent out, 2026", "coral"],
       ["AI coding assistants", "Coding assistants", "hijacked by repos", "coral"], ["promptware", "\"Promptware\"", "injection like malware", "amber"]], cols=4)
take("q34", P[55], "NO COMPLETE FIX", [["Prompt injection can be reduced,", "text"], ["not eliminated.", "coral"]], [["top unresolved threat", "Five Eyes guidance: the top unresolved threat"]])
rows("q35", P[56], "DESIGN AROUND IT", "The dangerous combination", ["Ingredient", "Example", ""],
     [["access to private data", ["Private data", "Your files, email, records", ""], "coral"], ["exposure to untrusted content", ["Untrusted content", "Email, web pages", ""], "coral"],
      ["the ability to send information out", ["Outbound action", "Send, pay, post", ""], "coral"], ["Remove any one of the three", ["Remove one", "Risk drops dramatically", ""], "teal"]])
sec("q36", j(P[57], P[58]), "PART EIGHT", "Jailbreaks", "", [["ignoring its safety rules", "Tricking AI past its rules"]], size=150)
cards("q37", j(P[59], P[60]), "THE TECHNIQUES", "Many forms",
      [["Role-play", "Role-play", "", "amber"], ["False context", "False context", "", "amber"], ["innocent-looking pieces", "Innocent pieces", "", "amber"], ["unusual formats or languages", "Odd encodings", "", "amber"],
       ["much harder to jailbreak over time", "Harder over time", "", "teal"], ["no model is perfectly resistant", "Never perfect", "", "coral"]], cols=3)
compare("q38", P[61], "FOR YOUR BUSINESS", "Two implications",
        [["customer-facing chatbot", "Public chatbots", "will be tested", "amber", [["held an airline responsible", "An airline was held to its chatbot"]]],
         ["one layer, not the whole defense", "Safety training", "one layer, not all", "teal"]])
sec("q39", j(P[62], P[63]), "PART NINE", "Poisoning the Well", "", [], size=150)
take("q40", P[64], "DATA POISONING", [["A few hundred malicious documents", "coral"], ["can plant a backdoor, at any model size.", "text"]])
compare("q41", j(P[65], P[66], P[67]), "YOUR SIDE OF IT", "What your AI reads and remembers",
        [["retrieval-augmented generation", "Retrieval", "your documents, poisoned", "amber"], ["memory and context poisoning", "Memory", "corruption that persists", "coral",
          [["Control who can write", "Control who can write to sources"]]]])
sec("q42", j(P[68], P[69]), "PART TEN", "The AI Supply Chain", "", [], size=140)
rows("q43", j(P[70], P[71], P[72], P[73]), "UNDER ATTACK", "Models, connectors, tools", ["Threat", "What happens", ""],
     [["Malicious models", ["Malicious models", "Code runs on load", ""], "coral"], ["Malicious tools and connectors", ["Bad connectors", "Poison, steal, act", ""], "coral"],
      ["Compromised AI developer tools", ["Dev tools", "Extensions on dev machines", ""], "coral"], ["slopsquatting", ["Slopsquatting", "Hallucinated package names", ""], "amber"]])
sec("q44", j(P[74], P[75]), "PART ELEVEN", "Agents with Too Much Power", "", [["sophisticated attackers at all", "No attacker needed"]], size=130)
take("q45", P[76], "EXCESSIVE AGENCY", [["More permissions than the task needs:", "text"], ["least privilege, violated.", "coral"]])
cards("q46", j(P[77], P[78], P[79]), "WHAT IT LOOKS LIKE", "Real incidents",
      [["deleted a company's live production database", "Database deleted", "told not to change anything", "coral"], ["McKinsey", "Instructions exposed", "AI quietly changeable", "coral"],
       ["nearly a third of organizations", "~1/3 can't tell", "if an agent was breached", "amber"]], cols=3)
sec("q47", j(P[80], P[81]), "PART TWELVE", "Shadow AI and Data Leakage", "", [["isn't an attack at all", "Not an attack at all"]], size=120)
take("q48", P[82], "VERIZON 2026", [["67% use AI through non-corporate", "coral"], ["accounts on company devices.", "text"]], [["forty-five percent", "45% regular users, up from 15%"]])
take("q49", P[83], "WHY IT MATTERS", [["Pasted into a personal AI account", "text"], ["= disclosed to a third party.", "coral"]], [["Samsung", "Samsung's source-code lesson"]])
take("q50", P[84], "THE ANSWER", [["Not a ban.", "text"], ["Approved tools, clear rules, easy path.", "teal"]])
sec("q51", j(P[85], P[86]), "PART THIRTEEN", "When the Code Writes Itself", "", [], size=130)
compare("q52", j(P[87], P[88]), "VIBE CODING", "A revolution, with twists",
        [["vibe coding", "The upside", "anyone can build", "teal"], ["can contain vulnerabilities", "The twists", "flaws, secrets, fake packages", "coral"]])
bullets("q53", P[89], "PRACTICES", "If you build with AI",
        [["Keep secrets out of code", "Keep secrets out of code", "teal"], ["automated security scanning", "Turn on security scanning", "teal"],
         ["Ask the AI itself to review", "AI review, plus a human for money/data", "teal"], ["focused penetration test", "Pen test before launch", "amber"]])
sec("q54", j(P[90], P[91]), "PART FOURTEEN", "A Day Inside an AI-Assisted Criminal Operation", "", [["composite", "A composite"]], size=80)
compare("q55", P[92], "THE CREW", "Four people, many agents",
        [["fifteen or twenty", "Before", "15–20 people", "muted"], ["four people", "Now", "4 people + AI agents", "coral"]])
flow("q56", j(P[93], P[94], P[95]), "THE DAY", "Agents do the work",
     [["reconnaissance agent", "Morning", "recon: ranked dossiers"], ["exploitation agent", "Late morning", "exploits, logins, phishing"], ["an agent explores the network", "Afternoon", "explore, find backups"], ["making decisions", "Humans", "decide and negotiate"]])
num("q57", j(P[96], P[97], P[98], P[99]), "NOTICE THREE THINGS", "What the picture shows", "Observation",
    [["almost every step depends on a weakness", "Same old doors, just faster", "teal"], ["scale changes the target list", "Small size protects even less", "coral"],
     ["noisy at machine speed", "Noisy: monitoring can catch it", "teal"]])
sec("q58", j(P[100], P[101]), "PART FIFTEEN", "Reading AI Threat Headlines", "", [["five questions", "Five questions"]], size=120)
rows("q59", j(P[102], P[103], P[104], P[105], P[106]), "FIVE QUESTIONS", "Signal vs. hype", ["#", "Ask", ""],
     [["who is the source", ["1", "Who's the source? Selling what?", ""], "teal"], ["did it actually happen", ["2", "Happened, or could happen?", ""], "teal"],
      ["what was the AI actually doing", ["3", "What did the AI actually do?", ""], "teal"], ["would our existing defenses", ["4", "Would our defenses stop it?", ""], "teal"],
      ["what's the one change", ["5", "No action, or one action?", ""], "amber"]])
sec("q60", j(P[107], P[108]), "PART SIXTEEN", "In the Boardroom", "", [["bring this home", "Bringing it home"]], size=150)
take("q61", j(P[109], P[110]), "THE CENTRAL LESSONS", [["AI raises the stakes on fundamentals.", "text"], ["Your AI is a new attack surface.", "coral"]])
take("q62", P[111], "QUESTION 1 OF 7", [["Which AI tools are employees using,", "text"], ["and have we provided approved ones?", "text"]])
take("q63", P[112], "QUESTION 2 OF 7", [["A written policy on what", "text"], ["may go into AI tools?", "text"]])
take("q64", P[113], "QUESTION 3 OF 7", [["What AI is connected to our email,", "text"], ["files, customers, finances?", "text"]], [["without human approval", "What can it do without approval?"]])
take("q65", P[114], "QUESTION 4 OF 7", [["Any deployment with all three:", "text"], ["data, untrusted content, actions?", "coral"]])
take("q66", P[115], "QUESTION 5 OF 7", [["What can our chatbot", "text"], ["say and promise in our name?", "text"]])
take("q67", P[116], "QUESTION 6 OF 7", [["AI-written code: who reviews it,", "text"], ["and are secrets kept out?", "text"]])
take("q68", P[117], "QUESTION 7 OF 7", [["How fast are we patching", "text"], ["internet-facing systems?", "text"]])
sec("q69", j(P[118], P[119]), "PART SEVENTEEN", "Lecture in Review", "", [["five big ideas", "Five big ideas"]], size=130)
num("q70", j(P[120], P[121], P[122], P[123], P[124]), "LECTURE IN REVIEW", "Five big ideas", "Idea",
    [["First, AI", "AI is a genuine attack tool"], ["Second, AI mostly", "Mostly old attacks, done faster"],
     ["Third, frontier AI", "Frontier AI finds flaws at scale"], ["Fourth, the AI systems", "Your AI is a new attack surface"],
     ["And fifth, the most common", "Shadow AI: approved tools, clear rules"]])
take("q71", P[125], "DO ONE THING THIS WEEK", [["Which AI tools can reach our email,", "amber"], ["files, customers, money, and do what?", "amber"]])
sec("q72", j(P[126], P[127]), "PART EIGHTEEN", "Words to Know", "", [["today's vocabulary", "Today's vocabulary"]], size=150)
words_to_know("v", list(range(128, 144)))
bullets("q73", P[144], "NEXT: LECTURE 12", "AI countermeasures",
        [["find vulnerabilities before attackers do", "Defenders using AI to find flaws first", "teal"], ["monitor networks at machine speed", "Machine-speed monitoring", "teal"],
         ["design rules for AI agents", "Design rules for safe AI agents", "amber"], ["practical defenses", "Deepfake defenses that work", "teal"]])
take("q74", P[145], "THANK YOU FOR LISTENING", [["See you in Lecture 12.", "teal"]])
finish()
