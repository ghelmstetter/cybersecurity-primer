"""HL7 v2 test segment: template-based motion graphics, one encoded file per scene.
Usage: python3 render.py preview  -> PNG stills at busy moments (fake durations if no audio)
       python3 render.py video    -> out/hl7_test.mp4 (needs audio/<id>.wav)"""
import json, math, os, subprocess, sys, wave
import cairocffi as cairo

W, H, FPS = 1920, 1080, 30
HERE = os.path.dirname(os.path.abspath(__file__))
SCENES = json.load(open(os.path.join(HERE, "scenes.json")))["scenes"]
AUD = os.path.join(HERE, "audio")
OUT = os.path.join(HERE, "out")
os.makedirs(OUT, exist_ok=True)

# ---------- palette & type ----------
BG = (0.055, 0.075, 0.125)
PANEL = (0.095, 0.12, 0.185)
LINE = (0.2, 0.25, 0.34)
TEXT = (0.93, 0.95, 0.98)
MUTED = (0.58, 0.64, 0.74)
TEAL = (0.24, 0.80, 0.76)
AMBER = (0.98, 0.72, 0.25)
CORAL = (0.98, 0.45, 0.42)
VIOLET = (0.62, 0.55, 0.98)
SANS, MONO = "Inter", "DejaVu Sans Mono"


def ease(x):
    x = max(0.0, min(1.0, x))
    return 1 - (1 - x) ** 3


def prog(t, start, dur=0.6):
    return ease((t - start) / dur)


def rgba(ctx, c, a=1.0):
    ctx.set_source_rgba(c[0], c[1], c[2], a)


def font(ctx, size, bold=False, mono=False):
    ctx.select_font_face(MONO if mono else SANS, cairo.FONT_SLANT_NORMAL,
                         cairo.FONT_WEIGHT_BOLD if bold else cairo.FONT_WEIGHT_NORMAL)
    ctx.set_font_size(size)


def text(ctx, s, x, y, size, c=TEXT, a=1.0, bold=False, mono=False, align="left"):
    font(ctx, size, bold, mono)
    w = ctx.text_extents(s)[4]
    if align == "center":
        x -= w / 2
    elif align == "right":
        x -= w
    rgba(ctx, c, a)
    ctx.move_to(x, y)
    ctx.show_text(s)
    return w


def rrect(ctx, x, y, w, h, r):
    ctx.new_sub_path()
    ctx.arc(x + w - r, y + r, r, -math.pi / 2, 0)
    ctx.arc(x + w - r, y + h - r, r, 0, math.pi / 2)
    ctx.arc(x + r, y + h - r, r, math.pi / 2, math.pi)
    ctx.arc(x + r, y + r, r, math.pi, 3 * math.pi / 2)
    ctx.close_path()


def box(ctx, x, y, w, h, fill=PANEL, a=1.0, stroke=None, r=14, lw=2):
    rrect(ctx, x, y, w, h, r)
    rgba(ctx, fill, a)
    if stroke:
        ctx.fill_preserve()
        rgba(ctx, stroke, a)
        ctx.set_line_width(lw)
        ctx.stroke()
    else:
        ctx.fill()


def arrow(ctx, x1, y1, x2, y2, c=MUTED, a=1.0, p=1.0, lw=3):
    x2p, y2p = x1 + (x2 - x1) * p, y1 + (y2 - y1) * p
    rgba(ctx, c, a)
    ctx.set_line_width(lw)
    ctx.move_to(x1, y1)
    ctx.line_to(x2p, y2p)
    ctx.stroke()
    if p > 0.95:
        ang = math.atan2(y2 - y1, x2 - x1)
        ctx.move_to(x2, y2)
        ctx.line_to(x2 - 16 * math.cos(ang - 0.45), y2 - 16 * math.sin(ang - 0.45))
        ctx.line_to(x2 - 16 * math.cos(ang + 0.45), y2 - 16 * math.sin(ang + 0.45))
        ctx.close_path()
        ctx.fill()


def header(ctx, t, title, kicker="HL7 VERSION 2"):
    a = prog(t, 0.1)
    text(ctx, kicker, 120, 130, 24, TEAL, a, bold=True)
    text(ctx, title, 120 - 20 * (1 - a), 190, 54, TEXT, a, bold=True)


def at(scene, phrase, dur):
    """Seconds into the scene when `phrase` is spoken (by character position)."""
    s = scene["text"]
    i = s.find(phrase)
    if i < 0:
        raise ValueError(f"{scene['id']}: phrase not found: {phrase}")
    return 0.15 + dur * i / len(s)


# ---------- the HL7 message used throughout ----------
MSG = [
    ("MSH", "MSH|^~\\&|LAB|MERCY_HOSP|EHR|MERCY_HOSP|202612140830||ORU^R01|MSG00042|P|2.5.1"),
    ("PID", "PID|1||483920^^^MERCY^MR||GARCIA^MARIA^L||19780412|F"),
    ("OBR", "OBR|1||LAB7781|BMP^BASIC METABOLIC PANEL"),
    ("OBX", "OBX|1|NM|2345-7^GLUCOSE^LN||98|mg/dL|70-99|N|||F"),
    ("OBX", "OBX|2|NM|2823-3^POTASSIUM^LN||4.1|mmol/L|3.5-5.1|N|||F"),
]
SEG_COLOR = {"MSH": VIOLET, "PID": TEAL, "OBR": MUTED, "OBX": AMBER}


def hl7_line(ctx, s, x, y, size, a=1.0, dim=False, sep_color=None, caret_color=None, base=TEXT):
    """Draw one HL7 line; segment id colored, separators optionally colored."""
    font(ctx, size, mono=True)
    cw = ctx.text_extents("M")[4]
    seg = s[:3]
    for i, ch in enumerate(s):
        if i < 3:
            c = SEG_COLOR.get(seg, TEXT)
            bold = True
        elif ch == "|" and sep_color:
            c, bold = sep_color, True
        elif ch == "^" and caret_color:
            c, bold = caret_color, True
        else:
            c, bold = base, False
        font(ctx, size, bold=bold, mono=True)
        rgba(ctx, c, a * (0.35 if dim else 1.0))
        ctx.move_to(x + i * cw, y)
        ctx.show_text(ch)
    return cw


def message_panel(ctx, t, focus=None, reveal_start=0.3, callouts=None):
    """Big panel with the whole message; `focus` = set of line indexes to highlight (others dim)."""
    x, y, w = 120, 290, 1680
    size = 30
    box(ctx, x, y, w, 70 + 62 * len(MSG), PANEL, 1.0, LINE)
    font(ctx, size, mono=True)
    for i, (seg, s) in enumerate(MSG):
        p = prog(t, reveal_start + 0.25 * i, 0.5)
        if p <= 0:
            continue
        ly = y + 72 + 62 * i
        dim = focus is not None and i not in focus
        if focus is not None and i in focus:
            rgba(ctx, SEG_COLOR[seg], 0.12)
            ctx.rectangle(x + 8, ly - 40, w - 16, 56)
            ctx.fill()
            rgba(ctx, SEG_COLOR[seg], 1)
            ctx.rectangle(x + 8, ly - 40, 6, 56)
            ctx.fill()
        hl7_line(ctx, s, x + 40 - 20 * (1 - p), ly, size, a=p, dim=dim)


def callout(ctx, t, start, x, y, title, body, c):
    p = prog(t, start, 0.5)
    if p <= 0:
        return
    box(ctx, x, y + 20 * (1 - p), 760, 150, PANEL, p, c)
    text(ctx, title, x + 30, y + 58 + 20 * (1 - p), 32, c, p, bold=True)
    text(ctx, body, x + 30, y + 112 + 20 * (1 - p), 28, TEXT, p)


# ---------- scenes ----------
def s01(ctx, t, d, sc):
    p = prog(t, 0.2, 0.9)
    text(ctx, "HEALTHCARE DATA, VISUALIZED", W / 2, 330, 26, TEAL, p, bold=True, align="center")
    text(ctx, "HL7 v2", W / 2, 520 + 30 * (1 - p), 190, TEXT, p, bold=True, align="center")
    q = prog(t, 1.2, 0.8)
    text(ctx, "Health Level Seven, version 2", W / 2, 620, 40, MUTED, q, align="center")
    chips = [("since 1989", at(sc, "1989", d) - 0.3), ("still everywhere", at(sc, "still everywhere", d) - 0.3)]
    cx = W / 2 - 300
    for label, st in chips:
        r = prog(t, st, 0.5)
        box(ctx, cx, 690, 280, 70, PANEL, r, TEAL, r=35)
        text(ctx, label, cx + 140, 736, 30, TEXT, r, bold=True, align="center")
        cx += 320


SYSTEMS = ["Registration", "Lab", "Pharmacy", "Radiology", "Billing"]


def s02(ctx, t, d, sc):
    header(ctx, t, "A hospital is many systems")
    cx, cy, R = W / 2, 640, 330
    pos = []
    for i, name in enumerate(SYSTEMS):
        ang = -math.pi / 2 + i * 2 * math.pi / len(SYSTEMS)
        pos.append((cx + R * 1.45 * math.cos(ang), cy + R * math.sin(ang)))
    st = at(sc, "Version two is the stream", d) - 0.3
    if t > st:
        a = prog(t, st, 0.6)
        for i, (x, y) in enumerate(pos):
            rgba(ctx, LINE, a)
            ctx.set_line_width(2)
            ctx.move_to(x, y)
            ctx.line_to(cx, cy)
            ctx.stroke()
            for k in range(3):
                f = ((t - st) * 0.55 + k / 3 + i * 0.17) % 1.0
                if (i + k) % 2:
                    f = 1 - f
                rgba(ctx, AMBER, a)
                ctx.arc(x + (cx - x) * f, y + (cy - y) * f, 7, 0, 2 * math.pi)
                ctx.fill()
    for i, name in enumerate(SYSTEMS):
        x, y = pos[i]
        p = prog(t, at(sc, name.lower(), d) - 0.2)
        box(ctx, x - 150, y - 45, 300, 90, PANEL, p, LINE)
        text(ctx, name, x, y + 11, 32, TEXT, p, bold=True, align="center")
    hub_p = prog(t, at(sc, "main health record", d) - 0.2)
    box(ctx, cx - 170, cy - 60, 340, 120, (0.08, 0.2, 0.22), hub_p, TEAL)
    text(ctx, "Health record", cx, cy + 12, 36, TEXT, hub_p, bold=True, align="center")
    if t > st:
        n = int(max(0, t - st) * 47) + 1200
        r = prog(t, at(sc, "thousands", d) - 0.2)
        text(ctx, f"{n:,} messages today", W - 120, 1010, 30, AMBER, r, bold=True, align="right")


def s03(ctx, t, d, sc):
    header(ctx, t, "What a message looks like")
    message_panel(ctx, t, reveal_start=0.4)
    p = prog(t, at(sc, "one line per segment", d) - 0.2)
    text(ctx, "Plain text  ·  one line = one segment", 120, 760, 32, MUTED, p)
    q = prog(t, at(sc, "cat walked", d))
    text(ctx, "ORU^R01  =  a lab result message", 120, 830, 32, AMBER, q, bold=True)


def s04(ctx, t, d, sc):
    header(ctx, t, "MSH: the message header")
    message_panel(ctx, t, focus={0}, reveal_start=-5)
    callout(ctx, t, at(sc, "who sent this", d) - 0.2, 120, 690, "Sender", "LAB at MERCY_HOSP", VIOLET)
    callout(ctx, t, at(sc, "who it's for", d) - 0.2, 1040, 690, "Receiver", "EHR at MERCY_HOSP", VIOLET)
    p = prog(t, at(sc, "lab result", d) - 0.2)
    text(ctx, "Type ORU^R01: observation result", W / 2, 950, 36, AMBER, p, bold=True, align="center")


def s05(ctx, t, d, sc):
    header(ctx, t, "PID: patient identification")
    message_panel(ctx, t, focus={1}, reveal_start=-5)
    items = [("medical record number", "MRN", "483920"), ("name", "Name", "GARCIA^MARIA^L"),
             ("date of birth", "Born", "19780412  (1978-04-12)")]
    x = 120
    for phrase, lab, val in items:
        p = prog(t, at(sc, phrase, d) - 0.2)
        w = 540
        box(ctx, x, 700 + 20 * (1 - p), w, 150, PANEL, p, TEAL)
        text(ctx, lab, x + 30, 758 + 20 * (1 - p), 30, TEAL, p, bold=True)
        text(ctx, val, x + 30, 812 + 20 * (1 - p), 30, TEXT, p, mono=True)
        x += w + 30


def s06(ctx, t, d, sc):
    header(ctx, t, "OBX: the results themselves")
    message_panel(ctx, t, focus={3, 4}, reveal_start=-5)
    rows = [("glucose", "Glucose", "98 mg/dL", "normal 70–99"), ("potassium", "Potassium", "4.1 mmol/L", "normal 3.5–5.1")]
    y = 700
    for phrase, name, val, rng in rows:
        p = prog(t, at(sc, phrase, d) - 0.2)
        box(ctx, 120, y, 1680 * p, 110, PANEL, p, AMBER)
        if p > 0.5:
            a = (p - 0.5) * 2
            text(ctx, name, 160, y + 70, 36, AMBER, a, bold=True)
            text(ctx, val, 700, y + 70, 36, TEXT, a, bold=True)
            text(ctx, rng, 1200, y + 70, 32, MUTED, a)
        y += 135


def s07(ctx, t, d, sc):
    header(ctx, t, "Pipes and carets")
    s = MSG[1][1]
    size = 44
    font(ctx, size, mono=True)
    cw = ctx.text_extents("M")[4]
    x0 = (W - cw * len(s)) / 2
    y0 = 520
    p0 = prog(t, 0.3)
    box(ctx, x0 - 40, y0 - 80, cw * len(s) + 80, 130, PANEL, p0, LINE)
    ps = prog(t, at(sc, "vertical bars", d) - 0.2)
    pc = prog(t, at(sc, "carets", d) - 0.2)
    hl7_line(ctx, s, x0, y0, size, a=p0, sep_color=CORAL if ps > 0.5 else None, caret_color=TEAL if pc > 0.5 else None)
    # labels
    if ps > 0:
        text(ctx, "|  separates fields", x0, y0 + 150, 40, CORAL, ps, bold=True)
    if pc > 0:
        text(ctx, "^  splits a field into parts", x0, y0 + 220, 40, TEAL, pc, bold=True)
        i = s.find("GARCIA")
        parts = [("GARCIA", "last"), ("MARIA", "first"), ("L", "middle")]
        for k, (word, lab) in enumerate(parts):
            j = s.find(word, i)
            q = prog(t, at(sc, "last name", d) - 0.2 + 0.25 * k)
            mx = x0 + (j + len(word) / 2) * cw
            text(ctx, lab, mx, y0 - 105, 30, TEAL, q, bold=True, align="center")
    q = prog(t, at(sc, "whole trick", d) - 0.2)
    text(ctx, "That's the whole trick.", W / 2, 960, 40, TEXT, q, bold=True, align="center")


def s08(ctx, t, d, sc):
    header(ctx, t, "Messages follow real events")
    rows = [("admitted", "Patient admitted · transferred · discharged", "ADT", "admit / discharge / transfer", TEAL),
            ("ordered", "Test ordered", "ORM", "order goes out", VIOLET),
            ("result is ready", "Result ready", "ORU", "result comes back", AMBER)]
    y = 330
    for phrase, ev, code, desc, c in rows:
        st = at(sc, phrase, d) - 0.3
        p = prog(t, st)
        box(ctx, 120, y, 720, 150, PANEL, p, LINE)
        text(ctx, ev if len(ev) < 30 else "Patient admitted,", 160, y + (68 if len(ev) >= 30 else 88), 34, TEXT, p, bold=True)
        if len(ev) >= 30:
            text(ctx, "transferred or discharged", 160, y + 114, 34, TEXT, p, bold=True)
        arrow(ctx, 870, y + 75, 1080, y + 75, c, p, prog(t, st + 0.4, 0.5))
        q = prog(t, st + 0.8)
        box(ctx, 1110, y, 690, 150, (0.08, 0.1, 0.16), q, c)
        text(ctx, code, 1150, y + 92, 64, c, q, bold=True, mono=True)
        text(ctx, desc, 1330, y + 88, 30, MUTED, q)
        y += 200


HOSP_A = ["PID|1||483920^^^MERCY^MR||GARCIA^MARIA||19780412|F", "PV1|1|I|3WEST^312^A"]
HOSP_B = ["PID|1||MRN-0483920||Garcia^Maria^L^^^^L||1978-04-12|F", "PV1|1|INPATIENT|3W-312A", "ZPD|1|VIP^N|PREF_LANG^SPA"]


def s09(ctx, t, d, sc):
    header(ctx, t, "Seen one interface, seen one interface")
    starts = [0.4, at(sc, "Version two is loose", d) - 0.2]
    for k, (name, lines, y) in enumerate([("Hospital A: admit", HOSP_A, 300), ("Hospital B: same admit", HOSP_B, 560)]):
        p = prog(t, starts[k])
        box(ctx, 120, y, 1680, 80 + 58 * len(lines), PANEL, p, LINE)
        text(ctx, name, 150, y + 48, 28, MUTED, p, bold=True)
        for i, s in enumerate(lines):
            z = s.startswith("Z")
            if z:
                zp = prog(t, at(sc, "Z segments", d) - 0.2)
                if zp <= 0:
                    continue
                rgba(ctx, CORAL, 0.15 * zp)
                ctx.rectangle(130, y + 66 + 58 * i, 1660, 52)
                ctx.fill()
                hl7_line(ctx, s, 160, y + 104 + 58 * i, 28, a=zp, base=CORAL)
                text(ctx, "custom Z segment", 1770, y + 102 + 58 * i, 26, CORAL, zp, bold=True, align="right")
            else:
                hl7_line(ctx, s, 160, y + 104 + 58 * i, 28, a=p,
                         base=AMBER if (k == 1 and prog(t, at(sc, "optional", d)) > 0.5) else TEXT)
    q = prog(t, at(sc, "The industry joke", d) - 0.2)
    text(ctx, "“Once you've seen one HL7 interface,", W / 2, 920, 42, TEXT, q, bold=True, align="center")
    q2 = prog(t, at(sc, "you've seen one HL7 interface.", d) - 0.2)
    text(ctx, "you've seen one HL7 interface.”", W / 2, 985, 42, AMBER, q2, bold=True, align="center")


def s10(ctx, t, d, sc):
    header(ctx, t, "Interface engines")
    src = ["Lab", "Pharmacy", "Registration", "Radiology"]
    dst = ["Health record", "Billing", "Your new product"]
    ex, ey = W / 2, 640
    pe = prog(t, 0.4)
    box(ctx, ex - 220, ey - 130, 440, 260, (0.08, 0.2, 0.22), pe, TEAL)
    text(ctx, "Interface engine", ex, ey - 55, 38, TEXT, pe, bold=True, align="center")
    steps = [("receives", "receive"), ("translates", "translate"), ("routes", "route")]
    for k, (phrase, lab) in enumerate(steps):
        q = prog(t, at(sc, phrase, d) - 0.2)
        text(ctx, lab, ex, ey + 5 + 44 * k, 32, TEAL, q, bold=True, align="center")
    flow = at(sc, "receives", d) - 0.3
    for i, name in enumerate(src):
        y = 400 + i * 160
        p = prog(t, 0.6 + 0.15 * i)
        box(ctx, 140, y - 40, 300, 80, PANEL, p, LINE)
        text(ctx, name, 290, y + 11, 30, TEXT, p, bold=True, align="center")
        arrow(ctx, 450, y, ex - 230, ey + (y - ey) * 0.3, LINE, p, 1.0, 2)
        if t > flow:
            f = ((t - flow) * 0.6 + i * 0.23) % 1
            rgba(ctx, AMBER, 1)
            ctx.arc(450 + (ex - 230 - 450) * f, y + (ey + (y - ey) * 0.3 - y) * f, 7, 0, 2 * math.pi)
            ctx.fill()
    for i, name in enumerate(dst):
        y = 470 + i * 170
        new = name.startswith("Your")
        p = prog(t, at(sc, "new product", d) - 0.2) if new else prog(t, 0.9 + 0.15 * i)
        box(ctx, W - 460, y - 40, 320, 80, PANEL, p, CORAL if new else LINE)
        text(ctx, name, W - 300, y + 11, 30, CORAL if new else TEXT, p, bold=True, align="center")
        arrow(ctx, ex + 230, ey + (y - ey) * 0.3, W - 470, y, LINE, p, 1.0, 2)
    q = prog(t, at(sc, "mapping and testing", d) - 0.2)
    text(ctx, "Each new connection = map + test that hospital's flavor", W / 2, 1010, 34, CORAL, q, bold=True, align="center")


def s11(ctx, t, d, sc):
    p = prog(t, 0.2)
    text(ctx, "TAKEAWAY", 160, 300, 28, TEAL, p, bold=True)
    text(ctx, "HL7 v2 is the real-time plumbing", 160, 400, 64, TEXT, p, bold=True)
    text(ctx, "inside the hospital.", 160, 480, 64, TEXT, p, bold=True)
    y = 620
    for phrase, s, c in [("Reliable", "Reliable", TEAL), ("universal", "Universal", TEAL),
                         ("every connection", "Every connection is a small custom project", AMBER)]:
        q = prog(t, at(sc, phrase, d) - 0.2)
        rgba(ctx, c, q)
        ctx.arc(180, y - 14, 10, 0, 2 * math.pi)
        ctx.fill()
        text(ctx, s, 215 - 20 * (1 - q), y, 44, TEXT, q, bold=True)
        y += 90


DRAW = {f"s{i:02d}": globals()[f"s{i:02d}"] for i in range(1, 12)}

# ---------- frame & timing ----------
PAD = 0.7  # silence after each scene's narration


def audio_secs(sid):
    p = os.path.join(AUD, sid + ".wav")
    if os.path.exists(p):
        with wave.open(p) as w:
            return w.getnframes() / w.getframerate()
    return None


def durations():
    out = {}
    for s in SCENES:
        a = audio_secs(s["id"])
        out[s["id"]] = (a if a else len(s["text"].split()) / 150 * 60) + PAD
    return out


def frame(sc, t, d):
    surf = cairo.ImageSurface(cairo.FORMAT_ARGB32, W, H)
    ctx = cairo.Context(surf)
    rgba(ctx, BG)
    ctx.paint()
    # subtle grid
    rgba(ctx, (1, 1, 1), 0.025)
    for x in range(0, W, 80):
        ctx.rectangle(x, 0, 1, H)
    for y in range(0, H, 80):
        ctx.rectangle(0, y, W, 1)
    ctx.fill()
    DRAW[sc["id"]](ctx, t, d, sc)
    # fade in / out
    fade = min(1.0, t / 0.35, (d - t) / 0.3)
    if fade < 1:
        rgba(ctx, BG, 1 - max(0, fade))
        ctx.paint()
    return surf


def preview():
    d = durations()
    for sc in SCENES:
        dur = d[sc["id"]]
        surf = frame(sc, dur - 0.5, dur)
        surf.write_to_png(os.path.join(OUT, f"prev_{sc['id']}.png"))
    print("previews written")


def render_scene(sc, dur):
    final = os.path.join(OUT, sc["id"] + ".mp4")
    tmp = os.path.join(OUT, sc["id"] + ".tmp.mp4")
    n = int(round(dur * FPS))
    ff = subprocess.Popen(["ffmpeg", "-y", "-loglevel", "error", "-f", "rawvideo", "-pix_fmt", "bgra",
                           "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-", "-c:v", "libx264", "-preset", "veryfast",
                           "-crf", "18", "-pix_fmt", "yuv420p", tmp], stdin=subprocess.PIPE)
    last_key, last_buf = None, None
    for i in range(n):
        t = i / FPS
        surf = frame(sc, t, dur)
        buf = bytes(surf.get_data())
        ff.stdin.write(buf)
    ff.stdin.close()
    if ff.wait() == 0:
        os.replace(tmp, final)
    return final


def video():
    d = durations()
    files, auds = [], []
    for sc in SCENES:
        print("rendering", sc["id"], f"{d[sc['id']]:.1f}s", flush=True)
        files.append(render_scene(sc, d[sc["id"]]))
        a = os.path.join(OUT, sc["id"] + "_a.wav")
        subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-i", os.path.join(AUD, sc["id"] + ".wav"),
                        "-af", f"apad=whole_dur={d[sc['id']]:.4f}", "-ar", "24000", "-ac", "1", a], check=True)
        auds.append(a)
    with open(os.path.join(OUT, "v.txt"), "w") as f:
        f.writelines(f"file '{x}'\n" for x in files)
    with open(os.path.join(OUT, "a.txt"), "w") as f:
        f.writelines(f"file '{x}'\n" for x in auds)
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-f", "concat", "-safe", "0", "-i", os.path.join(OUT, "v.txt"),
                    "-c", "copy", os.path.join(OUT, "video_only.mp4")], check=True)
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-f", "concat", "-safe", "0", "-i", os.path.join(OUT, "a.txt"),
                    "-af", "loudnorm=I=-16:TP=-1.5:LRA=11", "-ar", "48000", os.path.join(OUT, "narration.wav")], check=True)
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-i", os.path.join(OUT, "video_only.mp4"),
                    "-i", os.path.join(OUT, "narration.wav"), "-map", "0:v", "-map", "1:a", "-c:v", "copy",
                    "-c:a", "aac", "-b:a", "160k", "-shortest", "-movflags", "+faststart",
                    os.path.join(OUT, "HL7 v2 test.mp4")], check=True)
    print("done")


if __name__ == "__main__":
    {"preview": preview, "video": video}[sys.argv[1]]()
