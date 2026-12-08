"""Original teaching figures for Lecture 16 (from group theory to quarks and hadrons), plain SVG.

Run from the repository root:
    python3 slides/lectures/Lecture_16/scripts/make_figures.py
No dependencies. Drawing helpers come from Lecture 11.

Hadrons are drawn as soft bags with coloured quarks inside: red, green, blue for quarks,
the anticolours cyan, magenta, yellow for antiquarks (a bar over the letter), and curly
gluon lines between them. Every hadron drawn is a colour singlet.
"""
import sys
from math import atan2, cos, hypot, pi, radians, sin, sqrt
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "Lecture_11" / "scripts"))
from make_figures import BLUE, FONT, GREEN, INK, MUTED, ORANGE, RED, arrow, arrowhead, line, svg, text  # noqa: E402

OUT = Path(__file__).resolve().parent.parent / "figures"
HALO = 'style="paint-order:stroke;stroke:#fff;stroke-width:9px;stroke-linejoin:round"'
GLUON = "#c4ab7c"

# light, dark shade of each colour charge; anticolours for antiquarks
QCOL = {"r": ("#ff8f87", "#b8281f"), "g": ("#7fd6a0", "#1d7a44"), "b": ("#86bdf3", "#1f5aa3"),
        "c": ("#8fe3e8", "#168790"), "m": ("#eaa0e3", "#93308a"), "y": ("#ffe38a", "#b88600")}
ANTI = {"r": "c", "g": "m", "b": "y"}
GREY = ("#d5dde4", "#6d7d8b")


def defs():
    g = []
    for k, (lt, dk) in list(QCOL.items()) + [("k", GREY)]:
        g.append(f'<radialGradient id="q{k}" cx="36%" cy="30%" r="78%"><stop offset="0" stop-color="#fff" stop-opacity=".95"/>'
                 f'<stop offset=".28" stop-color="{lt}"/><stop offset="1" stop-color="{dk}"/></radialGradient>')
    g.append('<radialGradient id="bag" cx="40%" cy="34%" r="70%"><stop offset="0" stop-color="#ffffff"/>'
             '<stop offset=".62" stop-color="#edf2f7"/><stop offset="1" stop-color="#c9d6e2"/></radialGradient>')
    g.append('<radialGradient id="glow" cx="50%" cy="50%" r="50%"><stop offset=".72" stop-color="#e9b45a" stop-opacity=".55"/>'
             '<stop offset="1" stop-color="#e9b45a" stop-opacity="0"/></radialGradient>')
    return "<defs>" + "".join(g) + "</defs>"


def page(w, h, body):
    return svg(w, h, defs() + body)


def coil(x1, y1, x2, y2, amp=6.0, loops=None, color=GLUON, w=2.6):
    """Gluon: a curly line (prolate cycloid) from (x1, y1) to (x2, y2)."""
    L = hypot(x2 - x1, y2 - y1)
    n = loops or max(3, round(L / 13))
    ux, uy = (x2 - x1) / L, (y2 - y1) / L
    pts = []
    for i in range(n * 24 + 1):
        t = i / (n * 24)
        a = L * t - amp * 1.2 * sin(2 * pi * n * t)
        p = amp * (1 - cos(2 * pi * n * t))
        pts.append((x1 + ux * a - uy * p, y1 + uy * a + ux * p))
    d = "M" + " L".join(f"{x:.1f},{y:.1f}" for x, y in pts)
    return f'<path d="{d}" fill="none" stroke="{color}" stroke-width="{w}" stroke-linecap="round"/>'


def quark(x, y, r, flav, col, anti=False, spin=None):
    """A quark ball: flavour letter inside, a bar on top for an antiquark, an optional spin arrow (+1 up, -1 down)."""
    _, dark = GREY if col == "k" else QCOL[col]
    b = [f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{r:.1f}" fill="url(#q{col})" stroke="{dark}" stroke-width="{max(1.5, r / 14):.1f}"/>']
    fs = 1.15 * r
    b.append(f'<text x="{x:.1f}" y="{y + 0.38 * r:.1f}" {FONT} font-size="{fs:.1f}" font-weight="700" fill="#fff" text-anchor="middle" '
             f'style="paint-order:stroke;stroke:{dark};stroke-width:{r / 7:.1f}px;stroke-linejoin:round">{flav}</text>')
    if anti:
        b.append(f'<line x1="{x - 0.32 * r:.1f}" y1="{y - 0.58 * r:.1f}" x2="{x + 0.32 * r:.1f}" y2="{y - 0.58 * r:.1f}" '
                 f'stroke="#fff" stroke-width="{r / 7:.1f}" stroke-linecap="round" style="paint-order:stroke"/>')
        b.append(f'<line x1="{x - 0.32 * r:.1f}" y1="{y - 0.58 * r:.1f}" x2="{x + 0.32 * r:.1f}" y2="{y - 0.58 * r:.1f}" '
                 f'stroke="{dark}" stroke-width="{r / 16:.1f}" stroke-linecap="round"/>')
    if spin:
        sx, L = x + 1.28 * r, 1.5 * r
        y0, y1 = (y + L / 2, y - L / 2) if spin > 0 else (y - L / 2, y + L / 2)
        b.append(arrow(sx, y0, sx, y1, INK, max(3, r / 8), max(12, r / 2.6)))
    return "".join(b)


def layout(n, R):
    if n == 3:
        return [(0.46 * R * cos(radians(-90 + 120 * k)), 0.46 * R * sin(radians(-90 + 120 * k)) + 0.04 * R) for k in range(3)]
    if n == 2:
        return [(-0.40 * R, 0.0), (0.40 * R, 0.0)]
    return [(0.0, 0.0)]


def hadron(cx, cy, R, quarks, glow=False, dashed=False, spins=None):
    """quarks: list of (flavour, colour, anti). Drawn as a bag of radius R; gluons join every pair."""
    pos = layout(len(quarks), R)
    rq = 0.27 * R if len(quarks) == 3 else 0.29 * R
    b = []
    if glow:
        b.append(f'<circle cx="{cx:.1f}" cy="{cy:.1f}" r="{1.32 * R:.1f}" fill="url(#glow)"/>')
    stroke = 'stroke="#9fb1c1" stroke-width="3"' + (' stroke-dasharray="10 8"' if dashed else "")
    b.append(f'<circle cx="{cx:.1f}" cy="{cy:.1f}" r="{R:.1f}" fill="url(#bag)" {stroke}/>')
    b.append(f'<ellipse cx="{cx - 0.34 * R:.1f}" cy="{cy - 0.52 * R:.1f}" rx="{0.30 * R:.1f}" ry="{0.13 * R:.1f}" '
             f'fill="#fff" opacity=".8" transform="rotate(-28 {cx - 0.34 * R:.1f} {cy - 0.52 * R:.1f})"/>')
    pts = [(cx + dx, cy + dy) for dx, dy in pos]
    for i in range(len(pts)):
        for j in range(i + 1, len(pts)):
            (x1, y1), (x2, y2) = pts[i], pts[j]
            L = hypot(x2 - x1, y2 - y1)
            ux, uy = (x2 - x1) / L, (y2 - y1) / L
            b.append(coil(x1 + ux * rq * 0.9, y1 + uy * rq * 0.9, x2 - ux * rq * 0.9, y2 - uy * rq * 0.9,
                          amp=max(3.0, R / 22), w=max(1.8, R / 40)))
    for k, ((x, y), q) in enumerate(zip(pts, quarks)):
        flav, col, anti = (q + (False,))[:3]
        b.append(quark(x, y, rq, flav, col, anti, spins[k] if spins else None))
    return "".join(b)


def hname(x, y, base, sub="", sup="", size=34, fill=INK, anchor="middle", weight=700):
    s = base
    if sub:
        s += f'<tspan dy="{0.26 * size:.1f}" font-size="{0.64 * size:.1f}">{sub}</tspan>'
    if sup:
        s += f'<tspan dy="{-(0.72 if sub else 0.42) * size:.1f}" font-size="{0.64 * size:.1f}">{sup}</tspan>'
    return text(x, y, s, size, fill, anchor, weight, HALO)


def B(flavs, cols="rgb"):
    return [(f, c) for f, c in zip(flavs, cols)]


def M(q, qbar, col="r"):
    return [(q, col), (qbar, ANTI[col], True)]


# ---------------------------------------------------------------- 1 · groups

def triangle_hexagon():
    """S3 (symmetries of a triangle: rotations and flips) next to Z6 (rotations of a pinwheel)."""
    W, H = 1500, 720
    b = []
    # triangle
    cx, cy, r = 370, 330, 190
    P = [(cx + r * cos(radians(-90 + 120 * k)), cy + r * sin(radians(-90 + 120 * k))) for k in range(3)]
    for k in range(3):                                    # mirror axes: corner to midpoint of the opposite side
        x, y = P[k]
        mx, my = (P[(k + 1) % 3][0] + P[(k + 2) % 3][0]) / 2, (P[(k + 1) % 3][1] + P[(k + 2) % 3][1]) / 2
        b.append(line(x + (x - mx) * 0.18, y + (y - my) * 0.18, mx - (x - mx) * 0.25, my - (y - my) * 0.25, MUTED, 3, "10 9"))
    b.append(f'<polygon points="{" ".join(f"{x:.1f},{y:.1f}" for x, y in P)}" fill="#eef4fa" stroke="{BLUE}" stroke-width="6" stroke-linejoin="round"/>')
    for k, (x, y) in enumerate(P):
        b.append(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="24" fill="#fff" stroke="{INK}" stroke-width="3"/>')
        b.append(text(x, y + 10, str(k + 1), 28, INK, "middle", 700))
    # rotation arrow (arc) inside
    b.append(arc_arrow(cx, cy + 15, 70, -150, 30, ORANGE))
    b.append(text(cx, cy + 32, "120°", 26, ORANGE, "middle", 700))
    b.append(text(cx, 600, "S₃: rotate by 120°, or flip", 34, INK, "middle", 700))
    b.append(text(cx, 645, "orders of the elements: 1, 2, 2, 2, 3, 3", 28, MUTED, "middle"))
    # pinwheel: a hexagon with flags, chiral, so only rotations are symmetries
    cx, cy, r = 1110, 330, 160
    Hx = [(cx + r * cos(radians(-90 + 60 * k)), cy + r * sin(radians(-90 + 60 * k))) for k in range(6)]
    for k in range(6):
        x, y = Hx[k]
        a = radians(-90 + 60 * k)
        tx, ty = -sin(a), cos(a)                          # tangent, clockwise on screen
        f1 = (x + 70 * tx, y + 70 * ty)
        f2 = (x + 0.45 * 70 * tx + 60 * cos(a), y + 0.45 * 70 * ty + 60 * sin(a))
        b.append(f'<polygon points="{x:.1f},{y:.1f} {f1[0]:.1f},{f1[1]:.1f} {f2[0]:.1f},{f2[1]:.1f}" fill="#f3c76b" stroke="#b88600" stroke-width="3" stroke-linejoin="round"/>')
    b.append(f'<polygon points="{" ".join(f"{x:.1f},{y:.1f}" for x, y in Hx)}" fill="#eef4fa" stroke="{BLUE}" stroke-width="6" stroke-linejoin="round"/>')
    b.append(f'<circle cx="{Hx[0][0]:.1f}" cy="{Hx[0][1]:.1f}" r="13" fill="{INK}"/>')
    b.append(arc_arrow(cx, cy, 70, -150, -90, ORANGE))
    b.append(text(cx + 6, cy + 32, "60°", 26, ORANGE, "middle", 700))
    b.append(text(cx, 600, "Z₆: rotate by 60°, no flips", 34, INK, "middle", 700))
    b.append(text(cx, 645, "orders of the elements: 1, 6, 3, 2, 3, 6", 28, MUTED, "middle"))
    b.append(text(W / 2, 700, "six elements each", 28, MUTED, "middle"))
    return page(W, H, "".join(b))


def arc_arrow(cx, cy, r, a0, a1, color, w=5):
    """Circular arc from angle a0 to a1 (degrees, screen orientation) with a head at a1."""
    n = 40
    pts = [(cx + r * cos(radians(a0 + (a1 - a0) * i / n)), cy + r * sin(radians(a0 + (a1 - a0) * i / n))) for i in range(n + 1)]
    d = "M" + " L".join(f"{x:.1f},{y:.1f}" for x, y in pts[:-3])
    x2, y2 = pts[-1]
    x1, y1 = pts[-4]
    return (f'<path d="{d}" fill="none" stroke="{color}" stroke-width="{w}" stroke-linecap="round"/>'
            + arrowhead(x2, y2, atan2(y2 - y1, x2 - x1), color, 22))


# ---------------------------------------------------------------- 2 · rotations

def triad(cx, cy, s, flip=False, color=INK):
    """x, y, z axes in a simple oblique projection; flip=True mirrors z (a left-handed triad)."""
    ex, ey, ez = (s, 0.0), (-0.5 * s, 0.42 * s), (0.0, -s)
    if flip:
        ez = (0.0, s)
    b = []
    for (dx, dy), lab in ((ex, "x"), (ey, "y"), (ez, "z")):
        b.append(arrow(cx, cy, cx + dx, cy + dy, color, 4, 18))
        b.append(text(cx + 1.22 * dx + (8 if lab == "x" else 0), cy + 1.22 * dy + 10, lab, 28, color, "middle", 700))
    return "".join(b)


def blob(cx, cy, rx, ry, fill, stroke):
    k = 0.10
    pts = []
    for i in range(73):
        a = 2 * pi * i / 72
        f = 1 + k * sin(3 * a + 0.6) + 0.5 * k * cos(5 * a)
        pts.append((cx + rx * f * cos(a), cy + ry * f * sin(a)))
    d = "M" + " L".join(f"{x:.1f},{y:.1f}" for x, y in pts) + "Z"
    return f'<path d="{d}" fill="{fill}" stroke="{stroke}" stroke-width="4"/>'


def o3_islands():
    W, H = 1500, 700
    b = [blob(390, 360, 290, 250, "#eaf3fb", BLUE), blob(1110, 360, 290, 250, "#fbf0e6", ORANGE)]
    b.append(text(400, 70, "det R = +1: rotations", 34, BLUE, "middle", 700))
    b.append(text(1100, 70, "det R = −1", 34, ORANGE, "middle", 700))
    # a continuous path from 1 to a rotation
    b.append(f'<path d="M230,470 C300,380 380,520 470,420 S560,300 590,330" fill="none" stroke="{BLUE}" stroke-width="5" stroke-dasharray="2 12" stroke-linecap="round"/>')
    b.append(f'<circle cx="230" cy="470" r="12" fill="{BLUE}"/>')
    b.append(text(230, 520, "1", 34, BLUE, "middle", 700))
    b.append(f'<circle cx="590" cy="330" r="12" fill="{BLUE}"/>')
    b.append(text(600, 300, "R(θ)", 32, BLUE, "middle", 700))
    b.append(triad(330, 300, 85))
    b.append(text(400, 570, "right-handed stays right-handed", 26, MUTED, "middle", 400, HALO))
    # reflections
    b.append(f'<circle cx="960" cy="470" r="12" fill="{ORANGE}"/>')
    b.append(text(960, 520, "diag(1, 1, −1)", 30, ORANGE, "middle", 700))
    b.append(text(960, 555, "mirror", 26, MUTED, "middle"))
    b.append(f'<circle cx="1250" cy="470" r="12" fill="{ORANGE}"/>')
    b.append(text(1250, 520, "−1", 34, ORANGE, "middle", 700))
    b.append(text(1250, 555, "parity", 26, MUTED, "middle"))
    b.append(triad(1110, 250, 85, flip=True, color=ORANGE))
    # no path between
    b.append(arrow(690, 360, 810, 360, MUTED, 4, 20))
    b.append(line(728, 330, 772, 390, RED, 6))
    b.append(line(728, 390, 772, 330, RED, 6))
    b.append(text(750, 440, "no path", 28, RED, "middle", 700, HALO))
    b.append(text(W / 2, 680, "O(3): all R with RᵀR = 1, two disconnected pieces", 30, INK, "middle"))
    return page(W, H, "".join(b))


def grid(x0, y0, n, cell, filled, colors, labels=None):
    b = []
    for i in range(n):
        for j in range(n):
            f = filled(i, j)
            fill = colors.get(f, "#fff")
            b.append(f'<rect x="{x0 + j * cell:.1f}" y="{y0 + i * cell:.1f}" width="{cell}" height="{cell}" fill="{fill}" stroke="#b8c5d1" stroke-width="2"/>')
            if f is None:
                b.append(text(x0 + j * cell + cell / 2, y0 + i * cell + cell / 2 + 10, "0", 28, "#a9b6c2", "middle"))
    b.append(f'<rect x="{x0}" y="{y0}" width="{n * cell}" height="{n * cell}" fill="none" stroke="{INK}" stroke-width="3"/>')
    if labels:
        for i, lab in enumerate(labels):
            b.append(text(x0 - 16, y0 + i * cell + cell / 2 + 10, lab, 28, INK, "end", 600))
    return "".join(b)


def tensor_blocks():
    W, H = 1600, 640
    cell = 100
    b = [text(390, 60, "basis |m₁⟩|m₂⟩", 32, INK, "middle", 700)]
    b.append(grid(190, 110, 4, cell, lambda i, j: "a", {"a": "#dbe4ec"}, ["↑↑", "↑↓", "↓↑", "↓↓"]))
    b.append(text(390, 580, "D^½ ⊗ D^½: every entry mixes", 28, MUTED, "middle"))
    b.append(arrow(660, 310, 880, 310, ORANGE, 6, 26))
    b.append(text(770, 270, "change of basis", 28, ORANGE, "middle", 700))
    b.append(text(770, 370, "Clebsch–Gordan", 28, ORANGE, "middle", 700))
    blk = {"t": "#cfe3f5", "s": "#f9dcc0"}
    b.append(text(1200, 60, "basis |J, M⟩", 32, INK, "middle", 700))
    b.append(grid(1000, 110, 4, cell, lambda i, j: "t" if i < 3 and j < 3 else ("s" if i == j == 3 else None), blk,
                  ["|1, 1⟩", "|1, 0⟩", "|1, −1⟩", "|0, 0⟩"]))
    b.append(text(1150, 275, "D¹", 52, BLUE, "middle", 700))
    b.append(text(1350, 478, "D⁰", 40, ORANGE, "middle", 700))
    b.append(text(1200, 580, "two blocks: 2 ⊗ 2 = 3 ⊕ 1", 30, INK, "middle", 700))
    return page(W, H, "".join(b))


# ---------------------------------------------------------------- 3 · isospin

def i3_axis(b, x0, x1, y, ticks, unit_px, xc, label="I₃"):
    b.append(arrow(x0, y, x1, y, MUTED, 3, 18))
    b.append(text(x1 + 10, y + 10, label, 30, MUTED, "start", 700))
    for v, lab in ticks:
        x = xc + v * unit_px
        b.append(line(x, y - 10, x, y + 10, MUTED, 3))
        b.append(text(x, y + 44, lab, 26, MUTED, "middle"))


def ud_doublet():
    W, H = 1100, 440
    b = []
    xc, u = 550, 520
    i3_axis(b, 140, 960, 360, [(-0.5, "−½"), (0.5, "+½")], u, xc)
    b.append(quark(xc - 0.5 * u, 200, 70, "d", "r"))
    b.append(quark(xc + 0.5 * u, 200, 70, "u", "r"))
    b.append(f'<path d="M{xc - 150},150 Q{xc},80 {xc + 150},150" fill="none" stroke="{BLUE}" stroke-width="5"/>')
    b.append(arrowhead(xc + 156, 154, radians(32), BLUE, 24))
    b.append(text(xc, 92, "I₊", 34, BLUE, "middle", 700))
    b.append(f'<path d="M{xc + 150},250 Q{xc},320 {xc - 150},250" fill="none" stroke="{ORANGE}" stroke-width="5"/>')
    b.append(arrowhead(xc - 156, 246, radians(212), ORANGE, 24))
    b.append(text(xc, 322, "I₋", 34, ORANGE, "middle", 700))
    b.append(text(xc - 0.5 * u, 70, "|½, −½⟩", 30, INK, "middle", 700))
    b.append(text(xc + 0.5 * u, 70, "|½, +½⟩", 30, INK, "middle", 700))
    return page(W, H, "".join(b))


def xicc():
    W, H = 1400, 660
    b = []
    xc, u = 700, 760
    i3_axis(b, 160, 1230, 560, [(-0.5, "−½"), (0.5, "+½")], u, xc)
    R = 130
    b.append(hadron(xc + 0.5 * u, 300, R, [("c", "r"), ("c", "g"), ("u", "b")], glow=True))
    b.append(hadron(xc - 0.5 * u, 300, R, [("c", "r"), ("c", "g"), ("d", "b")], dashed=True))
    b.append(hname(xc + 0.5 * u, 120, "Ξ", "cc", "++", 44))
    b.append(hname(xc - 0.5 * u, 120, "Ξ", "cc", "+", 44))
    b.append(text(xc + 0.5 * u, 480, "3621.6 MeV · LHCb 2017", 26, INK, "middle"))
    b.append(text(xc - 0.5 * u, 480, "same mass expected · not yet seen", 26, MUTED, "middle"))
    b.append(f'<path d="M{xc - 170},250 Q{xc},180 {xc + 170},250" fill="none" stroke="{BLUE}" stroke-width="5"/>')
    b.append(arrowhead(xc + 176, 254, radians(32), BLUE, 24))
    b.append(f'<path d="M{xc + 170},350 Q{xc},420 {xc - 170},350" fill="none" stroke="{ORANGE}" stroke-width="5"/>')
    b.append(arrowhead(xc - 176, 346, radians(212), ORANGE, 24))
    b.append(text(xc, 205, "I₊: d → u", 30, BLUE, "middle", 700))
    b.append(text(xc, 420, "I₋: u → d", 30, ORANGE, "middle", 700))
    b.append(text(xc, 310, "rotate the light quark", 26, MUTED, "middle"))
    return page(W, H, "".join(b))


def sigmac():
    """qqc: the isospin triplet Σc and the singlet Λc, placed at their masses."""
    W, H = 1500, 820
    b = []
    xc, u = 640, 330
    m0, m1, y0, y1 = 2250.0, 2500.0, 720.0, 90.0
    Y = lambda m: y0 + (m - m0) / (m1 - m0) * (y1 - y0)
    b.append(line(120, y1 - 20, 120, y0, MUTED, 3))
    for m in (2300, 2350, 2400, 2450, 2500):
        b.append(line(110, Y(m), 130, Y(m), MUTED, 3))
        b.append(text(100, Y(m) + 9, str(m), 24, MUTED, "end"))
    b.append(text(60, y1 - 40, "mass (MeV)", 26, MUTED, "start", 700))
    for v, lab in ((-1, "−1"), (0, "0"), (1, "+1")):
        b.append(text(xc + v * u, y0 + 70, f"I₃ = {lab}", 28, MUTED, "middle", 700))
    R = 92
    mS = 2453.9
    b.append(line(xc - 1.5 * u, Y(mS), xc + 1.4 * u, Y(mS), BLUE, 3, "8 8"))
    b.append(line(xc - 1.5 * u, Y(2286.5), xc + 1.4 * u, Y(2286.5), ORANGE, 3, "8 8"))
    for v, fl, nm, ch in ((1, "uu", "Σ", "++"), (0, "ud", "Σ", "+"), (-1, "dd", "Σ", "0")):
        x = xc + v * u
        b.append(hadron(x, Y(mS) - 20, R, [(fl[0], "r"), (fl[1], "g"), ("c", "b")]))
        b.append(hname(x, Y(mS) - 20 - R - 18, nm, "c", ch, 40))
    b.append(hadron(xc, Y(2286.5) + 10, R, [("u", "r"), ("d", "g"), ("c", "b")]))
    b.append(hname(xc - R - 24, Y(2286.5) + 24, "Λ", "c", "+", 40, INK, "end"))
    xr = xc + 1.45 * u
    b.append(text(xr, Y(mS) - 40, "I = 1, triplet", 32, BLUE, "start", 700))
    b.append(text(xr, Y(mS) - 2, "uu, (ud + du)/√2, dd", 28, INK, "start"))
    b.append(text(xr, Y(mS) + 34, "2453–2454 MeV", 26, MUTED, "start"))
    b.append(text(xr, Y(2286.5) - 20, "I = 0, singlet", 32, ORANGE, "start", 700))
    b.append(text(xr, Y(2286.5) + 18, "(ud − du)/√2", 28, INK, "start"))
    b.append(text(xr, Y(2286.5) + 54, "2286 MeV", 26, MUTED, "start"))
    return page(W, H, "".join(b))


def pions():
    W, H = 1500, 720
    b = []
    xc, u = 680, 380
    i3_axis(b, 150, 1200, 360, [(-1, "−1"), (0, "0"), (1, "+1")], u, xc)
    R = 100
    for v, (q, qb), nm, ch, wf, col in ((1, ("u", "d"), "π", "+", "−u d̄", "r"), (0, ("q", "q"), "π", "0", "(u ū − d d̄)/√2", "g"),
                                       (-1, ("d", "u"), "π", "−", "d ū", "b")):
        x = xc + v * u
        if v == 0:
            b.append(hadron(x, 190, R, [("q", "k"), ("q", "k", True)]))
        else:
            b.append(hadron(x, 190, R, M(q, qb, col)))
        b.append(hname(x, 60, nm, "", ch, 42))
        b.append(text(x, 335, wf, 30, INK, "middle", 600, HALO))
    b.append(text(xc + 1.45 * u, 200, "I = 1", 34, BLUE, "start", 700))
    b.append(hadron(xc, 560, 80, [("q", "k"), ("q", "k", True)]))
    b.append(text(xc + 120, 552, "I = 0: (u ū + d d̄)/√2", 30, ORANGE, "start", 700))
    b.append(text(xc + 120, 592, "mixes with s s̄ (η, η′)", 26, MUTED, "start"))
    b.append(text(150, 690, "antiquark doublet: |½, +½⟩ = −d̄,  |½, −½⟩ = ū", 28, MUTED, "start"))
    return page(W, H, "".join(b))


def isospin_ladders():
    """Hadrons sorted by the number of light quarks: the isospin is fixed by that number."""
    W, H = 1800, 1000
    xc, u = 900, 360                    # px per unit of I3
    rows = [
        ("0", [(0, "J/ψ", "", "", M("c", "c", "g"))], "I = 0"),
        ("1", [(-0.5, "Ξ", "cc", "+", B("ccd")), (0.5, "Ξ", "cc", "++", B("ccu"))], "I = ½"),
        ("2", [(-1, "π", "", "−", M("d", "u", "b")), (0, "π", "", "0", [("q", "k"), ("q", "k", True)]),
               (1, "π", "", "+", M("u", "d", "r"))], "I = 1, 0"),
        ("3", [(-1.5, "Δ", "", "−", B("ddd")), (-0.5, "Δ", "", "0", B("udd")), (0.5, "Δ", "", "+", B("uud")),
               (1.5, "Δ", "", "++", B("uuu"))], "I = 3/2, ½"),
    ]
    b = [text(70, 60, "light quarks", 28, MUTED, "start", 700), text(W - 60, 60, "isospin", 28, MUTED, "end", 700)]
    R = 66
    for k, (n, items, iso) in enumerate(rows):
        y = 170 + 225 * k
        b.append(text(150, y + 18, n, 56, BLUE, "middle", 700))
        b.append(line(260, y + R + 40, W - 200, y + R + 40, "#e3e8ed", 2))
        for v, base, sub, sup, qs in items:
            x = xc + v * u
            b.append(hadron(x, y, R, qs))
            b.append(hname(x + R + 14, y - R + 26, base, sub, sup, 34, INK, "start"))
        b.append(text(W - 60, y + 14, iso, 34, ORANGE, "end", 700))
    for v, lab in ((-1.5, "−3/2"), (-1, "−1"), (-0.5, "−½"), (0, "0"), (0.5, "+½"), (1, "+1"), (1.5, "+3/2")):
        b.append(text(xc + v * u, H - 30, lab, 28, MUTED, "middle", 700))
    b.append(text(xc - 1.95 * u, H - 30, "I₃ =", 28, MUTED, "end", 700))
    return page(W, H, "".join(b))


# ---------------------------------------------------------------- 4 · SU(3)

def weight_xy(xc, yc, s):
    """(I3, Y) -> screen, with Y scaled by sqrt(3)/2 so that the triangles are equilateral."""
    return lambda i3, y: (xc + s * i3, yc - s * sqrt(3) / 2 * y)


def su3_triplets():
    W, H = 1600, 760
    b = []
    for xc, title, pts, anti in ((420, "quarks: 3", [("u", 0.5, 1 / 3), ("d", -0.5, 1 / 3), ("s", 0, -2 / 3)], False),
                                 (1200, "antiquarks: 3̄", [("u", -0.5, -1 / 3), ("d", 0.5, -1 / 3), ("s", 0, 2 / 3)], True)):
        P = weight_xy(xc, 400, 420)
        b.append(arrow(xc - 300, 400, xc + 300, 400, "#b5c1cc", 3, 16))
        b.append(arrow(xc, 650, xc, 110, "#b5c1cc", 3, 16))
        b.append(text(xc + 300, 440, "I₃", 28, MUTED, "middle", 700))
        b.append(text(xc - 24, 125, "Y", 28, MUTED, "end", 700))
        XY = {f: P(i, y) for f, i, y in pts}
        b.append(f'<polygon points="{" ".join(f"{x:.1f},{y:.1f}" for x, y in XY.values())}" fill="none" stroke="{INK}" stroke-width="3"/>')
        b.append(text(xc, 60, title, 36, INK, "middle", 700))
        for f, i, y in pts:
            x, yy = XY[f]
            b.append(quark(x, yy, 46, f, "y" if anti else "b", anti))
            frac = lambda v: {0.5: "½", -0.5: "−½", 0: "0", 1 / 3: "⅓", -1 / 3: "−⅓", 2 / 3: "⅔", -2 / 3: "−⅔"}[v]
            dy = -64 if (y > 0) else 86
            b.append(text(x, yy + dy, f"({frac(i)}, {frac(y)})", 24, MUTED, "middle", 400, HALO))
        if not anti:   # ladder operators between quarks
            (ux, uy), (dx, dy_), (sx, sy) = XY["u"], XY["d"], XY["s"]
            b.append(text((ux + dx) / 2, uy + 50, "I±", 32, BLUE, "middle", 700, HALO))
            b.append(text((ux + sx) / 2 + 52, (uy + sy) / 2 + 30, "V±", 32, GREEN, "middle", 700, HALO))
            b.append(text((dx + sx) / 2 - 52, (dy_ + sy) / 2 + 30, "U±", 32, ORANGE, "middle", 700, HALO))
    return page(W, H, "".join(b))


def nonet():
    W, H = 1300, 1060
    P = weight_xy(650, 520, 400)
    b = []
    hexpts = [P(0.5, 1), P(1, 0), P(0.5, -1), P(-0.5, -1), P(-1, 0), P(-0.5, 1)]
    b.append(f'<polygon points="{" ".join(f"{x:.1f},{y:.1f}" for x, y in hexpts)}" fill="#f4f7fa" stroke="{INK}" stroke-width="3"/>')
    R = 84
    items = [((-0.5, 1), "K", "0", "d", "s", "r", "498"), ((0.5, 1), "K", "+", "u", "s", "g", "494"),
             ((-1, 0), "π", "−", "d", "u", "b", "140"), ((1, 0), "π", "+", "u", "d", "r", "140"),
             ((-0.5, -1), "K", "−", "s", "u", "g", "494"), ((0.5, -1), "K̄", "0", "s", "d", "b", "498")]
    for (i3, y), base, ch, q, qb, col, m in items:
        x, yy = P(i3, y)
        b.append(hadron(x, yy, R, M(q, qb, col)))
        b.append(hname(x, yy - R - 16, base, "", ch, 38))
        b.append(text(x, yy + R + 38, m + " MeV", 24, MUTED, "middle", 400, HALO))
    x, yy = P(0, 0)
    for dx, base, m, col in ((-150, "π⁰", "135", "r"), (0, "η", "548", "g"), (150, "η′", "958", "b")):
        b.append(hadron(x + dx, yy, 62, [("q", "k"), ("q", "k", True)]))
        b.append(text(x + dx, yy - 80, base, 34, INK, "middle", 700, HALO))
        b.append(text(x + dx, yy + 98, m, 24, MUTED, "middle", 400, HALO))
    b.append(text(70, H - 40, "pseudoscalar mesons, J^P = 0⁻: 3 ⊗ 3̄ = 8 ⊕ 1", 30, INK, "start", 700))
    b.append(text(70, 60, "Y = +1: one s̄", 26, MUTED, "start"))
    b.append(text(70, H - 100, "Y = −1: one s", 26, MUTED, "start"))
    return page(W, H, "".join(b))


def octet():
    W, H = 1300, 1060
    P = weight_xy(650, 520, 400)
    b = []
    hexpts = [P(0.5, 1), P(1, 0), P(0.5, -1), P(-0.5, -1), P(-1, 0), P(-0.5, 1)]
    b.append(f'<polygon points="{" ".join(f"{x:.1f},{y:.1f}" for x, y in hexpts)}" fill="#f4f7fa" stroke="{INK}" stroke-width="3"/>')
    R = 84
    items = [((-0.5, 1), "n", "", "udd", "940"), ((0.5, 1), "p", "", "uud", "938"),
             ((-1, 0), "Σ", "−", "dds", "1197"), ((1, 0), "Σ", "+", "uus", "1189"),
             ((-0.5, -1), "Ξ", "−", "dss", "1322"), ((0.5, -1), "Ξ", "0", "uss", "1315")]
    for (i3, y), base, ch, fl, m in items:
        x, yy = P(i3, y)
        b.append(hadron(x, yy, R, B(fl)))
        b.append(hname(x, yy - R - 16, base, "", ch, 38))
        b.append(text(x, yy + R + 38, m + " MeV", 24, MUTED, "middle", 400, HALO))
    x, yy = P(0, 0)
    for dx, base, ch, m in ((-110, "Σ", "0", "1193"), (110, "Λ", "", "1116")):
        b.append(hadron(x + dx, yy, 72, B("uds")))
        b.append(hname(x + dx, yy - 90, base, "", ch, 34))
        b.append(text(x + dx, yy + 110, m, 24, MUTED, "middle", 400, HALO))
    b.append(text(70, H - 40, "baryon octet, J^P = ½⁺", 30, INK, "start", 700))
    return page(W, H, "".join(b))


def decuplet():
    W, H = 1600, 1080
    s = 330
    P = weight_xy(620, 390, s)
    b = []
    tri = [P(-1.5, 1), P(1.5, 1), P(0, -2)]
    b.append(f'<polygon points="{" ".join(f"{x:.1f},{y:.1f}" for x, y in tri)}" fill="#f4f7fa" stroke="{INK}" stroke-width="3"/>')
    R = 80
    rows = [(1, [(-1.5, "Δ", "−", "ddd"), (-0.5, "Δ", "0", "udd"), (0.5, "Δ", "+", "uud"), (1.5, "Δ", "++", "uuu")], 1232),
            (0, [(-1, "Σ*", "−", "dds"), (0, "Σ*", "0", "uds"), (1, "Σ*", "+", "uus")], 1385),
            (-1, [(-0.5, "Ξ*", "−", "dss"), (0.5, "Ξ*", "0", "uss")], 1533),
            (-2, [(0, "Ω", "−", "sss")], 1672)]
    xm = 1300
    prev = None
    for y, items, m in rows:
        for i3, base, ch, fl in items:
            x, yy = P(i3, y)
            b.append(hadron(x, yy, R, B(fl), glow=(base == "Ω")))
            b.append(hname(x + R * 0.72, yy - R * 0.82, base, "", ch, 34, INK, "start"))
        _, yy = P(0, y)
        b.append(line(xm - 40, yy, xm + 40, yy, BLUE if y > -2 else ORANGE, 5))
        b.append(text(xm + 60, yy + 11, f"{m} MeV", 32, BLUE if y > -2 else ORANGE, "start", 700))
        if prev:
            b.append(text(xm - 60, (yy + prev[0]) / 2 + 10, f"+{m - prev[1]}", 28, MUTED, "end", 700))
        prev = (yy, m)
    b.append(text(xm - 40, 36, "mass", 30, MUTED, "start", 700))
    x, yy = P(0, -2)
    b.append(text(x + R + 40, yy + 10, "predicted 1962, found 1964", 28, ORANGE, "start", 700, HALO))
    b.append(text(60, H - 30, "baryon decuplet, J^P = 3/2⁺", 30, INK, "start", 700))
    return page(W, H, "".join(b))


# ---------------------------------------------------------------- 5 · spin × flavour

def proton_spin():
    W, H = 1500, 640
    b = []
    R = 170
    for x, sp, prob, mu in ((370, [+1, +1, -1], "2/3", "2μ_u − μ_d"), (1130, [+1, -1, +1], "1/3", "μ_d")):
        b.append(hadron(x, 300, R, B("uud"), spins=sp))
        b.append(text(x, 80, f"probability {prob}", 36, BLUE, "middle", 700))
        b.append(text(x, 560, "μ = " + mu.replace("_u", "<tspan baseline-shift='sub' font-size='70%'>u</tspan>")
                     .replace("_d", "<tspan baseline-shift='sub' font-size='70%'>d</tspan>"), 38, ORANGE, "middle", 700))
    b.append(text(750, 310, "+", 70, MUTED, "middle", 700))
    b.append(text(750, 620, "the two u quarks: spin 1 · the d quark balances it to J = ½", 26, MUTED, "middle"))
    return page(W, H, "".join(b))


def delta_pp():
    W, H = 700, 600
    b = [hadron(350, 290, 200, B("uuu"), spins=[+1, +1, +1])]
    b.append(hname(350, 60, "Δ", "", "++", 46))
    b.append(text(350, 560, "u↑ u↑ u↑: symmetric in flavour and spin", 26, MUTED, "middle"))
    return page(W, H, "".join(b))


def title_hadrons():
    W, H = 1700, 400
    b = []
    items = [(190, [("u", "r"), ("u", "g"), ("d", "b")], ("p", "", "")), (590, M("u", "d", "g"), ("π", "", "+")),
             (1010, [("c", "r"), ("c", "g"), ("u", "b")], ("Ξ", "cc", "++")), (1430, B("sss"), ("Ω", "", "−"))]
    for x, qs, (base, sub, sup) in items:
        b.append(hadron(x, 200, 140, qs))
        b.append(hname(x, 390, base, sub, sup, 40, MUTED))
    return page(W, H, "".join(b))


if __name__ == "__main__":
    OUT.mkdir(exist_ok=True)
    for name, fn in (("s3-z6", triangle_hexagon), ("o3-islands", o3_islands), ("tensor-blocks", tensor_blocks),
                     ("ud-doublet", ud_doublet), ("xicc", xicc), ("sigmac", sigmac), ("pions", pions),
                     ("isospin-ladders", isospin_ladders), ("su3-triplets", su3_triplets), ("nonet", nonet),
                     ("octet", octet), ("decuplet", decuplet), ("proton-spin", proton_spin), ("delta-pp", delta_pp),
                     ("title-hadrons", title_hadrons)):
        (OUT / f"{name}.svg").write_text(fn())
        print("wrote", name)
