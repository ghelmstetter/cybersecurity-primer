import cairocffi as cairo, math, random
W, H = 1280, 720
NAVY = (0.055, 0.075, 0.125); PANEL = (0.095, 0.12, 0.185)
TEAL = (0.18, 0.78, 0.70); AMBER = (0.96, 0.70, 0.25); CORAL = (0.95, 0.42, 0.38)
TEXT = (0.95, 0.96, 0.98); MUTED = (0.60, 0.67, 0.78)
GOLD = (232/255, 182/255, 74/255)

def new():
    s = cairo.ImageSurface(cairo.FORMAT_RGB24, W, H); c = cairo.Context(s)
    c.set_source_rgb(*NAVY); c.paint()
    c.set_source_rgba(1, 1, 1, 0.035); c.set_line_width(1)
    for x in range(0, W, 48): c.move_to(x + .5, 0); c.line_to(x + .5, H)
    for y in range(0, H, 48): c.move_to(0, y + .5); c.line_to(W, y + .5)
    c.stroke(); return s, c

def font(c, size, weight="Black", fam="Inter Display"):
    c.select_font_face(f"{fam} {weight}" if weight not in ("Regular",) else fam, 0, 0); c.set_font_size(size)

def txt(c, s, x, y, size, col, weight="Black", fam="Inter Display", align="l", track=0):
    font(c, size, weight, fam); c.set_source_rgb(*col)
    w = c.text_extents(s)[4] + track * (len(s) - 1)
    x0 = x - w / 2 if align == "c" else (x - w if align == "r" else x)
    if track:
        for ch in s:
            c.move_to(x0, y); c.show_text(ch); x0 += c.text_extents(ch)[4] + track
    else:
        c.move_to(x0, y); c.show_text(s)
    return w

def fit(c, s, size, maxw, weight="Black", fam="Inter Display"):
    font(c, size, weight, fam); w = c.text_extents(s)[4]
    return size if w <= maxw else size * maxw / w

def rrect(c, x, y, w, h, r):
    c.new_sub_path(); c.arc(x + w - r, y + r, r, -math.pi / 2, 0); c.arc(x + w - r, y + h - r, r, 0, math.pi / 2)
    c.arc(x + r, y + h - r, r, math.pi / 2, math.pi); c.arc(x + r, y + r, r, math.pi, 3 * math.pi / 2); c.close_path()

def keyhole(c, cx, cy, R, col=GOLD, lw=None):
    c.new_path()
    c.set_source_rgb(*col); c.set_line_width(lw or R * 0.09); c.arc(cx, cy, R, 0, 2 * math.pi); c.stroke()
    r = R * 0.28; c.arc(cx, cy - R * 0.2, r, 0, 2 * math.pi); c.fill()
    c.move_to(cx - r * .55, cy - R * .2); c.line_to(cx + r * .55, cy - R * .2); c.line_to(cx + r * .95, cy + R * .58); c.line_to(cx - r * .95, cy + R * .58); c.close_path(); c.fill()

def brand(c, num):
    # small consistent series mark, bottom-left (bottom-right is covered by YouTube's duration stamp)
    keyhole(c, 62, H - 58, 20, lw=3.5)
    txt(c, f"THE PRIMER · {num:02d}", 96, H - 48, 26, MUTED, "SemiBold", "Inter", track=2)

def padlock(c, cx, cy, s, body=CORAL, open_=False):
    c.new_path()
    c.set_line_width(s * 0.13); c.set_source_rgb(*body)
    sh = -s * 0.25 if open_ else 0
    c.arc(cx + sh * 0, cy - s * 0.55 + sh, s * 0.38, math.pi, 0); c.stroke()
    c.move_to(cx - s * .38, cy - s * .55 + sh); c.line_to(cx - s * .38, cy - s * .2); c.stroke()
    c.move_to(cx + s * .38, cy - s * .55 + sh); c.line_to(cx + s * .38, cy - s * .35); c.stroke()
    rrect(c, cx - s * .62, cy - s * .25, s * 1.24, s * .95, s * .12); c.fill()
    c.set_source_rgb(*NAVY); c.arc(cx, cy + s * .12, s * .12, 0, 2 * math.pi); c.fill()
    c.rectangle(cx - s * .05, cy + s * .12, s * .1, s * .3); c.fill()

# A. Big hook: one question, one icon
s, c = new()
padlock(c, 1010, 400, 250)
txt(c, "PAY", 90, 300, 210, TEXT)
w = txt(c, "OR ", 90, 490, 150, MUTED); txt(c, "NOT?", 90 + w, 490, fit(c, "NOT?", 210, 700 - w), AMBER)
brand(c, 6); s.write_to_png("A big hook.png")

# B. Series card: consistent course template, topic word + promise
s, c = new()
c.set_source_rgb(*TEAL); c.rectangle(0, 0, 22, H); c.fill()
txt(c, "THE PRIMER · LECTURE 6", 90, 150, 34, TEAL, "Bold", "Inter", track=3)
txt(c, "RANSOMWARE", 84, 330, fit(c, "RANSOMWARE", 168, 1100), TEXT)
txt(c, "How the attack works,", 90, 440, 64, MUTED, "Bold")
txt(c, "and the first 6 hours", 90, 520, 64, AMBER, "Bold")
keyhole(c, 1150, 610, 52, lw=7)
s.write_to_png("B series card.png")

# C. Diagram: the attack chain, in the videos' own visual language
s, c = new()
txt(c, "HOW RANSOMWARE", 640, 150, 92, TEXT, align="c")
txt(c, "REALLY GETS IN", 640, 250, 92, AMBER, align="c")
nodes = [("PHISH", TEAL), ("SPREAD", TEAL), ("STEAL", AMBER), ("LOCK", CORAL)]
bw, gap = 240, 56; x0 = (W - (4 * bw + 3 * gap)) / 2
for i, (lab, col) in enumerate(nodes):
    x = x0 + i * (bw + gap); y = 360
    rrect(c, x, y, bw, 150, 16); c.set_source_rgb(*PANEL); c.fill_preserve(); c.set_source_rgb(*col); c.set_line_width(5); c.stroke()
    txt(c, lab, x + bw / 2, y + 98, 52, col, align="c")
    if i < 3:
        ax = x + bw + 8; c.set_source_rgb(*MUTED); c.set_line_width(5)
        c.move_to(ax, y + 75); c.line_to(ax + gap - 20, y + 75); c.stroke()
        c.move_to(ax + gap - 16, y + 75); c.line_to(ax + gap - 32, y + 63); c.line_to(ax + gap - 32, y + 87); c.close_path(); c.fill()
brand(c, 6); s.write_to_png("C diagram.png")

# D. The ransom screen: show the moment itself
s, c = new()
c.set_source_rgba(*CORAL, 0.10); c.rectangle(0, 0, W, H); c.fill()
rrect(c, 660, 110, 540, 440, 18); c.set_source_rgb(0.12, 0.04, 0.05); c.fill_preserve(); c.set_source_rgb(*CORAL); c.set_line_width(6); c.stroke()
padlock(c, 930, 250, 110, CORAL)
txt(c, "YOUR FILES ARE", 930, 395, 46, TEXT, align="c")
txt(c, "ENCRYPTED", 930, 450, 46, TEXT, align="c")
txt(c, "71:59:58", 930, 525, 58, CORAL, "Bold", "Inter Display", align="c")
fs = fit(c, "WHAT?", 170, 520)
txt(c, "NOW", 80, 330, fs, TEXT); txt(c, "WHAT?", 80, 330 + fs * 0.95, fs, AMBER)
brand(c, 6); s.write_to_png("D ransom screen.png")
