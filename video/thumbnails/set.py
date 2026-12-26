exec(open('/home/claude/thumbs/concepts.py').read().split('# A. Big hook')[0])
import sys
def hx(h): h = h.lstrip('#'); return tuple(int(h[i:i+2], 16) / 255 for i in (0, 2, 4))
NV = hx("#0e1320"); RED = hx("#ff2d3d")
TOPX, BOTX, L = 960, 860, 64
CY, S = 400, 200
BOTTOM = CY + S * 0.70          # icon bottom = baseline of hook line 2
TOP = CY - S * 0.95             # icon top
EDGE = TOPX - (TOPX - BOTX) * CY / H
CX = (EDGE + W) / 2
MAXW = BOTX - L - 50

# ---------- icons (navy on red, cut-outs in red); each fits x: CX±0.75S, y: TOP..BOTTOM ----------
def ink(c): c.set_source_rgb(*NV)
def cut(c): c.set_source_rgb(*RED)
MIDY = (TOP + BOTTOM) / 2; R = (BOTTOM - TOP) / 2          # icon half-height (~165)

def i_padlock(c): padlock(c, CX, CY, S, NV); cut(c); c.arc(CX, CY + S*.12, S*.12, 0, 2*math.pi); c.fill(); c.rectangle(CX - S*.05, CY + S*.12, S*.1, S*.3); c.fill()
def i_keyhole(c):
    ink(c); c.arc(CX, MIDY, R, 0, 2*math.pi); c.fill(); cut(c)
    r = R*.3; c.arc(CX, MIDY - R*.2, r, 0, 2*math.pi); c.fill()
    c.move_to(CX - r*.55, MIDY - R*.2); c.line_to(CX + r*.55, MIDY - R*.2); c.line_to(CX + r*.95, MIDY + R*.6); c.line_to(CX - r*.95, MIDY + R*.6); c.close_path(); c.fill()
def i_target(c):
    ink(c); c.set_line_width(R*.16)
    for k in (.88, .52): c.new_path(); c.arc(CX, MIDY, R*k, 0, 2*math.pi); c.stroke()
    c.new_path(); c.arc(CX, MIDY, R*.18, 0, 2*math.pi); c.fill()
    c.set_line_width(R*.1)
    for dx, dy in ((0, -1), (0, 1), (-1, 0), (1, 0)):
        c.move_to(CX + dx*R*.62, MIDY + dy*R*.62); c.line_to(CX + dx*R*1.08, MIDY + dy*R*1.08); c.stroke()
def i_globe(c):
    ink(c); c.set_line_width(R*.12)
    c.new_path(); c.arc(CX, MIDY, R*.95, 0, 2*math.pi); c.stroke()
    c.save(); c.translate(CX, MIDY); c.scale(.45, 1); c.new_path(); c.arc(0, 0, R*.95, 0, 2*math.pi); c.restore(); c.stroke()
    c.move_to(CX, MIDY - R*.95); c.line_to(CX, MIDY + R*.95); c.stroke()
    for k in (-.5, 0, .5):
        hw = R*.95*math.sqrt(1 - k*k); c.move_to(CX - hw, MIDY + k*R*.95); c.line_to(CX + hw, MIDY + k*R*.95); c.stroke()
def i_key(c):
    ink(c); c.save(); c.translate(CX, MIDY); c.rotate(-math.pi/4)
    c.new_path(); c.arc(-R*.55, 0, R*.45, 0, 2*math.pi); c.fill(); cut(c); c.new_path(); c.arc(-R*.62, 0, R*.17, 0, 2*math.pi); c.fill(); ink(c)
    c.rectangle(-R*.15, -R*.1, R*1.25, R*.2); c.fill()
    c.rectangle(R*.7, R*.08, R*.16, R*.3); c.fill(); c.rectangle(R*.95, R*.08, R*.16, R*.22); c.fill()
    c.restore()
def i_person(c):
    ink(c); c.new_path(); c.arc(CX, MIDY - R*.38, R*.4, 0, 2*math.pi); c.fill()
    c.new_path(); c.arc(CX, MIDY + R*1.0, R*.82, math.pi, 2*math.pi); c.close_path(); c.fill()
    cut(c); c.rectangle(CX - R, MIDY + R*1.0, 2*R, R); c.fill()
def i_bug(c):
    ink(c); c.save(); c.translate(CX, MIDY + R*.12); c.scale(.62, .82); c.new_path(); c.arc(0, 0, R*.8, 0, 2*math.pi); c.restore(); c.fill()
    c.new_path(); c.arc(CX, MIDY - R*.72, R*.3, 0, 2*math.pi); c.fill()
    c.set_line_width(R*.09)
    for sgn in (-1, 1):
        for dy, ddy in ((-.2, -.45), (.15, .15), (.5, .7)):
            c.move_to(CX + sgn*R*.4, MIDY + dy*R); c.line_to(CX + sgn*R*.9, MIDY + ddy*R); c.stroke()
        c.move_to(CX + sgn*R*.12, MIDY - R*.95); c.line_to(CX + sgn*R*.32, MIDY - R*1.12); c.stroke()
    cut(c); c.set_line_width(R*.07); c.move_to(CX, MIDY - R*.42); c.line_to(CX, MIDY + R*.75); c.stroke()
def i_hook(c):
    ink(c); c.set_line_width(R*.17); c.set_line_cap(cairo.LINE_CAP_ROUND)
    c.move_to(CX + R*.25, MIDY - R*1.0); c.line_to(CX + R*.25, MIDY + R*.35)
    c.arc_negative(CX - R*.15, MIDY + R*.35, R*.4, 0, math.pi); c.line_to(CX - R*.55, MIDY + R*.05); c.stroke()
    c.move_to(CX - R*.55, MIDY - R*.15); c.line_to(CX - R*.75, MIDY + R*.15); c.line_to(CX - R*.35, MIDY + R*.1); c.close_path(); c.fill()
    c.new_path(); c.arc(CX + R*.25, MIDY - R*1.0, R*.14, 0, 2*math.pi); c.fill(); c.set_line_cap(cairo.LINE_CAP_BUTT)
def i_chain(c):
    ink(c); c.set_line_width(R*.17)
    for ox, oy in ((-.33, -.33), (.33, .33)):
        c.save(); c.translate(CX + ox*R, MIDY + oy*R); c.rotate(-math.pi/4); rrect(c, -R*.62, -R*.28, R*1.24, R*.56, R*.28); c.restore(); c.stroke()
def i_clipboard(c):
    ink(c); rrect(c, CX - R*.7, MIDY - R*.85, R*1.4, R*1.85, R*.12); c.fill()
    cut(c); rrect(c, CX - R*.52, MIDY - R*.6, R*1.04, R*1.45, R*.06); c.fill(); ink(c)
    rrect(c, CX - R*.3, MIDY - R*1.0, R*.6, R*.3, R*.08); c.fill()
    c.set_line_width(R*.1); c.set_line_cap(cairo.LINE_CAP_ROUND)
    for k in range(3):
        y = MIDY - R*.3 + k*R*.42
        c.move_to(CX - R*.38, y); c.line_to(CX - R*.28, y + R*.1); c.line_to(CX - R*.1, y - R*.12); c.stroke()
        c.move_to(CX + R*.05, y); c.line_to(CX + R*.38, y); c.stroke()
    c.set_line_cap(cairo.LINE_CAP_BUTT)
def i_crowbar(c):
    ink(c); c.set_line_width(R*.2); c.set_line_cap(cairo.LINE_CAP_ROUND)
    c.move_to(CX - R*.55, MIDY + R*.95); c.line_to(CX + R*.25, MIDY - R*.65)
    c.curve_to(CX + R*.4, MIDY - R*.95, CX + R*.75, MIDY - R*.9, CX + R*.75, MIDY - R*.6); c.stroke()
    c.move_to(CX - R*.55, MIDY + R*.95); c.line_to(CX - R*.8, MIDY + R*.8); c.stroke(); c.set_line_cap(cairo.LINE_CAP_BUTT)
def i_robot(c):
    ink(c); c.set_line_width(R*.1); c.move_to(CX, MIDY - R*.55); c.line_to(CX, MIDY - R*.88); c.stroke()
    c.new_path(); c.arc(CX, MIDY - R*.92, R*.13, 0, 2*math.pi); c.fill()
    rrect(c, CX - R*.8, MIDY - R*.55, R*1.6, R*1.4, R*.25); c.fill()
    c.rectangle(CX - R*.95, MIDY - R*.1, R*.15, R*.5); c.fill(); c.rectangle(CX + R*.8, MIDY - R*.1, R*.15, R*.5); c.fill()
    cut(c); c.new_path(); c.arc(CX - R*.35, MIDY - R*.05, R*.17, 0, 2*math.pi); c.fill(); c.new_path(); c.arc(CX + R*.35, MIDY - R*.05, R*.17, 0, 2*math.pi); c.fill()
    rrect(c, CX - R*.4, MIDY + R*.4, R*.8, R*.15, R*.07); c.fill()
def i_shield(c):
    ink(c); c.new_path(); c.move_to(CX, MIDY - R)
    c.curve_to(CX + R*.45, MIDY - R*.8, CX + R*.8, MIDY - R*.8, CX + R*.8, MIDY - R*.8)
    c.curve_to(CX + R*.8, MIDY + R*.2, CX + R*.5, MIDY + R*.75, CX, MIDY + R)
    c.curve_to(CX - R*.5, MIDY + R*.75, CX - R*.8, MIDY + R*.2, CX - R*.8, MIDY - R*.8)
    c.curve_to(CX - R*.8, MIDY - R*.8, CX - R*.45, MIDY - R*.8, CX, MIDY - R); c.close_path(); c.fill()
    cut(c); c.set_line_width(R*.16); c.set_line_cap(cairo.LINE_CAP_ROUND); c.set_line_join(cairo.LINE_JOIN_ROUND)
    c.move_to(CX - R*.35, MIDY); c.line_to(CX - R*.08, MIDY + R*.28); c.line_to(CX + R*.4, MIDY - R*.25); c.stroke(); c.set_line_cap(cairo.LINE_CAP_BUTT)
def i_atom(c):
    ink(c); c.set_line_width(R*.09)
    for a in (0, math.pi/3, -math.pi/3):
        c.save(); c.translate(CX, MIDY); c.rotate(a); c.scale(1, .36); c.new_path(); c.arc(0, 0, R*.98, 0, 2*math.pi); c.restore(); c.stroke()
    c.new_path(); c.arc(CX, MIDY, R*.18, 0, 2*math.pi); c.fill()
def i_scales(c):
    ink(c); c.set_line_width(R*.1)
    c.move_to(CX, MIDY - R*.85); c.line_to(CX, MIDY + R*.8); c.stroke()
    c.rectangle(CX - R*.4, MIDY + R*.8, R*.8, R*.18); c.fill()
    c.move_to(CX - R*.85, MIDY - R*.6); c.line_to(CX + R*.85, MIDY - R*.6); c.stroke()
    c.new_path(); c.arc(CX, MIDY - R*.85, R*.12, 0, 2*math.pi); c.fill()
    c.set_line_width(R*.05)
    for sx in (-1, 1):
        px = CX + sx*R*.75
        c.move_to(px, MIDY - R*.6); c.line_to(px - R*.28, MIDY + R*.05); c.stroke()
        c.move_to(px, MIDY - R*.6); c.line_to(px + R*.28, MIDY + R*.05); c.stroke()
        c.new_path(); c.arc(px, MIDY + R*.05, R*.32, 0, math.pi); c.close_path(); c.fill()

def i_camera(c):
    ink(c); rrect(c, CX - R*.95, MIDY - R*.5, R*1.3, R*1.0, R*.18); c.fill()
    c.move_to(CX + R*.42, MIDY - R*.1); c.line_to(CX + R*.95, MIDY - R*.45); c.line_to(CX + R*.95, MIDY + R*.45); c.line_to(CX + R*.42, MIDY + R*.1); c.close_path(); c.fill()
    cut(c); c.new_path(); c.arc(CX - R*.3, MIDY - R*.08, R*.2, 0, 2*math.pi); c.fill()
    c.new_path(); c.arc(CX - R*.3, MIDY + R*.42, R*.33, math.pi, 2*math.pi); c.close_path(); c.fill()
def i_mask(c):
    ink(c); c.set_line_width(R*.12); c.new_path(); c.arc(CX, MIDY, R*.92, 0, 2*math.pi); c.stroke()
    c.new_path(); c.move_to(CX - R*.92, MIDY - R*.32)
    c.curve_to(CX - R*.5, MIDY - R*.42, CX + R*.5, MIDY - R*.42, CX + R*.92, MIDY - R*.32)
    c.line_to(CX + R*.9, MIDY + R*.12); c.curve_to(CX + R*.5, MIDY + R*.32, CX + R*.15, MIDY + R*.2, CX, MIDY + R*.05)
    c.curve_to(CX - R*.15, MIDY + R*.2, CX - R*.5, MIDY + R*.32, CX - R*.9, MIDY + R*.12); c.close_path(); c.fill()
    cut(c)
    for sx in (-1, 1):
        c.save(); c.translate(CX + sx*R*.4, MIDY - R*.08); c.scale(1, .62); c.new_path(); c.arc(0, 0, R*.2, 0, 2*math.pi); c.restore(); c.fill()

LECTURES = [
 (0,  "COURSE INTRO",           "START",  "",    "HERE",    i_keyhole),
 (1,  "ATTACKER MINDSET",       "WHY",    "",    "YOU?",    i_target),
 (2,  "NETWORK SECURITY",       "BUILT",  "ON",  "TRUST",   i_globe),
 (3,  "ENCRYPTION",             "MATH",   "",    "HOLDS",   i_key),
 (4,  "PASSWORDS & MFA",        "STOLEN", "",    "LOGIN",   i_person),
 (5,  "ZERO-DAYS & PATCHING",   "PATCH",  "",    "FASTER",  i_bug),
 (6,  "RANSOMWARE",             "PAY",    "OR",  "NOT?",    i_padlock),
 (7,  "SOCIAL ENGINEERING",     "VERIFY", "",    "FIRST", i_camera),
 (8,  "SUPPLY CHAIN ATTACKS",   "YOUR",   "",    "VENDOR?", i_chain),
 (9,  "SECURITY PROGRAM",       "90-DAY", "",    "PLAN",    i_clipboard),
 (10, "PENETRATION TESTING",    "HIRE",   "",    "HACKERS", i_mask),
 (11, "AI-POWERED ATTACKS",     "HACKED", "BY",  "AI",   i_robot),
 (12, "AI COUNTERMEASURES",     "AI",     "",    "VS. AI",  i_shield),
 (13, "POST-QUANTUM CRYPTO",    "HARVEST","",    "NOW",     i_atom),
 (14, "THE FUTURE OF SECURITY", "WHO",    "",    "WINS?",   i_scales),
]

def hook_size(c, l1, l2a, l2b):
    font(c, 235, "Black")
    w1 = c.text_extents(l1)[4]; w2 = c.text_extents((l2a + " " if l2a else "") + l2b)[4]
    return min(235, 235 * MAXW / w1, 235 * MAXW / w2)

def render(n, topic, l1, l2a, l2b, icon, fs, out):
    s = cairo.ImageSurface(cairo.FORMAT_RGB24, W, H); c = cairo.Context(s)
    c.set_source_rgb(*NV); c.paint()
    c.set_source_rgba(1, 1, 1, .035); c.set_line_width(1)
    for x in range(0, W, 48): c.move_to(x + .5, 0); c.line_to(x + .5, H)
    for y in range(0, H, 48): c.move_to(0, y + .5); c.line_to(W, y + .5)
    c.stroke()
    c.set_source_rgb(*RED); c.move_to(TOPX, 0); c.line_to(W, 0); c.line_to(W, H); c.line_to(BOTX, H); c.close_path(); c.fill()
    txt(c, topic, L, 140, fit(c, topic, 120, MAXW), TEAL)
    txt(c, l1, L - 6, BOTTOM - fs * .86, fs, TEXT)
    x = L
    if l2a: x += txt(c, l2a + " ", L, BOTTOM, fs, MUTED)
    txt(c, l2b, x, BOTTOM, fs, AMBER)
    icon(c)
    label = f"CYBERSECURITY COURSE · {n:02d}"; kx = L + 22; avail = BOTX - 30 - (kx + 40)
    font(c, 40, "SemiBold", "Inter"); base = c.text_extents("CYBERSECURITY COURSE · 06")[4] + 2 * 24; fsz = 40 * avail / base
    keyhole(c, kx, H - 50 - fsz * .36, fsz * .62, lw=fsz * .1)
    txt(c, label, kx + fsz * .62 + 18, H - 50, fsz, MUTED, "SemiBold", "Inter", track=2 * fsz / 40)
    s.write_to_png(out)

if __name__ == "__main__":
    import os; os.makedirs("set", exist_ok=True)
    s0 = cairo.ImageSurface(cairo.FORMAT_RGB24, 10, 10); c0 = cairo.Context(s0)
    sizes = {n: hook_size(c0, a, b, d) for n, _, a, b, d, _ in LECTURES}
    CAP = 185                         # hooks share one size unless a long one needs to be smaller
    print({k: round(v) for k, v in sizes.items()}, "-> cap", CAP)
    for n, topic, a, b, d, icon in LECTURES:
        render(n, topic, a, b, d, icon, min(CAP, sizes[n]), f"set/Lecture {n:02d} thumbnail.png")
