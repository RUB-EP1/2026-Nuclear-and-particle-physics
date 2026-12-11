"""Original teaching figures for Lecture 17 (SU(3) multiplets and the hadron zoo), plain SVG.

Run from the repository root:
    python3 slides/lectures/Lecture_17/scripts/make_figures.py
No dependencies. The hadron drawings (bags with coloured quarks) come from Lecture 16.

Weight diagrams: a state is a dot at (I3, Y), drawn with Y scaled by sqrt(3)/2 so that the
three SU(2) directions (I, U, V) are at 60 degrees. A weight that holds k states is drawn
as k concentric rings. Multiplicities follow the shell rule: the weights of the irrep (p, q)
are the lattice points in the hull of its Weyl orbit; a point lies in the hulls of
(p-k, q-k), k = 0..min(p, q), and its multiplicity is the number of these hulls.
"""
import importlib.util
from math import atan2, cos, hypot, pi, radians, sin, sqrt
from pathlib import Path

HERE = Path(__file__).resolve().parent
_spec = importlib.util.spec_from_file_location("l16_figures", HERE.parents[1] / "Lecture_16" / "scripts" / "make_figures.py")
L16 = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(L16)
B, M, MUTED, INK, BLUE, ORANGE, RED, GREEN = L16.B, L16.M, L16.MUTED, L16.INK, L16.BLUE, L16.ORANGE, L16.RED, L16.GREEN
hadron, hname, page, text, line, arrow, quark, HALO = L16.hadron, L16.hname, L16.page, L16.text, L16.line, L16.arrow, L16.quark, L16.HALO
decuplet, octet, delta_pp, proton_spin = L16.decuplet, L16.octet, L16.delta_pp, L16.proton_spin

OUT = HERE.parent / "figures"
DATA = HERE.parent / "data"
PURPLE = "#7a4fb0"
AXIS = "#b5c1cc"


# ---------------------------------------------------------------- weights

def dyn_to_xy(a, b):
    """Dynkin labels -> (I3, Y * sqrt(3)/2). w1 = u = (1/2, 1/3), w2 = s-bar = (0, 2/3)."""
    i3, y = a / 2, a / 3 + 2 * b / 3
    return i3, y * sqrt(3) / 2


def weyl_orbit(p, q):
    orb, todo = {(p, q)}, [(p, q)]
    while todo:
        a, b = todo.pop()
        for w in ((-a, a + b), (a + b, -b)):
            if w not in orb:
                orb.add(w)
                todo.append(w)
    return orb


def inside(pt, p, q, eps=1e-9):
    poly = [dyn_to_xy(*w) for w in weyl_orbit(p, q)]
    if len(poly) == 1:
        return hypot(pt[0] - poly[0][0], pt[1] - poly[0][1]) < 1e-6
    poly.sort(key=lambda v: atan2(v[1], v[0]))
    n = len(poly)
    for i in range(n):
        (x1, y1), (x2, y2) = poly[i], poly[(i + 1) % n]
        if (x2 - x1) * (pt[1] - y1) - (y2 - y1) * (pt[0] - x1) < -eps:
            return False
    return True


def weights(p, q):
    """{(a, b): multiplicity} for the SU(3) irrep with highest weight (p, q)."""
    out = {}
    N = 2 * (p + q) + 2
    for n1 in range(N + 1):
        for n2 in range(N + 1):
            w = (p - 2 * n1 + n2, q + n1 - 2 * n2)
            xy = dyn_to_xy(*w)
            if not inside(xy, p, q):
                continue
            m = sum(1 for k in range(min(p, q) + 1) if inside(xy, p - k, q - k))
            out[w] = m
    return out


def dim(p, q):
    return (p + 1) * (q + 1) * (p + q + 2) // 2


def draw_weights(b, cx, cy, s, p, q, color=BLUE, r=13, hull=True, fill="#f4f7fa"):
    ws = weights(p, q)
    if hull and len(ws) > 1:
        poly = sorted((dyn_to_xy(*w) for w in weyl_orbit(p, q)), key=lambda v: atan2(v[1], v[0]))
        pts = " ".join(f"{cx + s * x:.1f},{cy - s * y:.1f}" for x, y in poly)
        b.append(f'<polygon points="{pts}" fill="{fill}" stroke="{color}" stroke-width="3" stroke-linejoin="round"/>')
    for w, m in ws.items():
        x, y = dyn_to_xy(*w)
        X, Y = cx + s * x, cy - s * y
        b.append(f'<circle cx="{X:.1f}" cy="{Y:.1f}" r="{r}" fill="{color}"/>')
        for k in range(1, m):
            b.append(f'<circle cx="{X:.1f}" cy="{Y:.1f}" r="{r + 9 * k}" fill="none" stroke="{color}" stroke-width="3"/>')
    return ws


# ---------------------------------------------------------------- 1 · SU(2) repeated

def su2_sticks():
    """SU(2) irreps: a line of 2j+1 dots on the m axis."""
    W, H = 900, 820
    b = []
    u = 120
    xc = 520
    for k, (j, lab) in enumerate(((0, "0"), (0.5, "½"), (1, "1"), (1.5, "3/2"), (2, "2"))):
        y = 110 + k * 150
        n = int(2 * j + 1)
        x0 = xc - j * u
        if n > 1:
            b.append(line(x0, y, x0 + (n - 1) * u, y, "#9fc6e3", 8))
        for i in range(n):
            b.append(f'<circle cx="{x0 + i * u:.1f}" cy="{y}" r="22" fill="{BLUE}"/>')
        b.append(text(40, y + 13, f"j = {lab}", 38, INK, "start", 700))
        b.append(text(W - 20, y + 13, f"{n}", 44, ORANGE, "end", 700))
    for v, lab in ((-2, "−2"), (-1, "−1"), (0, "0"), (1, "+1"), (2, "+2")):
        b.append(text(xc + v * u, H - 20, lab, 28, MUTED, "middle", 700))
    b.append(text(xc - 2.45 * u, H - 20, "m =", 28, MUTED, "end", 700))
    b.append(text(W - 20, 40, "2j+1", 28, ORANGE, "end", 700))
    return page(W, H, "".join(b))


def stick_product():
    """1 ⊗ ½: place the ½ stick on every dot of the 1 stick; the column heights 1, 2, 2, 1 peel into 4 + 2.
    Below: the 6 x 6 rotation matrix in the product basis and in the coupled basis."""
    W, H = 1760, 900
    b = []
    u = 90
    # left: the two sticks
    def stick(x0, y, n, col):
        for i in range(n):
            b.append(f'<circle cx="{x0 + i * u:.1f}" cy="{y}" r="20" fill="{col}"/>')
        b.append(line(x0, y, x0 + (n - 1) * u, y, col, 5))
    stick(60, 160, 3, BLUE)
    b.append(text(150, 100, "j₁ = 1", 34, BLUE, "middle", 700))
    b.append(text(330, 175, "⊗", 56, INK, "middle", 700))
    stick(400, 160, 2, ORANGE)
    b.append(text(445, 100, "j₂ = ½", 34, ORANGE, "middle", 700))
    b.append(text(570, 175, "=", 56, INK, "middle", 700))
    # middle: columns over m = 3/2 .. -3/2, top layer j = 3/2, bottom layer j = 1/2
    xm = 690
    heights = [1, 2, 2, 1]
    for i, hgt in enumerate(heights):
        for k in range(hgt):
            col = GREEN if k == 0 else PURPLE
            b.append(f'<circle cx="{xm + i * u:.1f}" cy="{250 - k * 70}" r="22" fill="{col}"/>')
    b.append(line(xm - 30, 290, xm + 3 * u + 30, 290, AXIS, 3))
    for i, lab in enumerate(("−3/2", "−½", "+½", "+3/2")):
        b.append(text(xm + i * u, 330, lab, 26, MUTED, "middle", 700))
    b.append(text(xm + 1.5 * u, 70, "states per m", 28, MUTED, "middle", 700))
    # right: peeled
    b.append(text(1030, 175, "=", 56, INK, "middle", 700))
    stick(1100, 160, 4, GREEN)
    b.append(text(1100 + 1.5 * u, 100, "j = 3/2", 34, GREEN, "middle", 700))
    b.append(text(1430, 175, "⊕", 56, INK, "middle", 700))
    stick(1510, 160, 2, PURPLE)
    b.append(text(1555, 100, "j = ½", 34, PURPLE, "middle", 700))
    b.append(text(880, 400, "3 × 2 = 6 = 4 + 2:  j runs from |j₁ − j₂| to j₁ + j₂ in steps of 1", 32, INK, "middle", 700))
    # bottom: matrices
    c = 52
    def grid(x0, y0, blocks, colmap):
        for r_ in range(6):
            for c_ in range(6):
                blk = blocks(r_, c_)
                fill = colmap.get(blk, "#f6f8fa")
                b.append(f'<rect x="{x0 + c_ * c}" y="{y0 + r_ * c}" width="{c - 4}" height="{c - 4}" rx="4" fill="{fill}"/>')
    grid(330, 470, lambda r_, c_: "all", {"all": "#9fb1c1"})
    b.append(text(330 + 3 * c, 470 + 6 * c + 50, "product basis |m₁⟩|m₂⟩", 28, MUTED, "middle", 700))
    b.append(arrow(720, 470 + 3 * c, 1000, 470 + 3 * c, INK, 4, 22))
    b.append(text(860, 470 + 3 * c - 24, "change of basis", 28, INK, "middle", 700))
    b.append(text(860, 470 + 3 * c + 46, "Clebsch–Gordan", 28, ORANGE, "middle", 700))
    grid(1080, 470, lambda r_, c_: ("A" if r_ < 4 and c_ < 4 else "B" if r_ >= 4 and c_ >= 4 else "0"),
         {"A": "#7fc79b", "B": "#b79ad8"})
    b.append(text(1080 + 2 * c - 2, 470 + 2 * c + 12, "D", 40, "#fff", "middle", 700, ""))
    b.append(text(1080 + 2 * c + 18, 470 + 2 * c - 4, "3/2", 22, "#fff", "start", 700, ""))
    b.append(text(1080 + 5 * c - 8, 470 + 5 * c + 10, "D", 30, "#fff", "middle", 700, ""))
    b.append(text(1080 + 5 * c + 8, 470 + 5 * c - 4, "½", 18, "#fff", "start", 700, ""))
    b.append(text(1080 + 3 * c, 470 + 6 * c + 50, "coupled basis |j, m⟩: two blocks", 28, MUTED, "middle", 700))
    return page(W, H, "".join(b))


# ---------------------------------------------------------------- 2 · SU(3) multiplets

def su3_gallery():
    W, H = 1800, 1020
    b = []
    items = [((0, 0), "1", "singlet", "η₁, Λ(1405)-like, colour"),
             ((1, 0), "3", "quarks u, d, s", ""),
             ((0, 1), "3̄", "antiquarks", ""),
             ((2, 0), "6", "qq symmetric", ""),
             ((1, 1), "8", "mesons, baryons ½⁺", ""),
             ((3, 0), "10", "baryons 3/2⁺", "")]
    for k, ((p, q), name, what, _) in enumerate(items):
        col, row = k % 3, k // 3
        cx, cy = 300 + col * 600, 230 + row * 500
        s = 120 if (p + q) <= 2 else 105
        if (p, q) == (0, 0):
            b.append(f'<circle cx="{cx}" cy="{cy}" r="14" fill="{BLUE}"/>')
        else:
            draw_weights(b, cx, cy, s, p, q)
        b.append(text(cx - 250, cy - 150, name, 84, ORANGE, "start", 700))
        b.append(text(cx, cy + 250, what, 44, INK, "middle", 700))
    return page(W, H, "".join(b))


def su3_lines():
    """The octet read along the three SU(2) directions: every line of dots is an SU(2) multiplet."""
    W, H = 1800, 760
    b = []
    s = 210
    dirs = [("I-spin", BLUE, 0.0, "n p · Σ⁻ Σ⁰ Σ⁺ · Λ · Ξ⁻ Ξ⁰"),
            ("U-spin", ORANGE, 120.0, "d ↔ s"),
            ("V-spin", GREEN, 60.0, "u ↔ s")]
    ws = weights(1, 1)
    for k, (name, col, ang, note) in enumerate(dirs):
        cx, cy = 300 + 600 * k, 360
        a = ang * pi / 180
        ux, uy = cos(a), sin(a)          # line direction (screen, y up)
        nx, ny = -uy, ux                 # normal
        # group weights by their offset along the normal
        groups = {}
        for w, m in ws.items():
            x, y = dyn_to_xy(*w)
            off = round(x * nx + y * ny, 3)
            groups.setdefault(off, []).append((x * ux + y * uy, x, y, m))
        for off, pts in groups.items():
            pts.sort()
            t0, t1 = pts[0][0], pts[-1][0]
            if len(pts) > 1:
                x1, y1 = off * nx + t0 * ux, off * ny + t0 * uy
                x2, y2 = off * nx + t1 * ux, off * ny + t1 * uy
                b.append(line(cx + s * x1, cy - s * y1, cx + s * x2, cy - s * y2, col, 12))
        for w, m in ws.items():
            x, y = dyn_to_xy(*w)
            X, Y = cx + s * x, cy - s * y
            b.append(f'<circle cx="{X:.1f}" cy="{Y:.1f}" r="17" fill="{INK}"/>')
            if m == 2:
                b.append(f'<circle cx="{X:.1f}" cy="{Y:.1f}" r="29" fill="none" stroke="{INK}" stroke-width="4"/>')
        b.append(text(cx, 90, name, 44, col, "middle", 700))
        b.append(text(cx, 650, "2 + 3 + 1 + 2", 36, INK, "middle", 700))
        b.append(text(cx, 700, note, 28, MUTED, "middle", 400))
    return page(W, H, "".join(b))


def tri_points(cx, cy, s, flavs, anti=False):
    pts = {"u": (0.5, 1 / 3), "d": (-0.5, 1 / 3), "s": (0, -2 / 3)}
    out = {}
    for f in flavs:
        i3, y = pts[f]
        if anti:
            i3, y = -i3, -y
        out[f] = (cx + s * i3, cy - s * y * sqrt(3) / 2)
    return out


def product_3x3():
    """Row 1: 3 ⊗ 3 = 6 ⊕ 3̄. Row 2: 3 ⊗ 3̄ = 8 ⊕ 1. The product: one triangle placed on every corner of the other."""
    W, H = 1800, 1000
    b = []
    s = 150
    rows = [(250, False, "6", (2, 0), "3̄", (0, 1), "symmetric in the two quarks", "antisymmetric"),
            (730, True, "8", (1, 1), "1", (0, 0), "π, K, η₈", "(uū+dd̄+ss̄)/√3")]
    for cy, anti, n1, pq1, n2, pq2, t1, t2 in rows:
        # first factor
        cx = 170
        for f, (x, y) in tri_points(cx, cy, s, "uds").items():
            b.append(quark(x, y, 26, f, "b"))
        b.append(text(cx + 150, cy + 16, "⊗", 54, INK, "middle", 700))
        cx2 = 470
        for f, (x, y) in tri_points(cx2, cy, s, "uds", anti).items():
            b.append(quark(x, y, 26, f, "y" if anti else "r", anti))
        b.append(text(cx2 + 150, cy + 16, "=", 54, INK, "middle", 700))
        # product cloud: all 9 sums
        cx3 = 860
        pts = {}
        A = {"u": (0.5, 1 / 3), "d": (-0.5, 1 / 3), "s": (0, -2 / 3)}
        for f1, (a1, y1) in A.items():
            for f2, (a2, y2) in A.items():
                if anti:
                    a2, y2 = -a2, -y2
                key = (round(a1 + a2, 3), round(y1 + y2, 3))
                pts[key] = pts.get(key, 0) + 1
        for (i3, y), m in pts.items():
            X, Y = cx3 + s * i3, cy - s * y * sqrt(3) / 2
            b.append(f'<circle cx="{X:.1f}" cy="{Y:.1f}" r="13" fill="{INK}"/>')
            for k in range(1, m):
                b.append(f'<circle cx="{X:.1f}" cy="{Y:.1f}" r="{13 + 10 * k}" fill="none" stroke="{INK}" stroke-width="3"/>')
        b.append(text(cx3, cy + 235, "9 states", 30, MUTED, "middle", 700))
        b.append(text(cx3 + 220, cy + 16, "=", 54, INK, "middle", 700))
        cx4 = 1290
        if pq1 == (2, 0):
            draw_weights(b, cx4, cy, s, *pq1, color=BLUE)
        else:
            draw_weights(b, cx4, cy, s, *pq1, color=BLUE)
        b.append(text(cx4 - 170, cy - 120, n1, 52, BLUE, "middle", 700))
        b.append(text(cx4, cy + 235, t1, 26, BLUE, "middle", 700))
        b.append(text(cx4 + 200, cy + 16, "⊕", 54, INK, "middle", 700))
        cx5 = 1630
        if pq2 == (0, 0):
            b.append(f'<circle cx="{cx5}" cy="{cy}" r="13" fill="{ORANGE}"/>')
        else:
            draw_weights(b, cx5, cy, s, *pq2, color=ORANGE, fill="#fdf3ea")
        b.append(text(cx5 - 110, cy - 110, n2, 52, ORANGE, "middle", 700))
        b.append(text(cx5, cy + 235, t2, 26, ORANGE, "middle", 700))
    return page(W, H, "".join(b))


def chain_333():
    """3 ⊗ 3 ⊗ 3 = (6 ⊕ 3̄) ⊗ 3 = (10 ⊕ 8) ⊕ (8 ⊕ 1)."""
    W, H = 1800, 560
    b = []
    s = 74
    def lab(x, y, t, col=INK, size=50):
        b.append(text(x, y, t, size, col, "middle", 700))
    y = 260
    lab(110, y + 18, "3⊗3⊗3")
    lab(250, y + 18, "=")
    draw_weights(b, 370, y, s, 2, 0, BLUE); lab(370, y + 150, "6", BLUE, 40)
    lab(505, y + 18, "⊗ 3", INK, 44)
    lab(590, y + 18, "⊕")
    draw_weights(b, 670, y, s, 0, 1, ORANGE, fill="#fdf3ea"); lab(670, y + 150, "3̄", ORANGE, 40)
    lab(780, y + 18, "⊗ 3", INK, 44)
    lab(870, y + 18, "=")
    draw_weights(b, 1010, y - 20, s, 3, 0, BLUE, r=11); lab(1010, y + 150, "10", BLUE, 40)
    lab(1165, y + 18, "⊕")
    draw_weights(b, 1275, y, s, 1, 1, BLUE, r=11); lab(1275, y + 150, "8", BLUE, 40)
    lab(1395, y + 18, "⊕")
    draw_weights(b, 1510, y, s, 1, 1, ORANGE, r=11, fill="#fdf3ea"); lab(1510, y + 150, "8", ORANGE, 40)
    lab(1630, y + 18, "⊕")
    b.append(f'<circle cx="{1715}" cy="{y}" r="11" fill="{ORANGE}"/>'); lab(1715, y + 150, "1", ORANGE, 40)
    b.append(text(900, 520, "27 = 10 + 8 + 8 + 1", 36, INK, "middle", 700))
    b.append(text(370, 80, "first two quarks symmetric", 26, BLUE, "middle", 700))
    b.append(text(670, 80, "antisymmetric", 26, ORANGE, "middle", 700))
    return page(W, H, "".join(b))


def vector_nonet():
    W, H = 1300, 1060
    P = L16.weight_xy(650, 520, 400)
    b = []
    hexpts = [P(0.5, 1), P(1, 0), P(0.5, -1), P(-0.5, -1), P(-1, 0), P(-0.5, 1)]
    b.append(f'<polygon points="{" ".join(f"{x:.1f},{y:.1f}" for x, y in hexpts)}" fill="#f4f7fa" stroke="{INK}" stroke-width="3"/>')
    R = 84
    items = [((-0.5, 1), "K*", "0", "d", "s", "r", "896"), ((0.5, 1), "K*", "+", "u", "s", "g", "892"),
             ((-1, 0), "ρ", "−", "d", "u", "b", "775"), ((1, 0), "ρ", "+", "u", "d", "r", "775"),
             ((-0.5, -1), "K*", "−", "s", "u", "g", "892"), ((0.5, -1), "K̄*", "0", "s", "d", "b", "896")]
    for (i3, y), base, ch, q, qb, col, m in items:
        x, yy = P(i3, y)
        b.append(hadron(x, yy, R, M(q, qb, col)))
        b.append(hname(x, yy - R - 16, base, "", ch, 38))
        b.append(text(x, yy + R + 38, m + " MeV", 24, MUTED, "middle", 400, HALO))
    x, yy = P(0, 0)
    for dx, base, m, qs in ((-150, "ρ⁰", "775", [("q", "k"), ("q", "k", True)]), (0, "ω", "783", [("q", "k"), ("q", "k", True)]),
                            (150, "φ", "1019", M("s", "s", "g"))):
        b.append(hadron(x + dx, yy, 62, qs, glow=(base == "φ")))
        b.append(text(x + dx, yy - 80, base, 34, INK, "middle", 700, HALO))
        b.append(text(x + dx, yy + 98, m, 24, MUTED, "middle", 400, HALO))
    b.append(text(70, H - 40, "vector mesons, J^P = 1⁻: the same 3 ⊗ 3̄ = 8 ⊕ 1", 30, INK, "start", 700))
    b.append(text(1230, 60, "φ ≈ ss̄ almost pure", 26, ORANGE, "end", 700))
    return page(W, H, "".join(b))


# ---------------------------------------------------------------- 3 · experiments

def read_pdg(name):
    rows = []
    for ln in (DATA / name).read_text().splitlines()[11:]:
        parts = ln.split()
        if len(parts) < 9:
            continue
        try:
            plab, sig, ep, em = float(parts[1]), float(parts[4]), float(parts[5]), float(parts[6])
        except ValueError:
            continue
        ref = " ".join(parts[9:])
        rows.append((plab, sig, max(ep, em), ref))
    return rows


def sqrt_s(plab, m1=0.13957, m2=0.93827):
    e = sqrt(plab ** 2 + m1 ** 2)
    return sqrt(m1 ** 2 + m2 ** 2 + 2 * m2 * e)


def pion_proton():
    W, H = 1500, 900
    x0, x1, y0, y1 = 150, 1440, 800, 70
    smin, smax, smax_mb = 1.08, 2.10, 220
    X = lambda v: x0 + (v - smin) / (smax - smin) * (x1 - x0)
    Y = lambda v: y0 - v / smax_mb * (y0 - y1)
    b = []
    for v in range(0, 221, 50):
        b.append(line(x0, Y(v), x1, Y(v), "#eef1f4", 2))
        b.append(text(x0 - 16, Y(v) + 10, str(v), 28, MUTED, "end"))
    for v in (1.1, 1.2, 1.3, 1.4, 1.5, 1.6, 1.7, 1.8, 1.9, 2.0, 2.1):
        b.append(line(X(v), y0, X(v), y0 + 10, MUTED, 2))
        b.append(text(X(v), y0 + 44, f"{v:.1f}", 28, MUTED, "middle"))
    b.append(line(x0, y0, x1, y0, INK, 3))
    b.append(line(x0, y0, x0, y1, INK, 3))
    b.append(text((x0 + x1) / 2, H - 14, "√s = m(πp)  [GeV]", 32, INK, "middle", 700))
    b.append(f'<text x="40" y="{(y0 + y1) / 2}" font-family="Helvetica Neue,Helvetica,Arial,sans-serif" font-size="32" font-weight="700" '
             f'fill="{INK}" text-anchor="middle" transform="rotate(-90 40 {(y0 + y1) / 2})">σ(total)  [mb]</text>')
    for name, col in (("rpp2022-pipp_total.dat", RED), ("rpp2022-pimp_total.dat", BLUE)):
        for plab, sig, err, ref in read_pdg(name):
            w = sqrt_s(plab)
            if not (smin <= w <= smax) or sig > smax_mb:
                continue
            first = ref.startswith("ANDERSON 52") or ref.startswith("FERMI 52")
            xx, yy = X(w), Y(sig)
            if err > 0 and Y(sig - err) - Y(sig + err) > 6:
                b.append(line(xx, Y(sig + err), xx, Y(sig - err), col, 1.5))
            if first:
                b.append(f'<rect x="{xx - 11:.1f}" y="{yy - 11:.1f}" width="22" height="22" fill="#fff" stroke="{INK}" stroke-width="4"/>')
            else:
                b.append(f'<circle cx="{xx:.1f}" cy="{yy:.1f}" r="4.5" fill="{col}" opacity=".8"/>')
    b.append(line(X(1.232), y1 + 20, X(1.232), y0, ORANGE, 3, "10 8"))
    b.append(text(X(1.232) + 14, y1 + 40, "Δ(1232)", 34, ORANGE, "start", 700))
    b.append(text(X(1.31), Y(195), "π⁺p: only I = 3/2", 32, RED, "start", 700))
    b.append(text(X(1.31), Y(160), "π⁻p: I = 3/2 and ½", 32, BLUE, "start", 700))
    b.append(text(X(1.36), Y(120), "at the peak:  σ(π⁺p) : σ(π⁻p) ≈ 3 : 1", 32, INK, "start", 700))
    b.append(f'<rect x="{X(1.36):.1f}" y="{Y(88) - 16:.1f}" width="22" height="22" fill="#fff" stroke="{INK}" stroke-width="4"/>')
    b.append(text(X(1.36) + 36, Y(88) + 4, "Anderson, Fermi, Long, Nagle 1952 (Chicago cyclotron)", 26, INK, "start", 400))
    b.append(text(x1, Y(212), "data: PDG compilation", 24, MUTED, "end", 400))
    return page(W, H, "".join(b))


def beamline():
    """From the accelerator to the photograph: proton synchrotron, target, secondary beam, bubble chamber, cameras, scanning."""
    W, H = 1800, 760
    b = []
    # synchrotron ring
    cx, cy, r = 230, 330, 170
    b.append(f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="none" stroke="{BLUE}" stroke-width="16"/>')
    for k in range(12):
        a = 2 * pi * k / 12
        b.append(f'<rect x="{cx + r * cos(a) - 14:.1f}" y="{cy + r * sin(a) - 14:.1f}" width="28" height="28" rx="4" fill="#1d4f7a" '
                 f'transform="rotate({a * 180 / pi:.1f} {cx + r * cos(a):.1f} {cy + r * sin(a):.1f})"/>')
    b.append(text(cx, cy - 10, "proton", 30, BLUE, "middle", 700))
    b.append(text(cx, cy + 28, "synchrotron", 30, BLUE, "middle", 700))
    b.append(text(cx, cy + 600 - 380, "AGS 33 GeV · PS 28 GeV", 24, MUTED, "middle", 400))
    # extracted protons to target
    tx = 560
    b.append(arrow(cx + r, cy, tx - 14, cy, BLUE, 6, 24))
    b.append(f'<rect x="{tx - 10}" y="{cy - 40}" width="20" height="80" fill="{INK}"/>')
    b.append(text(tx, cy - 60, "target", 28, INK, "middle", 700))
    # spray of secondaries
    for a in (-30, -18, -8, 8, 20, 32):
        b.append(line(tx + 12, cy, tx + 12 + 110 * cos(a * pi / 180), cy + 110 * sin(a * pi / 180), MUTED, 3))
    b.append(text(tx + 70, cy + 120, "π, K, p, …", 26, MUTED, "middle", 700))
    # magnets & separator
    mx = 720
    b.append(f'<path d="M {mx} {cy - 70} h 90 l -20 140 h -90 z" fill="#d84a3a"/>')
    b.append(text(mx + 35, cy - 90, "bend", 26, INK, "middle", 700))
    b.append(text(mx + 35, cy + 110, "selects p", 24, MUTED, "middle"))
    sx = 870
    b.append(f'<rect x="{sx}" y="{cy - 80}" width="170" height="40" fill="#8aa6bf"/>')
    b.append(f'<rect x="{sx}" y="{cy + 40}" width="170" height="40" fill="#8aa6bf"/>')
    b.append(text(sx + 85, cy - 100, "E-field separator", 26, INK, "middle", 700))
    b.append(text(sx + 85, cy + 120, "K⁻ apart from π⁻", 24, MUTED, "middle"))
    qx = 1080
    for k in range(2):
        b.append(f'<ellipse cx="{qx + 40 + 60 * k}" cy="{cy}" rx="22" ry="56" fill="#d84a3a"/>')
    b.append(text(qx + 70, cy - 80, "focus", 26, INK, "middle", 700))
    b.append(arrow(780, cy, 1250, cy, ORANGE, 6, 24))
    b.append(text(1000, cy - 6 + 200 - 165, "", 1))
    b.append(text(1000, cy + 175, "beam: 5 GeV/c K⁻", 30, ORANGE, "middle", 700))
    # bubble chamber
    bx, by = 1270, cy - 150
    b.append(f'<rect x="{bx - 30}" y="{by - 30}" width="390" height="360" rx="20" fill="#e3e9ef" stroke="#9fb1c1" stroke-width="4"/>')
    b.append(f'<rect x="{bx}" y="{by}" width="330" height="300" rx="14" fill="#cfe4f7" stroke="{BLUE}" stroke-width="4"/>')
    for k in range(18):
        x = bx + 30 + (k * 53) % 290
        y = by + 40 + (k * 97) % 230
        b.append(f'<circle cx="{x}" cy="{y}" r="5" fill="#fff" stroke="#7da9cf" stroke-width="2"/>')
    b.append(f'<path d="M {bx} {cy} L {bx + 120} {cy} Q {bx + 200} {cy - 40} {bx + 300} {cy - 130}" fill="none" stroke="{INK}" stroke-width="4"/>')
    b.append(f'<path d="M {bx + 120} {cy} Q {bx + 210} {cy + 50} {bx + 310} {cy + 70}" fill="none" stroke="{INK}" stroke-width="4"/>')
    b.append(text(bx + 165, by - 50, "liquid-hydrogen bubble chamber", 28, INK, "middle", 700))
    b.append(text(bx + 165, by + 360, "the protons of H₂ are the target · magnet: curved tracks", 22, MUTED, "middle"))
    # cameras
    for k in range(3):
        x = bx + 60 + 105 * k
        b.append(f'<rect x="{x - 26}" y="{by + 400}" width="52" height="40" rx="6" fill="{INK}"/>')
        b.append(f'<circle cx="{x}" cy="{by + 400}" r="14" fill="#555"/>')
    b.append(text(bx + 165, by + 480, "three cameras: stereo photographs", 24, INK, "middle", 700))
    # scanning
    b.append(text(cx, 700, "1960s: expand · film · scan by eye · measure points · fit the kinematics (Lecture 2)", 28, INK, "start", 700))
    return page(W, H, "".join(b))


def omega_event():
    """Topology of the first Ω⁻ event (BNL 80-inch chamber, 1964), redrawn schematically after Barnes et al., PRL 12 (1964) 204."""
    W, H = 1100, 1060
    b = []
    def trk(path, col=INK, dash=None, w=5):
        d = f' stroke-dasharray="{dash}"' if dash else ""
        b.append(f'<path d="{path}" fill="none" stroke="{col}" stroke-width="{w}" stroke-linecap="round"{d}/>')
    def lab(x, y, t, col=INK, size=36, anchor="middle"):
        b.append(text(x, y, t, size, col, anchor, 700, HALO))
    V1 = (400, 860)     # K- p -> Omega- K+ K0
    V2 = (430, 760)     # Omega- -> Xi0 pi-
    V3 = (500, 560)     # Xi0 -> Lambda pi0
    V4 = (610, 320)     # Lambda -> p pi-
    trk(f"M 360 1040 L {V1[0]} {V1[1]}")
    lab(330, 1010, "K⁻", INK, 38, "end")
    b.append(text(250, 1050, "beam", 26, MUTED, "middle"))
    trk(f"M {V1[0]} {V1[1]} L {V2[0]} {V2[1]}", ORANGE, None, 9)
    lab(450, 850, "Ω⁻", ORANGE, 44, "start")
    trk(f"M {V1[0]} {V1[1]} Q 380 500 470 40")
    lab(400, 300, "K⁺", INK, 38, "end")
    trk(f"M {V1[0]} {V1[1]} L 250 620", MUTED, "14 10", 4)
    lab(230, 600, "K⁰", MUTED, 34, "end")
    trk(f"M {V2[0]} {V2[1]} Q 700 700 1060 760")
    lab(860, 690, "π⁻", INK, 38)
    trk(f"M {V2[0]} {V2[1]} L {V3[0]} {V3[1]}", BLUE, "14 10", 5)
    lab(500, 680, "Ξ⁰", BLUE, 38, "start")
    trk(f"M {V3[0]} {V3[1]} L {V4[0]} {V4[1]}", BLUE, "14 10", 5)
    lab(590, 470, "Λ", BLUE, 38, "start")
    trk(f"M {V4[0]} {V4[1]} Q 640 160 700 40")
    lab(720, 120, "p", INK, 38, "start")
    trk(f"M {V4[0]} {V4[1]} Q 560 200 560 60 Q 560 10 600 20 Q 640 40 600 80")
    lab(520, 140, "π⁻", INK, 38, "end")
    # pi0 -> two photons converting into e+e- pairs
    G1, G2 = (820, 420), (560, 260)
    trk(f"M {V3[0]} {V3[1]} L {G1[0]} {G1[1]}", GREEN, "6 10", 4)
    trk(f"M {V3[0]} {V3[1]} L {G2[0]} {G2[1]}", GREEN, "6 10", 4)
    lab(700, 520, "γ", GREEN, 36)
    lab(510, 400, "γ", GREEN, 36, "end")
    trk(f"M {G1[0]} {G1[1]} Q 950 380 1060 300", GREEN, None, 4)
    trk(f"M {G1[0]} {G1[1]} Q 950 440 1060 470", GREEN, None, 4)
    trk(f"M {G2[0]} {G2[1]} Q 520 170 480 140", GREEN, None, 4)
    trk(f"M {G2[0]} {G2[1]} Q 600 190 640 160", GREEN, None, 4)
    lab(1050, 270, "e⁺e⁻", GREEN, 28, "end")
    lab(830, 610 - 160, "", GREEN)
    for (x, y) in (V1, V2, V3, V4):
        b.append(f'<circle cx="{x}" cy="{y}" r="9" fill="#fff" stroke="{INK}" stroke-width="3"/>')
    b.append(text(40, 60, "solid: charged, seen", 26, INK, "start", 700))
    b.append(text(40, 96, "dashed: neutral, inferred", 26, MUTED, "start", 700))
    b.append(text(1080, 1040, "schematic, after Barnes et al. 1964", 24, MUTED, "end"))
    return page(W, H, "".join(b))


def omega_chain():
    """The decay chain of the Ω⁻ with strangeness bookkeeping."""
    W, H = 820, 880
    b = []
    rows = [("K⁻ p → Ω⁻ K⁺ K⁰", "strong", "S: −1 → −3 +1 +1", INK),
            ("Ω⁻ → Ξ⁰ π⁻", "weak", "ΔS = 1", ORANGE),
            ("Ξ⁰ → Λ π⁰", "weak", "ΔS = 1", BLUE),
            ("Λ → p π⁻", "weak", "ΔS = 1", BLUE),
            ("π⁰ → γ γ → e⁺e⁻ e⁺e⁻", "EM", "", GREEN)]
    for k, (r, kind, s, col) in enumerate(rows):
        y = 80 + k * 170
        b.append(text(20, y, r, 52, col, "start", 700))
        b.append(text(20, y + 56, f"{kind}  {s}", 36, MUTED, "start", 400))
    return page(W, H, "".join(b))


# ---------------------------------------------------------------- 4 · hadron classes

MESON_CLASSES = [  # name, quark, antiquark, examples
    ("light I = 1", "u", "d", "π, ρ, a₁, …"),
    ("light I = 0", "q", "q", "η, η′, ω, φ, …"),
    ("K", "u", "s", "K, K*, …"),
    ("D", "c", "u", "D, D*, …"),
    ("D_s", "c", "s", "Ds, Ds*, …"),
    ("B", "u", "b", "B, B*, …"),
    ("B_s", "s", "b", "Bs, Bs*, …"),
    ("B_c", "c", "b", "Bc, …"),
    ("cc̄", "c", "c", "ηc, J/ψ, χc, …"),
    ("bb̄", "b", "b", "ηb, Υ, χb, …"),
]

BARYON_CLASSES = [  # name, sub, flavours, observed
    ("N", "", "uud", True), ("Δ", "", "uuu", True), ("Λ", "", "uds", True), ("Σ", "", "uus", True),
    ("Ξ", "", "uss", True), ("Ω", "", "sss", True),
    ("Λ", "c", "udc", True), ("Σ", "c", "uuc", True), ("Ξ", "c", "usc", True), ("Ω", "c", "ssc", True),
    ("Λ", "b", "udb", True), ("Σ", "b", "uub", True), ("Ξ", "b", "usb", True), ("Ω", "b", "ssb", True),
    ("Ξ", "cc", "ucc", True), ("Ω", "cc", "scc", True), ("Ξ", "bc", "ubc", False), ("Ω", "bc", "sbc", False),
    ("Ξ", "bb", "ubb", False), ("Ω", "bb", "sbb", False),
    ("Ω", "ccc", "ccc", False), ("Ω", "ccb", "ccb", False), ("Ω", "cbb", "cbb", False), ("Ω", "bbb", "bbb", False),
]


def meson_classes():
    W, H = 1800, 760
    b = []
    for k, (name, q, qb, ex) in enumerate(MESON_CLASSES):
        col, row = k % 5, k // 5
        x, y = 190 + col * 355, 200 + row * 340
        qs = M(q, qb, "rgbrgbrgbr"[k])
        if q == "q":
            qs = [("q", "k"), ("q", "k", True)]
        b.append(hadron(x, y, 100, qs))
        sub = name.split("_")
        b.append(hname(x, y + 160, sub[0], sub[1] if len(sub) > 1 else "", "", 40))
        b.append(text(x, y + 200, ex, 26, MUTED, "middle"))
    return page(W, H, "".join(b))


def baryon_classes():
    W, H = 1800, 1000
    b = []
    groups = [(0, 6, "light: u, d, s"), (6, 14, "one heavy quark"), (14, 20, "two heavy quarks"), (20, 24, "three heavy quarks")]
    y = 120
    for g0, g1, title in groups:
        b.append(text(40, y - 60, title, 30, BLUE, "start", 700))
        for i, k in enumerate(range(g0, g1)):
            name, sub, fl, obs = BARYON_CLASSES[k]
            x = 120 + i * 205
            b.append(hadron(x, y + 25, 62, B(fl), dashed=not obs))
            b.append(hname(x, y + 130, name, sub, "", 34, INK if obs else MUTED))
        y += 240
    b.append(text(1760, 970, "dashed: predicted, not yet observed", 26, MUTED, "end", 700))
    return page(W, H, "".join(b))


def title_zoo():
    W, H = 1500, 400
    b = []
    items = [(160, M("u", "d", "g"), ("π", "", "+")), (450, M("u", "s", "r"), ("K", "", "+")),
             (750, B("uud"), ("p", "", "")), (1050, B("uuu"), ("Δ", "", "++")), (1340, B("sss"), ("Ω", "", "−"))]
    for x, qs, (base, sub, sup) in items:
        b.append(hadron(x, 200, 125, qs, glow=(base == "Ω")))
        b.append(hname(x, 385, base, sub, sup, 40, MUTED))
    return page(W, H, "".join(b))


# ---------------------------------------------------------------- hypercharge

def hypercharge():
    """Y = 2 <Q> of an isospin multiplet: quark triplet and baryon octet, row by row."""
    W, H = 1800, 820
    b = []
    names = {(0.5, 1): "p", (-0.5, 1): "n", (1, 0): "Σ⁺", (-1, 0): "Σ⁻", (0, 0): "Σ⁰ Λ",
             (0.5, -1): "Ξ⁰", (-0.5, -1): "Ξ⁻"}
    # left: quarks
    cx, cy, s = 330, 430, 300
    qpos = {"u": (0.5, 1 / 3), "d": (-0.5, 1 / 3), "s": (0, -2 / 3)}
    pts = [(cx + s * i3, cy - s * y * sqrt(3) / 2) for i3, y in qpos.values()]
    b.append('<polygon points="' + " ".join(f"{x:.1f},{y:.1f}" for x, y in pts) + f'" fill="#f4f7fa" stroke="{BLUE}" stroke-width="3"/>')
    for f, (i3, y) in qpos.items():
        X, Y = cx + s * i3, cy - s * y * sqrt(3) / 2
        b.append(quark(X, Y, 34, f, {"u": "r", "d": "g", "s": "b"}[f]))
    b.append(text(cx, 90, "quarks", 40, INK, "middle", 700))
    for y, lab in ((1 / 3, "⟨Q⟩ = (⅔ − ⅓)/2 = ⅙  →  Y = ⅓"), (-2 / 3, "⟨Q⟩ = −⅓  →  Y = −⅔")):
        b.append(text(cx, cy - s * y * sqrt(3) / 2 + (-62 if y > 0 else 92), lab, 30, ORANGE, "middle", 700, HALO))
    # right: octet
    cx, cy, s = 1230, 430, 240
    b.append(line(cx - 1.6 * s, cy - 1.15 * s, cx - 1.6 * s, cy + 1.15 * s, AXIS, 3))
    b.append(text(cx - 1.6 * s, cy - 1.2 * s, "Y", 36, MUTED, "middle", 700))
    for (i3, y), nm in names.items():
        X, Y = cx + s * i3, cy - s * y * sqrt(3) / 2
        b.append(f'<circle cx="{X:.1f}" cy="{Y:.1f}" r="16" fill="{BLUE}"/>')
        if nm == "Σ⁰ Λ":
            b.append(f'<circle cx="{X:.1f}" cy="{Y:.1f}" r="27" fill="none" stroke="{BLUE}" stroke-width="4"/>')
        b.append(text(X, Y - 36, nm, 36, INK, "middle", 700, HALO))
    for y, q, yl in ((1, "+½", "+1"), (0, "0", "0"), (-1, "−½", "−1")):
        Y = cy - s * y * sqrt(3) / 2
        xs = [cx + s * i3 for (i3, yy) in names if yy == y]
        b.append(line(min(xs) - 40, Y + 32, max(xs) + 40, Y + 32, "#e3c9a8", 4))
        b.append(text(cx - 1.6 * s - 20, Y + 12, yl, 34, MUTED, "end", 700))
        b.append(text(cx + 1.35 * s, Y + 12, f"⟨Q⟩ = {q}", 34, ORANGE, "start", 700))
    b.append(text(cx, 90, "baryon octet", 40, INK, "middle", 700))
    b.append(text(W / 2, H - 30, "Y = 2 × (mean charge of the isospin multiplet)", 36, INK, "middle", 700))
    return page(W, H, "".join(b))


# ---------------------------------------------------------------- spin ladder

def spin_ladder():
    """2 ⊗ 2 ⊗ 2 = 4 ⊕ 2 ⊕ 2, built with S- from the top and by orthogonality."""
    W, H = 1800, 840
    b = []
    cols = [(420, BLUE, "S = 3/2", "symmetric",
             ["↑↑↑", "(↑↑↓ + ↑↓↑ + ↓↑↑)/√3", "(↑↓↓ + ↓↑↓ + ↓↓↑)/√3", "↓↓↓"], [1.5, 0.5, -0.5, -1.5], ["√3", "2", "√3"]),
            (1010, ORANGE, "S = ½", "symmetric in 1 ↔ 2",
             ["(2↑↑↓ − ↑↓↑ − ↓↑↑)/√6", "(↑↓↓ + ↓↑↓ − 2↓↓↑)/√6"], [0.5, -0.5], ["1"]),
            (1545, GREEN, "S = ½", "antisymmetric in 1 ↔ 2",
             ["(↑↓↑ − ↓↑↑)/√2", "(↑↓↓ − ↓↑↓)/√2"], [0.5, -0.5], ["1"])]
    ymap = {1.5: 200, 0.5: 360, -0.5: 520, -1.5: 680}
    for m, y in ymap.items():
        lab = {1.5: "+3/2", 0.5: "+½", -0.5: "−½", -1.5: "−3/2"}[m]
        b.append(text(20, y + 11, f"M = {lab}", 28, MUTED, "start", 700))
        b.append(line(180, y + 34, W - 30, y + 34, "#eef1f4", 2))
    for x, col, sname, sym, kets, ms, fac in cols:
        b.append(text(x, 80, sname, 42, col, "middle", 700))
        b.append(text(x, 122, sym, 28, MUTED, "middle", 700))
        for k, (ket, m) in enumerate(zip(kets, ms)):
            y = ymap[m]
            b.append(f'<rect x="{x - 240}" y="{y - 30}" width="480" height="60" rx="14" fill="#fff" stroke="{col}" stroke-width="3"/>')
            b.append(text(x, y + 11, ket, 32, INK, "middle", 700))
            if k < len(kets) - 1:
                y2 = ymap[ms[k + 1]]
                b.append(arrow(x, y + 36, x, y2 - 36, col, 4, 16))
                b.append(text(x + 16, (y + y2) / 2 + 10, f"S₋ : × {fac[k]}", 26, col, "start", 700, HALO))
    b.append(text(W / 2, H - 70, "2 ⊗ 2 ⊗ 2 = 4 ⊕ 2 ⊕ 2   ·   S₊ on the top of an S = ½ column gives 0", 34, INK, "middle", 700))
    b.append(text(W / 2, H - 24, "flavour: u ↔ ↑, d ↔ ↓, I₋ ↔ S₋ · Δ⁺⁺, Δ⁺, Δ⁰, Δ⁻ in the first column", 28, MUTED, "middle", 700))
    return page(W, H, "".join(b))


# ---------------------------------------------------------------- SU(4) in 3D

H4 = sqrt(2 / 3)
OV = '<tspan text-decoration="overline">{}</tspan>'
QW = {"u": (0.5, 1 / 3, 0), "d": (-0.5, 1 / 3, 0), "s": (0, -2 / 3, 0), "c": (0, 0, 1)}  # (I3, Y, C)
CCOL = {-1: GREEN, 0: BLUE, 1: ORANGE, 2: RED, 3: PURPLE}


def q3(content, anti=""):
    """Position of a set of quarks (string) and antiquarks (string) in (I3, Y*sqrt3/2, C*sqrt(2/3))."""
    x = y = c = 0.0
    for f in content:
        x, y, c = x + QW[f][0], y + QW[f][1], c + QW[f][2]
    for f in anti:
        x, y, c = x - QW[f][0], y - QW[f][1], c - QW[f][2]
    return (x, y * sqrt(3) / 2, c * H4), round(c)


SU4_MESONS = [("u", "d", ("π", "", "+")), ("d", "u", ("π", "", "−")), ("u", "s", ("K", "", "+")), ("d", "s", ("K", "", "0")),
              ("s", "u", ("K", "", "−")), ("s", "d", (OV.format("K"), "", "0")), ("c", "u", ("D", "", "0")), ("c", "d", ("D", "", "+")),
              ("c", "s", ("D", "s", "+")), ("u", "c", (OV.format("D"), "", "0")), ("d", "c", ("D", "", "−")), ("s", "c", ("D", "s", "−")),
              ("u", "u", ("π", "", "0")), ("d", "d", ("η", "", "")), ("s", "s", ("η′", "", "")), ("c", "c", ("η", "c", ""))]
SU4_B12 = {"uud": [("p", "", "")], "udd": [("n", "", "")], "uus": [("Σ", "", "+")], "uds": [("Σ", "", "0"), ("Λ", "", "")],
           "dds": [("Σ", "", "−")], "uss": [("Ξ", "", "0")], "dss": [("Ξ", "", "−")],
           "uuc": [("Σ", "c", "++")], "udc": [("Σ", "c", "+"), ("Λ", "c", "+")], "ddc": [("Σ", "c", "0")],
           "usc": [("Ξ", "c", "+"), ("Ξ′", "c", "+")], "dsc": [("Ξ", "c", "0"), ("Ξ′", "c", "0")], "ssc": [("Ω", "c", "0")],
           "ucc": [("Ξ", "cc", "++")], "dcc": [("Ξ", "cc", "+")], "scc": [("Ω", "cc", "+")]}
SU4_B32 = {"uuu": ("Δ", "", "++"), "uud": ("Δ", "", "+"), "udd": ("Δ", "", "0"), "ddd": ("Δ", "", "−"),
           "uus": ("Σ*", "", "+"), "uds": ("Σ*", "", "0"), "dds": ("Σ*", "", "−"), "uss": ("Ξ*", "", "0"), "dss": ("Ξ*", "", "−"),
           "sss": ("Ω", "", "−"), "uuc": ("Σ*", "c", "++"), "udc": ("Σ*", "c", "+"), "ddc": ("Σ*", "c", "0"),
           "usc": ("Ξ*", "c", "+"), "dsc": ("Ξ*", "c", "0"), "ssc": ("Ω*", "c", "0"),
           "ucc": ("Ξ*", "cc", "++"), "dcc": ("Ξ*", "cc", "+"), "scc": ("Ω*", "cc", "+"), "ccc": ("Ω", "ccc", "++")}
SU4_UNSEEN = {"dcc", "ucc*", "dcc*", "scc*", "ccc*"}


def su4_states(kind):
    """[(xyz, C, [names], observed)] grouped by position."""
    pos = {}

    def add(xyz, c, name, obs):
        key = tuple(round(v, 4) for v in xyz)
        e = pos.setdefault(key, [xyz, c, [], True])
        e[2].append(name)
        e[3] = e[3] and obs

    if kind == "4":
        for f in "udsc":
            xyz, c = q3(f)
            add(xyz, c, (f, "", ""), True)
    elif kind == "16":
        for q, a, nm in SU4_MESONS:
            xyz, c = q3(q, a)
            add(xyz, c, nm, True)
    elif kind == "20'":
        for k, nms in SU4_B12.items():
            xyz, c = q3(k)
            for nm in nms:
                add(xyz, c, nm, k not in SU4_UNSEEN)
    elif kind == "20":
        for k, nm in SU4_B32.items():
            xyz, c = q3(k)
            add(xyz, c, nm, k + "*" not in SU4_UNSEEN)
    pts = list(pos.values())
    n = sum(len(p[2]) for p in pts)
    g = [sum(p[0][i] * len(p[2]) for p in pts) / n for i in range(3)]
    return [((p[0][0] - g[0], p[0][1] - g[1], p[0][2] - g[2]), p[1], p[2], p[3]) for p in pts]


def draw3d(b, cx, cy, s, states, phi=-28, tilt=20, r=15, fs=30, labels=True, spokes=True):
    ph, th = phi * pi / 180, tilt * pi / 180

    def proj(v):
        x, y, z = v
        xr, yr = x * cos(ph) - y * sin(ph), x * sin(ph) + y * cos(ph)
        up = z * cos(th) + yr * sin(th)
        depth = yr * cos(th) - z * sin(th)
        return cx + s * xr, cy - s * up, depth

    P = [proj(st[0]) for st in states]
    dmin, dmax = min(p[2] for p in P), max(p[2] for p in P)
    for i in range(len(states)):
        for j in range(i + 1, len(states)):
            d = sqrt(sum((states[i][0][k] - states[j][0][k]) ** 2 for k in range(3)))
            if abs(d - 1) < 1e-3:
                centre = len(states[i][2]) > 2 or len(states[j][2]) > 2
                if centre and not spokes:
                    continue
                far = ((P[i][2] + P[j][2]) / 2 - dmin) / (dmax - dmin + 1e-9)
                b.append(f'<line x1="{P[i][0]:.1f}" y1="{P[i][1]:.1f}" x2="{P[j][0]:.1f}" y2="{P[j][1]:.1f}" '
                         f'stroke="#9aa8b6" stroke-width="{3.2 - 1.6 * far:.1f}" stroke-opacity="{0.85 - 0.45 * far + (-0.35 if centre else 0):.2f}"/>')
    order = sorted(range(len(states)), key=lambda i: -P[i][2])
    for i in order:
        (X, Y, dep), (xyz, c, nms, obs) = P[i], states[i]
        far = (dep - dmin) / (dmax - dmin + 1e-9)
        col = CCOL[c]
        rr = r * (1.12 - 0.25 * far)
        op = 1 - 0.35 * far
        if obs:
            b.append(f'<circle cx="{X:.1f}" cy="{Y:.1f}" r="{rr:.1f}" fill="{col}" fill-opacity="{op:.2f}" stroke="#fff" stroke-width="2"/>')
        else:
            b.append(f'<circle cx="{X:.1f}" cy="{Y:.1f}" r="{rr:.1f}" fill="#fff" stroke="{col}" stroke-width="3" stroke-dasharray="5 4"/>')
        for k in range(1, len(nms)):
            b.append(f'<circle cx="{X:.1f}" cy="{Y:.1f}" r="{rr + 8 * k:.1f}" fill="none" stroke="{col}" stroke-width="2.5" stroke-opacity="{op:.2f}"/>')
        if labels:
            lab = " ".join(n[0] + (f'<tspan dy="{0.26 * fs:.1f}" font-size="{0.64 * fs:.1f}">{n[1]}</tspan>' if n[1] else "")
                           + (f'<tspan dy="{-(0.72 if n[1] else 0.42) * fs:.1f}" font-size="{0.64 * fs:.1f}">{n[2]}</tspan>' if n[2] else "")
                           + (f'<tspan dy="{(0.46 if n[1] else 0.42) * fs:.1f}"> </tspan>' if (n[1] or n[2]) else "")
                           for n in nms)
            b.append(text(X + rr + 6 + 8 * (len(nms) - 1), Y - rr - 2, lab, fs, INK if obs else MUTED, "start", 700, HALO))
    return P


def su4_axes(b, x, y, s=70, phi=-28, tilt=20):
    ph, th = phi * pi / 180, tilt * pi / 180
    for (vx, vy, vz), lab in (((1, 0, 0), "I₃"), ((0, 1, 0), "Y"), ((0, 0, 1), "C")):
        xr, yr = vx * cos(ph) - vy * sin(ph), vx * sin(ph) + vy * cos(ph)
        up = vz * cos(th) + yr * sin(th)
        X, Y = x + s * xr, y - s * up
        b.append(arrow(x, y, X, Y, MUTED, 3, 12))
        b.append(text(X + (X - x) * 0.35, Y + (Y - y) * 0.35 + 10, lab, 26, MUTED, "middle", 700))


def su4_gallery():
    """4 (quarks: a tetrahedron) and the pseudoscalar 15 ⊕ 1 (a cuboctahedron around four central states)."""
    W, H = 1800, 860
    b = []
    draw3d(b, 400, 470, 330, su4_states("4"), fs=40, r=24)
    b.append(text(400, 80, "4 : u, d, s, c", 44, INK, "middle", 700))
    b.append(text(400, 128, "a tetrahedron", 30, MUTED, "middle", 700))
    draw3d(b, 1250, 470, 300, su4_states("16"), fs=30, r=17, spokes=False)
    b.append(text(1250, 80, "4 ⊗ " + OV.format("4") + " = 15 ⊕ 1 : mesons 0⁻", 44, INK, "middle", 700))
    b.append(text(1250, 128, "π⁰, η, η′, η<tspan dy='8' font-size='20'>c</tspan><tspan dy='-8'> at the centre</tspan>", 30, MUTED, "middle", 700))
    su4_axes(b, 90, 780)
    for k, (c, lab) in enumerate(((-1, "C = −1"), (0, "C = 0"), (1, "C = +1"))):
        x = 1000 + k * 230
        b.append(f'<circle cx="{x}" cy="{H - 40}" r="14" fill="{CCOL[c]}"/>')
        b.append(text(x + 24, H - 30, lab, 28, INK, "start", 700))
    return page(W, H, "".join(b))


def su4_baryons():
    """The two ground-state baryon 20-plets, sliced into SU(3) layers by charm."""
    W, H = 1800, 900
    b = []
    draw3d(b, 430, 520, 230, su4_states("20'"), fs=27, r=15)
    b.append(text(430, 70, "20′ : baryons ½⁺", 44, INK, "middle", 700))
    b.append(text(430, 116, "8 ⊕ (" + OV.format("3") + " ⊕ 6) ⊕ 3", 32, MUTED, "middle", 700))
    draw3d(b, 1300, 600, 215, su4_states("20"), fs=27, r=15)
    b.append(text(1300, 70, "20 : baryons 3/2⁺", 44, INK, "middle", 700))
    b.append(text(1300, 116, "10 ⊕ 6 ⊕ 3 ⊕ 1", 32, MUTED, "middle", 700))
    su4_axes(b, 90, 820)
    for k, (c, lab) in enumerate(((0, "C = 0"), (1, "C = 1"), (2, "C = 2"), (3, "C = 3"))):
        x = 560 + k * 230
        b.append(f'<circle cx="{x}" cy="{H - 40}" r="14" fill="{CCOL[c]}"/>')
        b.append(text(x + 24, H - 30, lab, 28, INK, "start", 700))
    b.append(f'<circle cx="1530" cy="{H - 40}" r="14" fill="#fff" stroke="{MUTED}" stroke-width="3" stroke-dasharray="5 4"/>')
    b.append(text(1554, H - 30, "not yet seen", 28, MUTED, "start", 700))
    return page(W, H, "".join(b))


# ---------------------------------------------------------------- ½ ⊗ ½ and the CG table

def half_half():
    """½ ⊗ ½: columns 1, 2, 1 peel into 3 + 1; the 4 x 4 matrix becomes 3 x 3 ⊕ 1 x 1."""
    W, H = 1760, 900
    b = []
    u = 100

    def stick(x0, y, n, col):
        for i in range(n):
            b.append(f'<circle cx="{x0 + i * u:.1f}" cy="{y}" r="22" fill="{col}"/>')
        if n > 1:
            b.append(line(x0, y, x0 + (n - 1) * u, y, col, 5))
    stick(80, 160, 2, BLUE)
    b.append(text(130, 100, "j₁ = ½", 36, BLUE, "middle", 700))
    b.append(text(290, 177, "⊗", 58, INK, "middle", 700))
    stick(370, 160, 2, ORANGE)
    b.append(text(420, 100, "j₂ = ½", 36, ORANGE, "middle", 700))
    b.append(text(570, 177, "=", 58, INK, "middle", 700))
    xm = 680
    for i, hgt in enumerate([1, 2, 1]):
        for k in range(hgt):
            b.append(f'<circle cx="{xm + i * u:.1f}" cy="{250 - k * 75}" r="24" fill="{GREEN if k == 0 else PURPLE}"/>')
    b.append(line(xm - 34, 292, xm + 2 * u + 34, 292, AXIS, 3))
    for i, lab in enumerate(("−1", "0", "+1")):
        b.append(text(xm + i * u, 334, lab, 28, MUTED, "middle", 700))
    b.append(text(xm + u, 70, "states per M", 28, MUTED, "middle", 700))
    b.append(text(990, 177, "=", 58, INK, "middle", 700))
    stick(1070, 160, 3, GREEN)
    b.append(text(1170, 100, "S = 1 · triplet", 36, GREEN, "middle", 700))
    b.append(text(1380, 177, "⊕", 58, INK, "middle", 700))
    stick(1470, 160, 1, PURPLE)
    b.append(text(1470, 100, "S = 0 · singlet", 36, PURPLE, "middle", 700))
    b.append(text(880, 410, "2 × 2 = 4 = 3 + 1", 36, INK, "middle", 700))
    c = 66

    def grid(x0, y0, blk, colmap):
        for r_ in range(4):
            for c_ in range(4):
                b.append(f'<rect x="{x0 + c_ * c}" y="{y0 + r_ * c}" width="{c - 5}" height="{c - 5}" rx="5" fill="{colmap.get(blk(r_, c_), "#f6f8fa")}"/>')
    grid(380, 480, lambda r_, c_: "all", {"all": "#9fb1c1"})
    b.append(text(380 + 2 * c, 480 + 4 * c + 50, "↑↑, ↑↓, ↓↑, ↓↓", 30, MUTED, "middle", 700))
    b.append(arrow(720, 480 + 2 * c, 1000, 480 + 2 * c, INK, 4, 22))
    b.append(text(860, 480 + 2 * c - 26, "change of basis", 28, INK, "middle", 700))
    b.append(text(860, 480 + 2 * c + 48, "Clebsch–Gordan", 28, ORANGE, "middle", 700))
    grid(1080, 480, lambda r_, c_: ("A" if r_ < 3 and c_ < 3 else "B" if r_ == 3 and c_ == 3 else "0"),
         {"A": "#7fc79b", "B": "#b79ad8"})
    b.append(text(1080 + 1.5 * c - 6, 480 + 1.5 * c + 14, "D", 44, "#fff", "middle", 700, ""))
    b.append(text(1080 + 1.5 * c + 14, 480 + 1.5 * c - 6, "1", 24, "#fff", "start", 700, ""))
    b.append(text(1080 + 3.5 * c - 6, 480 + 3.5 * c + 10, "D", 30, "#fff", "middle", 700, ""))
    b.append(text(1080 + 3.5 * c + 8, 480 + 3.5 * c - 4, "0", 18, "#fff", "start", 700, ""))
    b.append(text(1080 + 2 * c, 480 + 4 * c + 50, "triplet ⊕ singlet", 30, MUTED, "middle", 700))
    return page(W, H, "".join(b))


def cg_table():
    """Clebsch–Gordan coefficients for ½ × ½ and 1 × ½ in the PDG layout (a square root over every entry)."""
    W, H = 1700, 1070
    b = []
    cw, rh = 124, 66

    def frac(s_):
        sign = "−" if s_.startswith("-") else ""
        return sign + s_.lstrip("-")

    def block(x0, y0, js, M, rows):
        """js: J labels; rows: [(m1, m2, [coefs])]."""
        w = cw * (2 + len(js))
        # header
        b.append(f'<rect x="{x0 + 2 * cw}" y="{y0}" width="{cw * len(js)}" height="{2 * rh}" fill="#eef4f9" stroke="#9fb1c1" stroke-width="2"/>')
        for i, J in enumerate(js):
            X = x0 + (2.5 + i) * cw
            b.append(text(X, y0 + 0.68 * rh, J, 34, BLUE, "middle", 700))
            b.append(text(X, y0 + 1.68 * rh, M, 34, BLUE, "middle", 700))
        for k, (m1, m2, cs) in enumerate(rows):
            Y = y0 + (2 + k) * rh
            b.append(f'<rect x="{x0}" y="{Y}" width="{w}" height="{rh}" fill="#fff" stroke="#9fb1c1" stroke-width="2"/>')
            b.append(text(x0 + 0.5 * cw, Y + 0.68 * rh, m1, 34, ORANGE, "middle", 700))
            b.append(text(x0 + 1.5 * cw, Y + 0.68 * rh, m2, 34, ORANGE, "middle", 700))
            for i, cf in enumerate(cs):
                b.append(text(x0 + (2.5 + i) * cw, Y + 0.68 * rh, frac(cf), 36, INK, "middle", 700))
        return y0 + (2 + len(rows)) * rh

    # ½ × ½
    x, y = 40, 110
    b.append(text(x, 70, "½ × ½", 48, INK, "start", 700))
    y1 = block(x, y, ["1"], "+1", [("+½", "+½", ["1"])])
    y2 = block(x + cw, y1, ["1", "0"], "0", [("+½", "−½", ["1/2", "1/2"]), ("−½", "+½", ["1/2", "-1/2"])])
    block(x + 2 * cw, y2, ["1"], "−1", [("−½", "−½", ["1"])])
    # 1 × ½
    x = 820
    b.append(text(x, 70, "1 × ½", 48, INK, "start", 700))
    y1 = block(x, y, ["3/2"], "+3/2", [("+1", "+½", ["1"])])
    y2 = block(x + cw, y1, ["3/2", "½"], "+½", [("+1", "−½", ["1/3", "2/3"]), ("0", "+½", ["2/3", "-1/3"])])
    y3 = block(x + 2 * cw, y2, ["3/2", "½"], "−½", [("0", "−½", ["2/3", "1/3"]), ("−1", "+½", ["1/3", "-2/3"])])
    block(x + 3 * cw, y3, ["3/2"], "−3/2", [("−1", "−½", ["1"])])
    b.append(text(60, H - 160, "√ over every entry:", 32, INK, "start", 700))
    b.append(text(60, H - 115, "−1/3 means −√(1/3)", 32, INK, "start", 700))
    b.append(text(60, H - 60, "columns J, M · rows m₁, m₂", 26, MUTED, "start", 700))
    b.append(text(60, H - 22, "PDG layout, Condon–Shortley", 26, MUTED, "start", 700))
    return page(W, H, "".join(b))


# ---------------------------------------------------------------- isospin with quark pictures

def iso_axis(b, x0, y, u, vals, lab="I₃"):
    b.append(line(x0 + vals[0] * u - 60, y, x0 + vals[-1] * u + 60, y, AXIS, 3))
    for v in vals:
        t = {0.5: "+½", -0.5: "−½", 1.5: "+3/2", -1.5: "−3/2", 1: "+1", -1: "−1", 0: "0"}[v]
        b.append(text(x0 + v * u, y + 38, t, 28, MUTED, "middle", 700))
    b.append(text(x0 + vals[0] * u - 80, y + 10, lab, 30, MUTED, "end", 700))


def flavour_vector():
    """Flavour space of one light quark: u = (1, 0), d = (0, 1), a rotation gives a bit of u and a bit of d."""
    W, H = 1240, 820
    b = []
    ox, oy, R = 300, 640, 460
    b.append(arrow(ox - 30, oy, ox + R + 90, oy, AXIS, 3, 16))
    b.append(arrow(ox, oy + 30, ox, oy - R - 90, AXIS, 3, 16))
    b.append(f'<path d="M{ox + R},{oy} A{R},{R} 0 0 0 {ox},{oy - R}" fill="none" stroke="#d7e3eb" stroke-width="3" stroke-dasharray="8 7"/>')
    b.append(arrow(ox, oy, ox + R - 40, oy, BLUE, 7, 24))
    b.append(quark(ox + R, oy, 38, "u", "r"))
    b.append(text(ox + R, oy + 82, "u = (1, 0)", 34, INK, "middle", 700))
    b.append(arrow(ox, oy, ox, oy - R + 40, BLUE, 7, 24))
    b.append(quark(ox, oy - R, 38, "d", "g"))
    b.append(text(ox - 56, oy - R + 12, "d = (0, 1)", 34, INK, "end", 700))
    th = radians(32)
    X, Y = ox + R * cos(th), oy - R * sin(th)
    b.append(arrow(ox, oy, ox + (R - 42) * cos(th), oy - (R - 42) * sin(th), ORANGE, 7, 24))
    b.append(quark(X, Y, 38, "q", "k"))
    b.append(text(X + 50, Y - 40, "cos(θ/2) u + sin(θ/2) d", 34, ORANGE, "start", 700, HALO))
    b.append(f'<path d="M{ox + 140},{oy} A140,140 0 0 0 {ox + 140 * cos(th):.1f},{oy - 140 * sin(th):.1f}" fill="none" stroke="{ORANGE}" stroke-width="3"/>')
    b.append(text(ox + 165, oy - 36, "θ/2", 34, ORANGE, "start", 700))
    return page(W, H, "".join(b))


def isospin_multiplets():
    """Isospin multiplets on the I3 axis: quarks, nucleons, pions."""
    W, H = 1500, 860
    b = []
    x0, u = 820, 300
    rows = [(150, "I = ½", [(-0.5, "q", ("d", "g"), "d"), (0.5, "q", ("u", "r"), "u")]),
            (420, "I = ½", [(-0.5, "h", B("udd"), "n"), (0.5, "h", B("uud"), "p")]),
            (690, "I = 1", [(-1, "h", M("d", "u", "r"), "π⁻"), (0, "h", [("q", "k"), ("q", "k", True)], "π⁰"), (1, "h", M("u", "d", "g"), "π⁺")])]
    for y, lab, items in rows:
        b.append(text(60, y + 12, lab, 40, ORANGE, "start", 700))
        for v, kind, q, name in items:
            X = x0 + v * u
            if kind == "q":
                b.append(quark(X, y, 40, q[0], q[1]))
            else:
                b.append(hadron(X, y, 82, q))
            b.append(text(X + (60 if kind == "q" else 100), y - 40, name, 36, INK, "start", 700, HALO))
        b.append(line(x0 - 1.25 * u, y + 110, x0 + 1.25 * u, y + 110, "#eef1f4", 2))
    iso_axis(b, x0, 820, u, [-1, -0.5, 0, 0.5, 1])
    return page(W, H, "".join(b))


def diquarks():
    """½ ⊗ ½ = 1 ⊕ 0 for two light quarks: the triplet (bad) and the singlet (good) diquark."""
    W, H = 1800, 820
    b = []
    x0, u = 560, 330
    y = 270
    trip = [(-1, [("d", "r"), ("d", "g")], "dd"), (0, [("u", "r"), ("d", "g")], "(ud + du)/√2"), (1, [("u", "r"), ("u", "g")], "uu")]
    for v, q, lab in trip:
        X = x0 + v * u
        b.append(hadron(X, y, 100, q))
        b.append(text(X, y + 150, lab, 34, INK, "middle", 700))
    b.append(line(x0 - u, y, x0 + u, y, GREEN, 0))
    b.append(text(x0, 80, "I = 1 · symmetric · 3 states", 40, GREEN, "middle", 700))
    b.append(text(x0, 124, "“bad” diquark (with spin 1): Σc", 30, MUTED, "middle", 700))
    xs = 1520
    b.append(text(1180, y + 20, "⊕", 64, INK, "middle", 700))
    b.append(hadron(xs, y, 100, [("u", "r"), ("d", "g")], glow=True))
    b.append(text(xs, y + 150, "(ud − du)/√2", 34, INK, "middle", 700))
    b.append(text(xs, 80, "I = 0 · antisymmetric", 40, PURPLE, "middle", 700))
    b.append(text(xs, 124, "“good” diquark (with spin 0): Λc", 30, MUTED, "middle", 700))
    iso_axis(b, x0, 560, u, [-1, 0, 1])
    b.append(text(xs, 598, "0", 28, MUTED, "middle", 700))
    b.append(line(xs - 60, 560, xs + 60, 560, AXIS, 3))
    b.append(text(W / 2, 720, "2 × 2 = 3 + 1, exactly like two spins", 38, INK, "middle", 700))
    return page(W, H, "".join(b))


def iso_baryons():
    """½ ⊗ ½ ⊗ ½ = 3/2 ⊕ ½ ⊕ ½: the Δ quartet and the nucleon doublet."""
    W, H = 1800, 860
    b = []
    x0, u = 900, 300
    for v, q, nm in ((-1.5, "ddd", "Δ⁻"), (-0.5, "udd", "Δ⁰"), (0.5, "uud", "Δ⁺"), (1.5, "uuu", "Δ⁺⁺")):
        X = x0 + v * u
        b.append(hadron(X, 220, 95, B(q)))
        b.append(text(X + 110, 170, nm, 38, INK, "start", 700, HALO))
    b.append(text(60, 232, "I = 3/2", 40, GREEN, "start", 700))
    b.append(text(x0, 360, "symmetric · Δ(1232)", 30, MUTED, "middle", 700))
    for v, q, nm in ((-0.5, "udd", "n"), (0.5, "uud", "p")):
        X = x0 + v * u
        b.append(hadron(X, 520, 95, B(q)))
        b.append(text(X + 110, 470, nm, 38, INK, "start", 700, HALO))
    b.append(text(60, 532, "I = ½", 40, PURPLE, "start", 700))
    b.append(text(x0, 660, "mixed symmetry, appears twice: N(939)", 30, MUTED, "middle", 700))
    iso_axis(b, x0, 750, u, [-1.5, -0.5, 0.5, 1.5])
    return page(W, H, "".join(b))


def iso_antiquarks():
    """Quark doublet (d, u) and antiquark doublet (ū, −d̄) on the I3 axis."""
    W, H = 1300, 640
    b = []
    x0, u = 760, 420
    for v, f, col, lab in ((-0.5, "d", "g", "d = (0, 1)"), (0.5, "u", "r", "u = (1, 0)")):
        b.append(quark(x0 + v * u, 150, 46, f, col))
        b.append(text(x0 + v * u, 240, lab, 32, INK, "middle", 700))
    for v, f, col, lab in ((-0.5, "u", "c", "ū = (0, 1)"), (0.5, "d", "m", "−d̄ = (1, 0)")):
        b.append(quark(x0 + v * u, 360, 46, f, col, anti=True))
        b.append(text(x0 + v * u, 450, lab, 32, INK, "middle", 700))
    b.append(text(60, 162, "quarks", 38, BLUE, "start", 700))
    b.append(text(60, 372, "antiquarks", 38, ORANGE, "start", 700))
    iso_axis(b, x0, 560, u, [-0.5, 0.5])
    return page(W, H, "".join(b))


def iso_mesons():
    """Quark ⊗ antiquark: the pion triplet and the isospin singlet."""
    W, H = 1800, 800
    b = []
    x0, u = 560, 330
    y = 260
    for v, q, nm, lab in ((-1, M("d", "u", "r"), "π⁻", "dū"), (0, [("q", "k"), ("q", "k", True)], "π⁰", "(uū − dd̄)/√2"), (1, M("u", "d", "g"), "π⁺", "−ud̄")):
        X = x0 + v * u
        b.append(hadron(X, y, 100, q))
        b.append(text(X + 116, y - 60, nm, 40, INK, "start", 700, HALO))
        b.append(text(X, y + 150, lab, 34, INK, "middle", 700))
    b.append(text(x0, 80, "I = 1 · triplet", 40, GREEN, "middle", 700))
    xs = 1520
    b.append(text(1180, y + 20, "⊕", 64, INK, "middle", 700))
    b.append(hadron(xs, y, 100, [("q", "k"), ("q", "k", True)]))
    b.append(text(xs, y + 150, "(uū + dd̄)/√2", 34, INK, "middle", 700))
    b.append(text(xs, 80, "I = 0 · singlet", 40, PURPLE, "middle", 700))
    b.append(text(xs, 124, "η, ω (mixed with ss̄)", 30, MUTED, "middle", 700))
    iso_axis(b, x0, 560, u, [-1, 0, 1])
    b.append(line(xs - 60, 560, xs + 60, 560, AXIS, 3))
    b.append(text(xs, 598, "0", 28, MUTED, "middle", 700))
    b.append(text(W / 2, 710, "2 × 2 = 3 + 1 again: the same Clebsch–Gordan numbers as two spins", 38, INK, "middle", 700))
    return page(W, H, "".join(b))


# ---------------------------------------------------------------- multiplets: same mass; Δ puzzle; Ω story

def sigmac_multiplet():
    """Σc triplet: I± move along the line, masses equal; the middle dot written in the product basis; Λc beside it."""
    W, H = 1800, 1000
    b = []
    y, R = 250, 92
    xs = {-1: 300, 0: 760, 1: 1220}
    data = {-1: ("0", "ddc", "2453.8"), 0: ("+", "udc", "2452.7"), 1: ("++", "uuc", "2454.0")}
    b.append(line(xs[-1], y, xs[1], y, "#cfe8d8", 26))
    for v, (ch, fl, m) in data.items():
        X = xs[v]
        b.append(hadron(X, y, R, B(fl)))
        b.append(hname(X + 0.72 * R, y - 0.85 * R, "Σ", "c", ch, 38, INK, "start"))
        b.append(text(X, y + R + 50, f"{m} MeV", 32, INK, "middle", 700))
    for a_, c_ in ((-1, 0), (0, 1)):
        xa, xc = xs[a_] + R + 20, xs[c_] - R - 20
        b.append(f'<path d="M{xa},{y - 40} Q{(xa + xc) / 2},{y - 130} {xc},{y - 40}" fill="none" stroke="{GREEN}" stroke-width="4"/>')
        b.append(arrow(xc - 30, y - 62, xc, y - 40, GREEN, 4, 18))
        b.append(text((xa + xc) / 2, y - 112, "I₊", 34, GREEN, "middle", 700))
        b.append(f'<path d="M{xc},{y + 40} Q{(xa + xc) / 2},{y + 130} {xa},{y + 40}" fill="none" stroke="{GREEN}" stroke-width="4"/>')
        b.append(arrow(xa + 30, y + 62, xa, y + 40, GREEN, 4, 18))
        b.append(text((xa + xc) / 2, y + 112 + 26, "I₋", 34, GREEN, "middle", 700))
    b.append(text(760, 50, "I = 1 · one multiplet · the strong force cannot tell them apart", 34, GREEN, "middle", 700))
    # Λc
    b.append(hadron(1610, y, R, B("udc"), glow=True))
    b.append(hname(1610 + 0.72 * R, y - 0.85 * R, "Λ", "c", "+", 38, INK, "start"))
    b.append(text(1610, y + R + 50, "2286.5 MeV", 32, PURPLE, "middle", 700))
    b.append(text(1610, 50, "I = 0", 34, PURPLE, "middle", 700))
    # expansions in the product basis
    r = 62

    def row(yy, name, sign, col):
        b.append(hname(70, yy + 14, name[0], "c", name[1], 40, col, "start"))
        b.append(text(200, yy + 14, "=", 44, INK, "middle", 700))
        b.append(text(280, yy + 14, "1/√2", 36, INK, "middle", 700))
        b.append(hadron(420, yy, r, B("udc")))
        b.append(text(540, yy + 14, sign, 48, INK, "middle", 700))
        b.append(text(620, yy + 14, "1/√2", 36, INK, "middle", 700))
        b.append(hadron(760, yy, r, B("duc")))
    row(620, ("Σ", "+"), "+", GREEN)
    row(820, ("Λ", "+"), "−", PURPLE)
    b.append(text(900, 600, "the middle dot is a combination", 32, INK, "start", 700))
    b.append(text(900, 640, "of the old product states u d c and d u c", 32, INK, "start", 700))
    b.append(text(900, 800, "same quarks, the other combination:", 32, INK, "start", 700))
    b.append(text(900, 840, "another multiplet, another mass", 32, PURPLE, "start", 700))
    b.append(text(W / 2, 970, "masses: PDG 2024", 24, MUTED, "middle", 700))
    return page(W, H, "".join(b))


def decuplet_1962():
    """The decuplet as known in 1962: nine states, an empty corner; flat rows, equal steps."""
    W, H = 1600, 1120
    s = 300
    P = L16.weight_xy(650, 440, s)
    b = []
    tri = [P(-1.5, 1), P(1.5, 1), P(0, -2)]
    b.append(f'<polygon points="{" ".join(f"{x:.1f},{y:.1f}" for x, y in tri)}" fill="#f4f7fa" stroke="{INK}" stroke-width="3" stroke-dasharray="0"/>')
    R = 72
    rows = [(1, [(-1.5, "Δ", "−", "ddd"), (-0.5, "Δ", "0", "udd"), (0.5, "Δ", "+", "uud"), (1.5, "Δ", "++", "uuu")], "1232", "1952"),
            (0, [(-1, "Σ*", "−", "dds"), (0, "Σ*", "0", "uds"), (1, "Σ*", "+", "uus")], "1385", "1960"),
            (-1, [(-0.5, "Ξ*", "−", "dss"), (0.5, "Ξ*", "0", "uss")], "1533", "1962")]
    xm = 1300
    ys = []
    for Y, items, m, yr in rows:
        for i3, base, ch, fl in items:
            x, yy = P(i3, Y)
            b.append(hadron(x, yy, R, B(fl)))
            b.append(hname(x + R * 0.72, yy - R * 0.82, base, "", ch, 32, INK, "start"))
        _, yy = P(0, Y)
        ys.append(yy)
        b.append(line(xm - 40, yy, xm + 40, yy, BLUE, 5))
        b.append(text(xm + 60, yy + 11, f"{m} MeV", 32, BLUE, "start", 700))
        b.append(text(xm + 60, yy + 46, f"found {yr}", 24, MUTED, "start", 700))
    x, yy = P(0, -2)
    ys.append(yy)
    b.append(f'<circle cx="{x:.1f}" cy="{yy:.1f}" r="{R}" fill="#fff" stroke="{ORANGE}" stroke-width="4" stroke-dasharray="12 9"/>')
    b.append(text(x, yy + 26, "?", 76, ORANGE, "middle", 700))
    b.append(line(xm - 40, yy, xm + 40, yy, ORANGE, 5))
    b.append(text(xm + 60, yy + 11, "? MeV", 32, ORANGE, "start", 700))
    for k, st in enumerate(("+153", "+148", "+ ?")):
        b.append(text(xm - 60, (ys[k] + ys[k + 1]) / 2 + 10, st, 30, ORANGE if k == 2 else MUTED, "end", 700))
    b.append(text(xm - 40, 50, "mass of the row", 28, MUTED, "start", 700))
    b.append(text(60, ys[0] - 80, "Y", 30, MUTED, "start", 700))
    for Y, yy in zip((1, 0, -1, -2), ys):
        b.append(text(60, yy + 10, f"{Y:+d}" if Y else "0", 28, MUTED, "start", 700))
    b.append(text(60, H - 30, "the decuplet in July 1962", 30, INK, "start", 700))
    return page(W, H, "".join(b))


def omega_thresholds():
    """Mass scale: strong decays of an S = −3 baryon need ΞK̄ (> 1800 MeV); weak ΔS = 1 channels lie below."""
    W, H = 1500, 940
    b = []

    def Y(m):
        return 860 - (m - 1350) * 0.86
    b.append(line(150, Y(1350), 150, Y(2150), AXIS, 3))
    for m in range(1400, 2201, 100):
        b.append(line(140, Y(m), 160, Y(m), AXIS, 3))
        b.append(text(125, Y(m) + 10, str(m), 26, MUTED, "end", 700))
    b.append(text(125, Y(2150) - 40, "MeV", 26, MUTED, "end", 700))
    # strong channels (S = −3)
    b.append(text(560, 60, "strong: keeps S = −3", 34, RED, "middle", 700))
    for m, lab in ((1809, "Ξ " + OV.format("K") + "  1809"), (2103, "Λ " + OV.format("K") + " " + OV.format("K") + "  2103")):
        b.append(line(380, Y(m), 740, Y(m), RED, 5))
        b.append(text(760, Y(m) + 11, lab, 30, RED, "start", 700))
    # weak channels (S = −2)
    b.append(text(1200, Y(1700) - 6 if False else 60, "weak: changes S by 1", 34, GREEN, "middle", 700))
    for m, lab in ((1609, "Λ K⁻"), (1455, "Ξ⁰ π⁻")):
        b.append(line(1010, Y(m), 1290, Y(m), GREEN, 5))
        b.append(text(1300, Y(m) + 11, f"{lab}", 30, GREEN, "start", 700))
        b.append(text(1300, Y(m) + 44, f"{m}", 24, GREEN, "start", 700))
    # Ω level
    yo = Y(1672)
    b.append(line(190, yo, 1330, yo, ORANGE, 7))
    b.append(text(200, yo + 46, "Ω⁻  ≈ 1680 predicted · 1672 today", 32, ORANGE, "start", 700, HALO))
    b.append(text(560, (yo + Y(1809)) / 2 + 12, "↑ too heavy: closed", 30, RED, "middle", 700, HALO))
    b.append(arrow(1150, yo + 10, 1150, Y(1609) - 10, GREEN, 5, 22))
    b.append(arrow(1080, yo + 10, 1080, Y(1455) - 10, GREEN, 5, 22))
    b.append(text(1180, Y(1530), "open", 30, GREEN, "start", 700))
    return page(W, H, "".join(b))


def pauli_puzzle(colour=False):
    """Lithium puts its third electron in 2s; the Δ⁺⁺ puts three u↑ in its lowest level. With colour the quarks differ."""
    W, H = 1700, 820
    b = []
    if colour:
        b.append('<g transform="translate(-900,0)">')
    # lithium
    b.append(text(380, 70, "lithium: 3 electrons", 36, INK, "middle", 700))
    for yy, lab in ((620, "1s"), (330, "2s")):
        b.append(line(200, yy, 560, yy, INK, 5))
        b.append(text(180, yy + 12, lab, 32, MUTED, "end", 700))
    for x, sp, yy in ((330, 1, 620), (430, -1, 620), (380, 1, 330)):
        b.append(f'<circle cx="{x}" cy="{yy - 50}" r="26" fill="#86bdf3" stroke="#1f5aa3" stroke-width="3"/>')
        b.append(text(x, yy - 40, "e", 30, "#fff", "middle", 700))
        y0, y1 = (yy - 20, yy - 82) if sp > 0 else (yy - 82, yy - 20)
        b.append(arrow(x + 40, y0, x + 40, y1, INK, 4, 14))
    b.append(text(380, 720, "the third one must go up", 30, MUTED, "middle", 700))
    b.append(line(850, 120, 850, 740, "#e3e8ed", 3))
    # Δ++
    b.append(text(1280, 70, "Δ⁺⁺: 3 u quarks, J = 3/2", 36, INK, "middle", 700))
    b.append(line(1000, 620, 1560, 620, INK, 5))
    b.append(text(1580, 632, "L = 0", 30, MUTED, "start", 700))
    cols = "rgb" if colour else "kkk"
    for k, x in enumerate((1130, 1280, 1430)):
        b.append(quark(x, 545, 48, "u", cols[k], spin=1))
    if colour:
        b.append(f'<path d="M1130,470 Q1205,380 1280,470" fill="none" stroke="{ORANGE}" stroke-width="4"/>')
        b.append(arrow(1250, 445, 1280, 470, ORANGE, 4, 16))
        b.append(arrow(1160, 445, 1130, 470, ORANGE, 4, 16))
        b.append(text(1205, 380, "swap → −1 from colour", 30, ORANGE, "middle", 700, HALO))
        b.append(text(1280, 720, "the quarks are no longer identical", 30, GREEN, "middle", 700))
    else:
        b.append(f'<path d="M1130,470 Q1205,380 1280,470" fill="none" stroke="{RED}" stroke-width="4"/>')
        b.append(arrow(1250, 445, 1280, 470, RED, 4, 16))
        b.append(arrow(1160, 445, 1130, 470, RED, 4, 16))
        b.append(text(1205, 380, "swap → the same state (+1)", 30, RED, "middle", 700, HALO))
        b.append(text(1280, 720, "all three in the same state ?!", 30, RED, "middle", 700))
    if colour:
        b.append("</g>")
        return page(800, H, "".join(b))
    return page(W, H, "".join(b))


FIGS = {
    "title-zoo": title_zoo, "su2-sticks": su2_sticks, "stick-product": stick_product,
    "su3-gallery": su3_gallery, "su3-lines": su3_lines, "product-3x3": product_3x3, "chain-333": chain_333,
    "vector-nonet": vector_nonet, "pion-proton": pion_proton, "beamline": beamline,
    "omega-event": omega_event, "omega-chain": omega_chain,
    "meson-classes": meson_classes, "baryon-classes": baryon_classes,
    "hypercharge": hypercharge, "sigmac-multiplet": sigmac_multiplet, "decuplet-1962": decuplet_1962,
    "omega-thresholds": omega_thresholds, "pauli-puzzle": pauli_puzzle, "colour-label": lambda: pauli_puzzle(True), "half-half": half_half, "cg-table": cg_table, "flavour-vector": flavour_vector,
    "isospin-multiplets": isospin_multiplets, "diquarks": diquarks, "iso-baryons": iso_baryons, "iso-antiquarks": iso_antiquarks, "iso-mesons": iso_mesons, "spin-ladder": spin_ladder, "su4-gallery": su4_gallery, "su4-baryons": su4_baryons,
    # drawn in Lecture 16's script, used here
    "su3-triplets": L16.su3_triplets, "nonet": L16.nonet,
    "decuplet": decuplet, "octet": octet, "delta-pp": delta_pp, "proton-spin": proton_spin,
}

if __name__ == "__main__":
    for (p, q), d in (((1, 1), 8), ((3, 0), 10), ((2, 2), 27), ((1, 2), 15), ((2, 0), 6)):
        assert sum(weights(p, q).values()) == d == dim(p, q), (p, q)
    for k, d in (("4", 4), ("16", 16), ("20'", 20), ("20", 20)):
        assert sum(len(st[2]) for st in su4_states(k)) == d, k
    OUT.mkdir(exist_ok=True)
    for name, fn in FIGS.items():
        (OUT / f"{name}.svg").write_text(fn())
        print("wrote", name)
