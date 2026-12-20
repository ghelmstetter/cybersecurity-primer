import sys; sys.path.insert(0, "..")
from scenekit import *
title("r01", j(P[1], sp(2, 0, 1)), 12, "Fighting Back: AI Countermeasures")
cards("r02", sp(2, 1), "LAST TIME", "AI as weapon and target",
      [["espionage at machine speed", "Machine-speed espionage", "", "coral"], ["zero-days by the thousands", "Zero-days by thousands", "", "coral"], ["Deepfakes", "Deepfakes", "", "coral"],
       ["no complete fix", "Prompt injection", "", "coral"]], cols=4)
take("r03", P[3], "TODAY: WHAT TO DO", [["AI on the defender's side,", "teal"], ["and adopting AI safely.", "text"]], [["concrete design rules", "Design rules that hold even when injection succeeds"]])
take("r04", P[4], "WHERE WE BEGIN", [["A browser.", "teal"]])
sec("r05", P[5], "PART ONE", "Two Hundred Seventy-One Bugs", "", [], size=110)
cards("r06", j(P[6], P[7]), "FIREFOX", "Among the most scrutinized software",
      [["open source", "Open source", "", "teal"], ["bug bounty program", "Bug bounty", "", "teal"], ["automated fuzzing", "Years of fuzzing", "", "teal"], ["dedicated security team", "Security team", "", "teal"]], cols=4)
take("r07", P[8], "SPRING 2026 · MOZILLA + MYTHOS PREVIEW", [["271 vulnerabilities fixed", "amber"], ["in a single release.", "text"]], [["more than ten times", "10x the previous AI generation"]])
take("r08", P[9], "ACROSS GLASSWING", [["10,000+ high and critical flaws", "amber"], ["found in about a month.", "text"]], [["over six thousand issues", "Plus 6,000+ in open source"]])
take("r09", P[10], "WHY START HERE", [["Every fixed flaw is one", "text"], ["no attacker will ever use.", "teal"]], [["never been enough skilled people", "For once, defenders aren't outnumbered"]])
flow("r10", P[11], "THE CATCH", "The bottleneck moves",
     [["AI can find flaws faster", "Finding", "AI: fast"], ["verification, disclosure, and patching", "Fixing", "humans: slower"], ["about two weeks", "~2 weeks", "to patch, on average"], ["every customer", "Then you", "must install it"]])
sec("r11", j(P[12], P[13]), "PART TWO", "The Defender's Advantages", "", [["structural advantages", "Structural advantages"]], size=130)
num("r12", j(P[14], P[15], P[16], P[17]), "FOUR ADVANTAGES", "If defenders use them", "Advantage",
    [["defenders know the terrain", "They know the terrain"], ["defenders have the data", "They have the data"],
     ["use AI openly and at scale", "They use AI openly"], ["defenders can fix things", "They can fix flaws forever", "amber"]])
take("r13", P[18], "NOT AUTOMATIC", [["The advantages only matter", "text"], ["if defenders deploy and act.", "amber"]])
sec("r14", j(P[19], P[20]), "PART THREE", "AI in the Security Operations Center", "", [], size=100)
take("r15", P[21], "THE PROBLEM", [["Alert fatigue:", "text"], ["the real attack lost in the noise.", "coral"]], [["shortage of skilled security analysts", "Plus a global analyst shortage"]])
rows("r16", P[22], "WHAT AI DOES", "Triage to response", ["Capability", "Example", ""],
     [["triage alerts", ["Triage", "Investigates and explains each alert", ""], "teal"], ["connect related events", ["Correlate", "Three oddities = one attack", ""], "teal"],
      ["answer analysts' questions", ["Answer", "\"Every machine this account touched\"", ""], "teal"], ["take initial response actions", ["Respond", "Isolate, disable, block in seconds", ""], "amber"]])
take("r17", P[23], "WHY SPEED MATTERS", [["Next-morning detection", "text"], ["is too slow for AI-driven attacks.", "coral"]])
bullets("r18", P[24], "ASK YOUR PROVIDERS", "How they use AI",
        [["How much faster", "How much faster are investigations?", "teal"], ["What actions can they take automatically", "What happens automatically?", "teal"],
         ["isn't missing things", "How do they check the AI?", "teal"], ["humans remain accountable", "Who's accountable?", "amber"]])
sec("r19", j(P[25], P[26]), "PART FOUR", "AI That Finds and Fixes Flaws", "", [], size=120)
compare("r20", j(P[27], P[28]), "BEYOND GLASSWING", "Finding and fixing automatically",
        [["AI Cyber Challenge", "DARPA AIxCC", "find and patch, open-sourced", "teal"], ["AI security review", "In development", "flags flaws as code is written", "teal"]])
take("r21", j(P[29], P[30]), "THE NEAR TERM", [["More patches than ever,", "text"], ["partly for good reasons.", "teal"]], [["tireless junior security reviewer", "If you build: use AI as a security reviewer"]])
sec("r22", j(P[31], P[32]), "PART FIVE", "AI Against Fraud and Phishing", "", [["nearly invisible", "Catching what filters missed"]], size=120)
cards("r23", P[33], "BEHAVIORAL EMAIL SECURITY", "Learning your normal",
      [["model the normal patterns", "Your normal", "Who emails whom, how they write, what they ask for.", "teal"], ["doesn't match her writing style", "Wrong style", "", "coral"],
       ["suddenly requesting a change", "New bank request", "", "coral"], ["slightly different domain", "Look-alike thread", "", "coral"]])
take("r24", P[34], "ASK YOUR BANK", [["What fraud detection and", "text"], ["payment verification do you offer?", "amber"]])
compare("r25", P[35], "DEEPFAKE DETECTION", "One layer, not the defense",
        [["detect deepfakes", "Detection", "an arms race it may lose", "muted"], ["verify sensitive requests", "Verification", "works however good the fake", "teal"]])
sec("r26", j(P[36], P[37]), "PART SIX", "AI Governance: Adopting AI Safely", "", [["most direct influence", "Your most direct influence"]], size=110)
rows("r27", j(P[38], P[39], P[40], P[41]), "THE ESSENTIALS", "Light governance", ["#", "Piece", ""],
     [["an inventory", ["1", "An inventory of AI in use", ""], "teal"], ["an owner", ["2", "An accountable owner", ""], "teal"],
      ["approved tools under business agreements", ["3", "Approved tools, business terms", ""], "amber"]],
     footer=[["make the safe path the easy path", "Make the safe path the easy path", "teal"]])
rows("r28", j(P[42], P[43], P[44]), "THE ESSENTIALS", "Rules and questions", ["#", "Piece", ""],
     [["acceptable use policy", ["4", "An acceptable use policy", ""], "teal"], ["vendor questions", ["5", "Questions for AI vendors", ""], "teal"],
      ["AI Risk Management Framework", ["Help", "NIST AI RMF as a checklist", ""], "muted"]])
sec("r29", j(P[45], P[46]), "PART SEVEN", "Design Rules for AI Agents", "", [["safe even if they're manipulated", "Safe even when manipulated"]], size=120)
take("r30", P[47], "THE RIGHT QUESTION", [["Not \"how do we prevent it?\"", "text"], ["\"What's the worst if it's tricked?\"", "amber"]], [["designing for containment", "Designing for containment"]])
take("r31", P[48], "RULE 1", [["Least privilege for agents.", "teal"], ["Separate, scoped credentials.", "text"]])
rows("r32", P[49], "RULE 2 · BREAK THE LETHAL TRIFECTA", "Never all three in one agent", ["Ingredient", "Example", ""],
     [["access to private data", ["Private data", "Files, records", ""], "coral"], ["exposed to untrusted content", ["Untrusted content", "Outside email, web", ""], "coral"],
      ["ability to communicate externally", ["External communication", "Send, request, post", ""], "coral"], ["split it across separate agents", ["If needed", "Split agents or add a human", ""], "teal"]])
rows("r33", j(P[50], P[51], P[52], P[53]), "RULES 3 TO 6", "Approve, separate, restrict, sandbox", ["Rule", "In practice", ""],
     [["human in the loop", ["3 · Human approval", "Money, messages, deletion", ""], "teal"], ["separate reading from acting", ["4 · Read ≠ act", "Readers can't act", ""], "teal"],
      ["restrict where agents can send", ["5 · Allowlist", "Limited destinations", ""], "teal"], ["contain agents that write and run code", ["6 · Sandbox", "Code runs isolated", ""], "teal"]])
rows("r34", j(P[54], P[55], P[56], P[57]), "RULES 7 TO 10", "Log, stop, distrust, protect", ["Rule", "In practice", ""],
     [["log everything agents do", ["7 · Log", "Every action and tool call", ""], "teal"], ["have a kill switch", ["8 · Kill switch", "Disable and revoke fast", ""], "teal"],
      ["treat agent output as untrusted input", ["9 · Distrust output", "Validate what it produces", ""], "teal"], ["never let an agent change its own", ["10 · Locked rules", "Agents can't edit guardrails", ""], "amber"]])
take("r35", P[58], "IF YOU REMEMBER ONE IDEA", [["A fully manipulated agent", "text"], ["shouldn't be able to do serious harm.", "amber"]])
sec("r36", j(P[59], P[60]), "PART EIGHT", "A Worked Example: The Accounts Payable Agent", "", [], size=86)
take("r37", P[61], "THE GOAL", [["Dozens of invoices a day.", "text"], ["Let an agent do most of the work.", "teal"]])
flow("r38", j(P[62], P[63]), "THE NAIVE DESIGN", "A machine for vendor fraud",
     [["access to the accounts payable inbox", "Inbox", "untrusted content"], ["full access to the accounting system", "Accounting", "private data"], ["schedule payments", "Payments", "money out"], ["executing vendor fraud", "All three", "lethal trifecta"]])
flow("r39", j(P[64], P[65], P[66], P[67]), "THE REDESIGN", "Read, match, flag",
     [["the reader", "Reader", "inbox only, can't act"], ["structured data, not raw email", "Matcher", "read-only records"], ["flags the invoice for human review", "Flag", "bank change? verify"]])
bullets("r40", j(P[68], P[69], P[70], P[71]), "AND", "Humans hold the money",
        [["a human approves the batch", "A human approves payments", "teal"], ["no agent can change vendor bank details", "No agent changes bank details", "teal"],
         ["everything is logged", "Everything logged", "teal"], ["red team it", "Red team it before launch", "amber"]])
take("r41", j(P[72], P[73]), "WHAT WE ACHIEVED", [["We haven't solved prompt injection.", "text"], ["We've made it irrelevant.", "teal"]])
sec("r42", j(P[74], P[75]), "PART NINE", "Guardrails and Their Limits", "", [], size=130)
compare("r43", j(P[76], P[77], P[78]), "GUARDRAILS", "Valuable, but not complete",
        [["Model providers build safety training", "Provider side", "training, misuse monitoring", "teal"], ["input and output filters", "Filters", "scan in and out", "teal"]],
        footer=[["none is a complete solution", "None is complete: design rules matter more", "amber"]])
sec("r44", j(P[79], P[80]), "PART TEN", "Testing Your AI: AI Red Teaming", "", [], size=120)
bullets("r45", P[81], "WHAT IT TESTS", "What pen tests don't",
        [["jailbroken into saying something damaging", "Can the chatbot be jailbroken?", "coral"], ["revealing its instructions", "Can it leak instructions or data?", "coral"],
         ["take an unauthorized action", "Can an email trigger actions?", "coral"], ["respect its permission boundaries", "Does it respect its limits?", "amber"]])
take("r46", j(P[82], P[83]), "RESOURCES", [["OWASP LLM and agentic Top Tens,", "text"], ["MITRE ATLAS. Test before you deploy.", "teal"]])
sec("r47", j(P[84], P[85]), "PART ELEVEN", "Defending Against Deepfakes", "", [["gather the countermeasures", "All the countermeasures"]], size=120)
rows("r48", j(P[86], P[87], P[88]), "THE LAYERS", "Process first", ["Layer", "Defense", ""],
     [["The foundation is process", ["Process", "Out-of-band, dual control, code words", ""], "teal"], ["protect your help desk", ["Help desk", "Call-backs, keys, managers", ""], "teal"],
      ["verify new hires and new vendors", ["New people", "Verify hires and vendors", ""], "teal"]])
take("r49", j(P[89], P[90]), "CONTENT PROVENANCE (C2PA)", [["Don't detect fakes:", "text"], ["prove authenticity.", "teal"]], [["content credentials", "Signed \"content credentials\" on media"]])
sec("r50", j(P[91], P[92]), "PART TWELVE", "AI as Your Security Assistant", "", [], size=120)
cards("r51", P[93], "WHAT IT CAN HELP WITH", "Doing the fundamentals better",
      [["explain a confusing security alert", "Explain alerts", "", "teal"], ["draft policies", "Draft policies", "", "teal"], ["tabletop exercise scenario", "Tabletop scenarios", "", "teal"],
       ["review configuration settings", "Review settings", "", "teal"], ["analyze logs", "Analyze logs", "", "teal"], ["security awareness messages", "Awareness messages", "", "teal"]], cols=3)
take("r52", P[94], "TWO CAUTIONS", [["Share carefully: never credentials.", "coral"], ["Verify: AI can be confidently wrong.", "text"]])
sec("r53", j(P[95], P[96], P[97]), "PART THIRTEEN", "Hype, Limits, and the Right Questions", "", [["\"AI-powered.\"", "Everything is \"AI-powered\""]], size=110)
bullets("r54", P[98], "CUT THROUGH THE HYPE", "Ask vendors",
        [["What specifically does the AI do", "What does the AI actually do?", "teal"], ["How do you measure whether it's working", "How is it measured?", "teal"],
         ["What happens when the AI is wrong", "Who's accountable when it's wrong?", "teal"], ["protected against manipulation", "Can it be prompt-injected?", "coral"]])
take("r55", P[99], "THE LIMITS", [["Beware false confidence:", "coral"], ["AI should make humans faster, not absent.", "text"]])
sec("r56", j(P[100], P[101]), "PART FOURTEEN", "An AI Policy You Could Adopt Tomorrow", "", [["not as legal advice", "A starting point, not legal advice"]], size=100)
rows("r57", j(P[102], P[103], P[104], P[105]), "THE POLICY", "Part one", ["Section", "Says", ""],
     [["Approved tools.", ["Approved tools", "Company accounts; ask for others", ""], "teal"], ["What you may share.", ["What you may share", "Never keys, IDs, health, card numbers", ""], "amber"],
      ["You're responsible for the output.", ["Your output", "Check it; you're accountable", ""], "teal"]])
rows("r58", j(P[106], P[107], P[108], P[109]), "THE POLICY", "Part two", ["Section", "Says", ""],
     [["Agents and connections.", ["Agents", "Approved connections; humans approve actions", ""], "teal"], ["Watch for manipulation.", ["Manipulation", "Odd AI behavior? Report it", ""], "amber"],
      ["Deepfakes.", ["Deepfakes", "Always follow verification", ""], "teal"], ["Questions and mistakes.", ["Mistakes", "Report fast, no trouble", ""], "teal"]])
take("r59", j(P[110], P[111]), "NOTICE WHAT IT DOES", [["Says yes by default,", "teal"], ["draws a few bright lines.", "text"]], [["every six months", "Revisit every six months"]])
sec("r60", j(P[112], P[113]), "PART FIFTEEN", "Before You Switch On an AI Feature", "", [["five quick questions", "Five quick questions"]], size=110)
rows("r61", j(P[114], P[115], P[116], P[117], P[118]), "FIVE QUESTIONS", "Before enabling AI features", ["#", "Ask", ""],
     [["what can it see", ["1", "What can it see?", ""], "teal"], ["what can it do", ["2", "What can it do?", ""], "teal"], ["what outside content does it read", ["3", "What outside content does it read?", ""], "coral"],
      ["where does our data go", ["4", "Where does our data go?", ""], "teal"], ["can we see and undo", ["5", "Can we see and undo it?", ""], "teal"]])
take("r62", P[119], "EITHER WAY", [["Make a decision,", "text"], ["not a default.", "amber"]], [["small pilot group", "Unsure? Pilot with a small group"]])
sec("r63", j(P[120], P[121]), "PART SIXTEEN", "In the Boardroom", "", [["bring this home", "Bringing it home"]], size=150)
take("r64", j(P[122], P[123]), "THE CENTRAL LESSON", [["Defensive AI needs humans who keep pace.", "text"], ["Safe AI adoption is solvable today.", "teal"]])
take("r65", P[124], "ACTION 1 OF 8", [["Ask your EDR and MDR providers", "text"], ["how they use and measure AI.", "text"]])
take("r66", P[125], "ACTION 2 OF 8", [["Behavioral email security?", "text"], ["Bank fraud detection features?", "text"]])
take("r67", P[126], "ACTION 3 OF 8", [["An AI owner, an inventory,", "text"], ["and a one-page policy.", "text"]])
take("r68", P[127], "ACTION 4 OF 8", [["Approved AI tools under", "text"], ["business agreements, with SSO.", "text"]])
take("r69", P[128], "ACTION 5 OF 8", [["Every agent: least privilege,", "text"], ["no trifecta, approval, logs, kill switch.", "text"]])
take("r70", P[129], "ACTION 6 OF 8", [["Red team customer-facing AI", "text"], ["and sensitive agents first.", "text"]])
take("r71", P[130], "ACTION 7 OF 8", [["Deepfake defenses", "text"], ["based on process.", "text"]])
take("r72", P[131], "ACTION 8 OF 8", [["Use AI for the fundamentals,", "text"], ["and verify it.", "text"]])
sec("r73", j(P[132], P[133]), "PART SEVENTEEN", "Lecture in Review", "", [["five big ideas", "Five big ideas"]], size=130)
num("r74", j(P[134], P[135], P[136], P[137], P[138]), "LECTURE IN REVIEW", "Five big ideas", "Idea",
    [["First, AI is a powerful defender", "AI is a powerful defender"], ["Second, the bottleneck", "The bottleneck is now fixing"],
     ["Third, you'll mostly get", "Get defensive AI via providers"], ["Fourth, safe AI adoption", "Govern AI; design agents for containment"],
     ["And fifth, the defense against deepfakes", "Deepfakes: process, not detection"]])
take("r75", P[139], "DO ONE THING THIS WEEK", [["Pick one AI agent and ask:", "amber"], ["what's the worst if it's fully manipulated?", "amber"]])
sec("r76", j(P[140], P[141]), "PART EIGHTEEN", "Words to Know", "", [["today's vocabulary", "Today's vocabulary"]], size=150)
words_to_know("v", list(range(142, 156)))
bullets("r77", P[156], "NEXT: LECTURE 13", "The cryptographic reckoning",
        [["post-quantum cryptography", "The NSA's post-quantum advisory", "amber"], ["stop being hard", "What if the hard math stops being hard?", "coral"],
         ["the new algorithms, the deadlines", "New algorithms and deadlines", "teal"], ["harvest now, decrypt later", "\"Harvest now, decrypt later\"", "coral"]])
take("r78", P[157], "THANK YOU FOR LISTENING", [["See you in Lecture 13.", "teal"]])
finish()
