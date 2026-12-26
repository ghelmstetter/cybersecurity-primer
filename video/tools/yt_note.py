import json, re
NAMES = {'00': 'Lecture 00 Welcome to the Course.mp4', '01': 'Lecture 01 Thinking Like an Attacker.mp4', '02': 'Lecture 02 How the Internet Works and Where It Leaks.mp4', '03': 'Lecture 03 Secrets and Math.mp4', '04': 'Lecture 04 Who Are You.mp4', '05': 'Lecture 05 How Software Breaks.mp4', '06': 'Lecture 06 Malware and the Ransomware Economy.mp4', '07': 'Lecture 07 The Human Layer Social Engineering.mp4', '08': 'Lecture 08 Nation-States Supply Chains and the Cloud.mp4', '09': 'Lecture 09 Defense in Depth.mp4', '10': 'Lecture 10 Hiring the Burglars.mp4', '11': 'Lecture 11 AI as Weapon AI as Target.mp4', '12': 'Lecture 12 Fighting Back AI Countermeasures.mp4', '13': 'Lecture 13 The Cryptographic Reckoning.mp4', '14': 'Lecture 14 Where the Arms Race Settles.mp4'}
CH = json.load(open("/home/claude/video/chapters.json"))
BASE = "https://ghelmstetter.github.io/cybersecurity-primer/"
FEED = BASE + "feed.xml"

L = [
 ("00", "Cybersecurity for Business Leaders: Course Introduction (Start Here)",
  "Start here. A five-minute tour of The Primer: who it's for, what each of the fourteen lectures covers, and how to use the companion guides.",
  "Who the course is for, the road map of all fourteen lectures, how each lecture and companion guide works, and what comes after the course: a weekly security briefing every Monday, alerts when something big happens, and a Deep Dive every Wednesday.",
  "#cybersecurity #smallbusiness #leadership"),
 ("01", "Thinking Like an Attacker: Cybersecurity Basics for Business Leaders",
  "Why do small and medium-sized businesses get hacked, and how do attackers choose targets? The foundation for everything else in the course.",
  "The Morris Worm; the CIA triad; threats, vulnerabilities and risk; who attacks and why small businesses get hit; forty years of cyber threats; and threat modeling for CEOs.",
  "#cybersecurity #threatmodeling #smallbusiness"),
 ("02", "How the Internet Works, and Where It Leaks: Network Security Explained",
  "The internet was built on trust, not verification. Here's where that trust leaks, and what it means for your business network.",
  "Packets, ports, DNS, email and routing, and where the internet trusts instead of verifies. The Mirai botnet, the Target breach, firewalls, VPNs and segmentation.",
  "#networksecurity #cybersecurity #DNS"),
 ("03", "Secrets and Math: How Encryption Protects Your Business",
  "Encryption's math almost never fails. The way it's used often does. A plain-language guide to cryptography for business leaders.",
  "Enigma, symmetric and public-key encryption, the hard math problems underneath, hashing, signatures, certificates, TLS, Heartbleed, and six myths about encryption.",
  "#encryption #cryptography #cybersecurity"),
 ("04", "Who Are You? Passwords, MFA and Passkeys Explained for Executives",
  "Identity is the new perimeter. Why a stolen password should never be enough, why not all MFA is equal, and why passkeys matter.",
  "Colonial Pipeline and Change Healthcare; password cracking and reuse; why not all MFA is equal; passkeys; session theft; least privilege; machine and AI identities.",
  "#MFA #passkeys #cybersecurity"),
 ("05", "How Software Breaks: Vulnerabilities, Zero-Days and Patching Explained",
  "Most damage comes from known, fixable flaws. How software breaks, why the patch window keeps shrinking, and what to do about it.",
  "Log4Shell and Equifax; bugs, vulnerabilities and exploits; zero-days and the KEV list; the shrinking patch window; AI-found flaws; end-of-life systems; patch management.",
  "#zeroday #patchmanagement #cybersecurity"),
 ("06", "Malware and the Ransomware Economy: How Ransomware Attacks Work",
  "Ransomware is a business, with suppliers, affiliates and customer service. How an attack unfolds, whether to pay, and what to do in the first six hours.",
  "Kaseya, WannaCry and NotPetya; a field guide to malware; anatomy of a ransomware attack; the ransomware-as-a-service industry; whether to pay; the first six hours.",
  "#ransomware #malware #cybersecurity"),
 ("07", "The Human Layer: Phishing, Deepfakes and Social Engineering Explained",
  "A finance worker paid out $25 million after a video call where everyone else was a deepfake. How manipulation works, and the processes that stop it.",
  "The Arup deepfake video call and the MGM help-desk call; the psychology of manipulation; the phishing family; business email compromise; deepfakes; process over perception.",
  "#phishing #deepfakes #socialengineering"),
 ("08", "Nation-States, Supply Chains and the Cloud: Supply Chain Attacks Explained",
  "You are someone's supply chain, and you depend on your own. How nation-state hackers reach their targets through trusted suppliers and cloud services.",
  "XZ Utils, Stuxnet, SolarWinds and Volt Typhoon; advanced persistent threats; supply chain attacks; the shared responsibility model; managing third-party risk.",
  "#supplychain #cloudsecurity #cybersecurity"),
 ("09", "Defense in Depth: How to Run a Cybersecurity Program as a CEO",
  "What a security program actually looks like for a small or medium-sized business, and a 90-day plan to get one running.",
  "Governance, the NIST CSF, zero trust, backups that survive, detection and MDR, incident response, tabletop exercises, cyber insurance, compliance, metrics, and a 90-day plan.",
  "#cybersecurity #NIST #riskmanagement"),
 ("10", "Hiring the Burglars: Penetration Testing and Red Teams Explained",
  "You don't know your security until someone authorized tries to break it. What a pen test is, how to buy one, and how to use the report.",
  "Scope and authorization; scans vs. pen tests vs. red teams; how a test unfolds; reading the report; purple teams; bug bounties; buying a test; AI-driven testing.",
  "#penetrationtesting #redteam #cybersecurity"),
 ("11", "AI as Weapon, AI as Target: How Hackers Use AI (and Attack It)",
  "Attackers now use AI to find flaws and run campaigns, and the AI tools your business adopts are a new attack surface of their own.",
  "The first AI-orchestrated espionage campaign; how attackers use AI; machines that find zero-days; prompt injection, jailbreaks, poisoning and the AI supply chain; shadow AI.",
  "#AIsecurity #promptinjection #cybersecurity"),
 ("12", "Fighting Back: Using AI for Cyber Defense, Safely",
  "AI is also a powerful defender. How to use it in your security program, and how to design AI agents that can't do serious harm even when manipulated.",
  "Project Glasswing; AI in the SOC; AI against fraud; AI governance; ten design rules for safe AI agents; the lethal trifecta; AI red teaming; deepfake defenses.",
  "#AIsecurity #AIagents #cybersecurity"),
 ("13", "The Cryptographic Reckoning: Quantum Computing, AI and Post-Quantum Crypto",
  "Quantum computers and AI-discovered math both threaten today's encryption. What's at stake, what changed in December 2026, and what a business should do now.",
  "Quantum computing, Shor and Grover, harvest now decrypt later, ML-KEM and ML-DSA, AI cryptanalysis, the December 2, 2026 NSA advisory, and what a small or medium-sized business should do.",
  "#postquantum #quantumcomputing #encryption"),
 ("14", "Where the Cyber Arms Race Settles: AI, Attackers and the Future of Security",
  "Will AI ultimately favor attackers or defenders? Four possible futures, the signposts to watch, and how to lead your business through the transition.",
  "Lessons from other arms races; the cases for attackers and defenders; the dangerous transition; four possible futures; a managed equilibrium; signposts; leading through the transition.",
  "#cybersecurity #AI #futureofsecurity"),
]

def secs(t):
    p = [int(x) for x in t.split(":")]
    return sum(v * 60 ** i for i, v in enumerate(reversed(p)))

def chapters(n):
    c = CH.get(n)
    if not c: return None
    out = []
    for i, line in enumerate(c):
        t, name = line.split(" ", 1)
        nxt = secs(c[i + 1].split(" ", 1)[0]) if i + 1 < len(c) else 10 ** 9
        if nxt - secs(t) < 10:   # YouTube needs 10 s per chapter
            continue
        out.append(f"{t} {name[0].upper() + name[1:]}")
    return out

md = ["# Locks, Keys, and Machines That Think: YouTube titles and descriptions", "",
      "Tagline: **Cybersecurity for people who run businesses**", "",
      "Video files are in this folder (`Outputs/Cybersecurity Primer`). Copy the title and the description block for each upload.", "",
      "## Channel setup", "",
      "**Name:** Locks, Keys, and Machines That Think", "",
      "**Handle ideas** (first one that's free): @LocksKeysMachines · @LocksKeysAndMachines · @LocksKeysMachinesThatThink", "",
      "**Images** (in this folder): `Channel profile picture.png` (800×800) and `Channel banner.png` (2048×1152; text sits inside YouTube's safe area, so it shows on phones and TVs).", "",
      "**Channel description:**", "", "```",
      "Cybersecurity for people who run businesses. Plain-language explanations of how attacks work and what to do about them, for leaders of small and medium-sized businesses. No technical background needed.",
      "",
      "Start with The Primer, a fifteen-part course that goes from the foundations to AI-era threats, AI countermeasures and post-quantum cryptography. The podcast adds a security briefing every Monday and a Deep Dive every Wednesday.",
      "",
      f"Podcast (RSS): {FEED}", "```", "",
      "## Playlist", "",
      "**Title:** The Primer: Cybersecurity for Business Leaders (Full Course)", "",
      "**Description:**", "", "```",
      "A complete fifteen-part course in cybersecurity for people who run businesses, from the foundations to AI-era threats and post-quantum cryptography. No technical background needed. Start with the introduction and watch in order.",
      "",
      "Part of Locks, Keys, and Machines That Think. New episodes: a security briefing every Monday and a Deep Dive every Wednesday.",
      f"Podcast (RSS): {FEED}", "```", "",
      "## Upload settings (all videos)", "",
      "- Category: Education. Audience: not made for kids.",
      "- Add each video to the playlist in lecture order (0 to 14).",
      "- Thumbnail: on each video's details screen, click Upload thumbnail and pick its file from the `Thumbnails` folder (needs a phone-verified account).",
      "- Altered or synthetic content: the narration is an AI voice, but it isn't a real person and nothing realistic is depicted, so YouTube's disclosure label likely isn't required. The descriptions say so anyway; delete that line if you prefer.",
      ""]
for n, title, hook, covers, tags in L:
    num = int(n)
    guide = f"{BASE}guides/Course%20Guide.pdf" if n == "00" else f"{BASE}guides/Lecture%20{n}%20Companion%20Guide.pdf"
    md += [f"## Lecture {num}", "", f"**File:** {NAMES[n]}", "", f"**Thumbnail:** `Thumbnails/Lecture {n} thumbnail.png`", "", f"**Title** ({len(title)} characters):", "", f"`{title}`", "",
           "**Description:**", "", "```", hook, "",
           f"Part {num + 1} of 15 in The Primer, a course in cybersecurity for people who run businesses, from Locks, Keys, and Machines That Think.", "",
           f"In this lecture: {covers}", ""]
    ch = chapters(n)
    if ch:
        md += ["Chapters:"] + ch + [""]
    else:
        md += ["Chapters: (to come, after the re-voiced video is rendered)", ""]
    md += [f"{'Course guide' if n == '00' else 'Companion guide'} (PDF): {guide}",
           f"Podcast (RSS): {FEED}", "",
           "Narrated with an AI voice. This is general education, not legal or financial advice.", "", tags, "```", ""]
open("/home/claude/video/YouTube titles and descriptions.md", "w").write("\n".join(md))
print(max(len(t) for _, t, *_ in L), len("\n".join(md)))
