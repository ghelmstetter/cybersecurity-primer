import sys; sys.path.insert(0, "..")
from scenekit import *
title("d01", j(P[1], sp(2, 0, 1)), 3, "Secrets and Math: The Foundations of Cryptography")
cards("d02", sp(2, 1), "TODAY", "The technology that adds the checking",
      [["called cryptography", "Cryptography", "One of the great achievements of the twentieth century, quietly at work everywhere.", "teal"],
       ["padlock in your browser", "The padlock", "", "muted"], ["unlock your phone", "Your phone", "", "muted"], ["install a software update", "Software updates", "", "muted"]])
take("d03", P[3], "WHY TODAY MATTERS", [["The foundation for Lecture 13:", "teal"], ["why the NSA wants the world's", "amber"], ["cryptography replaced.", "amber"]],
     [["no math required", "A working mental model, with no math required"]])
sec("d04", j(P[4], P[5]), "PART ONE", "The Machine That Lost a War", "", [["most famous cipher machine", "The most famous cipher machine"]], size=110)
flow("d05", P[6], "ENIGMA", "A typewriter that scrambled letters",
     [["like a typewriter", "Press a key", "a typewriter in a box"], ["rotating wheels", "Wheels scramble", "and turn every letter"], ["changed every day", "Daily settings", "astronomical possibilities"]],
     footer=[["could not be read", "The Germans were sure it could not be read", "amber"]])
flow("d06", P[7], "THEY WERE WRONG", "From Poland to Bletchley Park",
     [["Polish mathematicians", "Poland", "broke early versions, 1930s"], ["Bletchley Park", "Bletchley Park", "thousands, incl. Alan Turing"], ["electromechanical machines", "Machines", "testing settings at speed"], ["possibly years", "War shortened", "possibly by years"]])
bullets("d07", P[8], "HOW ENIGMA FELL", "Not the math. The people.",
        [["Operators reused settings", "Reused settings", "coral"], ["predictable phrases", "Predictable phrases: weather reports, salutations", "coral"],
         ["three identical letters", "Lazy settings", "coral"], ["captured codebooks", "Captured codebooks and machines", "amber"]])
take("d08", P[9], "THE MOST IMPORTANT LESSON", [["The mathematics is rarely what fails.", "teal"], ["Implementation, procedures, keys", "coral"], ["and people fail.", "coral"]])
sec("d09", j(P[10], P[11]), "PART TWO", "The Basic Vocabulary of Secrets", "", [["Let's establish some terms", "Some terms"]], size=100)
flow("d10", j(P[12], P[13]), "ENCRYPTION", "Scramble, then unscramble",
     [["called the plaintext", "Plaintext", "readable original"], ["Encryption is the process", "Encryption", "scramble with the key"], ["called the ciphertext", "Ciphertext", "scrambled"]],
     footer=[["The reverse is decryption", "Decryption: the reverse", "muted"]])
compare("d11", j(P[14], P[15]), "ALGORITHM AND KEY", "The recipe and the secret",
        [["called an algorithm", "Algorithm", "the recipe (cipher)", "teal"], ["the key", "Key", "the secret ingredient", "amber"]],
        footer=[["completely different ciphertext", "Same recipe, different key, completely different result", "muted"]])
cards("d12", P[16], "THE CAESAR CIPHER", "Shift every letter",
      [["Julius Caesar", "Shift by 3", "A becomes D, B becomes E. Algorithm: shift. Key: three.", "teal"],
       ["twenty-five possible shifts", "25 possible keys", "", "muted"], ["try them all", "Try them all", "", "muted"], ["brute force attack", "Brute force", "", "coral"]])
take("d13", P[17], "KERCKHOFFS'S PRINCIPLE", [["The algorithm is public.", "teal"], ["Only the key is secret.", "amber"]], [["Auguste Kerckhoffs", "Auguste Kerckhoffs, 1880s"]])
compare("d14", P[18], "WHY PUBLISH THE RECIPE?", "Secret algorithms tend to be weak",
        [["When an algorithm is public", "Public", "tested by the world for years", "teal"], ["If an algorithm is secret", "Secret", "tested only by its builders", "coral"]],
        footer=[["treat that as a warning sign", "\"Proprietary secret encryption\" is a warning sign", "coral"]])
sec("d15", P[19], "PART THREE", "Symmetric Encryption: One Key to Lock and Unlock", "", [], size=68)
flow("d16", P[20], "SYMMETRIC", "Two identical keys",
     [["lock it with your key", "Lock", "your key"], ["send the box", "Send", "the box"], ["identical copy", "Unlock", "their identical key"]])
cards("d17", P[21], "AES · ADVANCED ENCRYPTION STANDARD", "The world's standard symmetric cipher",
      [["called AES", "AES", "Chosen by NIST in 2001 after an open competition; designed by two Belgians. Fast enough to have its own circuitry.", "teal"],
       ["web traffic", "Web traffic", "", "muted"], ["laptop hard drives", "Hard drives", "", "muted"], ["files in cloud services", "Cloud files", "", "muted"]])
cards("d18", P[22], "HOW STRONG IS AES?", "Longer than the universe",
      [["one hundred twenty-eight bits", "128-bit key", "a 39-digit number of keys", "teal"], ["a billion computers", "A billion computers", "a billion keys a second each", "amber"],
       ["hundreds of times the current age of the universe", "Universe lifetimes", "hundreds, to find one key", "coral"]], cols=3)
compare("d19", j(P[23], P[24]), "THE CATCH", "The key distribution problem",
        [["you can hand over the key", "Same office", "just hand it over", "teal"], ["a website you've never visited", "The internet", "strangers, eavesdroppers everywhere", "coral"]],
        footer=[["couriers, diplomatic bags, and codebooks", "History's answer: couriers and diplomatic bags", "muted"]])
sec("d20", P[25], "PART FOUR", "Public-Key Cryptography: The Padlock Anyone Can Close", "", [], size=62)
rows("d21", P[26], "THE BREAKTHROUGH", "Solving key distribution", ["Year", "Who", ""],
     [["In nineteen seventy-six", ["1976", "Diffie and Hellman, Stanford", ""], "teal"], ["named RSA", ["1977", "Rivest, Shamir, Adleman, MIT: RSA", ""], "teal"],
      ["kept them classified", ["Earlier", "British intelligence, kept secret", ""], "muted"]])
compare("d22", P[27], "PUBLIC-KEY CRYPTOGRAPHY", "A matched pair of keys",
        [["One is the public key", "Public key", "share with the world", "teal"], ["The other is the private key", "Private key", "never share it", "amber"]],
        footer=[["what one locks, only the other can unlock", "What one locks, only the other unlocks", "text"]])
flow("d23", P[28], "THE BEST ANALOGY", "Open padlocks, free to anyone",
     [["hand them out", "Hand out padlocks", "your public keys"], ["snap the padlock shut", "Anyone snaps one shut", "no key needed"], ["only you can open it", "Only you open it", "your private key"]])
flow("d24", P[29], "THE PADLOCK IN YOUR BROWSER", "Public key to agree, AES to talk",
     [["publishes its public key", "Site's public key", "published"], ["lock up a fresh symmetric key", "Lock a fresh key", "send it over"], ["switch to fast AES", "Switch to AES", "for the conversation"]])
flow("d25", P[30], "DIFFIE-HELLMAN KEY EXCHANGE", "A shared secret, agreed in public",
     [["say yellow", "Yellow", "agreed in public"], ["private color", "+ private colors", "mixed in secret"], ["swap the mixtures", "Swap", "in public"], ["same final color", "Same final color", "the eavesdropper can't un-mix"]])
sec("d26", j(P[31], P[32]), "PART FIVE", "The Hard Problems Underneath", "", [["sets up Lecture Thirteen", "Setting up Lecture 13"]], size=100)
compare("d27", P[33], "ONE-WAY FUNCTIONS", "Easy one way, hard to undo",
        [["easy to do in one direction", "Easy", "one direction", "teal"], ["extraordinarily hard to undo", "Extraordinarily hard", "the other direction", "coral"]],
        footer=[["trapdoor functions", "Trapdoor: the private key makes the hard way easy", "amber"]])
flow("d28", P[34], "RSA'S HARD PROBLEM", "Factoring",
     [["Multiplying two large prime numbers", "Multiply primes", "a fraction of a second"], ["six hundred digits", "600-digit product", "the public key"], ["called factoring", "Factor it back", "practically impossible"]])
compare("d29", P[35], "OTHER HARD PROBLEMS", "Discrete logs and elliptic curves",
        [["discrete logarithms", "Diffie-Hellman", "discrete logarithms", "teal"], ["elliptic-curve cryptography", "Elliptic curves (ECC)", "same security, smaller keys", "violet"]])
take("d30", P[36], "THE CRUCIAL POINT", [["Nobody has ever proven", "coral"], ["these problems are hard.", "coral"], ["We believe it.", "amber"]])
compare("d31", P[37], "TWO THREATS TO THAT BELIEF", "Quantum computers and new math",
        [["The first, which has been understood", "Quantum computers", "Shor's algorithm breaks RSA and ECC", "violet"], ["The second threat is newer", "New math", "now including AI discoveries", "coral"]],
        footer=[["December second, twenty twenty-six", "Dec 2, 2026: NSA urges faster migration", "amber"]])
sec("d32", j(P[38], P[39]), "PART SIX", "Hashing: Digital Fingerprints", "", [["works differently", "Just as important, works differently"]], size=110)
flow("d33", P[40], "HASH FUNCTION", "Any data in, a fingerprint out",
     [["any piece of data", "Any data", "a word, a contract, a drive"], ["produces a short, fixed-length string", "Hash function", ""], ["fingerprint", "Fingerprint", "short, fixed length"]])
bullets("d34", P[41], "A GOOD HASH FUNCTION", "Three properties",
        [["First, it's one-way", "One-way: can't rebuild the data", "teal"], ["Second, it's sensitive", "Sensitive: one comma changes everything", "teal"],
         ["Third, it's unique in practice", "Unique: collisions mean it's broken", "teal"], ["SHA-256", "Today's standard: SHA-2 (SHA-256)", "amber"]])
cards("d35", j(P[42], P[43], P[44], P[45]), "WHAT HASHING IS FOR", "Three big jobs",
      [["checking integrity", "Integrity", "compare the posted hash", "teal"], ["storing passwords", "Passwords", "store the hash, add a salt", "amber"], ["digital signatures", "Signatures", "next", "violet"]], cols=3,
      footer=[["add a salt", "Salt: identical passwords get different fingerprints", "amber"]])
sec("d36", j(P[46], P[47]), "PART SEVEN", "Digital Signatures: Proving Who Sent It", "", [["who sent something", "Who sent it, and is it unchanged?"]], size=84)
flow("d37", P[48], "SIGNING", "The padlock, run backwards",
     [["use your private key", "Sign", "with your private key"], ["use your public key to check", "Verify", "anyone, with your public key"], ["hasn't been changed", "Proven", "who sealed it, unchanged"]])
cards("d38", P[49], "EVERYWHERE", "Signatures you rely on daily",
      [["software update", "Software updates", "", "teal"], ["sign a contract electronically", "E-signed contracts", "", "teal"], ["banking transactions", "Banking", "", "teal"], ["cryptocurrency transfers", "Crypto transfers", "", "teal"]], cols=4)
take("d39", P[50], "WHAT IT DOESN'T PROVE", [["A valid signature doesn't mean", "text"], ["the contents are good.", "coral"]],
     [["SolarWinds", "SolarWinds: malicious code, legitimately signed"]])
take("d40", P[51], "STOLEN PRIVATE KEY", [["They can sign anything as you.", "coral"]], [["key management", "Protecting keys: key management"]])
sec("d41", j(P[52], P[53]), "PART EIGHT", "Certificates and the Chain of Trust", "", [["really belongs to your bank", "Is that key really your bank's?"]], size=96)
flow("d42", P[54], "DIGITAL CERTIFICATE", "An ID card for a website",
     [["This public key belongs to this domain name", "Certificate", "this key = this domain"], ["certificate authority", "Signed by a CA", "a trusted third party"], ["checks the signature", "Browser checks", "against its trusted list"], ["you get the padlock", "Padlock", ""]])
cards("d43", P[55], "PKI · PUBLIC KEY INFRASTRUCTURE", "The whole system of trust",
      [["certificate authorities", "Certificate authorities", "", "teal"], ["the certificates", "Certificates", "", "teal"], ["rules for issuing and revoking", "Issue and revoke rules", "", "teal"], ["trusted lists", "Trusted lists", "", "teal"]], cols=4)
compare("d44", j(P[56], P[57], P[58]), "WHAT THE PADLOCK MEANS", "And what it doesn't",
        [["The padlock means two things", "Means", "", "teal", [["connection to this website is encrypted", "Encrypted connection"], ["valid certificate for the exact domain", "A valid cert for that domain"]]],
         ["does not mean the website is legitimate", "Doesn't mean", "", "coral", [["legitimate, safe, or honest", "Legitimate, safe, honest"], ["look-alike domain", "Look-alikes get padlocks too"]]]])
take("d45", P[59], "RETIRE OLD ADVICE", [["Not \"look for the padlock.\"", "muted"], ["Check the actual domain name.", "teal"]], [["typing the address yourself", "Type the address or use a bookmark"]])
sec("d46", P[60], "PART NINE", "TLS: Putting It All Together", "", [], size=110)
compare("d47", P[61], "TLS · TRANSPORT LAYER SECURITY", "The protocol behind the padlock",
        [["called TLS", "TLS", "the modern protocol", "teal"], ["older name SSL", "SSL", "its predecessor, still said", "muted"]])
flow("d48", P[62], "THE TLS HANDSHAKE", "Every tool, in one connection",
     [["presents its certificate", "Certificate", "identity"], ["agree on a fresh, shared symmetric key", "Key agreement", "elliptic-curve Diffie-Hellman"], ["switch to fast symmetric encryption", "AES", "the conversation"], ["tampered with", "Hashing", "integrity"]])
compare("d49", P[63], "THE HYBRID DESIGN", "What quantum-safe migration replaces",
        [["the public-key pieces", "Replaced", "key agreement, signatures", "coral"], ["The symmetric parts", "Mostly kept", "just longer keys", "teal"]])
take("d50", P[64], "TLS 1.3", [["Finalized 2018. Faster, safer.", "teal"]], [["quantum-resistant settings", "NSA's Dec 2026 guidance: TLS 1.3, quantum-resistant"], ["retire them", "Old TLS versions? Ask for a retirement plan"]])
sec("d51", j(P[65], P[66]), "PART TEN", "Heartbleed: When the Lock Is Fine but the Door Frame Rots", "", [], size=56)
cards("d52", P[67], "APRIL 2014", "A flaw in OpenSSL",
      [["called OpenSSL", "OpenSSL", "An open-source library much of the web used to run TLS", "teal"], ["half a million", "~500,000 servers", "vulnerable", "coral"]], cols=2)
flow("d53", P[68], "HEARTBLEED", "Echo back more than you were sent",
     [["called the heartbeat", "Heartbeat", "are you alive? echo this"], ["trusted the stated length", "Fake length", "never checked"], ["whatever else happened to be sitting", "Memory leaks", "~64,000 characters a time"], ["private key", "Secrets out", "passwords, even private keys"]])
compare("d54", P[69], "THINK ABOUT WHAT THIS MEANS", "The lock was fine",
        [["The encryption algorithms were fine", "Fine", "AES, RSA, TLS design", "teal"], ["a single missing check", "Broken", "one missing check in code", "coral"]])
take("d55", P[70], "A SECOND LESSON", [["Critical infrastructure,", "text"], ["maintained by a handful of volunteers.", "amber"]], [["fund critical open-source projects", "Heartbleed prompted funding for open source"]])
take("d56", P[71], "DON'T ROLL YOUR OWN CRYPTO", [["The math is the strongest part.", "teal"], ["Code, procedures, keys: where it breaks.", "coral"]], [["well-established, well-maintained libraries", "Use well-maintained libraries, kept updated"]])
sec("d57", j(P[72], P[73]), "PART ELEVEN", "At Rest, in Transit, and End to End", "", [["where encryption protects your business", "Where encryption protects you"]], size=100)
compare("d58", P[74], "TWO STATES OF DATA", "Moving and stored",
        [["Data in transit", "In transit", "moving: mostly TLS", "teal"], ["Data at rest", "At rest", "stored: laptops, servers, cloud", "amber"]])
take("d59", P[75], "FULL-DISK ENCRYPTION", [["Lost encrypted laptop: a bad afternoon.", "teal"], ["Lost unencrypted laptop: maybe a breach.", "coral"]], [["verify, not assume", "Verify it's on; don't assume"]])
compare("d60", P[76], "END-TO-END ENCRYPTION · E2EE", "Only the two ends can read it",
        [["ordinary encryption in transit", "Ordinary", "provider can read it", "muted"], ["With end-to-end encryption", "End-to-end", "provider sees only ciphertext", "teal"]],
        footer=[["policy decision", "For business: a retention and policy decision", "amber"]])
cards("d61", P[77], "METADATA", "What encryption doesn't hide",
      [["Who talked to whom", "Who talked to whom", "", "amber"], ["when, from where", "When and where", "", "amber"], ["how often", "How often", "", "amber"], ["how much data", "How much", "", "amber"]], cols=4,
      footer=[["It often doesn't hide that you said it", "Encryption hides what you said, not that you said it", "teal"]])
sec("d62", P[78], "PART TWELVE", "Key Management: The Hard Part", "", [], size=110)
cards("d63", P[79], "KEY MANAGEMENT", "A key's whole life",
      [["created", "Created", "", "teal"], ["stored", "Stored", "", "teal"], ["distributed", "Distributed", "", "teal"], ["rotated", "Rotated", "", "teal"], ["backed up", "Backed up", "", "teal"], ["destroyed", "Destroyed", "", "teal"]], cols=3)
bullets("d64", P[80], "ATTACKERS STEAL KEYS", "Not worth breaking. Worth stealing.",
        [["configuration file", "In a configuration file?", "amber"], ["email from two years ago", "In an old email?", "amber"], ["accidentally posted publicly", "Accidentally posted in public code?", "coral"],
         ["within minutes of a leak", "Criminals find leaks within minutes", "coral"]])
take("d65", P[81], "THE OTHER SIDE", [["Losing your own keys", "coral"], ["can lock you out of your own data.", "coral"]], [["encrypt your backups", "Encrypted backups are useless without the key"]])
take("d66", P[82], "AN IRONY", [["Ransomware is cryptography", "text"], ["turned against you.", "coral"]], [["good backups they can't touch", "The defense: backups they can't touch"]])
bullets("d67", P[83], "FOR A BUSINESS YOUR SIZE", "Rely on providers who do it well",
        [["managed key systems", "Cloud managed key systems", "teal"], ["Password managers", "Password managers (Lecture 4)", "teal"], ["where are the keys", "Ask: where are the keys, who can reach them?", "amber"]])
sec("d68", j(P[84], P[85]), "PART THIRTEEN", "Six Myths About Encryption", "", [["common misunderstandings", "Common misunderstandings"]], size=110)
take("d69", P[86], "MYTH 1 OF 6", [["\"Our data is encrypted,", "muted"], ["so we're safe.\"", "muted"]], [["stolen accounts", "It doesn't stop stolen accounts"], ["Encrypted against what", "Ask: encrypted against what, keys held by whom?"]])
take("d70", P[87], "MYTH 2 OF 6", [["\"Military-grade encryption.\"", "muted"]], [["usually just means AES", "Usually just AES, like your phone"], ["doesn't want you asking", "Ask about implementation, keys, access"]])
take("d71", P[88], "MYTH 3 OF 6", [["\"Hackers can break encryption.\"", "muted"]], [["stole the keys", "They steal keys or log in as you"], ["quantum computing", "The real exception: quantum and new math"]])
take("d72", P[89], "MYTH 4 OF 6", [["\"Passwords are encrypted.\"", "muted"]], [["hash them, with salt", "Good systems hash them, with salt"], ["reversible form", "Reversible storage is a red flag"]])
take("d73", P[90], "MYTH 5 OF 6", [["\"The cloud provider handles it.\"", "muted"]], [["shared responsibility model", "Shared responsibility (Lecture 8)"], ["configured to allow anyone", "Encrypted storage, left open to anyone"]])
take("d74", P[91], "MYTH 6 OF 6", [["\"Too complicated for a small business.\"", "muted"]], [["built in and turned on by default", "Mostly built in and on by default"], ["management tasks", "Your job: verify, update, decide on keys"]])
sec("d75", j(P[92], P[93]), "PART FOURTEEN", "In the Boardroom", "", [["bring this home", "Bringing it home"]], size=130)
take("d76", j(P[94], P[95]), "THE BIG IDEA", [["Cryptography is your strongest layer,", "teal"], ["when it's used properly.", "amber"]], [["might not stay hard forever", "And public-key math might not stay hard forever"]])
take("d77", P[96], "QUESTION 1 OF 7", [["Are all our laptops and phones", "text"], ["fully encrypted? How do we verify?", "text"]])
take("d78", P[97], "QUESTION 2 OF 7", [["Is sensitive data encrypted", "text"], ["at rest and in transit?", "text"]])
take("d79", P[98], "QUESTION 3 OF 7", [["Any old TLS versions", "text"], ["or outdated settings?", "text"]], [["plan to upgrade", "What's the upgrade plan?"]])
take("d80", P[99], "QUESTION 4 OF 7", [["Where are our keys and secrets,", "text"], ["and who can access them?", "text"]], [["never end up in code or emails", "Keep them out of code and email"]])
take("d81", P[100], "QUESTION 5 OF 7", [["Where is our backup key,", "text"], ["and would we still have it?", "text"]])
take("d82", P[101], "QUESTION 6 OF 7", [["Do any vendors use", "text"], ["\"proprietary\" encryption?", "text"]])
take("d83", P[102], "QUESTION 7 OF 7 · START NOW", [["Where do we depend on public-key crypto,", "text"], ["and do vendors have a quantum plan?", "text"]], [["start asking early", "Early askers have an easier transition"]])
take("d84", P[103], "TRAIN YOUR COMPANY", [["Check the domain, not the padlock.", "teal"]], [["don't click links to sensitive sites", "Don't click links to sensitive sites"], ["stop and call IT", "Certificate warning? Stop and call IT"]])
sec("d85", j(P[104], P[105]), "PART FIFTEEN", "Lecture in Review", "", [["five big ideas", "Five big ideas"]], size=130)
num("d86", j(P[106], P[107], P[108], P[109], P[110]), "LECTURE IN REVIEW", "Five big ideas", "Idea",
    [["First, modern cryptography's", "The math is strong; people and code fail"], ["Second, symmetric encryption", "AES does the work; public keys agree and prove"],
     ["Third, the padlock", "The padlock means encrypted, not legitimate"], ["Fourth, encryption at rest", "Encrypt every laptop and phone"],
     ["And fifth, public-key cryptography", "Public-key math: believed hard, now threatened"]])
take("d87", P[111], "DO ONE THING THIS WEEK", [["Confirm full-disk encryption", "amber"], ["on every laptop and phone.", "amber"]], [["how that's verified", "And ask how it's verified"]])
sec("d88", j(P[112], P[113]), "PART SIXTEEN", "Words to Know", "", [["today's vocabulary", "Today's vocabulary"]], size=150)
words_to_know("v", list(range(114, 132)))
bullets("d89", P[132], "NEXT: LECTURE 4", "Who are you?",
        [["how passwords are stored and stolen", "How passwords are stored and stolen", "teal"], ["multi-factor authentication", "Why some MFA beats others", "teal"],
         ["what passkeys are", "Passkeys", "amber"], ["one old password", "A pipeline shut down by one old password", "coral"]])
take("d90", P[133], "THANK YOU FOR LISTENING", [["See you in Lecture 4.", "teal"]])
finish()
