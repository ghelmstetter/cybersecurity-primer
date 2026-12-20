import sys; sys.path.insert(0, "..")
from scenekit import *
title("e01", j(P[1], sp(2, 0, 1)), 4, "Who Are You? Identity, Passwords, and Authentication")
take("e02", sp(2, 1), "LAST TIME", [["The math rarely fails.", "teal"], ["Everything around it does,", "coral"], ["especially who may use the keys.", "coral"]])
take("e03", P[3], "TODAY'S QUESTION", [["Who are you?", "text"], ["Identity is the new perimeter.", "amber"]], [["a login screen", "What's left between attackers and your data: a login screen"]])
bullets("e04", P[4], "BY THE END OF THIS LECTURE", "What you'll understand",
        [["how passwords are stored and stolen", "How passwords are stored and stolen", "teal"], ["some kinds of multi-factor authentication", "Why some MFA beats others", "teal"],
         ["what passkeys are", "What passkeys are", "teal"], ["skip the login entirely", "How attackers skip the login", "coral"]])
sec("e05", P[5], "PART ONE", "One Old Password", "", [], size=130)
cards("e06", P[6], "MAY 7, 2021", "A ransom note in the control room",
      [["Colonial Pipeline", "Colonial Pipeline", "The largest refined fuel pipeline in the U.S., from Texas to the New York area.", "teal"],
       ["gasoline, diesel, and jet fuel", "Gasoline, diesel, jet fuel", "", "muted"], ["forty-five percent", "~45% of East Coast fuel", "", "amber"], ["ransom note", "A ransom note", "", "coral"]])
compare("e07", P[7], "THE DECISION", "Shut it all down",
        [["business systems", "Hit", "billing and admin systems", "coral"], ["had not reached the operational systems", "Not hit", "the systems moving fuel", "teal"]],
        footer=[["fifty-seven-year history", "First full shutdown in 57 years", "amber"]])
cards("e08", P[8], "SIX DAYS", "Fuel shortages across the Southeast",
      [["Panic buying", "Panic buying", "", "coral"], ["Gas stations across the southeast ran dry", "Stations ran dry", "", "coral"], ["Airlines rerouted", "Flights rerouted", "", "coral"],
       ["declared an emergency", "States of emergency", "", "coral"], ["four point four million dollars", "~$4.4M ransom", "", "amber"], ["recover a significant portion", "FBI recovered part", "", "teal"]], cols=3)
bullets("e09", P[9], "HOW THEY GOT IN", "They logged in",
        [["valid username and password", "A valid username and password", "coral"], ["old virtual private network account", "An old VPN account, never turned off", "coral"],
         ["did not require a second form of verification", "No second factor", "coral"], ["perhaps because it had been reused", "Probably exposed elsewhere, maybe reused", "amber"]])
take("e10", j(P[10], P[11]), "THE STORY OF IDENTITY", [["One forgotten account. One password.", "text"], ["No second factor.", "coral"]],
     [["They involve logging in", "The worst attacks often don't break anything. They log in."]])
sec("e11", j(P[12], P[13]), "PART TWO", "Authentication, Authorization, and Identity", "", [["precise vocabulary", "Precise vocabulary"]], size=80)
compare("e12", j(P[14], P[15], P[16]), "TWO WORDS PEOPLE BLUR", "Authentication vs. authorization",
        [["Authentication is proving", "Authentication", "proving who you are", "teal", [["bouncer checking your ID", "The bouncer checking your ID"]]],
         ["Authorization is deciding", "Authorization", "what you're allowed to do", "amber", [["the wristband", "The VIP-room wristband"]]]])
cards("e13", P[17], "CREDENTIALS", "Whatever lets you pass",
      [["called credentials", "Credentials", "Whatever proves identity. \"Stolen credentials\" means they passed as someone legitimate.", "teal"],
       ["Usernames, passwords", "Passwords", "", "muted"], ["security keys", "Security keys", "", "muted"], ["special access keys that software uses", "Software keys", "", "muted"]])
cards("e14", P[18], "IAM · IDENTITY AND ACCESS MANAGEMENT", "Managing who has what",
      [["who has which accounts", "Who has accounts", "", "teal"], ["how they prove who they are", "How they prove it", "", "teal"], ["what they're allowed to do", "What they may do", "", "teal"],
       ["change roles or leave", "When they move or leave", "", "amber"]], cols=4,
      footer=[["one of the most important security functions", "One of your most important security functions", "teal"]])
sec("e15", j(P[19], P[20]), "PART THREE", "How Passwords Are Stored, and Stolen", "", [["still everywhere", "Still everywhere"]], size=90)
flow("e16", j(P[21], sp(22, 0, 6)), "PASSWORD CRACKING", "Guess, hash, compare",
     [["take a list of likely passwords", "Guess", "likely passwords"], ["hash each one", "Hash", "each guess"], ["compare the results", "Compare", "to stolen hashes"], ["Any match reveals a password", "Match", "password revealed"]])
rows("e17", sp(22, 6), "ATTACKERS GUESS SMART", "Billions of guesses a second", ["Order", "Guess list", ""],
     [["the most common passwords", ["First", "The most common passwords", ""], "coral"], ["words from dictionaries", ["Then", "Dictionary words", ""], "coral"],
      ["word followed by a year", ["Then", "Word + year + !", ""], "coral"], ["leaked from previous breaches", ["Then", "Real leaked passwords", ""], "coral"]])
compare("e18", P[23], "HOW A SITE STORES PASSWORDS", "Slow hashing beats fast hashing",
        [["deliberately designed to be slow", "Slow + salted", "billions of guesses become thousands", "teal"], ["Other methods are fast", "Fast", "great for files, terrible for passwords", "coral"]])
flow("e19", j(P[24], P[25]), "A CAUTIONARY TALE", "LinkedIn, 2012",
     [["six and a half million password hashes", "6.5M hashes", "posted on a forum"], ["had not been salted", "Fast, unsalted", "cracked within days"], ["well over a hundred million", "100M+ accounts", "revealed in 2016"], ["reused by their owners", "Reused", "unlocking other accounts"]])
sec("e20", j(P[26], P[27]), "PART FOUR", "The Reuse Problem", "", [["Nobody can remember a hundred", "Nobody remembers a hundred passwords"]], size=130)
flow("e21", P[28], "CREDENTIAL STUFFING", "Leaked pairs, tried everywhere",
     [["Every major data breach", "Breach", "millions of email-password pairs"], ["automatically try them", "Automated tries", "email, banks, company logins"], ["reuse passwords", "Reused password", "works somewhere"]],
     footer=[["simply because the automated tool tried", "They log in as your employee, because a tool tried", "coral"]])
compare("e22", P[29], "PASSWORD SPRAYING", "Few passwords, many accounts",
        [["trying many passwords against one account", "One account", "many passwords: lockouts", "muted"], ["a few very common passwords against many accounts", "Many accounts", "a few common passwords", "coral"]],
        footer=[["Spring2026", "\"Spring2026!\" against every employee", "amber"]])
flow("e23", P[30], "INFOSTEALERS", "Fresh passwords, by the batch",
     [["called infostealers", "Infostealer", "malware on a home or work PC"], ["every password saved in the web browser", "Harvests", "every saved browser password"], ["sold in bulk", "Sold", "a few dollars per log"]])
flow("e24", P[31], "SNOWFLAKE CUSTOMERS, 2024", "Same pattern, massive scale",
     [["stolen by infostealer malware", "Infostealers", "employees and contractors"], ["one hundred sixty-five customers", "~165 customers", "accounts accessed"], ["didn't require a second form", "No second factor", ""], ["hundreds of millions of people", "Extortion", "data on hundreds of millions"]])
sec("e25", j(P[32], P[33]), "PART FIVE", "Better Passwords and Password Managers", "", [["now considered outdated", "Much old advice is outdated"]], size=86)
rows("e26", P[34], "NIST'S CURRENT ADVICE", "Modern password policy", ["Do", "In plain language", ""],
     [["Length matters far more than complexity", ["Length", "Long passphrases beat short complex ones", ""], "teal"],
      ["Don't force people to change", ["No forced resets", "Only on evidence of compromise", ""], "teal"],
      ["Do check new passwords", ["Block breached", "Reject known-breached passwords", ""], "teal"], ["allow people to paste passwords", ["Allow paste", "So password managers work", ""], "teal"]])
cards("e27", P[35], "PASSWORD MANAGER", "Unique, strong, remembered for you",
      [["A password manager is software", "Password manager", "Generates and stores a unique random password for every account, behind one strong master passphrase.", "teal"],
       ["fills in the right password", "Fills it in", "", "muted"], ["only fill in your bank password on your bank's real domain", "Real domains only", "", "muted"], ["useful warning sign", "Phishing warning", "", "amber"]])
cards("e28", P[36], "FOR A BUSINESS", "One of the best investments you can make",
      [["unique passwords for everything", "Unique everywhere", "every employee, every account", "teal"], ["shared securely", "Shared safely", "not sticky notes or spreadsheets", "teal"],
       ["revoked in one place", "Revoked in one place", "when someone leaves", "amber"]], cols=3)
take("e29", P[37], "THE FUNDAMENTAL WEAKNESS", [["Anything you know", "text"], ["can be stolen, guessed, or phished.", "coral"]], [["more than one factor", "So: more than one factor"]])
sec("e30", P[38], "PART SIX", "Multi-Factor Authentication, and Why Not All MFA Is Equal", "", [], size=56)
cards("e31", P[39], "MFA · MULTI-FACTOR AUTHENTICATION", "Two or more kinds of proof",
      [["something you know", "Something you know", "password, PIN", "teal"], ["something you have", "Something you have", "phone, security key", "amber"], ["something you are", "Something you are", "fingerprint, face", "violet"]], cols=3,
      footer=[["two-factor authentication", "Two-factor (2FA): MFA with exactly two", "muted"]])
take("e32", P[40], "WHY IT WORKS", [["They have the password,", "text"], ["but not your phone.", "teal"]], [["Colonial Pipeline", "Colonial Pipeline: a second factor would likely have stopped it"]])
take("e33", P[41], "THE KEY TAKEAWAY", [["Not all MFA", "text"], ["is equally strong.", "amber"]], [["from weakest to strongest", "From weakest to strongest"]])
rows("e34", P[42], "MFA LADDER · RUNG 1 (WEAKEST)", "Text message codes", ["Weakness", "How it works", ""],
     [["through an attack called a SIM swap", ["SIM swap", "Carrier tricked into moving your number", ""], "coral"], ["simply be phished", ["Phishing", "A fake page asks for the code", ""], "coral"]],
     footer=[["far better than nothing", "Far better than nothing, but the weakest rung", "amber"]])
compare("e35", P[43], "RUNG 2", "Authenticator app codes",
        [["avoids SIM swapping", "Better", "no SIM swaps: made on your device", "teal"], ["it can still be phished", "Still", "phishable: a fake page asks", "coral"]])
flow("e36", sp(44, 0, 7), "RUNG 3 · PUSH NOTIFICATIONS", "MFA fatigue",
     [["Are you trying to sign in", "Approve?", "one tap, very convenient"], ["over and over", "Push bombing", "dozens of prompts, late at night"], ["taps approve just to make it stop", "Approved", "to make it stop"], ["against a contractor at Uber", "Uber, 2022", "plus a fake IT message"]])
take("e37", sp(44, 7), "THE FIX", [["Number matching:", "teal"], ["type the number shown on screen.", "teal"]], [["make sure number matching is turned on", "Using push? Make sure number matching is on"]])
cards("e38", P[45], "RUNG 4 (STRONGEST) · PHISHING-RESISTANT MFA", "Keys tied to the real domain",
      [["physical security keys", "Security keys", "plug in or tap", "teal"], ["passkeys", "Passkeys", "next", "teal"], ["key simply won't respond", "Phishing site?", "the key won't respond", "amber"],
       ["essentially eliminating successful phishing", "Phishing eliminated", "where fully rolled out", "teal"]], cols=2)
take("e39", P[46], "THE PRACTICAL TAKEAWAY", [["First: MFA of any kind, everywhere.", "teal"], ["Then: phishing-resistant", "amber"], ["for your most important accounts.", "amber"]],
     [["administrators, your finance team", "Admins, finance, executives, email"]])
sec("e40", j(P[47], P[48]), "PART SEVEN", "Passkeys: The Beginning of the End of Passwords", "", [["built on ideas you learned last lecture", "Built on last lecture's ideas"]], size=66)
flow("e41", P[49], "HOW A PASSKEY WORKS", "Public-key cryptography, for logging in",
     [["generates a matched pair of keys", "Key pair", "public to the site, private stays"], ["sends a challenge", "Challenge", "from the website"], ["signs it with the private key", "Sign", "after your face, finger or PIN"], ["checks the signature", "Verified", "with your public key"]],
     footer=[["FIDO2", "FIDO Alliance standard: FIDO2", "muted"]])
bullets("e42", P[50], "WHAT PASSKEYS ACHIEVE", "Nothing to steal, nothing to phish",
        [["nothing useful to steal", "Nothing useful to steal from the website", "teal"], ["nothing to phish", "Nothing to type, nothing to phish", "teal"],
         ["bound to the real domain", "Bound to the real domain", "teal"], ["inherently multi-factor", "Inherently multi-factor", "teal"]])
compare("e43", P[51], "WHERE PASSKEYS LIVE", "One device, or synced",
        [["single device", "Single device", "e.g. a hardware key: tight control", "teal"], ["synchronized across your devices", "Synced", "convenient, some trade-offs", "amber"]])
take("e44", P[52], "ADOPTION IS ACCELERATING", [["Prefer passkeys or security keys", "teal"], ["wherever critical systems support them.", "teal"]], [["administrator accounts and email", "Start with administrators and email"]])
sec("e45", j(P[53], P[54]), "PART EIGHT", "Skipping the Login: Session Tokens", "", [["surprises almost everyone", "This surprises almost everyone"]], size=96)
flow("e46", j(P[55], P[56]), "SESSION TOKENS", "The concert wristband",
     [["showing your ticket and ID", "Log in", "show ticket and ID once"], ["session token", "Session token", "a wristband in a cookie"], ["steal your wristband", "Stolen", "they're you, no MFA prompt"]])
compare("e47", P[57], "HOW TOKENS ARE STOLEN", "Two main ways",
        [["adversary-in-the-middle phishing kits", "Phishing kits", "relay you, capture the token", "coral"], ["infostealer malware", "Infostealers", "grab cookies from the browser", "coral"]],
        footer=[["pass-the-cookie attacks", "Reusing stolen tokens: pass-the-cookie attacks", "muted"]])
rows("e48", P[58], "DEFENSES", "Making stolen tokens useless", ["Defense", "What it does", ""],
     [["Phishing-resistant MFA stops the first method", ["Phishing-proof MFA", "Kills the fake-page route", ""], "teal"], ["Shorter session lifetimes", ["Shorter sessions", "Tokens expire sooner", ""], "teal"],
      ["conditional access", ["Conditional access", "New device or place: log in again", ""], "teal"], ["bind a session to the specific device", ["Device binding", "Token works only on its device", ""], "teal"]])
sec("e49", P[59], "PART NINE", "Single Sign-On and Its Double Edge", "", [], size=100)
flow("e50", P[60], "SSO · SINGLE SIGN-ON", "Log in once, reach everything",
     [["log in once", "Log in once", "to an identity provider"], ["central identity provider", "Identity provider", "often your email company"], ["access to many other applications", "Many apps", "CRM, accounting, files"]])
cards("e51", P[61], "WHY SSO IS A WIN", "Three reasons",
      [["one place to enforce strong authentication", "One place to enforce MFA", "", "teal"], ["one place to turn off access", "One place to cut access", "", "teal"], ["fewer passwords", "Fewer passwords", "", "teal"]], cols=3)
take("e52", P[62], "THE DOUBLE EDGE", [["One login to everything", "text"], ["is one key to the kingdom.", "coral"]], [["very strongest protections", "Give its admins your very strongest protections"]])
flow("e53", P[63], "OAUTH AND CONSENT PHISHING", "\"Allow this app to read your email?\"",
     [["malicious app", "Malicious app", "innocent-sounding name"], ["ask you to grant it access", "You click Allow", ""], ["no password required", "Token granted", "a password change won't revoke it"]],
     footer=[["restrict which apps employees are allowed", "Restrict and review which apps can be granted access", "teal"]])
sec("e54", P[64], "PART TEN", "Authorization and the Principle of Least Privilege", "", [], size=70)
take("e55", P[65], "WHY AUTHORIZATION MATTERS", [["Damage depends on what", "text"], ["the compromised account can do.", "amber"]])
cards("e56", P[66], "LEAST PRIVILEGE", "Only what the job needs",
      [["called least privilege", "Least privilege", "Every person and system gets the minimum access needed, nothing more.", "teal"],
       ["The receptionist", "Receptionist: no payroll", "", "muted"], ["marketing intern", "Intern: no admin rights", "", "muted"], ["heating system", "HVAC vendor: no billing", "", "muted"]])
take("e57", P[67], "PRIVILEGE CREEP", [["Access accumulates.", "coral"]], [["regular access review", "Fix: access reviews, once or twice a year"]])
flow("e58", P[68], "PRIVILEGED ACCOUNTS", "The crown jewels for attackers",
     [["ordinary account", "Ordinary account", "how they get in"], ["escalate to an administrator account", "Escalate", "privilege escalation"], ["they control the environment", "Control", "the whole environment"]])
bullets("e59", P[69], "RULES FOR ADMINISTRATORS", "Fewer, separate, strongest, logged",
        [["as small as possible", "As few administrators as possible", "teal"], ["two accounts", "Separate everyday and admin accounts", "teal"],
         ["phishing-resistant MFA", "Phishing-resistant MFA", "teal"], ["privileged access management", "Log and review: PAM tools", "amber"]])
take("e60", P[70], "YOUR IT PROVIDER", [["Their security", "text"], ["is your security.", "amber"]], [["how they protect the accounts", "Ask how they protect accounts that reach you"]])
sec("e61", P[71], "PART ELEVEN", "Joiners, Movers, and Leavers", "", [], size=110)
take("e62", j(P[72], P[73]), "ORPHANED ACCOUNTS", [["An account that belongs", "text"], ["to nobody.", "coral"]], [["joiners, movers, and leavers", "Prevent them across the whole employee lifecycle"]])
flow("e63", j(P[74], P[75], P[76]), "THE EMPLOYEE LIFECYCLE", "Joiners, movers, leavers",
     [["Joiners", "Joiners", "exact access, MFA from day one"], ["Movers", "Movers", "gain new access, lose the old"], ["Leavers", "Leavers", "everything removed, promptly"]],
     footer=[["personal devices that have company email", "Leavers: every app, shared password, device, and phone with company email", "amber"]])
take("e64", P[77], "A RECOMMENDED EXERCISE", [["Compare every active account", "text"], ["to your current employee list.", "text"]], [["unlocked door", "Each leftover account is an unlocked door"]])
cards("e65", P[78], "SERVICE ACCOUNTS", "Accounts used by software",
      [["used by software rather than people", "Service accounts", "Used by software, not people. Often broad access, passwords that never change, nobody watching.", "violet"],
       ["need an owner", "An owner", "", "muted"], ["a strong credential", "A strong credential", "", "muted"], ["only the access they need", "Least privilege", "", "muted"]])
sec("e66", j(P[79], P[80]), "PART TWELVE", "The Help Desk: The Side Door to Identity", "", [["with a phone call", "Bypassing it all with a phone call"]], size=86)
flow("e67", P[81], "ACCOUNT RECOVERY", "\"Hi, this is Dana from accounting\"",
     [["I'm traveling, I got a new phone", "The call", "new phone, locked out"], ["Can you reset my MFA", "The ask", "reset my MFA"], ["the attacker now controls", "The result", "attacker owns the account"]])
flow("e68", P[82], "MGM RESORTS, 2023", "A phone call to the help desk",
     [["Scattered Spider", "Scattered Spider", "found details on LinkedIn"], ["calling its IT help desk", "Help desk call", "impersonating an employee"], ["hotel check-ins, slot machines", "Days of disruption", "check-ins, slots, room keys"], ["one hundred million dollars", "~$100M", "estimated impact"]])
bullets("e69", P[83], "THE LESSON", "Recovery is part of authentication",
        [["only as strong as its weakest step", "Only as strong as its weakest step", "amber"], ["calling the employee back", "Call back on a number on file", "teal"],
         ["requiring a manager to confirm", "A manager confirms", "teal"], ["clone a person's voice", "Voices can now be cloned (Lecture 11)", "coral"]])
sec("e70", j(P[84], P[85]), "PART THIRTEEN", "Change Healthcare: The Price of a Missing Second Factor", "", [["what's at stake", "What's at stake"]], size=58)
cards("e71", P[86], "FEBRUARY 2024", "In the middle of American health care",
      [["Change Healthcare", "Change Healthcare", "Processes a large share of U.S. medical claims, prescriptions and payments.", "teal"],
       ["ALPHV, or BlackCat", "ALPHV / BlackCat", "", "coral"], ["broke in", "Broke in", "", "coral"], ["shut it down", "Shut it down", "", "coral"]])
cards("e72", P[87], "THE EFFECTS", "Staggering",
      [["Pharmacies couldn't process", "Pharmacies stalled", "", "coral"], ["small medical practices couldn't get paid", "Practices unpaid", "", "coral"], ["twenty-two million dollars", "$22M ransom", "", "amber"],
       ["ran into the billions", "Billions in cost", "", "coral"], ["a hundred ninety million people", "~190M people", "", "coral"], ["largest health care data breach", "Largest ever", "", "amber"]], cols=3)
take("e73", P[88], "HOW THEY GOT IN", [["Stolen credentials.", "coral"], ["A remote access portal.", "text"], ["No multi-factor authentication.", "coral"]])
rows("e74", P[89], "THE PATTERN", "Three of the decade's biggest attacks", ["Attack", "Front door", ""],
     [["Colonial Pipeline", ["Colonial Pipeline", "Valid login, no second factor", ""], "coral"], ["Snowflake's customers", ["Snowflake users", "Valid login, no second factor", ""], "coral"],
      ["Change Healthcare", ["Change Healthcare", "Valid login, no second factor", ""], "coral"]], footer=[["remember that pattern", "Remember that pattern", "amber"]])
sec("e75", j(P[90], P[91]), "PART FOURTEEN", "Something You Are: A Word on Biometrics", "", [["the third factor", "The third factor"]], size=80)
cards("e76", P[92], "BIOMETRICS", "Authenticating with your body",
      [["fingerprint", "Fingerprint", "", "violet"], ["your face", "Face", "", "violet"], ["your iris", "Iris", "", "violet"], ["your voice", "Voice", "", "violet"]], cols=4)
flow("e77", P[93], "BIOMETRICS DONE WELL", "Never leaves the device",
     [["never leaves the device", "Your face or finger", "checked on the device"], ["inside secure hardware", "Secure hardware", "local check"], ["unlock something else", "Unlocks", "e.g. a passkey's private key"]])
compare("e78", j(P[94], P[95]), "REAL WEAKNESSES", "When used differently",
        [["you can't change them", "Can't change them", "no new fingers after a leak", "coral", [["talk to your lawyer first", "Fingerprint time clocks? Lawyer first"]]],
         ["faked by artificial intelligence", "AI fakes", "voice, increasingly video", "coral", [["no longer proof of identity", "A voice is no longer proof"]]]])
take("e79", P[96], "THE PRACTICAL SUMMARY", [["On your own device: great.", "teal"], ["As remote proof, especially voice:", "coral"], ["real skepticism.", "coral"]])
sec("e80", P[97], "PART FIFTEEN", "Machines Have Identities Too", "", [], size=110)
cards("e81", P[98], "MACHINE CONNECTIONS", "Software logging into software",
      [["Your accounting software connects to your bank", "Accounting → bank", "", "teal"], ["Your website connects", "Website → payments", "", "teal"], ["Your customer relationship system", "CRM → email tool", "", "teal"],
       ["Your backup system", "Backups → files", "", "teal"], ["called an API key", "API keys, tokens", "", "amber"], ["application programming interface", "API = app to app", "", "muted"]], cols=3)
bullets("e82", P[99], "NON-HUMAN IDENTITIES", "Outnumbering people, rarely managed",
        [["vastly outnumber the human accounts", "They vastly outnumber human accounts", "violet"], ["given broad access", "Given broad access", "coral"],
         ["never set to expire", "Never expire, then forgotten", "coral"], ["accidentally published in public code", "Secrets end up in public code", "coral"]])
take("e83", P[100], "WHY IT MATTERS MORE EVERY MONTH", [["A stolen token: no login screen,", "text"], ["no MFA prompt, nothing strange.", "coral"]], [["very hard to notice", "Because the connection should exist, it's hard to notice"]])
take("e84", P[101], "A NEW IDENTITY · THE AI AGENT", [["Giving AI access creates", "text"], ["a new identity with permissions.", "violet"]],
     [["least privilege", "Least privilege, reviews, protected credentials"], ["talked into doing things", "Unique risk: it can be talked into things (Lectures 11–12)"]])
take("e85", P[102], "ASK ABOUT YOUR SOFTWARE CONNECTIONS", [["What can each one access,", "text"], ["who owns it, and would we notice?", "text"]])
sec("e86", j(P[103], P[104]), "PART SIXTEEN", "Identity Theft and Personal Information", "", [["breach notifications and regulations", "Terms from breach notices and laws"]], size=86)
cards("e87", P[105], "PII · PERSONALLY IDENTIFIABLE INFORMATION", "Information that identifies a person",
      [["name, address, date of birth", "Name, address, birth date", "", "teal"], ["Social Security number", "Social Security number", "", "teal"], ["driver's license number", "Driver's license", "", "teal"],
       ["trigger notification requirements", "Breached: notices required", "", "amber"], ["Health information", "Health data: more rules", "", "amber"], ["financial information", "Financial data: more rules", "", "amber"]], cols=3)
flow("e88", P[106], "IDENTITY THEFT", "A cycle",
     [["Identity theft is using", "Identity theft", "impersonation with stolen PII"], ["opening credit cards", "Fraud", "cards, tax returns, loans"], ["passing the identity checks", "Defeat checks", "at carriers and help desks"]],
     footer=[["It's a cycle", "Stolen PII fuels identity theft, which fuels more breaches", "coral"]])
take("e89", P[107], "FOR YOUR BUSINESS", [["Collect less. Keep less.", "teal"]], [["deleting customer and employee data", "Delete data you no longer need"]])
sec("e90", j(P[108], P[109]), "PART SEVENTEEN", "In the Boardroom", "", [["bring this home", "Bringing it home"]], size=130)
take("e91", j(P[110], P[111]), "THE CENTRAL LESSON", [["Make sure a stolen password", "text"], ["is never enough.", "amber"]], [["action list", "Your action list and questions"]])
take("e92", P[112], "QUESTION 1 OF 8", [["Is MFA required on every account", "text"], ["that matters, with no exceptions?", "text"]], [["Ask specifically about exceptions", "Ask about exceptions: that's where attackers get in"]])
take("e93", P[113], "QUESTION 2 OF 8", [["Phishing-resistant MFA", "text"], ["for our most critical accounts?", "text"]], [["number matching on", "Push approvals: number matching on?"], ["text message codes anywhere important", "Text codes anywhere important?"]])
take("e94", P[114], "QUESTION 3 OF 8", [["Do we provide a company", "text"], ["password manager, and is it used?", "text"]])
take("e95", P[115], "QUESTION 4 OF 8", [["Single sign-on? How are its", "text"], ["administrator accounts protected?", "text"]])
take("e96", P[116], "QUESTION 5 OF 8", [["How fast is access removed", "text"], ["when someone leaves?", "text"]], [["Ask for that comparison this month", "Compare accounts to staff this month"]])
take("e97", P[117], "QUESTION 6 OF 8", [["Separate admin accounts?", "text"], ["Does everyone with admin need it?", "text"]])
take("e98", P[118], "QUESTION 7 OF 8", [["How does our help desk verify", "text"], ["someone before a reset?", "text"]], [["well-prepared impostor", "Could a well-prepared impostor pass?"]])
take("e99", P[119], "QUESTION 8 OF 8", [["Does our IT provider protect", "text"], ["its access to us with strong MFA?", "text"]])
bullets("f01", P[120], "AND FOR YOU PERSONALLY", "You're a top target",
        [["Use a password manager", "A password manager", "teal"], ["passkeys or security keys on your email", "Passkeys or keys on email and finance", "teal"],
         ["protection against SIM swaps", "A carrier PIN against SIM swaps", "amber"], ["executive assistant's accounts", "Your assistant's accounts too", "amber"]])
sec("f02", j(P[121], P[122]), "PART EIGHTEEN", "Lecture in Review", "", [["five big ideas", "Five big ideas"]], size=130)
num("f03", j(P[123], P[124], P[125], P[126], P[127]), "LECTURE IN REVIEW", "Five big ideas", "Idea",
    [["First, identity", "Identity is the new perimeter"], ["Second, passwords", "Passwords leak and get reused: use a manager"],
     ["Third, multi-factor", "Not all MFA is equal: passkeys for the critical"], ["Fourth, attackers", "Session theft and help-desk calls skip logins"],
     ["And fifth, authorization", "Least privilege limits the damage"]])
take("f04", P[128], "DO ONE THING THIS WEEK", [["List every account that logs in", "amber"], ["without a second factor.", "amber"]], [["comparison of active accounts", "And compare active accounts to current staff"]])
sec("f05", j(P[129], P[130]), "PART NINETEEN", "Words to Know", "", [["today's vocabulary", "Today's vocabulary"]], size=150)
words_to_know("v", list(range(131, 150)))
bullets("f06", P[150], "NEXT: LECTURE 5", "How software breaks",
        [["Why is all software full of bugs", "Why all software is full of bugs", "teal"], ["a vulnerability into an exploit", "From bug to vulnerability to exploit", "amber"],
         ["What's a zero-day", "Zero-days, and why they cost millions", "coral"], ["updating your software", "Why updating matters most", "teal"]])
take("f07", P[151], "THANK YOU FOR LISTENING", [["See you in Lecture 5.", "teal"]])
finish()
