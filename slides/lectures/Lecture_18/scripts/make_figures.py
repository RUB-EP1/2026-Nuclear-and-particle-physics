"""Original teaching figures for Lecture 18 (QCD), plain SVG.

Run from the repository root:
    python3 slides/lectures/Lecture_18/scripts/make_figures.py
No dependencies. Drawing helpers from Lectures 16 and 17.
"""
import importlib.util
from math import log, log10, pi, sqrt
from pathlib import Path

HERE = Path(__file__).resolve().parent
_spec = importlib.util.spec_from_file_location("l17_figures", HERE.parents[1] / "Lecture_17" / "scripts" / "make_figures.py")
L17 = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(L17)
L16 = L17.L16
page, text, line, arrow, quark, hadron, hname, HALO = L17.page, L17.text, L17.line, L17.arrow, L17.quark, L17.hadron, L17.hname, L17.HALO
BLUE, ORANGE, RED, GREEN, MUTED, INK = L17.BLUE, L17.ORANGE, L17.RED, L17.GREEN, L17.MUTED, L17.INK
OUT = HERE.parent / "figures"
DATA = HERE.parent / "data"
FONTF = "Helvetica Neue,Helvetica,Arial,sans-serif"
SUBT = "<tspan baseline-shift='sub' font-size='70%'>{}</tspan>"


def ylabel(x, y, s, size=32):
    return (f'<text x="{x}" y="{y}" font-family="{FONTF}" font-size="{size}" font-weight="700" fill="{INK}" '
            f'text-anchor="middle" transform="rotate(-90 {x} {y})">{s}</text>')


# ---------------------------------------------------------------- colour

def colour_octet():
    """Colour triplet, and 3 ⊗ 3̄ = 8 ⊕ 1 with the gluon colour labels."""
    W, H = 1800, 860
    b = []
    s = 300
    P = lambda i3, y, cx, cy: (cx + s * i3, cy - s * y * sqrt(3) / 2)
    # triplet
    cx, cy = 260, 430
    for col, (i3, y) in (("r", (0.5, 1 / 3)), ("g", (-0.5, 1 / 3)), ("b", (0, -2 / 3))):
        x, yy = P(i3, y, cx, cy)
        b.append(quark(x, yy, 44, "q", col))
    b.append(text(cx, 120, "quark: 3 colours", 34, INK, "middle", 700))
    b.append(text(cx, 790, "exact SU(3): no colour is special", 26, MUTED, "middle", 700))
    # octet
    cx, cy = 1030, 450
    hexp = [P(0.5, 1, cx, cy), P(1, 0, cx, cy), P(0.5, -1, cx, cy), P(-0.5, -1, cx, cy), P(-1, 0, cx, cy), P(-0.5, 1, cx, cy)]
    b.append(f'<polygon points="{" ".join(f"{x:.1f},{y:.1f}" for x, y in hexp)}" fill="#f4f7fa" stroke="{INK}" stroke-width="3"/>')
    outer = [((0.5, 1), "r", "b"), ((-0.5, 1), "g", "b"), ((1, 0), "r", "g"), ((-1, 0), "g", "r"),
             ((0.5, -1), "b", "g"), ((-0.5, -1), "b", "r")]
    # anticolour: anti-r = c, anti-g = m, anti-b = y
    for (i3, y), c1, c2 in outer:
        x, yy = P(i3, y, cx, cy)
        b.append(hadron(x, yy, 70, [("", c1), ("", L16.ANTI[c2], True)]))
    x, yy = P(0, 0, cx, cy)
    b.append(text(x, yy - 20, "(rr̄ − gḡ)/√2", 30, INK, "middle", 700, HALO))
    b.append(text(x, yy + 30, "(rr̄ + gḡ − 2bb̄)/√6", 30, INK, "middle", 700, HALO))
    b.append(text(cx, 70, "8 gluons: colour + anticolour", 34, INK, "middle", 700))
    b.append(text(cx, 830, "a gluon carries colour: gluons couple to gluons", 26, MUTED, "middle", 700))
    # singlet
    cx = 1650
    b.append(text(1465, cy + 16, "⊕", 60, INK, "middle", 700))
    b.append(f'<circle cx="{cx}" cy="{cy}" r="16" fill="{ORANGE}"/>')
    b.append(text(cx, cy - 50, "1", 52, ORANGE, "middle", 700))
    b.append(text(cx, cy + 70, "(rr̄ + gḡ + bb̄)/√3", 28, ORANGE, "middle", 700))
    b.append(text(cx, cy + 115, "colourless:", 26, MUTED, "middle", 700))
    b.append(text(cx, cy + 150, "not a gluon,", 26, MUTED, "middle", 700))
    b.append(text(cx, cy + 185, "but every meson", 26, MUTED, "middle", 700))
    return page(W, H, "".join(b))


def read_r():
    rows = []
    for ln in (DATA / "rpp2022-hadronicrpp_page1001.dat").read_text().splitlines():
        if ln.startswith("*") or not ln.strip():
            continue
        p = ln.split()
        try:
            rows.append((float(p[0]), float(p[3]), float(p[4])))
        except (ValueError, IndexError):
            continue
    return rows


def r_ratio():
    W, H = 1600, 900
    x0, x1, y0, y1 = 150, 1550, 790, 60
    lmin, lmax, ymax = log10(1.0), log10(60.0), 6.0
    X = lambda v: x0 + (log10(v) - lmin) / (lmax - lmin) * (x1 - x0)
    Y = lambda v: y0 - v / ymax * (y0 - y1)
    b = []
    for v in range(0, 7):
        b.append(line(x0, Y(v), x1, Y(v), "#eef1f4", 2))
        b.append(text(x0 - 16, Y(v) + 10, str(v), 28, MUTED, "end"))
    for v in (1, 2, 3, 5, 10, 20, 30, 50):
        b.append(line(X(v), y0, X(v), y0 + 10, MUTED, 2))
        b.append(text(X(v), y0 + 44, str(v), 28, MUTED, "middle"))
    b.append(line(x0, y0, x1, y0, INK, 3))
    b.append(line(x0, y0, x0, y1, INK, 3))
    b.append(text((x0 + x1) / 2, H - 14, "√s  [GeV]", 32, INK, "middle", 700))
    b.append(ylabel(46, (y0 + y1) / 2, "R = σ(e⁺e⁻→hadrons) / σ(e⁺e⁻→μ⁺μ⁻)", 30))
    for w, r, e in read_r():
        if not (1.0 <= w <= 60) or r > ymax:
            continue
        if e > 0:
            b.append(line(X(w), Y(min(ymax, r + e)), X(w), Y(max(0, r - e)), "#9fb1c1", 1.2))
        b.append(f'<circle cx="{X(w):.1f}" cy="{Y(r):.1f}" r="3.5" fill="{INK}" opacity=".7"/>')
    # quark-model steps, with and without colour
    steps = [(1.0, 3.7, 2 / 3, "uds"), (3.7, 10.5, 10 / 9, "udsc"), (10.5, 60, 11 / 9, "udscb")]
    for a, c, sumq2, lab in steps:
        for nc, col, dash in ((3, BLUE, None), (1, RED, "12 8")):
            v = nc * sumq2 * (1.05 if nc == 3 else 1.0)
            b.append(line(X(a), Y(v), X(c), Y(v), col, 6 if nc == 3 else 4, dash))
    b.append(text(X(2.4), Y(2.1) - 46, "3 · Σe² = 2", 30, BLUE, "middle", 700, HALO))
    b.append(text(X(6.0), Y(3.5) - 18, "10/3", 30, BLUE, "middle", 700, HALO))
    b.append(text(X(25), Y(3.85) - 18, "11/3", 30, BLUE, "middle", 700, HALO))
    b.append(text(X(25), Y(1.22) + 46, "one colour: 11/9", 30, RED, "middle", 700, HALO))
    b.append(text(x1, Y(5.6), "N_c = 3 (blue, with the α_s/π correction) fits; N_c = 1 (red) does not", 26, INK, "end", 700))
    b.append(text(X(3.3), Y(5.0), "cc̄ threshold", 24, MUTED, "middle"))
    b.append(text(X(10.0), Y(5.0), "bb̄ threshold", 24, MUTED, "middle"))
    b.append(text(x1, Y(0.25), "data: PDG compilation", 24, MUTED, "end"))
    return page(W, H, "".join(b))


def alpha_s():
    """One-loop running of alpha_s from alpha_s(M_Z) = 0.118 with n_f thresholds at m_c, m_b (illustrative)."""
    W, H = 1500, 900
    x0, x1, y0, y1 = 150, 1450, 790, 60
    lmin, lmax, ymax = log10(1.0), log10(1000.0), 0.5
    X = lambda v: x0 + (log10(v) - lmin) / (lmax - lmin) * (x1 - x0)
    Y = lambda v: y0 - v / ymax * (y0 - y1)
    b = []
    for v in (0, 0.1, 0.2, 0.3, 0.4, 0.5):
        b.append(line(x0, Y(v), x1, Y(v), "#eef1f4", 2))
        b.append(text(x0 - 16, Y(v) + 10, f"{v:.1f}", 28, MUTED, "end"))
    for v in (1, 2, 5, 10, 20, 50, 100, 200, 500, 1000):
        b.append(line(X(v), y0, X(v), y0 + 10, MUTED, 2))
        b.append(text(X(v), y0 + 44, str(v), 28, MUTED, "middle"))
    b.append(line(x0, y0, x1, y0, INK, 3))
    b.append(line(x0, y0, x0, y1, INK, 3))
    b.append(text((x0 + x1) / 2, H - 14, "Q  [GeV]", 32, INK, "middle", 700))
    b.append(ylabel(50, (y0 + y1) / 2, "α" + SUBT.format("s") + "(Q)"))
    MZ, aZ = 91.19, 0.118

    def run(a0, mu0, mu, nf):
        b0 = 11 - 2 * nf / 3
        return a0 / (1 + a0 * b0 / (4 * pi) * log(mu ** 2 / mu0 ** 2))
    a_b = run(aZ, MZ, 4.18, 5)       # down to m_b with 5 flavours
    a_c = run(a_b, 4.18, 1.27, 4)    # down to m_c with 4 flavours

    def alpha(q):
        if q >= 4.18:
            return run(aZ, MZ, q, 5)
        if q >= 1.27:
            return run(a_b, 4.18, q, 4)
        return run(a_c, 1.27, q, 3)
    pts = []
    q = 1.2
    while q <= 1000:
        a = alpha(q)
        if a < ymax:
            pts.append((X(q), Y(a)))
        q *= 1.02
    d = "M" + " L".join(f"{x:.1f},{y:.1f}" for x, y in pts)
    b.append(f'<path d="{d}" fill="none" stroke="{BLUE}" stroke-width="6"/>')
    b.append(f'<circle cx="{X(MZ):.1f}" cy="{Y(aZ):.1f}" r="10" fill="{ORANGE}"/>')
    b.append(text(X(MZ) + 18, Y(aZ) - 22, "α" + SUBT.format("s") + "(M" + SUBT.format("Z") + ") = 0.118", 30, ORANGE, "start", 700, HALO))
    b.append(text(X(1.6), Y(0.46), "strong: hadrons, confinement", 30, RED, "start", 700, HALO))
    b.append(text(X(150), Y(0.2), "weak: quarks almost free", 30, GREEN, "start", 700, HALO))
    b.append(text(X(150), Y(0.165), "(asymptotic freedom)", 28, GREEN, "start", 400, HALO))
    b.append(text(x1, Y(0.48), "one loop, β₀ = 11 − 2n" + SUBT.format("f") + "/3", 26, MUTED, "end", 700))
    return page(W, H, "".join(b))


def screening():
    """QED screening versus QCD antiscreening, as a sketch of the effective charge versus distance."""
    W, H = 1600, 640
    b = []
    for k, (title, col, sign) in enumerate((("QED: e⁺e⁻ pairs screen", BLUE, +1), ("QCD: gluons antiscreen", RED, -1))):
        cx = 400 + 800 * k
        cy = 330
        b.append(text(cx, 60, title, 36, col, "middle", 700))
        b.append(quark(cx, cy, 40, "e" if k == 0 else "q", "b" if k == 0 else "r"))
        for i in range(10):
            from math import cos, sin
            a = 2 * pi * i / 10
            r = 140
            x, y = cx + r * cos(a), cy + r * sin(a)
            # dipoles pointing towards (QED) or away from (QCD) the charge
            ux, uy = cos(a), sin(a)
            plus = (x + sign * 22 * ux, y + sign * 22 * uy)
            minus = (x - sign * 22 * ux, y - sign * 22 * uy)
            b.append(line(minus[0], minus[1], plus[0], plus[1], "#b5c1cc", 3))
            b.append(f'<circle cx="{minus[0]:.1f}" cy="{minus[1]:.1f}" r="12" fill="#86bdf3"/>')
            b.append(f'<circle cx="{plus[0]:.1f}" cy="{plus[1]:.1f}" r="12" fill="#ff8f87"/>')
        msg = "closer → larger charge: α grows with Q" if k == 0 else "closer → smaller charge: α_s falls with Q"
        b.append(text(cx, 590, msg, 30, INK, "middle", 700))
    return page(W, H, "".join(b))


# ---------------------------------------------------------------- backup: the R ratio

def fermion(x1, y1, x2, y2, col, w=5):
    """A fermion line with an arrow in the middle pointing from (x1, y1) to (x2, y2)."""
    mx, my = (x1 + x2) / 2, (y1 + y2) / 2
    dx, dy = x2 - x1, y2 - y1
    L = sqrt(dx * dx + dy * dy)
    ux, uy = dx / L, dy / L
    h = 22
    tip = (mx + ux * h / 2, my + uy * h / 2)
    b1 = (mx - ux * h / 2 - uy * h * 0.55, my - uy * h / 2 + ux * h * 0.55)
    b2 = (mx - ux * h / 2 + uy * h * 0.55, my - uy * h / 2 - ux * h * 0.55)
    return (line(x1, y1, x2, y2, col, w) +
            f'<path d="M{tip[0]:.1f},{tip[1]:.1f} L{b1[0]:.1f},{b1[1]:.1f} L{b2[0]:.1f},{b2[1]:.1f} Z" fill="{col}"/>')


def photon(x1, x2, y, col=INK):
    n = max(4, round((x2 - x1) / 26))
    d = f"M{x1},{y}"
    step = (x2 - x1) / n
    for k in range(n):
        xa = x1 + k * step
        d += f" Q{xa + step / 4:.1f},{y - 16 if k % 2 == 0 else y + 16} {xa + step / 2:.1f},{y} T{xa + step:.1f},{y}"
    return f'<path d="{d}" fill="none" stroke="{col}" stroke-width="4"/>'


def ee_diagrams():
    """e+e- -> gamma* -> mu+mu- and e+e- -> gamma* -> q qbar: the same diagram, quark charge and colour count."""
    W, H = 1760, 720
    b = []

    def diagram(x0, out_col, out_lab, vlab, extra):
        v1, v2, yv = x0 + 230, x0 + 500, 280
        b.append(fermion(x0 + 20, 70, v1, yv, BLUE))
        b.append(fermion(v1, yv, x0 + 20, 490, BLUE))
        b.append(text(x0 + 10, 60, "e⁻", 36, BLUE, "start", 700))
        b.append(text(x0 + 10, 530, "e⁺", 36, BLUE, "start", 700))
        b.append(photon(v1, v2, yv))
        b.append(text((v1 + v2) / 2, yv - 34, "γ*", 34, INK, "middle", 700))
        b.append(fermion(v2, yv, x0 + 710, 70, out_col))
        b.append(fermion(x0 + 710, 490, v2, yv, out_col))
        b.append(text(x0 + 720, 60, out_lab[0], 36, out_col, "start", 700))
        b.append(text(x0 + 720, 530, out_lab[1], 36, out_col, "start", 700))
        for v, lab in ((v1, "e"), (v2, vlab)):
            b.append(f'<circle cx="{v}" cy="{yv}" r="8" fill="{INK}"/>')
        b.append(text(v1 - 6, yv + 52, "e", 32, INK, "middle", 700))
        b.append(text(v2 + 6, yv + 52, vlab, 32, out_col, "middle", 700))
        b.append(extra)

    diagram(40, GREEN, ("μ⁻", "μ⁺"), "e", "")
    b.append(text(420, 640, "σ(e⁺e⁻ → μ⁺μ⁻) = 4πα² / 3s", 36, INK, "middle", 700))
    qcol = "#b8281f"
    diagram(930, qcol, ("q", "q̄"), "Q<tspan baseline-shift='sub' font-size='70%'>q</tspan> e", text(1750, 300, "× N<tspan baseline-shift='sub' font-size='70%'>c</tspan>", 44, ORANGE, "end", 700))
    b.append(text(1310, 640, "σ(e⁺e⁻ → q q̄) = N<tspan baseline-shift='sub' font-size='70%'>c</tspan> Q<tspan baseline-shift='sub' font-size='70%'>q</tspan>² · 4πα² / 3s", 36, INK, "middle", 700))
    b.append(text(1310, 690, "one final state per colour: r r̄, g ḡ, b b̄", 28, MUTED, "middle", 700))
    return page(W, H, "".join(b))


def jets():
    """A q qbar pair flies apart, the colour string stretches and breaks into hadrons: two back-to-back jets."""
    W, H = 1800, 620
    b = []
    y = 280
    b.append('<defs><linearGradient id="tube" x1="0" x2="0" y1="0" y2="1"><stop offset="0" stop-color="#ffe9b8"/>'
             '<stop offset="0.5" stop-color="#f7c66b"/><stop offset="1" stop-color="#ffe9b8"/></linearGradient></defs>')
    # panel 1
    c = 280
    b.append(quark(c - 60, y, 34, "q", "r"))
    b.append(quark(c + 60, y, 34, "q", "c", anti=True))
    b.append(arrow(c - 100, y, c - 220, y, INK, 4, 18))
    b.append(arrow(c + 100, y, c + 220, y, INK, 4, 18))
    b.append(text(c, 470, "1 · q q̄ produced,", 32, INK, "middle", 700))
    b.append(text(c, 512, "fly apart", 32, INK, "middle", 700))
    # panel 2
    c = 900
    b.append(f'<rect x="{c - 210}" y="{y - 22}" width="420" height="44" rx="22" fill="url(#tube)"/>')
    b.append(quark(c - 230, y, 34, "q", "r"))
    b.append(quark(c + 230, y, 34, "q", "c", anti=True))
    b.append(text(c, 470, "2 · the colour field forms a tube,", 32, INK, "middle", 700))
    b.append(text(c, 512, "energy grows with length", 32, INK, "middle", 700))
    # panel 3
    c = 1500
    for sgn in (-1, 1):
        b.append(f'<path d="M{c},{y} L{c + sgn * 300},{y - 120} L{c + sgn * 300},{y + 120} Z" fill="#eef4f9"/>')
    mesons = [(-250, -55, ("u", "r"), ("u", "c")), (-170, 25, ("d", "g"), ("u", "m")), (-90, -15, ("s", "b"), ("d", "y")),
              (90, 15, ("u", "g"), ("s", "m")), (170, -30, ("d", "r"), ("d", "c")), (250, 50, ("u", "b"), ("d", "y"))]
    for dx, dy, q1, q2 in mesons:
        b.append(hadron(c + dx, y + dy, 40, [q1, (q2[0], q2[1], True)]))
    b.append(text(c, 470, "3 · it breaks into q q̄ pairs:", 32, INK, "middle", 700))
    b.append(text(c, 512, "two jets of hadrons", 32, INK, "middle", 700))
    b.append(text(W / 2, 590, "every q q̄ pair ends as hadrons (probability 1): σ(e⁺e⁻ → hadrons) = Σ<tspan baseline-shift='sub' font-size='70%'>q</tspan> σ(e⁺e⁻ → q q̄)", 30, BLUE, "middle", 700))
    return page(W, H, "".join(b))


# ---------------------------------------------------------------- colour: same group, different symmetry



def flavour_vs_colour():
    """Flavour SU(3) rotates (u, d, s); colour SU(3) rotates (r, g, b): same matrices, different space."""
    W, H = 1760, 680
    b = []

    def triad(cx, items, title, tcol, lines):
        b.append(text(cx, 60, title, 40, tcol, "middle", 700))
        pos = [(cx, 170), (cx - 210, 400), (cx + 210, 400)]
        b.append(f'<polygon points="{" ".join(f"{x},{y}" for x, y in pos)}" fill="#f4f7fa" stroke="#c9d6e0" stroke-width="3"/>')
        for (x, y), (f, col, lab) in zip(pos, items):
            b.append(quark(x, y, 48, f, col))
            b.append(text(x, y + 92, lab, 32, INK, "middle", 700, HALO))
        for k, (t, c) in enumerate(lines):
            b.append(text(cx, 580 + 44 * k, t, 32, c, "middle", 700))

    triad(420, [("u", "k", "u = (1, 0, 0)"), ("d", "k", "d = (0, 1, 0)"), ("s", "k", "s = (0, 0, 1)")],
          "flavour: rotate (u, d, s)", BLUE, [("approximate: m" + SUBT.format("s") + " ≠ m" + SUBT.format("u,d"), MUTED),
                                                ("the same rotation everywhere", MUTED)])
    triad(1340, [("q", "r", "red = (1, 0, 0)"), ("q", "g", "green = (0, 1, 0)"), ("q", "b", "blue = (0, 0, 1)")],
          "colour: rotate (r, g, b)", ORANGE, [("exact: no colour is special", INK),
                                                ("a different rotation at every x", INK)])
    b.append(text(880, 300, "same SU(3)", 34, INK, "middle", 700))
    b.append(text(880, 344, "same λ" + SUBT.format("a"), 34, INK, "middle", 700))
    b.append(arrow(800, 380, 960, 380, MUTED, 4, 18))
    b.append(arrow(960, 380, 800, 380, MUTED, 4, 18))
    b.append(text(880, 430, "different space", 30, MUTED, "middle", 700))
    return page(W, H, "".join(b))


def global_local():
    """A colour dial at each point of space: global rotation turns them all alike; local rotation turns each its own way and needs a gauge field."""
    W, H = 1760, 820
    b = []
    xs = [180 + 230 * k for k in range(7)]
    tick = {"r": ("#d23b2f", 0), "g": ("#2e9e5b", 120), "b": ("#2f6fc0", 240)}
    from math import cos, sin, radians

    def dial(x, y, ang, rot_col=INK):
        R = 56
        out = [f'<circle cx="{x}" cy="{y}" r="{R}" fill="#fbfcfd" stroke="#c9d6e0" stroke-width="3"/>']
        for col, a in tick.values():
            ax, ay = x + R * cos(radians(a - 90)), y + R * sin(radians(a - 90))
            bx, by = x + (R - 14) * cos(radians(a - 90)), y + (R - 14) * sin(radians(a - 90))
            out.append(line(bx, by, ax, ay, col, 7))
        tx, ty = x + (R - 10) * cos(radians(ang - 90)), y + (R - 10) * sin(radians(ang - 90))
        out.append(arrow(x, y, tx, ty, rot_col, 5, 16))
        out.append(f'<circle cx="{x}" cy="{y}" r="6" fill="{rot_col}"/>')
        return "".join(out)

    b.append(text(60, 70, "global: the same rotation everywhere", 36, BLUE, "start", 700))
    for x in xs:
        b.append(dial(x, 180, 40))
    b.append(text(60, 340, "local: α(x) differs from point to point", 36, ORANGE, "start", 700))
    angs = [10, 60, 140, 200, 170, 260, 320]
    y = 450
    for k, (x, a) in enumerate(zip(xs, angs)):
        b.append(dial(x, y, a, ORANGE))
        if k < 6:
            x1, x2 = x + 64, xs[k + 1] - 64
            n = 6
            d = f"M{x1},{y}"
            st = (x2 - x1) / n
            for j in range(n):
                d += f" q{st / 2:.1f},{-18 if j % 2 == 0 else 18} {st:.1f},0"
            b.append(f'<path d="{d}" fill="none" stroke="{GREEN}" stroke-width="4"/>')
    b.append(text(880, 560, "to compare the colour at x and x + dx, a field must connect neighbours:", 30, INK, "middle", 700))
    b.append(text(880, 600, "the gluon field A" + SUBT.format("μ") + "ᵃ(x), one for each of the 8 generators", 30, GREEN, "middle", 700))
    b.append(arrow(100, 680, 1680, 680, MUTED, 3, 16))
    b.append(text(1690, 690, "x", 30, MUTED, "start", 700))
    b.append(text(880, 760, "SU(3) rotations do not commute, [T" + SUBT.format("a") + ", T" + SUBT.format("b") + "] = i f" + SUBT.format("abc") + " T" + SUBT.format("c") +
                  ": the gluons carry colour themselves (non-abelian)", 30, INK, "middle", 700))
    return page(W, H, "".join(b))


# ---------------------------------------------------------------- running coupling: screening pictures

def _cloud(b, cx, cy, sign, n=12, r=150, seed=0):
    """Virtual pairs around a charge, the opposite charge turned towards the centre (sign=+1)."""
    from math import cos, sin
    for i in range(n):
        a = 2 * pi * (i + 0.5 * (seed % 2)) / n
        rr = r + (28 if i % 2 else -10)
        x, y = cx + rr * cos(a), cy + rr * sin(a)
        ux, uy = cos(a), sin(a)
        pin = (x - 20 * ux, y - 20 * uy)
        pout = (x + 20 * ux, y + 20 * uy)
        b.append(line(pin[0], pin[1], pout[0], pout[1], "#c3ccd5", 3))
        b.append(f'<circle cx="{pin[0]:.1f}" cy="{pin[1]:.1f}" r="13" fill="#ff8f87"/>')
        b.append(text(pin[0], pin[1] + 7, "+", 20, "#ffffff", "middle", 700))
        b.append(f'<circle cx="{pout[0]:.1f}" cy="{pout[1]:.1f}" r="13" fill="#86bdf3"/>')
        b.append(text(pout[0], pout[1] + 7, "−", 20, "#ffffff", "middle", 700))


def qed_running():
    """Left: an electron dressed by virtual e+e- pairs, probed at long and short distance. Right: 1/alpha(Q), leading log."""
    W, H = 1760, 760
    b = []
    cx, cy = 400, 390
    _cloud(b, cx, cy, +1)
    b.append(f'<circle cx="{cx}" cy="{cy}" r="44" fill="#2f6fc0"/>')
    b.append(text(cx, cy + 12, "e⁻", 43, "#ffffff", "middle", 700))
    b.append(f'<circle cx="{cx}" cy="{cy}" r="290" fill="none" stroke="{BLUE}" stroke-width="4" stroke-dasharray="14 10"/>')
    b.append(f'<circle cx="{cx}" cy="{cy}" r="95" fill="none" stroke="{ORANGE}" stroke-width="4" stroke-dasharray="10 8"/>')
    b.append(text(cx, 70, "far away (low Q): screened", 36, BLUE, "middle", 700))
    b.append(text(cx, 712, "close in (high Q): more of the bare charge", 36, ORANGE, "middle", 700))
    # plot of 1/alpha
    x0, x1, y0, y1 = 980, 1700, 640, 110
    lmin, lmax = log10(1e-3), log10(200.0)
    vmin, vmax = 126.0, 140.0
    X = lambda q: x0 + (log10(q) - lmin) / (lmax - lmin) * (x1 - x0)
    Y = lambda v: y0 - (v - vmin) / (vmax - vmin) * (y0 - y1)
    for v in (128, 130, 132, 134, 136, 138, 140):
        b.append(line(x0, Y(v), x1, Y(v), "#eef1f4", 2))
        b.append(text(x0 - 14, Y(v) + 10, str(v), 31, MUTED, "end"))
    for q, lab in ((1e-3, "1 MeV"), (1e-2, "10 MeV"), (0.1, "0.1"), (1, "1"), (10, "10"), (100, "100 GeV")):
        b.append(line(X(q), y0, X(q), y0 + 10, MUTED, 2))
        b.append(text(X(q), y0 + 42, lab, 31, MUTED, "middle"))
    b.append(line(x0, y0, x1, y0, INK, 3))
    b.append(line(x0, y0, x0, y1, INK, 3))
    b.append(text((x0 + x1) / 2, y0 + 92, "Q", 36, INK, "middle", 700))
    b.append(ylabel(x0 - 92, (y0 + y1) / 2, "1/α(Q)", 30))
    # leading log with effective quark masses (illustrative): (charge^2 * colours, mass in GeV)
    ferm = [(1, 0.000511), (1, 0.1057), (1, 1.777), (3 * 4 / 9, 0.3), (3 / 9, 0.3), (3 / 9, 0.5), (3 * 4 / 9, 1.5), (3 / 9, 4.7)]
    inv = lambda q: 137.036 - 2 / (3 * pi) * sum(w * log(q / m) for w, m in ferm if q > m)
    pts, q = [], 1e-3
    while q <= 200:
        pts.append((X(q), Y(inv(q))))
        q *= 1.03
    b.append('<path d="M' + " L".join(f"{x:.1f},{y:.1f}" for x, y in pts) + f'" fill="none" stroke="{BLUE}" stroke-width="6"/>')
    MZ = 91.19
    b.append(f'<circle cx="{X(1e-3):.1f}" cy="{Y(137.036):.1f}" r="10" fill="{BLUE}"/>')
    b.append(text(X(1.5e-3), Y(137.036) - 26, "1/137: atoms, Thomson limit", 34, BLUE, "start", 700, HALO))
    b.append(f'<circle cx="{X(MZ):.1f}" cy="{Y(inv(MZ)):.1f}" r="10" fill="{ORANGE}"/>')
    b.append(text(X(MZ) - 20, Y(inv(MZ)) + 8, "≈ 1/128 at M" + SUBT.format("Z") + " (LEP)", 34, ORANGE, "end", 700, HALO))
    b.append(text(x1, y1 - 30, "leading log, e, μ, τ and quarks", 29, MUTED, "end", 700))
    return page(W, H, "".join(b))


def qcd_antiscreening():
    """Left: quark pairs screen colour, as in QED. Right: gluons carry colour away and spread it out: antiscreening."""
    W, H = 1760, 720
    b = []
    b.append('<defs><radialGradient id="glue" cx="0.5" cy="0.5" r="0.5"><stop offset="0" stop-color="#e5483d" stop-opacity="0.55"/>'
             '<stop offset="0.6" stop-color="#f08a7f" stop-opacity="0.28"/><stop offset="1" stop-color="#f6b3ab" stop-opacity="0"/></radialGradient></defs>')
    # left: quark loops
    cx, cy = 420, 360
    _cloud(b, cx, cy, +1, n=10, r=140)
    b.append(quark(cx, cy, 42, "q", "r"))
    b.append(text(cx, 60, "quark pairs: screen", 41, BLUE, "middle", 700))
    b.append(text(cx, 640, "like e⁺e⁻ in QED: −⅔ n" + SUBT.format("f") + " in β₀", 36, INK, "middle", 700))
    # right: gluon cloud
    cx = 1300
    b.append(f'<circle cx="{cx}" cy="{cy}" r="250" fill="url(#glue)"/>')
    from math import cos, sin
    for i in range(7):
        a = 2 * pi * i / 7 + 0.3
        x2, y2 = cx + 190 * cos(a), cy + 190 * sin(a)
        n, d = 8, f"M{cx + 50 * cos(a):.1f},{cy + 50 * sin(a):.1f}"
        for j in range(1, n + 1):
            t = 50 + (190 - 50) * j / n
            off = 14 if j % 2 else -14
            px, py = cx + t * cos(a) - off * sin(a), cy + t * sin(a) + off * cos(a)
            d += f" L{px:.1f},{py:.1f}"
        b.append(f'<path d="{d}" fill="none" stroke="{GREEN}" stroke-width="4"/>')
        b.append(f'<circle cx="{x2:.1f}" cy="{y2:.1f}" r="14" fill="#e5483d" stroke="#ffffff" stroke-width="3"/>')
    b.append(quark(cx, cy, 42, "q", "r"))
    b.append(f'<circle cx="{cx}" cy="{cy}" r="85" fill="none" stroke="{ORANGE}" stroke-width="4" stroke-dasharray="10 8"/>')
    b.append(text(cx, 60, "gluons: antiscreen", 41, RED, "middle", 700))
    b.append(text(cx, 640, "gluons carry colour and spread it out: +11 in β₀", 36, INK, "middle", 700))
    b.append(text(cx + 230, cy - 190, "close in:", 31, ORANGE, "start", 700, HALO))
    b.append(text(cx + 230, cy - 150, "less colour", 31, ORANGE, "start", 700, HALO))
    return page(W, H, "".join(b))


def dis_parton():
    """Hard and soft: the virtual photon knocks out one quark in a time 1/Q; the quark turns into hadrons only after about 1/Lambda."""
    W, H = 1760, 700
    b = []
    b.append('<defs><linearGradient id="tube2" x1="0" x2="1" y1="0" y2="0"><stop offset="0" stop-color="#f7c66b"/>'
             '<stop offset="1" stop-color="#ffe9b8"/></linearGradient></defs>')
    # electron and photon
    b.append(fermion(60, 90, 330, 190, INK))
    b.append(fermion(330, 190, 640, 108, INK))
    b.append(text(60, 70, "e⁻", 41, INK, "start", 700))
    b.append(text(640, 70, "e⁻", 41, INK, "start", 700))
    d, n = "M330,190", 10
    for j in range(1, n + 1):
        y = 190 + (380 - 190) * j / n
        d += f" Q{330 + (22 if j % 2 else -22)},{y - 9.5:.1f} 330,{y:.1f}"
    b.append(f'<path d="{d}" fill="none" stroke="{ORANGE}" stroke-width="5"/>')
    b.append(text(305, 290, "γ*, large Q²", 36, ORANGE, "end", 700))
    # proton
    b.append(f'<ellipse cx="300" cy="470" rx="190" ry="110" fill="#f4f7fa" stroke="#c9d6e0" stroke-width="3"/>')
    b.append(f'<circle cx="345" cy="396" r="26" fill="none" stroke="#9aa1a8" stroke-width="3" stroke-dasharray="6 5"/>')
    b.append(quark(210, 500, 30, "u", "g"))
    b.append(quark(380, 530, 30, "d", "b"))
    b.append(text(300, 620, "proton", 36, MUTED, "middle", 700))
    # struck quark and string
    b.append(f'<path d="M360,392 L1020,330" stroke="url(#tube2)" stroke-width="30" stroke-linecap="round" fill="none"/>')
    b.append(quark(1040, 328, 30, "u", "r"))
    for k, (x, y) in enumerate(((1200, 300), (1310, 345), (1420, 290), (1530, 340), (1640, 300))):
        b.append(hadron(x, y, 38, [("u" if k % 2 else "d", "r", False), ("d" if k % 2 else "u", "c", True)]))
    b.append(text(740, 250, "hard: Δt ≈ ħ/Q, α" + SUBT.format("s") + " small", 36, GREEN, "middle", 700, HALO))
    b.append(text(740, 296, "the quark is hit as if it were free", 34, GREEN, "middle", 400, HALO))
    b.append(text(1420, 420, "soft: Δt ≈ ħ/Λ" + SUBT.format("QCD") + " ≈ 1 fm/c", 36, RED, "middle", 700, HALO))
    b.append(text(1420, 462, "α" + SUBT.format("s") + " large, the string breaks into hadrons", 34, RED, "middle", 400, HALO))
    b.append(text(1100, 600, "Q = 10 GeV: ħ/Q ≈ 0.02 fm/c, fifty times shorter than hadron formation", 36, INK, "middle", 700))
    return page(W, H, "".join(b))


FIGS = {"colour-octet": colour_octet, "r-ratio": r_ratio, "alpha-s": alpha_s, "ee-diagrams": ee_diagrams, "jets": jets,
        "flavour-vs-colour": flavour_vs_colour, "global-local": global_local,
        "qed-running": qed_running, "qcd-antiscreening": qcd_antiscreening, "dis-parton": dis_parton}

if __name__ == "__main__":
    OUT.mkdir(exist_ok=True)
    for name, fn in FIGS.items():
        (OUT / f"{name}.svg").write_text(fn())
        print("wrote", name)
