#!/usr/bin/env python3
"""Voice the course lectures with Gemini TTS and publish an RSS podcast feed.

Adapted from the AI News Digest build (same TTS calls, chunk size and Whisper QA).

Layout:
  scripts/lectureNN.txt     clean lecture script (also used for the PDF guides)
  scripts/lectureNN.json    {"title": ..., "description": ...}
  data/pronunciation.json   respellings applied only to the text sent to TTS
  guides/*.pdf              companion PDFs, published alongside the audio
  site/                     checkout of gh-pages (what gets published)
    episodes/lectureNN.mp3, guides/*.pdf, qa/lectureNN.txt, feed.xml, cover.png

Env: GEMINI_API_KEY (+ optional GEMINI_API_KEY_2/_3 from other Google projects, each with its own daily quota),
     MAX_REQUESTS (per key per run, default 80), CHUNK_CHARS (default 1600), TTS_MODEL, TTS_VOICE, TTS_STYLE, MAX_LECTURES (per run), REDO (e.g. "3,7"),
     REDO_CHUNKS (e.g. "lecture01:1" to re-voice only chunk 1 of lecture 1; combine with REDO),
     FAKE_TTS=1 (local test: silent audio, no API), BASE_URL.
"""
import base64, datetime as dt, email.utils, glob, html, json, os, re, shutil, struct, subprocess, sys, time
import urllib.request, urllib.error

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SITE = os.path.join(ROOT, "site")
EP_DIR = os.path.join(SITE, "episodes")
QA_DIR = os.path.join(SITE, "qa")
BASE_URL = os.environ.get("BASE_URL", "https://ghelmstetter.github.io/cybersecurity-primer").rstrip("/")
MODEL = os.environ.get("TTS_MODEL", "gemini-3.8-flash-tts")
VOICE = os.environ.get("TTS_VOICE", "Charon")
STYLE = os.environ.get("TTS_STYLE", "Warm, clear, authoritative university lecturer speaking to business leaders. "
                       "Measured, unhurried lecture pace with natural pauses between ideas.")
MAX_LECTURES = int(os.environ.get("MAX_LECTURES", "14") or 14)
FAKE = os.environ.get("FAKE_TTS") == "1"
API_KEYS = [k for k in (os.environ.get("GEMINI_API_KEY", ""), os.environ.get("GEMINI_API_KEY_2", ""),
                        os.environ.get("GEMINI_API_KEY_3", "")) if k]
API_KEY = API_KEYS[0] if API_KEYS else ""
MAX_REQUESTS = int(os.environ.get("MAX_REQUESTS", "80") or 80)  # per key per run; Tier 1 allows 100/day/model
CHUNK_CHARS = int(os.environ.get("CHUNK_CHARS", "1600") or 1600)
_used = {}   # key index -> requests made this run
_dead = set()  # keys whose daily quota is exhausted


class QuotaExhausted(Exception):
    pass


def _quota_day():
    from zoneinfo import ZoneInfo
    return dt.datetime.now(ZoneInfo("America/Los_Angeles")).strftime("%Y-%m-%d")


def _usage_path():
    return os.path.join(SITE, "qa", "usage.json")


def load_usage():
    """Requests already used today (per key) by earlier runs, so several runs in one day share one budget."""
    try:
        u = json.load(open(_usage_path()))
    except Exception:
        u = {}
    day = u.get(_quota_day(), {})
    for i in range(len(API_KEYS)):
        _prior[i] = int(day.get(str(i), 0))


def save_usage():
    try:
        u = json.load(open(_usage_path()))
    except Exception:
        u = {}
    today = _quota_day()
    u = {today: {str(i): _prior.get(i, 0) + _used.get(i, 0) for i in range(len(API_KEYS))}}
    os.makedirs(os.path.dirname(_usage_path()), exist_ok=True)
    json.dump(u, open(_usage_path(), "w"))


_prior = {}
WPM = float(os.environ.get("EXPECTED_WPM", "150"))
TITLE = "Locks, Keys, and Machines That Think"
FEED_DESC = ("Cybersecurity for people who run businesses. Plain-language explanations of how attacks work and what to "
             "do about them, for leaders of small and medium-sized businesses. Start with The Primer (Season 1): a "
             "fourteen-lecture course from the foundations to AI-era threats, AI countermeasures and post-quantum "
             "cryptography. Season 2 is a weekly security briefing every Monday, plus alert episodes when something big "
             "happens. Season 3 is Deep Dives: new long-form episodes on Wednesdays.")

RATE = 24000


def log(*a):
    print(*a, flush=True)


# ---------- text preparation ----------
def apply_pronunciation(text):
    rep = json.load(open(os.path.join(ROOT, "data", "pronunciation.json")))["replacements"]
    for key in sorted(rep, key=len, reverse=True):
        if rep[key] != key:
            text = re.sub(r"(?<![\w-])" + re.escape(key) + r"(?![\w-])", rep[key], text)
    return re.sub(r"\.\.(?!\.)", ".", text)  # "D.N.S.." at sentence end -> "D.N.S."


def segments(text, limit=None):
    """('speech', chunk) / ('pause', seconds). Paragraphs are packed into chunks of up to `limit` characters
    (fewer requests; Tier 1 allows 100/day). Whisper QA catches the occasional repeat."""
    limit = limit or CHUNK_CHARS
    paras = [p.strip() for p in re.split(r"\n\s*\n", text) if p.strip()]
    out, cur = [], ""
    def flush():
        nonlocal cur
        if cur:
            out.append(("speech", cur)); cur = ""
    for p in paras:
        if p == "* * *":
            flush(); out.append(("pause", 1.6)); continue
        pieces = [p]
        if len(p) > limit:
            pieces, buf = [], ""
            for s in re.split(r"(?<=[.!?])\s+", p):
                if buf and len(buf) + len(s) + 1 > limit:
                    pieces.append(buf.strip()); buf = ""
                buf += s + " "
            if buf.strip():
                pieces.append(buf.strip())
        for piece in pieces:
            if cur and len(cur) + len(piece) + 2 > limit:
                flush()
            cur = (cur + "\n\n" + piece).strip()
    flush()
    return out


# ---------- Gemini TTS (same request shapes as the AI News Digest) ----------
def post(url, body, key):
    req = urllib.request.Request(url, data=json.dumps(body).encode(), method="POST",
                                 headers={"Content-Type": "application/json", "x-goog-api-key": key})
    with urllib.request.urlopen(req, timeout=300) as r:
        return json.loads(r.read())


def find_audio(obj):
    best, stack = "", [obj]
    while stack:
        o = stack.pop()
        if isinstance(o, dict):
            for k, v in o.items():
                if k == "data" and isinstance(v, str) and len(v) > len(best):
                    best = v
                else:
                    stack.append(v)
        elif isinstance(o, list):
            stack.extend(o)
    return base64.b64decode(best) if best else b""


def pcm_to_wav(pcm, rate=RATE):
    hdr = b"RIFF" + struct.pack("<I", 36 + len(pcm)) + b"WAVEfmt " + struct.pack("<IHHIIHH", 16, 1, 1, rate, rate * 2, 2, 16)
    return hdr + b"data" + struct.pack("<I", len(pcm)) + pcm


def tts(text):
    if FAKE:  # silent audio of the expected length, for local pipeline tests
        return pcm_to_wav(b"\x00\x00" * int(RATE * len(text.split()) / WPM * 60))
    base = "https://generativelanguage.googleapis.com/v1beta"
    attempts = [
        ("interactions", f"{base}/interactions", {
            "model": MODEL,
            "input": [{"type": "user_input", "content": [{"type": "text", "text": text,
                        "annotations": [{"type": "speech_metadata", "style": STYLE}]}]}],
            "response_format": {"type": "audio"},
            "generation_config": {"speech_config": [{"voice": VOICE}]},
        }),
        ("generateContent", f"{base}/models/{MODEL}:generateContent", {
            "contents": [{"parts": [{"text": text, "speech_metadata": {"style": STYLE}}]}],
            "generationConfig": {"responseModalities": ["AUDIO"],
                                 "speechConfig": {"voiceConfig": {"prebuiltVoiceConfig": {"voiceName": VOICE}}}},
        }),
        ("generateContent-plain", f"{base}/models/{MODEL}:generateContent", {
            "contents": [{"parts": [{"text": text}]}],
            "generationConfig": {"responseModalities": ["AUDIO"],
                                 "speechConfig": {"voiceConfig": {"prebuiltVoiceConfig": {"voiceName": VOICE}}}},
        }),
    ]
    errors = []
    live = [i for i in range(len(API_KEYS)) if i not in _dead and _prior.get(i, 0) + _used.get(i, 0) < MAX_REQUESTS]
    if not live:
        raise QuotaExhausted("request budget for this run is used up")
    ki = min(live, key=lambda i: _prior.get(i, 0) + _used.get(i, 0))
    key = API_KEYS[ki]
    for name, url, body in attempts:
        for attempt in range(4):
            try:
                _used[ki] = _used.get(ki, 0) + 1
                audio = find_audio(post(url, body, key))
                if not audio:
                    raise RuntimeError("response contained no audio")
                return audio if audio[:4] == b"RIFF" else pcm_to_wav(audio)
            except urllib.error.HTTPError as e:
                msg = e.read().decode(errors="replace")[:500]
                errors.append(f"{name}: HTTP {e.code} {msg}")
                if e.code == 429 and ("per day" in msg or "per_day" in msg):
                    _dead.add(ki)
                    log(f"    key {ki + 1}: daily quota reached")
                    return tts(text)  # try another key, or raise QuotaExhausted
                if e.code in (429, 500, 502, 503, 504):
                    time.sleep(15 * (attempt + 1)); continue
                break
            except Exception as e:
                errors.append(f"{name}: {e}")
                time.sleep(5)
    raise RuntimeError("TTS failed:\n" + "\n".join(errors))


# ---------- QA (same checks as the AI News Digest) ----------
_WHISPER = None


def words(s):
    return re.sub(r"[^a-z0-9 ]", " ", s.lower().replace("-", " ")).split()


def wav_seconds(path):
    out = subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", path],
                         capture_output=True, text=True).stdout.strip()
    return float(out or 0)


def check_audio(wav, text):
    global _WHISPER
    want = words(re.sub(r"\b((?:[A-Za-z]\.){2,})", lambda m: m.group(1).replace(".", ""), text))
    secs = wav_seconds(wav)
    ratio = secs / max(1, len(want) / WPM * 60)
    if FAKE:
        return True, f"length={ratio:.2f}x (fake)", 0, secs
    if _WHISPER is None:
        from faster_whisper import WhisperModel
        _WHISPER = WhisperModel("base.en", device="cpu", compute_type="int8")
    import numpy as np
    raw = subprocess.run(["ffmpeg", "-loglevel", "error", "-i", wav, "-f", "f32le", "-ac", "1", "-ar", "16000", "-"],
                         capture_output=True, check=True).stdout
    segs, _ = _WHISPER.transcribe(np.frombuffer(raw, dtype=np.float32), beam_size=1)
    heard = words(" ".join(s.text for s in segs))

    def grams(ws, n=6):
        g = {}
        for k in range(len(ws) - n + 1):
            t = tuple(ws[k:k + n]); g[t] = g.get(t, 0) + 1
        return g
    hg, wg = grams(heard), grams(want)
    repeated = [" ".join(t) for t, c in hg.items() if c > max(1, wg.get(t, 0))]
    # skipped passages: a run of 8+ script words with (almost) nothing heard in their place
    # (number words vs digits show up as short replacements, so they don't trigger this)
    import difflib
    missing = []
    for op, i1, i2, j1, j2 in difflib.SequenceMatcher(None, want, heard, autojunk=False).get_opcodes():
        if op in ("delete", "replace") and i2 - i1 >= 8 and (j2 - j1) <= (i2 - i1) / 4:
            missing.append(" ".join(want[i1:i2]))
    ok = not repeated and not missing and 0.65 <= ratio <= 1.50
    reason = (f"length={ratio:.2f}x expected" + (f"; repeated: '{repeated[0]}'" if repeated else "")
              + (f"; skipped: '{missing[0][:60]}'" if missing else ""))
    return ok, reason, len(repeated) + 2 * len(missing) + abs(1 - ratio), secs


# ---------- building ----------
def silence_wav(path, seconds):
    open(path, "wb").write(pcm_to_wav(b"\x00\x00" * int(RATE * seconds)))


def make_episode(n, report, src=None, slug=None, out_dir=None):
    """n: lecture number (or None for a news episode, which passes src/slug/out_dir)."""
    src = src or os.path.join(ROOT, "scripts", f"lecture{n:02d}.txt")
    slug = slug or f"lecture{n:02d}"
    out_dir = out_dir or EP_DIR
    raw = open(src, encoding="utf-8").read()
    text = apply_pronunciation(raw)
    segs = segments(text)
    tmp = os.path.join(ROOT, f".parts-{slug}")
    legacy = os.path.join(ROOT, f".parts{n:02d}") if n is not None else None
    if legacy and os.path.isdir(legacy) and not os.path.isdir(tmp):  # chunk cache from before the folder rename
        os.rename(legacy, tmp)
    os.makedirs(tmp, exist_ok=True)
    # REDO_CHUNKS="lecture01:1,3" re-voices only those spoken chunks (1-based), ignoring their cache
    redo_chunks = set()
    for item in os.environ.get("REDO_CHUNKS", "").split(";"):
        if ":" in item and item.split(":")[0].strip() == slug:
            redo_chunks = {int(x) for x in item.split(":")[1].split(",") if x.strip()}
    listing, spoken, total = [], 0, 0.0
    gap = os.path.join(tmp, "gap.wav"); silence_wav(gap, 0.55)
    nspeech = sum(1 for k, _ in segs if k == "speech")
    for i, (kind, val) in enumerate(segs):
        if kind == "pause":
            p = os.path.join(tmp, f"{i:04d}.wav"); silence_wav(p, val)
            listing.append(f"file '{p}'"); total += val; continue
        spoken += 1
        wav = os.path.join(tmp, f"{i:04d}.wav")
        okf = wav + ".ok"
        if spoken not in redo_chunks and os.path.exists(okf) and open(okf, encoding="utf-8").read() == val:  # cached chunk, same text
            listing += [f"file '{wav}'", f"file '{gap}'"]; total += wav_seconds(wav) + 0.55; continue
        log(f"  {slug} chunk {spoken}/{nspeech} ({len(val)} chars)")
        best = None
        for attempt in range(1, 5):
            open(wav, "wb").write(tts(val))
            try:
                ok, reason, score, secs = check_audio(wav, val)
            except Exception as e:
                ok, reason, score, secs = True, f"NOT CHECKED ({type(e).__name__}: {e})", 0, wav_seconds(wav)
                report.append(f"chunk {spoken}: WARNING - audio not checked: {e}")
            if best is None or score < best[0]:
                best = (score, open(wav, "rb").read(), reason, ok, secs)
            if ok:
                break
            log(f"    attempt {attempt} REJECTED ({reason})")
        open(wav, "wb").write(best[1]); open(wav + ".ok", "w", encoding="utf-8").write(val)
        report.append(f"chunk {spoken}: {'OK' if best[3] else 'WARNING - best of 4 attempts still off'} "
                      f"({best[2]}) :: {val[:60]}...")
        listing += [f"file '{wav}'", f"file '{gap}'"]; total += best[4] + 0.55
    lst = os.path.join(tmp, "list.txt"); open(lst, "w").write("\n".join(listing))
    os.makedirs(out_dir, exist_ok=True)
    mp3 = os.path.join(out_dir, f"{slug}.mp3")
    title = raw.splitlines()[0].strip()
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-f", "concat", "-safe", "0", "-i", lst,
                    "-af", "loudnorm=I=-16:TP=-1.5:LRA=11", "-ac", "1", "-ar", "24000",
                    "-codec:a", "libmp3lame", "-b:a", "64k",
                    "-metadata", f"title={title}", "-metadata", f"album={TITLE}", "-metadata", f"artist={TITLE}",
                    *(["-metadata", f"track={n}"] if n else []), mp3], check=True)
    shutil.rmtree(tmp)
    report.insert(0, f"{slug}: {len(raw.split())} words, {total/60:.1f} minutes, "
                     f"{len(raw.split())/(total/60):.0f} words per minute overall")
    return total


def meta(n):
    m = json.load(open(os.path.join(ROOT, "scripts", f"lecture{n:02d}.json")))
    return m["title"], m["description"]


def build_feed():
    items = []
    base_date = dt.datetime(2026, 12, 2, 12, tzinfo=dt.timezone.utc)
    for mp3 in sorted(glob.glob(os.path.join(EP_DIR, "lecture*.mp3")), reverse=True):
        n = int(re.search(r"(\d+)", os.path.basename(mp3)).group(1))
        title, desc = meta(n)
        if n == 0:  # Lecture 0 is the course trailer; it points to the course guide
            guide = f"{BASE_URL}/guides/Course Guide.pdf".replace(" ", "%20")
            desc_full = f"{desc} Course guide (PDF): {guide}"
        else:
            guide = f"{BASE_URL}/guides/Lecture {n:02d} Companion Guide.pdf".replace(" ", "%20")
            desc_full = f"{desc} Companion guide (PDF): {guide}"
        secs = int(wav_seconds(mp3))
        pub = base_date + dt.timedelta(minutes=n)  # strictly increasing so apps keep course order
        items.append(f"""    <item>
      <title>{html.escape(title)}</title>
      <itunes:season>1</itunes:season>{f"{chr(10)}      <itunes:episode>{n}</itunes:episode>" if n else ""}
      <itunes:episodeType>{"trailer" if n == 0 else "full"}</itunes:episodeType>
      <description>{html.escape(desc_full)}</description>
      <link>{guide}</link>
      <guid isPermaLink="false">cybersecurity-primer-lecture-{n:02d}{redo_suffix(n)}</guid>
      <pubDate>{email.utils.format_datetime(pub)}</pubDate>
      <enclosure url="{BASE_URL}/episodes/lecture{n:02d}.mp3" length="{os.path.getsize(mp3)}" type="audio/mpeg"/>
      <itunes:duration>{secs // 60}:{secs % 60:02d}</itunes:duration>
    </item>""")
    items = news_items() + items
    now = email.utils.format_datetime(dt.datetime.now(dt.timezone.utc))
    feed = f"""<?xml version="1.0" encoding="UTF-8"?>
<rss version="2.0" xmlns:itunes="http://www.itunes.com/dtds/podcast-1.0.dtd" xmlns:atom="http://www.w3.org/2005/Atom">
  <channel>
    <title>{TITLE}</title>
    <link>{BASE_URL}/</link>
    <atom:link href="{BASE_URL}/feed.xml" rel="self" type="application/rss+xml"/>
    <description>{html.escape(FEED_DESC)}</description>
    <language>en-us</language>
    <lastBuildDate>{now}</lastBuildDate>
    <itunes:author>{TITLE}</itunes:author>
    <itunes:image href="{BASE_URL}/cover.png"/>
    <itunes:type>episodic</itunes:type>
    <itunes:explicit>false</itunes:explicit>
    <itunes:block>Yes</itunes:block>
    <itunes:category text="Technology"/>
{chr(10).join(items)}
  </channel>
</rss>
"""
    open(os.path.join(SITE, "feed.xml"), "w", encoding="utf-8").write(feed)
    open(os.path.join(SITE, "index.html"), "w").write(
        '<!doctype html><meta name="robots" content="noindex"><title>Nothing here</title>')
    open(os.path.join(SITE, "robots.txt"), "w").write("User-agent: *\nDisallow: /\n")
    open(os.path.join(SITE, ".nojekyll"), "w").close()


# Series beyond the course: (source dir, episode subdir, season, guid prefix)
SERIES = {
    "news": (os.path.join(ROOT, "scripts", "news"), "news", 2, "news"),
    "deepdives": (os.path.join(ROOT, "scripts", "deepdives"), "deepdives", 3, "deepdive"),
}


def series_meta(name, slug):
    src_dir = SERIES[name][0]
    m = json.load(open(os.path.join(src_dir, f"{slug}.json")))
    pub = m.get("pubdate")
    if pub:
        pub = dt.datetime.fromisoformat(pub.replace("Z", "+00:00"))
    elif name == "news":  # weekly: Monday 6 am Mountain (13:00 UTC); alerts sort just after their day's slot
        d = dt.datetime.strptime(slug[:10], "%Y-%m-%d").replace(hour=13, tzinfo=dt.timezone.utc)
        pub = d + dt.timedelta(hours=6 if "alert" in slug else 0)
    elif m.get("date"):
        pub = dt.datetime.strptime(m["date"], "%Y-%m-%d").replace(hour=13, tzinfo=dt.timezone.utc)
    else:
        pub = dt.datetime.fromtimestamp(os.path.getmtime(os.path.join(src_dir, f"{slug}.txt")), dt.timezone.utc)
    return m, pub


def deepdive_guide_name(slug):
    n = int(re.search(r"(\d+)", slug).group(1))
    return f"Deep Dive {n:02d} Companion Guide.pdf"


def news_items():
    items = []
    for name, (src_dir, sub, season, prefix) in SERIES.items():
        for mp3 in glob.glob(os.path.join(EP_DIR, sub, "*.mp3")):
            slug = os.path.basename(mp3)[:-4]
            if not os.path.exists(os.path.join(src_dir, f"{slug}.json")):
                continue
            m, pub = series_meta(name, slug)
            desc, extra = m["description"], ""
            if name == "deepdives":
                n = int(re.search(r"(\d+)", slug).group(1))
                guide = f"{BASE_URL}/guides/{deepdive_guide_name(slug)}".replace(" ", "%20")
                if os.path.exists(os.path.join(SITE, "guides", deepdive_guide_name(slug))):
                    desc = f"{desc} Companion guide (PDF): {guide}"
                    extra += f"\n      <link>{guide}</link>"
                extra += f"\n      <itunes:episode>{n}</itunes:episode>"
            secs = int(wav_seconds(mp3))
            kind = "bonus" if "alert" in slug else "full"
            items.append((pub, f"""    <item>
      <title>{html.escape(m["title"])}</title>
      <itunes:season>{season}</itunes:season>{extra}
      <itunes:episodeType>{kind}</itunes:episodeType>
      <description>{html.escape(desc)}</description>
      <guid isPermaLink="false">cybersecurity-primer-{prefix}-{slug}</guid>
      <pubDate>{email.utils.format_datetime(pub)}</pubDate>
      <enclosure url="{BASE_URL}/episodes/{sub}/{slug}.mp3" length="{os.path.getsize(mp3)}" type="audio/mpeg"/>
      <itunes:duration>{secs // 60}:{secs % 60:02d}</itunes:duration>
    </item>"""))
    return [x for _, x in sorted(items, key=lambda t: t[0], reverse=True)]


def build_news():
    """Voice any news or deep-dive script that has no MP3 yet (oldest first). Returns False if the quota ran out."""
    for name, (src_dir, sub, season, prefix) in SERIES.items():
        out_dir = os.path.join(EP_DIR, sub)
        for src in sorted(glob.glob(os.path.join(src_dir, "*.txt"))):
            slug = os.path.basename(src)[:-4]
            if os.path.exists(os.path.join(out_dir, f"{slug}.mp3")) or not os.path.exists(src[:-4] + ".json"):
                continue
            if not API_KEYS and not FAKE:
                sys.exit("GEMINI_API_KEY secret is not set")
            log(f"Generating {name} episode {slug}")
            report = []
            try:
                make_episode(None, report, src=src, slug=slug, out_dir=out_dir)
            except QuotaExhausted as e:
                log(f"Stopping for today ({e}); finished chunks are cached for the next run.")
                return False
            open(os.path.join(QA_DIR, f"{prefix}-{slug}.txt"), "w").write("\n".join(report) + "\n")
            save_usage()
            build_feed()
    return True


def redone():
    f = os.path.join(QA_DIR, "redone.txt")
    return dict(l.split() for l in open(f).read().splitlines() if l.strip()) if os.path.exists(f) else {}


def redo_suffix(n):
    v = redone().get(str(n))
    return f"-v{v}" if v else ""


def main():
    os.makedirs(EP_DIR, exist_ok=True); os.makedirs(QA_DIR, exist_ok=True)
    os.makedirs(os.path.join(SITE, "guides"), exist_ok=True)
    for f in glob.glob(os.path.join(ROOT, "guides", "*.pdf")) + glob.glob(os.path.join(ROOT, ".guides-built", "*.pdf")):
        shutil.copy(f, os.path.join(SITE, "guides"))
    cover = os.path.join(ROOT, "tools", "cover.png")
    if os.path.exists(cover):
        shutil.copy(cover, os.path.join(SITE, "cover.png"))
    # redo.txt lists lecture numbers to re-voice once; site/qa/redone.txt records "N version"
    wanted = set(open(os.path.join(ROOT, "redo.txt")).read().split()) if os.path.exists(os.path.join(ROOT, "redo.txt")) else set()
    forced = set(x.strip() for x in os.environ.get("REDO", "").split(",") if x.strip())
    done = redone()
    load_usage()
    log(f"Requests already used today: {sum(_prior.values())} (daily budget {MAX_REQUESTS} per key)")
    made = 0
    for n in range(0, 15):
        if not os.path.exists(os.path.join(ROOT, "scripts", f"lecture{n:02d}.txt")):
            continue
        mp3 = os.path.join(EP_DIR, f"lecture{n:02d}.mp3")
        redo = str(n) in forced or (str(n) in wanted and str(n) not in done)
        if os.path.exists(mp3) and not redo:
            continue
        if made >= MAX_LECTURES:
            break
        if not API_KEYS and not FAKE:
            sys.exit("GEMINI_API_KEY secret is not set")
        log(f"Generating lecture {n}")
        report = []
        try:
            make_episode(n, report)
        except QuotaExhausted as e:
            log(f"Stopping for today ({e}); finished chunks are cached for the next run.")
            break
        open(os.path.join(QA_DIR, f"lecture{n:02d}.txt"), "w").write("\n".join(report) + "\n")
        if redo:
            done[str(n)] = str(int(done.get(str(n), "1")) + 1)
            open(os.path.join(QA_DIR, "redone.txt"), "w").write("\n".join(f"{k} {v}" for k, v in done.items()) + "\n")
        made += 1
        save_usage()
        build_feed()  # keep the feed current even if a later lecture times out
    build_news()
    save_usage()
    build_feed()
    remaining = [n for n in range(0, 15) if not os.path.exists(os.path.join(EP_DIR, f"lecture{n:02d}.mp3"))]
    open(os.path.join(ROOT, ".remaining"), "w").write(" ".join(map(str, remaining)))
    log(f"Done: {made} new lecture(s); requests used: {sum(_used.values())}; remaining: {remaining or 'none'}; feed at {BASE_URL}/feed.xml")


if __name__ == "__main__":
    main()
