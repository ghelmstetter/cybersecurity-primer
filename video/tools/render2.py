"""Full course video: HL7 scenes from render.py + data-driven templates for the rest.
python3 render2.py preview [ids...] | split | video"""
import json, math, os, subprocess, sys, wave
import render as R
from render import (W, H, FPS, BG, PANEL, LINE, TEXT, MUTED, TEAL, AMBER, CORAL, VIOLET,
                    prog, rgba, font, text, box, arrow, header)
import cairocffi as cairo

HERE = R.HERE
COURSE = json.load(open(os.path.join(HERE, "course.json")))["scenes"]
HL7 = {s["id"]: s for s in R.SCENES}
for s in COURSE:
    if s["type"] == "hl7":
        s.update(HL7[s["id"]])
COL = {"teal": TEAL, "amber": AMBER, "coral": CORAL, "violet": VIOLET, "muted": MUTED, "text": TEXT}
AUD = os.path.join(HERE, "audio")
OUT = os.path.join(HERE, "out2")
os.makedirs(OUT, exist_ok=True)


TIMING_PATH = os.path.join(HERE, "timing.json")  # existing-audio mode: exact phrase times from align_existing.py
TIMING = json.load(open(TIMING_PATH)) if os.path.exists(TIMING_PATH) else {}
if TIMING:
    R.PAD = 0.15  # the cuts already carry the narrator's natural pauses


def fit(ctx, s, size, maxw, bold=True):
    """Largest size <= size at which s fits in maxw."""
    font(ctx, size, bold)
    w = ctx.text_extents(s)[4]
    return size if w <= maxw else max(12, int(size * maxw / w))


def at(sc, ph, d):
    if ph is None or ph.startswith("@"):
        return float(ph[1:]) if ph else 0.0
    if ph in TIMING.get(sc["id"], {}):
        return TIMING[sc["id"]][ph]
    return R.at(sc, ph, d)


def ap(t, sc, ph, d, lead=0.2):
    return prog(t, at(sc, ph, d) - lead)


def wrap(ctx, s, size, maxw, bold=False, mono=False):
    font(ctx, size, bold, mono)
    lines, cur = [], ""
    for w in s.split():
        trial = (cur + " " + w).strip()
        if ctx.text_extents(trial)[4] > maxw and cur:
            lines.append(cur)
            cur = w
        else:
            cur = trial
    if cur:
        lines.append(cur)
    return lines


def footer(ctx, t, sc, d, y=None):
    items = sc.get("footer", [])
    y = y or (1010 - 62 * (len(items) - 1))
    for ph, s, c in items:
        text(ctx, s, W / 2, y, 34, COL[c], ap(t, sc, ph, d), bold=True, align="center")
        y += 62


def t_section(ctx, t, d, sc):
    p = prog(t, 0.2, 0.9)
    text(ctx, sc["kicker"], W / 2, 330, 26, TEAL, p, bold=True, align="center")
    big = sc.get("size") or (190 if len(sc["title"]) < 8 else 140)
    big = fit(ctx, sc["title"], big, 1720)
    text(ctx, sc["title"], W / 2, 520 + 30 * (1 - p), big, TEXT, p, bold=True, align="center")
    q = prog(t, 0.9, 0.8)
    text(ctx, sc["subtitle"], W / 2, 620, 40, MUTED, q, align="center")
    chips = sc.get("chips", [])
    font(ctx, 30, True)
    ws = [ctx.text_extents(c[1])[4] + 70 for c in chips]
    total = sum(ws) + 30 * (len(ws) - 1)
    x = W / 2 - total / 2
    for (ph, lab), w in zip(chips, ws):
        r = ap(t, sc, ph, d, 0.15)
        box(ctx, x, 690, w, 70, PANEL, r, TEAL, r=35)
        text(ctx, lab, x + w / 2, 736, 30, TEXT, r, bold=True, align="center")
        x += w + 30


def t_compare(ctx, t, d, sc):
    header(ctx, t, sc["title"], sc["kicker"])
    cols = sc["cols"]
    n = 2
    cw = (1680 - 60) / n
    for i, col in enumerate(cols):
        x = 120 + i * (cw + 60)
        c = COL[col["color"]]
        p = 1.0 if col["phrase"].startswith("@") else ap(t, sc, col["phrase"], d)
        if not col["items"]:
            box(ctx, x, 400 + 20 * (1 - p), cw, 280, PANEL, p, c)
            text(ctx, col["title"], x + cw / 2, 530 + 20 * (1 - p), fit(ctx, col["title"], 80, cw - 60), c, p, bold=True, align="center")
            text(ctx, col["sub"], x + cw / 2, 610 + 20 * (1 - p), 38, TEXT, p, align="center")
            continue
        box(ctx, x, 290 + 20 * (1 - p), cw, 640, PANEL, p, c)
        text(ctx, col["title"], x + 50, 380 + 20 * (1 - p), fit(ctx, col["title"], 56, cw - 100), c, p, bold=True)
        text(ctx, col["sub"], x + 50, 440 + 20 * (1 - p), 32, MUTED, p)
        y = 540
        for ph, lab in col["items"]:
            q = 1.0 if ph.startswith("@") else ap(t, sc, ph, d)
            text(ctx, lab, x + 50 + 20 * (1 - q), y, fit(ctx, lab, 40, cw - 100), TEXT, q * p, bold=True)
            y += 80
    footer(ctx, t, sc, d)


def t_cards(ctx, t, d, sc):
    header(ctx, t, sc["title"], sc["kicker"])
    cards = sc["cards"]
    ncol = sc.get("cols", min(4, len(cards)))
    big = len(cards) == 4 and ncol == 4 and cards[0][2] and not cards[1][2]
    gap = 30
    cw = (1680 - gap * (ncol - 1)) / ncol
    ch = 260 if any(c[2] for c in cards) else 160
    nrows = math.ceil(len(cards) / ncol)
    y0 = 300 if nrows > 1 or sc.get("footer") else 360
    if big:  # first card wide, the rest small
        p = ap(t, sc, cards[0][0], d)
        box(ctx, 120, 300, 1680, 260, PANEL, p, COL[cards[0][3]])
        text(ctx, cards[0][1], 170, 390, 52, COL[cards[0][3]], p, bold=True)
        for k, ln in enumerate(wrap(ctx, cards[0][2], 36, 1580)):
            text(ctx, ln, 170, 460 + 50 * k, 36, TEXT, p)
        cw = (1680 - gap * 2) / 3
        for i, (ph, title, body, c) in enumerate(cards[1:]):
            x = 120 + i * (cw + gap)
            q = ap(t, sc, ph, d)
            box(ctx, x, 620 + 20 * (1 - q), cw, 150, PANEL, q, LINE)
            text(ctx, title, x + cw / 2, 710 + 20 * (1 - q), 40, TEXT, q, bold=True, align="center")
        return
    for i, (ph, title, body, c) in enumerate(cards):
        x = 120 + (i % ncol) * (cw + gap)
        y = y0 + (i // ncol) * (ch + gap)
        q = ap(t, sc, ph, d)
        box(ctx, x, y + 20 * (1 - q), cw, ch, PANEL, q, COL[c] if c != "muted" else LINE)
        tc = COL[c] if c != "muted" else TEXT
        ts = 44 if cw > 450 else 38
        if len(title) > 18 and cw < 600:
            ts = 34
        ts = fit(ctx, title, ts, cw - 60)
        text(ctx, title, x + 40, y + (80 if body else ch / 2 + 15) + 20 * (1 - q), ts, tc, q, bold=True)
        if body:
            for k, ln in enumerate(wrap(ctx, body, 30, cw - 80)):
                text(ctx, ln, x + 40, y + 140 + 42 * k + 20 * (1 - q), 30, MUTED, q)
    footer(ctx, t, sc, d)


def t_code(ctx, t, d, sc):
    header(ctx, t, sc["title"], sc["kicker"])
    lines = sc["lines"]
    size = 30 if len(lines) <= 8 else 28
    lh = size * 1.75
    x, y = 120, 280
    h = 50 + lh * len(lines)
    box(ctx, x, y, 1180, h, PANEL, prog(t, 0.2), LINE)
    p0 = prog(t, 0.3)
    active = [hl for hl in sc["highlights"] if t >= at(sc, hl[0], d) - 0.2]
    cur = active[-1] if active else None
    for i, ln in enumerate(lines):
        ly = y + 50 + lh * i + size * 0.4
        inside = cur and cur[1] <= i <= cur[2]
        if inside:
            q = ap(t, sc, cur[0], d)
            rgba(ctx, COL[cur[3]], 0.13 * q)
            ctx.rectangle(x + 8, ly - size * 1.05, 1164, lh)
            ctx.fill()
        dim = cur is not None and not inside
        text(ctx, ln, x + 40, ly, size, TEXT, p0 * (0.4 if dim else 1.0), mono=True)
    # labels on the right
    ly = y + 30
    for ph, a, b, c, lab in sc["highlights"]:
        q = ap(t, sc, ph, d)
        if q <= 0:
            continue
        on = cur and cur[0] == ph
        box(ctx, 1340, ly, 460, 100, PANEL, q, COL[c] if on else LINE)
        for k, s in enumerate(wrap(ctx, lab, 30, 400, bold=True)):
            text(ctx, s, 1370, ly + 60 + 36 * k - (18 if len(wrap(ctx, lab, 30, 400, True)) > 1 else 0), 30, COL[c], q * (1 if on else 0.55), bold=True)
        ly += 125
    footer(ctx, t, sc, d)


def t_flow(ctx, t, d, sc):
    header(ctx, t, sc["title"], sc["kicker"])
    nodes = sc["nodes"]
    n = len(nodes)
    gap = 90
    nw = (1680 - gap * (n - 1)) / n
    y = 420 if sc.get("footer") else 460
    maxl = max(len(wrap(ctx, s, 30, nw - 60)) for _, _, s in nodes)
    for i, (ph, big, small) in enumerate(nodes):
        x = 120 + i * (nw + gap)
        q = ap(t, sc, ph, d)
        c = [TEAL, VIOLET, AMBER, CORAL][i % 4]
        ls = wrap(ctx, small, 30, nw - 60)
        bh = max(240, 150 + 42 * maxl + 30)
        box(ctx, x, y + 20 * (1 - q), nw, bh, PANEL, q, c)
        text(ctx, big, x + nw / 2, y + 100 + 20 * (1 - q), fit(ctx, big, 50 if len(big) < 12 else 40, nw - 36), c, q, bold=True, align="center")
        for k, s in enumerate(ls):
            text(ctx, s, x + nw / 2, y + 160 + 42 * k + 20 * (1 - q), 30, TEXT, q, align="center")
        if i:
            arrow(ctx, x - gap + 15, y + 120, x - 15, y + 120, MUTED, q, q)
    footer(ctx, t, sc, d)


def t_bullets(ctx, t, d, sc):
    header(ctx, t, sc["title"], sc["kicker"])
    y = 360
    for ph, s, c in sc["items"]:
        q = ap(t, sc, ph, d)
        box(ctx, 120, y - 62 + 15 * (1 - q), 1680, 110, PANEL, q, LINE)
        rgba(ctx, COL[c], q)
        ctx.rectangle(120, y - 62 + 15 * (1 - q), 10, 110)
        ctx.fill()
        text(ctx, s, 175, y + 13 + 15 * (1 - q), 42, TEXT, q, bold=True)
        y += 150
    footer(ctx, t, sc, d)


def t_rows(ctx, t, d, sc):
    header(ctx, t, sc["title"], sc["kicker"])
    hdr = sc["headers"]
    xs = [120, 560, 1440] if hdr[2] else [120, 520, 1800]
    if sc.get("numcol"):  # narrow first column for short numbers (e.g. lecture lists)
        xs = [120, 260, 1800]
    if sc["id"] == "k09":
        xs = [120, 700, 1440]
    if sc["id"] == "f07":
        xs = [120, 720, 1120]
    p0 = prog(t, 0.3)
    for x, h in zip(xs, hdr):
        text(ctx, h.upper(), x + 30, 320, 24, MUTED, p0, bold=True)
    rows = sc["rows"]
    rh = 110 if len(rows) <= 4 else 92
    y = 350
    for ph, cells, c in rows:
        q = ap(t, sc, ph, d)
        box(ctx, 120, y + 15 * (1 - q), 1680, rh - 18, PANEL, q, COL[c])
        mid = y + (rh - 18) / 2 + 13 + 15 * (1 - q)
        for k, (x, cell) in enumerate(zip(xs, cells)):
            if not cell:
                continue
            mono = (k == 0 and sc.get("mono0"))
            col = COL[c] if k == 0 or (k == 2 and sc["id"] == "k09") else TEXT
            size = 40 if k == 0 else 36
            if mono:
                size = 38
            nxt = xs[k + 1] if k + 1 < len(xs) and cells[k + 1:] and any(cells[k + 1:]) else 1800
            if not mono:
                size = fit(ctx, cell, size, nxt - x - 50, bold=(k != 1 or sc["id"] == "k09"))
            text(ctx, cell, x + 30, mid, size, col, q, bold=(k != 1 or sc["id"] == "k09"), mono=mono or (sc["id"] == "k09" and k < 2))
        y += rh
    footer(ctx, t, sc, d)


def t_takeaway(ctx, t, d, sc):
    p = prog(t, 0.2)
    text(ctx, sc["kicker"], 160, 300, 28, TEAL, p, bold=True)
    y = 400
    for ph, s, c in sc["lines"]:
        q = ap(t, sc, ph, d, 0.6) if sc["id"] == "i04" else p
        text(ctx, s, 160, y, 60, COL[c], q, bold=True)
        y += 85
    y += 70
    for ph, s in sc["bullets"]:
        q = ap(t, sc, ph, d)
        rgba(ctx, TEAL, q)
        ctx.arc(180, y - 14, 10, 0, 2 * math.pi)
        ctx.fill()
        text(ctx, s, 215 - 20 * (1 - q), y, 42, TEXT, q, bold=True)
        y += 85


def t_breakdown(ctx, t, d, sc):
    header(ctx, t, sc["title"], sc["kicker"])
    code = sc["code"]
    size = 150
    font(ctx, size, True, True)
    cw = ctx.text_extents("M")[4]
    x0 = (W - cw * len(code)) / 2
    y0 = 520
    p0 = prog(t, 0.3)
    active = [pt for pt in sc["parts"] if t >= at(sc, pt[0], d) - 0.2]
    cur = active[-1] if active else None
    for i, ch in enumerate(code):
        c = TEXT
        if cur and cur[1] <= i < cur[2]:
            c = COL[cur[4]]
        elif cur:
            c = MUTED
        text(ctx, ch, x0 + i * cw, y0, size, c, p0, bold=True, mono=True)
    if cur:
        q = ap(t, sc, cur[0], d)
        a, b = cur[1], cur[2]
        rgba(ctx, COL[cur[4]], q)
        ctx.rectangle(x0 + a * cw, y0 + 30, (b - a) * cw, 8)
        ctx.fill()
    # legend of what's been explained
    y = 700
    for k, (ph, a, b, lab, c) in enumerate(sc["parts"]):
        q = ap(t, sc, ph, d)
        if q <= 0:
            continue
        col = k % 2
        row = k // 2
        x = 120 + col * 860
        yy = y - 40 + row * 105
        on = cur and cur[0] == ph
        box(ctx, x, yy, 820, 90, PANEL, q, COL[c] if on else LINE)
        text(ctx, code[a:b], x + 30, yy + 58, 34, COL[c], q, bold=True, mono=True)
        text(ctx, lab, x + 60 + 22 * (b - a) + 30, yy + 57, 30, TEXT, q * (1 if on else 0.7))


STEPS = [("Registration", "ADT message", "HL7 v2", TEAL), ("Labs & EKG", "order + results", "HL7 v2", TEAL),
         ("Coding & claim", "codes on the claim", "ICD-10 + CPT", AMBER), ("Referral", "summary document", "C-CDA", VIOLET),
         ("Phone app", "Observations", "SMART on FHIR", CORAL)]


def t_journey(ctx, t, d, sc):
    k = sc["step"]
    header(ctx, t if k == 0 else 99, "Maria's afternoon", "PUTTING IT TOGETHER")
    n = len(STEPS)
    gap = 40
    nw = (1680 - gap * (n - 1)) / n
    y = 420
    rgba(ctx, LINE, 1)
    ctx.rectangle(120, y + 140, 1680, 4)
    ctx.fill()
    for i, (title, sub, std, c) in enumerate(STEPS):
        if i > k:
            continue
        x = 120 + i * (nw + gap)
        q = prog(t, 0.6) if i == k else 1.0
        on = i == k
        box(ctx, x, y + 20 * (1 - q), nw, 280, PANEL if on else (0.075, 0.095, 0.15), q, c if on else LINE, lw=3 if on else 2)
        text(ctx, f"{i + 1}", x + 30, y + 60 + 20 * (1 - q), 30, c, q, bold=True)
        text(ctx, title, x + 30, y + 120 + 20 * (1 - q), 36, TEXT if on else MUTED, q, bold=True)
        text(ctx, sub, x + 30, y + 175 + 20 * (1 - q), 28, MUTED, q)
        box(ctx, x + 30, y + 205 + 20 * (1 - q), nw - 60, 50, c, q * (0.9 if on else 0.35), r=25)
        text(ctx, std, x + nw / 2, y + 240 + 20 * (1 - q), 26 if len(std) < 16 else 22, BG, q, bold=True, align="center", mono=False)
    if k == 4:
        q = prog(t, d - 5.0)
        text(ctx, "One patient, one afternoon, all five standards.", W / 2, 900, 46, TEXT, q, bold=True, align="center")
    else:
        text(ctx, "Maria · urgent care · chest pain", W / 2, 900, 34, MUTED, prog(t, 0.3) if k == 0 else 1, align="center")


def t_title(ctx, t, d, sc):
    """Show title card: kicker first, then the title arrives in groups as it's spoken, then subtitle and chips.
    fields: kicker, groups[[phrase, text, line]] (line 0 or 1), subtitle (optional), chips[[phrase,label]]"""
    p = prog(t, 0.2, 0.9)
    text(ctx, sc["kicker"], W / 2, 300, 30, TEAL, p, bold=True, align="center")
    size = sc.get("size", 120)
    font(ctx, size, True)
    for line, y in ((0, 480), (1, 620)):
        gs = [g for g in sc["groups"] if g[2] == line]
        if not gs:
            continue
        ws = [ctx.text_extents(g[1])[4] for g in gs]
        sp = ctx.text_extents(" ")[4]
        x = W / 2 - (sum(ws) + sp * (len(gs) - 1)) / 2
        for (ph, s, _), w in zip(gs, ws):
            q = ap(t, sc, ph, d, 0.1)
            text(ctx, s, x, y + 24 * (1 - q), size, TEXT, q, bold=True)
            x += w + sp
    if sc.get("subtitle"):
        last = sc["groups"][-1][0]
        q = prog(t, at(sc, last, d) + 1.0, 0.8)
        text(ctx, sc["subtitle"], W / 2, 710, 40, MUTED, q, align="center")
    chips = sc.get("chips", [])
    font(ctx, 30, True)
    ws = [ctx.text_extents(c[1])[4] + 70 for c in chips]
    x = W / 2 - (sum(ws) + 30 * (len(ws) - 1)) / 2
    for (ph, lab), w in zip(chips, ws):
        r = ap(t, sc, ph, d, 0.15)
        box(ctx, x, 780, w, 70, PANEL, r, TEAL, r=35)
        text(ctx, lab, x + w / 2, 826, 30, TEXT, r, bold=True, align="center")
        x += w + 30


def t_term(ctx, t, d, sc):
    """Words to Know card: the term, then its definition (both from the scene's text unless given)."""
    p = prog(t, 0.15, 0.7)
    text(ctx, sc["kicker"], 160, 300, 28, TEAL, p, bold=True)
    size = fit(ctx, sc["term"], 96 if len(sc["term"]) < 22 else 72, 1640)
    text(ctx, sc["term"], 160, 440 + 20 * (1 - p), size, TEXT, p, bold=True)
    q = prog(t, 0.6, 0.8)
    y = 560
    for ln in wrap(ctx, sc["definition"], 44, 1600):
        text(ctx, ln, 160, y + 20 * (1 - q), 44, MUTED, q)
        y += 64


TEMPL = {"term": t_term, "title": t_title, "section": t_section, "compare": t_compare, "cards": t_cards, "code": t_code, "flow": t_flow,
         "bullets": t_bullets, "rows": t_rows, "takeaway": t_takeaway, "breakdown": t_breakdown, "journey": t_journey}


def draw(ctx, sc, t, d):
    if sc["type"] == "hl7":
        R.DRAW[sc["id"]](ctx, t, d, sc)
    else:
        TEMPL[sc["type"]](ctx, t, d, sc)


def frame(sc, t, d):
    surf = cairo.ImageSurface(cairo.FORMAT_ARGB32, W, H)
    ctx = cairo.Context(surf)
    rgba(ctx, BG)
    ctx.paint()
    rgba(ctx, (1, 1, 1), 0.025)
    for x in range(0, W, 80):
        ctx.rectangle(x, 0, 1, H)
    for y in range(0, H, 80):
        ctx.rectangle(0, y, W, 1)
    ctx.fill()
    draw(ctx, sc, t, d)
    fade = min(1.0, t / 0.35, (d - t) / 0.3)
    if fade < 1:
        rgba(ctx, BG, 1 - max(0, fade))
        ctx.paint()
    return surf


def dur(sc):
    p = os.path.join(AUD, sc["id"] + ".wav")
    if os.path.exists(p):
        with wave.open(p) as w:
            return w.getnframes() / w.getframerate() + R.PAD
    return len(sc["text"].split()) / 150 * 60 + R.PAD


def preview(ids):
    scs = [s for s in COURSE if not ids or s["id"] in ids]
    ims = []
    for sc in scs:
        d = dur(sc)
        path = os.path.join(OUT, f"prev_{sc['id']}.png")
        frame(sc, d - 0.5, d).write_to_png(path)
        ims.append(path)
    from PIL import Image
    for gi in range(0, len(ims), 9):
        g = Image.new("RGB", (1920, 1080), (0, 0, 0))
        for k, p in enumerate(ims[gi:gi + 9]):
            g.paste(Image.open(p).convert("RGB").resize((640, 360)), ((k % 3) * 640, (k // 3) * 360))
        g.save(os.path.join(OUT, f"grid{gi // 9}.png"))
    print("grids:", math.ceil(len(ims) / 9))


def render_scene(sc, d):
    final = os.path.join(OUT, sc["id"] + ".mp4")
    if os.path.exists(final) and os.path.getmtime(final) > os.path.getmtime(os.path.join(HERE, "course.json")) and "--force" not in sys.argv:
        return final
    tmp = os.path.join(OUT, sc["id"] + ".tmp.mp4")
    ff = subprocess.Popen(["ffmpeg", "-y", "-loglevel", "error", "-f", "rawvideo", "-pix_fmt", "bgra", "-s", f"{W}x{H}",
                           "-r", str(FPS), "-i", "-", "-c:v", "libx264", "-preset", "veryfast", "-crf", "18",
                           "-pix_fmt", "yuv420p", tmp], stdin=subprocess.PIPE)
    for i in range(int(round(d * FPS))):
        ff.stdin.write(bytes(frame(sc, i / FPS, d).get_data()))
    ff.stdin.close()
    if ff.wait() == 0:
        os.replace(tmp, final)
    return final


def video(name):
    files, auds = [], []
    for sc in COURSE:
        d = dur(sc)
        print("rendering", sc["id"], f"{d:.1f}s", flush=True)
        files.append(render_scene(sc, d))
        a = os.path.join(OUT, sc["id"] + "_a.wav")
        subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-i", os.path.join(AUD, sc["id"] + ".wav"),
                        "-af", f"apad=whole_dur={d:.4f}", "-ar", "24000", "-ac", "1", a], check=True)
        auds.append(a)
    open(os.path.join(OUT, "v.txt"), "w").writelines(f"file '{x}'\n" for x in files)
    open(os.path.join(OUT, "a.txt"), "w").writelines(f"file '{x}'\n" for x in auds)
    run = lambda *a: subprocess.run(["ffmpeg", "-y", "-loglevel", "error", *a], check=True)
    run("-f", "concat", "-safe", "0", "-i", os.path.join(OUT, "v.txt"), "-c", "copy", os.path.join(OUT, "video_only.mp4"))
    run("-f", "concat", "-safe", "0", "-i", os.path.join(OUT, "a.txt"), "-af", "loudnorm=I=-16:TP=-1.5:LRA=11",
        "-ar", "48000", os.path.join(OUT, "narration.wav"))
    run("-i", os.path.join(OUT, "video_only.mp4"), "-i", os.path.join(OUT, "narration.wav"), "-map", "0:v", "-map", "1:a",
        "-c:v", "copy", "-c:a", "aac", "-b:a", "160k", "-shortest", "-movflags", "+faststart", os.path.join(OUT, name))
    print("done")


if __name__ == "__main__":
    cmd = sys.argv[1]
    if cmd == "preview":
        preview([a for a in sys.argv[2:] if not a.startswith("--")])
    elif cmd == "video":
        names = [a for a in sys.argv[2:] if not a.startswith("--")]
        video(names[0] if names else "Healthcare Data Visualized.mp4")
