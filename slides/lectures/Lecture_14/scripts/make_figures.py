"""Original teaching figures for Lecture 14 (deep inelastic scattering, partons), plain SVG.

Run from the repository root:
    python3 slides/lectures/Lecture_14/scripts/make_figures.py
No dependencies. Drawing helpers come from Lecture 11. The parton parametrisation is the
same toy as in widgets/structure.html (illustrative, not a fit):
    x u_v ∝ x^0.65 (1-x)^3, x d_v ∝ x^0.65 (1-x)^4, momentum 0.28 and 0.115;
    x ubar = x dbar = x u_sea = x d_sea = 0.16/5 Beta(x; 0.8, 8), strange half of that;
    x g ∝ x^-0.2 (1-x)^5 with momentum 0.445.
"""
import sys
from math import exp, lgamma, log, log10, sin, sqrt, tan, radians
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "Lecture_11" / "scripts"))
from make_figures import (BLUE, GREEN, INK, LINE, MUTED, ORANGE, RED, Plot, arrow, dot,  # noqa: E402
                          fermion, line, svg, text, wavy)

OUT = Path(__file__).resolve().parent.parent / "figures"
MP = 0.938
PURPLE, GREY = "#8a6bb0", "#9fb3c2"


def sup(s):
    return f"<tspan baseline-shift='super' font-size='70%'>{s}</tspan>"


def sub(s):
    return f"<tspan baseline-shift='sub' font-size='70%'>{s}</tspan>"


def beta_pdf(x, a, b):
    if x <= 0 or x >= 1:
        return 0.0
    return exp((a - 1) * log(x) + (b - 1) * log(1 - x) - (lgamma(a) + lgamma(b) - lgamma(a + b)))


# ---------------------------------------------------------------- toy partons (momentum densities x q(x))

def xuv(x):
    return 0.28 * beta_pdf(x, 1.65, 4)


def xdv(x):
    return 0.115 * beta_pdf(x, 1.65, 5)


def xsea(x):          # one light antiquark flavour (ubar = dbar = u_sea = d_sea)
    return 0.16 / 5 * beta_pdf(x, 0.8, 8)


def xglue(x):
    return 0.445 * beta_pdf(x, 0.8, 6)


def F2p(x):
    s = xsea(x)
    return 4 / 9 * (xuv(x) + 2 * s) + 1 / 9 * (xdv(x) + 2 * s) + 1 / 9 * s


def F2n(x):
    s = xsea(x)
    return 4 / 9 * (xdv(x) + 2 * s) + 1 / 9 * (xuv(x) + 2 * s) + 1 / 9 * s


def path(P, pts, color, w=5, dash=None):
    d = "M" + " L".join(f"{P.X(a):.1f},{P.Y(b):.1f}" for a, b in pts)
    da = f' stroke-dasharray="{dash}"' if dash else ""
    return (f'<clipPath id="k{id(P)}{color[1:]}{w}"><rect x="{P.l}" y="{P.t}" width="{P.r - P.l}" height="{P.b - P.t}"/></clipPath>'
            f'<path d="{d}" fill="none" stroke="{color}" stroke-width="{w}"{da} clip-path="url(#k{id(P)}{color[1:]}{w})"/>')


# ---------------------------------------------------------------- 0. spinor dimensions in M (recap of Lecture 11)

def spinors():
    """M = -(e^2/q^2) [ubar gamma^mu u]_e g_{mu nu} [ubar gamma^nu u]_mu drawn as row x matrix x column boxes."""
    W, H = 1430, 380
    c = 30                      # cell size
    y0 = 70                     # top of the 4x4 matrices
    b = []

    def grid(x, y, nr, nc, col, fill):
        out = [f'<rect x="{x}" y="{y}" width="{nc * c}" height="{nr * c}" fill="{fill}" stroke="{col}" stroke-width="3"/>']
        for i in range(1, nc):
            out.append(line(x + i * c, y, x + i * c, y + nr * c, col, 1.5))
        for j in range(1, nr):
            out.append(line(x, y + j * c, x + nc * c, y + j * c, col, 1.5))
        return "".join(out)

    def bracket(x, col, label, dims, spinor_out, gam, spinor_in):
        """One current: ubar (1x4) gamma (4x4) u (4x1). Returns the right edge."""
        mid = y0 + 2 * c
        parts = []
        parts.append(text(x, mid + 12, "[", 92, col, "middle", 300))
        x += 30
        parts.append(grid(x, mid - c / 2, 1, 4, col, "#fff"))
        parts.append(text(x + 2 * c, mid - c / 2 - 16, spinor_out, 30, col, "middle", 700))
        parts.append(text(x + 2 * c, y0 + 4 * c + 50, "1 × 4", 24, MUTED, "middle"))
        x += 4 * c + 22
        parts.append(grid(x, y0, 4, 4, col, "#f4f7fa"))
        parts.append(text(x + 2 * c, y0 - 16, gam, 30, col, "middle", 700))
        parts.append(text(x + 2 * c, y0 + 4 * c + 50, "4 × 4", 24, MUTED, "middle"))
        x += 4 * c + 22
        parts.append(grid(x, y0, 4, 1, col, "#fff"))
        parts.append(text(x + c / 2, y0 - 16, spinor_in, 30, col, "middle", 700))
        parts.append(text(x + c / 2, y0 + 4 * c + 50, "4 × 1", 24, MUTED, "middle"))
        x += c + 30
        parts.append(text(x, mid + 12, "]", 92, col, "middle", 300))
        x += 30
        b.append("".join(parts))
        return x

    x = 40
    b.append(text(x, y0 + 2 * c + 12, "ℳ = −", 40, INK, "start", 400))
    b.append(f'<text x="{x + 165}" y="{y0 + 2 * c - 8}" font-family="Helvetica Neue,Helvetica,Arial,sans-serif" font-size="32" fill="{INK}" text-anchor="middle">e{sup("2")}</text>')
    b.append(line(x + 135, y0 + 2 * c + 4, x + 195, y0 + 2 * c + 4, INK, 2))
    b.append(f'<text x="{x + 165}" y="{y0 + 2 * c + 40}" font-family="Helvetica Neue,Helvetica,Arial,sans-serif" font-size="32" fill="{INK}" text-anchor="middle">q{sup("2")}</text>')
    x0 = x + 245
    x1 = bracket(x0, BLUE, "e", "", "ū(p" + sub("3") + ")", "γ" + sup("μ"), "u(p" + sub("1") + ")")
    b.append(text(x1 + 50, y0 + 2 * c + 12, "g" + sub("μν"), 38, ORANGE, "middle", 700))
    x2 = bracket(x1 + 100, GREEN, "μ", "", "ū(p" + sub("4") + ")", "γ" + sup("ν"), "u(p" + sub("2") + ")")
    # what each bracket is
    yb = y0 + 4 * c + 96
    for xa, xb, col, s in ((x0, x1 - 30, BLUE, "electron current j" + sub("e") + sup("μ")),
                           (x1 + 100, x2 - 30, GREEN, "muon current J" + sup("ν"))):
        b.append(f'<path d="M{xa + 10},{yb - 30} Q{xa + 10},{yb - 10} {xa + 30},{yb - 10} L{xb - 30},{yb - 10} Q{xb - 10},{yb - 10} {xb - 10},{yb - 30}" fill="none" stroke="{col}" stroke-width="2.5"/>')
        b.append(text((xa + xb) / 2, yb + 26, s, 26, col, "middle", 700))
    b.append(text(x2 + 10, y0 + 2 * c + 12, "= a number", 32, INK, "start", 700))
    b.append(text((x0 + x2) / 2 - 15, yb + 66, "each current: 4 numbers, one per μ = 0, 1, 2, 3;  g" + sub("μν") + " contracts them to one", 24, MUTED, "middle"))
    return svg(W, H, "".join(b))


# ---------------------------------------------------------------- 0b. magnetic moment of a current loop

def loop():
    """A ring of wire with an AAA battery and a resistor: I = U/R, mu = I A, pointing up."""
    from math import cos, sin, pi
    W, H = 1000, 700
    cx, cy, rx, ry = 520, 430, 300, 120
    b = []
    b.append(f'<ellipse cx="{cx}" cy="{cy}" rx="{rx}" ry="{ry}" fill="#eef5fb" stroke="none"/>')
    # radius
    b.append(line(cx, cy, cx + rx, cy, MUTED, 2, "8 6") + dot(cx, cy, 6, MUTED))
    b.append(text(cx + rx / 2, cy + 34, "r = 1 cm", 26, MUTED, "middle"))
    b.append(text(cx - 120, cy + 10, "A = πr" + sup("2"), 28, BLUE, "middle", 700))
    # wire
    b.append(f'<ellipse cx="{cx}" cy="{cy}" rx="{rx}" ry="{ry}" fill="none" stroke="{INK}" stroke-width="6"/>')
    # battery at the front (bottom of the ellipse): wire horizontal there
    bx, by = cx, cy + ry
    b.append(f'<rect x="{bx - 34}" y="{by - 40}" width="68" height="80" fill="#fff"/>')
    b.append(line(bx - 34, by, bx - 12, by, INK, 6) + line(bx + 12, by, bx + 34, by, INK, 6))
    b.append(line(bx + 12, by - 34, bx + 12, by + 34, INK, 5))      # long plate (+)
    b.append(line(bx - 12, by - 18, bx - 12, by + 18, INK, 10))     # short plate (-)
    b.append(text(bx - 30, by - 44, "−", 30, INK, "middle", 700) + text(bx + 30, by - 44, "+", 30, INK, "middle", 700))
    b.append(text(bx, by + 76, "AAA battery, U = 1.5 V", 28, INK, "middle", 700))
    # resistor at the back (top of the ellipse)
    rx0, ry0 = cx, cy - ry
    b.append(f'<rect x="{rx0 - 70}" y="{ry0 - 26}" width="140" height="52" fill="#eef5fb"/>')
    zig = [(rx0 - 70, ry0)] + [(rx0 - 55 + 12 * i, ry0 + (-18 if i % 2 == 0 else 18)) for i in range(10)] + [(rx0 + 70, ry0)]
    b.append(f'<path d="M' + " L".join(f"{a:.1f},{c:.1f}" for a, c in zig) + f'" fill="none" stroke="{INK}" stroke-width="5" stroke-linejoin="round"/>')
    b.append(text(rx0 - 84, ry0 - 30, "R = 1.5 kΩ", 28, INK, "end", 700))
    # current arrows: front left to right, back right to left (counter-clockwise seen from above)
    for t, lab in ((pi * 0.72, True), (pi * 0.28, False), (pi * 1.22, False), (pi * 1.78, False)):
        x, y = cx + rx * cos(t), cy + ry * sin(t)
        dx, dy = -rx * sin(t), ry * cos(t)          # d/dt: increasing t runs left to right at the front
        L = (dx * dx + dy * dy) ** 0.5
        ux, uy = -dx / L, -dy / L                    # current runs with decreasing t
        b.append(arrow(x - 26 * ux, y - 26 * uy, x + 26 * ux, y + 26 * uy, ORANGE, 5, 26))
    b.append(text(cx - rx + 30, cy + ry + 40, "I = U/R = 1 mA", 28, ORANGE, "end", 700))
    # magnetic moment
    b.append(arrow(cx, cy - 10, cx, 60, RED, 9, 40))
    b.append(text(cx + 24, 90, "μ = I A", 36, RED, "start", 700))
    b.append(text(cx + 24, 130, "≈ 3 × 10" + sup("−7") + " A m" + sup("2"), 28, RED, "start"))
    b.append(text(cx + 24, 168, "≈ 6 × 10" + sup("19") + " μ" + sub("N"), 28, RED, "start"))
    return svg(W, H, "".join(b))


# ---------------------------------------------------------------- 0c. e p -> e X: the proton breaks up

def dis():
    W, H = 1300, 760
    A, B = (520, 250), (520, 470)
    b = []
    b.append(fermion(110, 80, *A, BLUE, 5) + fermion(*A, 930, 80, BLUE, 5) + dot(*A, 11))
    b.append(text(100, 74, "e⁻ (p" + sub("1") + ")", 32, BLUE, "end", 700) + text(940, 74, "e⁻ (p" + sub("3") + ")", 32, BLUE, "start", 700))
    b.append(text(940, 120, "measured: E′, θ", 28, BLUE, "start"))
    b.append(wavy(A[0], A[1], B[0], B[1] - 62, ORANGE, 12, w=5))
    b.append(text(A[0] + 30, 350, "γ*,  q = p" + sub("1") + " − p" + sub("3"), 32, ORANGE, "start", 700))
    for dy in (-14, 0, 14):
        b.append(line(110, 650 + dy, B[0] - 56, B[1] + 22 + dy * 0.6, RED, 4))
    b.append(text(100, 664, "p (P)", 32, RED, "end", 700))
    for ang in (-34, -17, 0, 17, 34):
        b.append(line(B[0] + 56, B[1] + 20, 930, 520 + 6 * ang, ORANGE, 4))
    b.append(text(950, 515, "X", 38, ORANGE, "start", 700))
    b.append(text(950, 555, "mass W, not measured", 28, MUTED, "start"))
    b.append(f'<ellipse cx="{B[0]}" cy="{B[1] + 12}" rx="74" ry="66" fill="#fbe9ec" stroke="{RED}" stroke-width="5"/>')
    return svg(W, H, "".join(b))


# ---------------------------------------------------------------- 1c. densities and their form factors

def shapes():
    """Six charge densities rho(r) (top row) and |F(q)|^2 (bottom row), F computed numerically:
    F(q) = int rho(r) sin(qr)/(qr) 4 pi r^2 dr / int rho(r) 4 pi r^2 dr. Lengths in fm, q in fm^-1."""
    from math import sin, exp, pi
    N, RMAX = 4000, 6.0
    rs = [RMAX * (i + 0.5) / N for i in range(N)]
    dr = RMAX / N
    profiles = [
        ("point-like", None),
        ("exponential", lambda r: exp(-r / 0.25)),
        ("Gaussian", lambda r: exp(-r * r / (2 * 0.5 ** 2))),
        ("uniform, r &lt; R", lambda r: 1.0 if r < 1.1 else 0.0),
        ("Fermi", lambda r: 1 / (1 + exp((r - 1.0) / 0.12))),
        ("two steps", lambda r: 1.0 if r < 0.5 else (0.3 if r < 1.2 else 0.0)),
    ]

    def ff2(rho, q):
        num = den = 0.0
        for r in rs:
            w = rho(r) * r * r
            den += w
            num += w * (sin(q * r) / (q * r) if q > 0 else 1.0)
        return (num / den) ** 2

    W, H = 1770, 475
    pw, ph, gap = 245, 150, 30
    x0, ytop, ybot = 130, 52, 270
    RX, QX = 2.0, 8.0
    LO = -6                          # log10 floor of |F|^2
    b = []
    b.append(f'<g transform="translate(28,{ytop + ph / 2}) rotate(-90)">' + text(0, 8, "ρ(r)", 28, BLUE, "middle", 700) + '</g>')
    b.append(f'<g transform="translate(28,{ybot + ph / 2}) rotate(-90)">' + text(0, 8, "|F|" + sup("2"), 28, RED, "middle", 700) + '</g>')
    for k, (name, rho) in enumerate(profiles):
        L = x0 + k * (pw + gap)
        b.append(text(L + pw / 2, ytop - 18, name, 26, INK, "middle", 700))
        # frames: two axes each
        for yt in (ytop, ybot):
            b.append(line(L, yt + ph, L + pw, yt + ph, INK, 2) + line(L, yt, L, yt + ph, INK, 2))
        b.append(text(L + pw - 4, ytop + ph + 30, "r", 24, MUTED, "end"))
        b.append(text(L + pw - 4, ybot + ph + 30, "|q" + sup("2") + "|", 24, MUTED, "end"))
        X = lambda r: L + r / RX * pw
        Yr = lambda v: ytop + ph - v * (ph - 10)
        Xq = lambda q: L + q * q / (QX * QX) * pw          # linear in |q|^2
        Yq = lambda v: ybot + ph * (min(max(v, LO), 0) / LO)
        if rho is None:
            b.append(arrow(L + 3, ytop + ph, L + 3, ytop + 6, BLUE, 5, 18))
            b.append(line(Xq(0), Yq(0), Xq(QX), Yq(0), RED, 4))
            continue
        top = max(rho(r) for r in rs[:5])
        pts = [(X(r), Yr(rho(r) / top)) for r in [RX * i / 300 for i in range(301)]]
        d = "M" + " L".join(f"{a:.1f},{c:.1f}" for a, c in pts)
        b.append(f'<path d="{d}" fill="#e3f0f9" stroke="none" opacity="0.9"/>'.replace('d="M', f'd="M{X(0):.1f},{ytop + ph:.1f} L', 1))
        b.append(f'<path d="{d}" fill="none" stroke="{BLUE}" stroke-width="4" stroke-linejoin="round"/>')
        qs = [QX * (i / 400) ** 0.5 for i in range(401)]   # uniform in q^2
        vals = []
        for q in qs:
            f = ff2(rho, q)
            vals.append(log10(f) if f > 0 else LO)
        d = "M" + " L".join(f"{Xq(q):.1f},{Yq(v):.1f}" for q, v in zip(qs, vals))
        b.append(f'<path d="{d}" fill="none" stroke="{RED}" stroke-width="3.5" stroke-linejoin="round"/>')
    # one set of scale marks, first column only
    L = x0
    for v, lab in ((0, "1"), (-3, "10" + sup("−3")), (-6, "10" + sup("−6"))):
        y = ybot + ph * (v / LO)
        b.append(line(L - 8, y, L, y, INK, 2) + text(L - 12, y + 8, lab, 20, MUTED, "end"))
    return svg(W, H, "".join(b))


# ---------------------------------------------------------------- 1. inelastic spectrum (schematic)

def spectrum():
    """Counts versus W at fixed beam energy and angle: elastic peak, three resonance regions, continuum."""
    W, H = 1500, 720
    P = Plot(W, H, (0.8, 3.0), (0, 1.15), left=110, right=40, bottom=120)
    b = [P.frame([(w, f"{w:g}") for w in (0.8, 1.0, 1.2, 1.4, 1.6, 1.8, 2.0, 2.2, 2.4, 2.6, 2.8, 3.0)], [],
                 "invariant mass W of the hadronic final state (GeV)", "counts (arb. units)")]
    peaks = ((0.938, 1.0, 0.012), (1.232, 0.42, 0.06), (1.52, 0.30, 0.06), (1.68, 0.27, 0.06))

    def f(w):
        v = sum(a * exp(-((w - m) / s) ** 2 / 2) if s < 0.02 else a / (1 + ((w - m) / s) ** 2) for m, a, s in peaks)
        cont = 0.32 / (1 + exp(-(w - 1.45) / 0.12))
        return v + cont
    b.append(P.curve(f, BLUE, 5, n=1400))
    b.append(f'<rect x="{P.X(2.0)}" y="{P.t}" width="{P.X(3.0) - P.X(2.0)}" height="{P.b - P.t}" fill="#e8f2f9" opacity="0.6"/>')
    b.append(P.curve(f, BLUE, 5, n=1400))
    for m, lab, y in ((0.938, "elastic: W = M", 1.04), (1.232, "Δ(1232)", 0.66), (1.50, "N(1520)", 0.56), (1.70, "N(1680)", 0.72)):
        b.append(text(P.X(m) + (10 if m < 1 else 0), P.Y(y), lab, 28, RED if m < 1 else INK, "start" if m < 1 else "middle", 700))
    b.append(text(P.X(2.5), P.Y(0.5), "continuum:", 30, BLUE, "middle", 700))
    b.append(text(P.X(2.5), P.Y(0.5) + 38, "deep inelastic, W > 2 GeV", 28, BLUE, "middle"))
    b.append(text(P.X(1.05), P.Y(0.9), "threshold M + m" + sub("π") + " = 1.08 GeV", 24, MUTED))
    b.append(line(P.X(1.078), P.Y(0), P.X(1.078), P.Y(0.85), MUTED, 2, "6 6"))
    b.append(text(P.X(2.98), P.Y(1.08), "schematic, fixed E and θ", 24, MUTED, "end"))
    return svg(W, H, "".join(b))


# ---------------------------------------------------------------- 1b. the (nu, Q^2) plane with the resonances

def plane():
    """Kinematic plane at E = 5 GeV: physical region, elastic line, resonance lines W = const, the DIS region,
    and the path of a fixed-angle measurement (theta = 20 deg) that produces the spectrum of spectrum.svg."""
    E, TH = 5.0, radians(20)
    W, H = 1150, 900
    P = Plot(W, H, (0, 5.2), (0, 6), left=120, right=40, top=30, bottom=110)
    b = [P.frame([(v, f"{v:g}") for v in range(0, 6)], [(q, f"{q:g}") for q in range(0, 7)],
                 "energy transfer ν = E − E′ (GeV)", "Q" + sup("2") + " (GeV" + sup("2") + ")")]
    M2 = MP * MP
    n = 600
    nus = [5.2 * i / n for i in range(n + 1)]

    def phys(v):                       # upper edge of the physical region: x <= 1, theta <= 180 deg, nu <= E
        return min(2 * MP * v, 4 * E * (E - v)) if v <= E else 0.0

    def wline(Wv, v):                  # Q^2 on the line of constant W
        return 2 * MP * v - (Wv * Wv - M2)

    def seg(f, color, w, dash=None, lo=0.0, hi=5.2):
        pts = [(v, f(v)) for v in nus if lo <= v <= hi and 0 <= f(v) <= 6]
        return path(P, pts, color, w, dash)

    def band(lo_f, hi_f, fill, op, cap=True):
        top = [(v, max(0.0, min(phys(v), hi_f(v)) if cap else hi_f(v))) for v in nus]
        bot = [(v, max(0.0, min(phys(v), lo_f(v)))) for v in nus]
        pts = top + bot[::-1]
        d = "M" + " L".join(f"{P.X(a):.1f},{P.Y(c):.1f}" for a, c in pts) + "Z"
        return f'<path d="{d}" fill="{fill}" opacity="{op}" stroke="none"/>'

    # unphysical region
    b.append(band(lambda v: phys(v), lambda v: 99, "#e3e7eb", 1, cap=False))
    # resonance region: threshold W = M + m_pi to W = 2 GeV
    b.append(band(lambda v: wline(2.0, v), lambda v: wline(MP + 0.14, v), "#f6dcc4", 0.85))
    # deep inelastic region: W > 2 GeV
    b.append(band(lambda v: -1, lambda v: wline(2.0, v), "#dcebf6", 0.85))
    # resonance lines
    for Wv, lab in ((1.232, "Δ(1232)"), (1.52, "N(1520)"), (1.68, "N(1680)")):
        b.append(seg(lambda v, Wv=Wv: min(wline(Wv, v), phys(v)) if wline(Wv, v) <= phys(v) else -1, ORANGE, 3))
    b.append(seg(lambda v: wline(MP + 0.14, v) if wline(MP + 0.14, v) <= phys(v) else -1, MUTED, 2, "6 6"))
    b.append(seg(lambda v: wline(2.0, v) if wline(2.0, v) <= phys(v) else -1, BLUE, 3, "12 8"))
    # lines of constant x
    for xv in (0.5, 0.2):
        b.append(seg(lambda v, xv=xv: 2 * MP * xv * v if 2 * MP * xv * v <= phys(v) else -1, MUTED, 2, "3 7"))
        vv = 4.3
        b.append(text(P.X(vv), P.Y(2 * MP * xv * vv) - 12, f"x = {xv:g}", 22, MUTED, "middle"))
    # elastic line and backward boundary
    b.append(seg(lambda v: 2 * MP * v, RED, 6))
    b.append(seg(lambda v: 4 * E * (E - v), INK, 3, hi=E))
    # rotated labels along the W lines
    sx = (P.r - P.l) / 5.2
    sy = (P.b - P.t) / 6
    from math import atan2, degrees
    ang = -degrees(atan2(2 * MP * sy, sx))

    def rlabel(Wv, q2, s, col, size=24, wt=700, dy=-14):
        v = (q2 + Wv * Wv - M2) / (2 * MP)
        x, y = P.X(v), P.Y(q2)
        return (f'<g transform="translate({x:.1f},{y:.1f}) rotate({ang:.1f})">'
                + text(0, dy, s, size, col, "middle", wt) + '</g>')
    b.append(rlabel(MP, 4.4, "elastic: W = M, x = 1", RED, 28))
    for Wv, lab in ((1.232, "Δ(1232)"), (1.52, "N(1520)"), (1.68, "N(1680)")):
        b.append(rlabel(Wv, 4.6, lab, "#b5651d", 22))
    b.append(rlabel(2.0, 4.6, "W = 2 GeV", BLUE, 24))
    # region names
    b.append(text(P.X(0.25), P.Y(5.5), "forbidden: x > 1", 26, MUTED, "start", 700))
    b.append(text(P.X(3.95), P.Y(2.85), "deep inelastic", 30, BLUE, "middle", 700))
    b.append(text(P.X(3.95), P.Y(2.85) + 36, "W > 2 GeV", 26, BLUE, "middle"))
    b.append(f'<g transform="translate({P.X(5.12):.1f},{P.Y(2.2):.1f}) rotate(-90)">' + text(0, 8, "θ > 180°", 22, MUTED, "middle", 700) + '</g>')
    # fixed-angle measurement path: Q^2 = 4 E E' sin^2(theta/2), stops at the elastic line
    s2 = sin(TH / 2) ** 2
    vel = 4 * E * E * s2 / (2 * MP + 4 * E * s2)
    b.append(path(P, [(v, 4 * E * (E - v) * s2) for v in [vel + (E - vel) * i / 200 for i in range(201)]], INK, 4))
    b.append(dot(P.X(vel), P.Y(2 * MP * vel), 10, RED))
    for Wv in (1.232, 1.52, 1.68, 2.0):
        v = (4 * E * E * s2 + Wv * Wv - M2) / (2 * MP + 4 * E * s2)
        b.append(dot(P.X(v), P.Y(4 * E * (E - v) * s2), 8, ORANGE if Wv < 2 else BLUE))
    vt = 3.55
    pang = degrees(atan2(4 * E * s2 * sy, sx))
    b.append(f'<g transform="translate({P.X(vt):.1f},{P.Y(4 * E * (E - vt) * s2):.1f}) rotate({pang:.1f})">'
             + text(0, 34, "fixed E = 5 GeV, θ = 20°: scan E′", 24, INK, "middle", 700) + '</g>')
    return svg(W, H, "".join(b))


# ---------------------------------------------------------------- 2. three diagrams: elastic, inelastic, partons

def diagrams():
    W, H = 1800, 640
    b = []
    titles = ("elastic: e⁻p → e⁻p", "inelastic: e⁻p → e⁻X", "parton model: e⁻q → e⁻q")
    for k in range(3):
        ox = 40 + 600 * k
        A, B = (ox + 290, 190), (ox + 290, 420)
        b.append(text(ox + 290, 44, titles[k], 32, INK, "middle", 700))
        b.append(fermion(ox + 60, 90, *A, BLUE) + fermion(*A, ox + 520, 90, BLUE) + dot(*A, 10))
        b.append(text(ox + 48, 96, "e⁻", 30, BLUE, "end", 600) + text(ox + 532, 96, "e⁻", 30, BLUE, "start", 600))
        b.append(text(ox + 322, 300, "γ*,  q", 30, ORANGE, "start", 600))
        if k < 2:
            b.append(wavy(A[0], A[1], B[0], B[1] - 58))
            for dy in (-12, 0, 12):
                b.append(line(ox + 60, 560 + dy, B[0] - 50, B[1] + 18 + dy * 0.6, RED, 3))
            b.append(text(ox + 48, 575, "p", 30, RED, "end", 600))
            if k == 0:
                for dy in (-12, 0, 12):
                    b.append(line(B[0] + 50, B[1] + 18 + dy * 0.6, ox + 520, 560 + dy, RED, 3))
                b.append(text(ox + 532, 575, "p", 30, RED, "start", 600))
                b.append(text(ox + 290, 625, "W = M:  one variable (Q²)", 28, MUTED, "middle"))
            else:
                for i, ang in enumerate((-30, -15, 0, 15, 30)):
                    ex, ey = ox + 520, 560 + 8 * ang
                    b.append(line(B[0] + 50, B[1] + 18, ex, ey, ORANGE, 3))
                b.append(text(ox + 540, 470, "X", 32, ORANGE, "start", 700))
                b.append(text(ox + 290, 625, "W > M:  two variables (x, Q²)", 28, MUTED, "middle"))
            b.append(f'<ellipse cx="{B[0]}" cy="{B[1] + 10}" rx="66" ry="60" fill="#fbe9ec" stroke="{RED}" stroke-width="4"/>')
        else:
            Q = (A[0] + 10, 400)
            b.append(wavy(A[0], A[1], Q[0], Q[1]))
            b.append(dot(*Q, 10))
            b.append(fermion(ox + 120, 560, *Q, GREEN, 5) + fermion(*Q, ox + 520, 330, GREEN, 5))
            b.append(text(ox + 170, 520, "ξp", 30, GREEN, "end", 700))
            b.append(text(ox + 535, 330, "ξp + q", 30, GREEN, "start", 700))
            for dy in (0, 14):
                b.append(line(ox + 60, 600 + dy, ox + 520, 600 + dy, MUTED, 3, "10 7"))
            b.append(f'<ellipse cx="{ox + 120}" cy="580" rx="46" ry="40" fill="#fbe9ec" stroke="{RED}" stroke-width="4"/>')
            b.append(text(ox + 48, 590, "p", 30, RED, "end", 600))
            b.append(text(ox + 535, 615, "spectators", 26, MUTED, "start"))
            b.append(text(ox + 300, 460, "(ξp + q)² = 0  ⇒  ξ = x", 28, INK, "start", 700))
    return svg(W, H, "".join(b))


# ---------------------------------------------------------------- 3. what F2 becomes: four scenarios

def scenarios():
    W, H = 1800, 760
    panels = (
        ("one point-like proton", "F₂ = δ(1 − x)"),
        ("three static quarks", "F₂ = ⅓ δ(x − ⅓)"),
        ("three bound quarks", "smeared around x ≈ ⅓"),
        ("+ gluons and sea", "valence + sea at small x"),
    )
    b = []
    pw = 450
    for k, (title, formula) in enumerate(panels):
        P = Plot(pw, H, (0, 1), (0, 0.75), left=70 if k == 0 else 40, right=20, top=110, bottom=110)
        g = [P.frame([(0, "0"), (1 / 3, "⅓"), (1, "1")], [], "x", "F₂(x)" if k == 0 else "")]
        g.append(text((P.l + P.r) / 2, 40, title, 30, INK, "middle", 700))
        g.append(text((P.l + P.r) / 2, 82, formula, 28, BLUE if k else RED, "middle", 600))
        if k == 0:
            g.append(arrow(P.X(0.985), P.Y(0), P.X(0.985), P.Y(0.7), RED, 6, 28))
        elif k == 1:
            g.append(arrow(P.X(1 / 3), P.Y(0), P.X(1 / 3), P.Y(0.7), BLUE, 6, 28))
        elif k == 2:
            a, bb = 1 / 3 * 6.5, 2 / 3 * 6.5            # Beta with mean 1/3, sd ≈ 0.17
            g.append(P.curve(lambda x: x * beta_pdf(x, a, bb), BLUE, 6, n=600))
        else:
            g.append(P.curve(F2p, BLUE, 6, n=600))
            g.append(P.curve(lambda x: 4 / 9 * xuv(x) + 1 / 9 * xdv(x), BLUE, 3, "8 6", n=600))
            g.append(text(P.X(0.42), P.Y(0.22), "valence", 26, BLUE, "start"))
            g.append(text(P.X(0.03), P.Y(0.45), "sea ↑", 26, BLUE, "start", 700))
            g.append(text(P.X(0.5), P.Y(0.6), "gluons: no charge", 24, MUTED, "middle"))
        b.append(f'<g transform="translate({k * pw},0)">{"".join(g)}</g>')
    return svg(W, H, "".join(b))


# ---------------------------------------------------------------- 4. the SLAC surprise (toy model, after Breidenbach et al. 1969)

def slac():
    W, H = 1100, 760
    P = Plot(W, H, (0, 6), (1e-4, 2), left=150, right=40, logy=True)
    yt = [(1, "1"), (0.1, "0.1"), (0.01, "10⁻²"), (1e-3, "10⁻³"), (1e-4, "10⁻⁴")]
    b = [P.frame([(q, f"{q:g}") for q in range(0, 7)], yt, "Q² (GeV²)", "σ / σ" + sub("Mott")), ]
    th = radians(6)

    def GD(q2):
        return (1 + q2 / 0.71) ** -2

    def el(q2):
        tau = q2 / (4 * MP * MP)
        ge, gm = GD(q2), 2.79 * GD(q2)
        return (ge * ge + tau * gm * gm) / (1 + tau) + 2 * tau * gm * gm * tan(th / 2) ** 2

    b.append(P.curve(el, RED, 6, n=500))
    b.append(text(P.X(2.2), P.Y(el(2.2)) + 40, "elastic  ∝ G" + sup("2") + "  (dipole)", 28, RED, "start", 700))
    for Wf, col, dy in ((2.0, BLUE, 34), (3.0, GREEN, -40), (3.5, ORANGE, -10)):
        def inel(q2, Wf=Wf):
            nu = (Wf * Wf - MP * MP + q2) / (2 * MP)
            x = q2 / (2 * MP * nu)
            f2 = F2p(x)
            w2, w1 = f2 / nu, f2 / (2 * x * MP)          # Callan–Gross
            return w2 + 2 * w1 * tan(th / 2) ** 2
        b.append(P.curve(lambda q, f=inel: f(max(q, 0.3)), col, 5, n=400))
        b.append(text(P.X(5.9), P.Y(inel(5.9)) + dy, f"W = {Wf:g} GeV", 26, col, "end", 700))
    b.append(text(P.X(0.15), P.Y(1.4e-4), "θ = 6°; inelastic in GeV⁻¹ (per unit E′). Toy partons, not data;", 22, MUTED))
    b.append(text(P.X(0.15), P.Y(1.4e-4) - 28, "compare Breidenbach et al., PRL 23 (1969) 935.", 22, MUTED))
    return svg(W, H, "".join(b))


# ---------------------------------------------------------------- 5. parton distributions

def pdfs():
    W, H = 1100, 760
    P = Plot(W, H, (-3, 0), (0, 0.85), left=120, right=40)
    b = [P.frame([(e, "1" if e == 0 else "10" + sup(str(e).replace("-", "−"))) for e in (-3, -2, -1, 0)],
                 [(y, f"{y:g}") for y in (0, 0.2, 0.4, 0.6, 0.8)], "x", "x f(x)")]

    def lc(f, col, w=6, dash=None):
        return P.curve(lambda u: f(10 ** u), col, w, dash, n=600)
    b.append(lc(lambda x: xglue(x) / 10, PURPLE, 5, "10 7"))
    b.append(lc(xuv, RED))
    b.append(lc(xdv, GREEN))
    b.append(lc(lambda x: 2 * xsea(x) + 2 * xsea(x) + xsea(x), GREY, 6))
    b.append(text(P.X(-0.62), P.Y(0.58), "x u" + sub("v"), 30, RED, "start", 700))
    b.append(text(P.X(-0.55), P.Y(0.27), "x d" + sub("v"), 30, GREEN, "start", 700))
    b.append(text(P.X(-2.9), P.Y(0.47), "sea: all q" + sub("sea") + " and q̄, summed", 28, "#62788a", "start", 700))
    b.append(text(P.X(-2.9), P.Y(0.75), "gluons x g(x) / 10", 28, PURPLE, "start", 700))
    b.append(text(P.X(-0.02), P.Y(0.8), "toy parametrisation, Q² ≈ 10 GeV²", 22, MUTED, "end"))
    return svg(W, H, "".join(b))


# ---------------------------------------------------------------- 5b. what q(x) counts: q(x) and x q(x), u and d, p and n

def _integral(f, n=20000):
    return sum(f((i + 0.5) / n) for i in range(n)) / n


def _area(P, f, color, n=400, x0=0.0, x1=1.0):
    pts = [(x0 + (x1 - x0) * i / n) for i in range(n + 1)]
    d = f"M{P.X(x0):.1f},{P.Y(0):.1f} " + " ".join(f"L{P.X(x):.1f},{P.Y(f(x)):.1f}" for x in pts) + f" L{P.X(x1):.1f},{P.Y(0):.1f} Z"
    return f'<path d="{d}" fill="{color}" opacity="0.16" stroke="none"/>'


def _clipped(P, f, color, w=6, dash=None, n=600):
    """Curve drawn only where it is inside the y range (no flat line along the top)."""
    pts = [(x, f(x)) for x in [(i + 0.5) / n for i in range(n)]]
    return path(P, [(x, y) for x, y in pts if P.yr[0] <= y <= P.yr[1]], color, w, dash)


def _panel(ox, P, body):
    return f'<g transform="translate({ox},0)">' + body + '</g>'


def uv(x):
    x = max(x, 1e-6)
    return xuv(x) / x


def dv(x):
    x = max(x, 1e-6)
    return xdv(x) / x


def qx():
    """Left: number densities u_v(x), d_v(x) (areas 2 and 1). Right: momentum densities x u_v, x d_v."""
    W, H = 1700, 640
    nu, nd = _integral(uv), _integral(dv)
    mu, md = _integral(xuv), _integral(xdv)
    P1 = Plot(820, H, (0, 1), (0, 6), left=110, right=30, top=60)
    b1 = [P1.frame([(x, f"{x:g}") for x in (0, 0.2, 0.4, 0.6, 0.8, 1)], [(y, f"{y:g}") for y in range(0, 7, 2)], "x", "q(x)")]
    b1.append(_area(P1, uv, RED) + _area(P1, dv, GREEN))
    b1.append(_clipped(P1, uv, RED) + _clipped(P1, dv, GREEN))
    b1.append(text(P1.X(0.5), 40, "number density", 32, INK, "middle", 700))
    b1.append(text(P1.X(0.42), P1.Y(4.6), f"u" + sub("v") + f":  area = {nu:.2f}", 30, RED, "start", 700))
    b1.append(text(P1.X(0.42), P1.Y(3.9), f"d" + sub("v") + f":  area = {nd:.2f}", 30, GREEN, "start", 700))
    b1.append(text(P1.X(0.42), P1.Y(3.25), "areas count quarks", 26, MUTED, "start"))
    P2 = Plot(820, H, (0, 1), (0, 0.75), left=110, right=30, top=60)
    b2 = [P2.frame([(x, f"{x:g}") for x in (0, 0.2, 0.4, 0.6, 0.8, 1)], [(y, f"{y:g}") for y in (0, 0.2, 0.4, 0.6)], "x", "x q(x)")]
    b2.append(_area(P2, xuv, RED) + _area(P2, xdv, GREEN))
    b2.append(P2.curve(xuv, RED, 6, n=600) + P2.curve(xdv, GREEN, 6, n=600))
    b2.append(text(P2.X(0.5), 40, "momentum density", 32, INK, "middle", 700))
    b2.append(text(P2.X(0.55), P2.Y(0.68), "x u" + sub("v") + f":  area = {mu:.2f}", 30, RED, "start", 700))
    b2.append(text(P2.X(0.55), P2.Y(0.60), "x d" + sub("v") + f":  area = {md:.2f}", 30, GREEN, "start", 700))
    b2.append(text(P2.X(0.55), P2.Y(0.53), "areas: momentum fractions", 26, MUTED, "start"))
    return svg(W, H, _panel(0, P1, "".join(b1)) + _panel(880, P2, "".join(b2)))


def ud():
    """Left: x u_v against 2 x d_v (equal if d_v = u_v/2 everywhere). Right: d_v/u_v."""
    W, H = 1700, 600
    P1 = Plot(820, H, (0, 1), (0, 0.75), left=110, right=30, top=60)
    b1 = [P1.frame([(x, f"{x:g}") for x in (0, 0.2, 0.4, 0.6, 0.8, 1)], [(y, f"{y:g}") for y in (0, 0.2, 0.4, 0.6)], "x", "x q(x)")]
    b1.append(P1.curve(xuv, RED, 6, n=600) + P1.curve(lambda x: 2 * xdv(x), GREEN, 5, "14 9", n=600) + P1.curve(xdv, GREEN, 6, n=600))
    b1.append(text(P1.X(0.5), 40, "u and d valence", 32, INK, "middle", 700))
    b1.append(text(P1.X(0.42), P1.Y(0.58), "x u" + sub("v"), 30, RED, "start", 700))
    b1.append(text(P1.X(0.42), P1.Y(0.49), "2 x d" + sub("v") + " (dashed)", 30, GREEN, "start", 700))
    b1.append(text(P1.X(0.42), P1.Y(0.40), "x d" + sub("v"), 30, GREEN, "start", 700))
    P2 = Plot(820, H, (0, 1), (0, 0.8), left=150, right=30, top=60)
    b2 = [P2.frame([(x, f"{x:g}") for x in (0, 0.2, 0.4, 0.6, 0.8, 1)], [(y, f"{y:g}") for y in (0, 0.2, 0.4, 0.6, 0.8)], "x", "d" + sub("v") + " / u" + sub("v"))]
    b2.append(path(P2, [(0, 0.5), (1, 0.5)], MUTED, 3, "10 8"))
    b2.append(text(P2.X(0.97), P2.Y(0.5) - 14, "uud, same shapes: ½", 26, MUTED, "end"))
    b2.append(P2.curve(lambda x: dv(min(x, 0.999)) / uv(min(x, 0.999)), INK, 6, n=600))
    b2.append(text(P2.X(0.5), 40, "ratio", 32, INK, "middle", 700))
    b2.append(text(P2.X(0.05), P2.Y(0.08), "toy: falls at large x", 26, INK, "start"))
    return svg(W, H, _panel(0, P1, "".join(b1)) + _panel(880, P2, "".join(b2)))


def f2pn():
    """Left: F2 of proton and neutron (toy). Right: F2n/F2p with the quark-model bounds."""
    W, H = 1700, 600
    P1 = Plot(820, H, (0, 1), (0, 0.6), left=110, right=30, top=60)
    b1 = [P1.frame([(x, f"{x:g}") for x in (0, 0.2, 0.4, 0.6, 0.8, 1)], [(y, f"{y:g}") for y in (0, 0.2, 0.4, 0.6)], "x", "F" + sub("2"))]
    b1.append(_clipped(P1, F2p, RED) + _clipped(P1, F2n, BLUE))
    b1.append(text(P1.X(0.5), 40, "proton and neutron", 32, INK, "middle", 700))
    b1.append(text(P1.X(0.5), P1.Y(0.42), "F" + sub("2") + sup("p"), 32, RED, "start", 700))
    b1.append(text(P1.X(0.5), P1.Y(0.34), "F" + sub("2") + sup("n"), 32, BLUE, "start", 700))
    P2 = Plot(820, H, (0, 1), (0, 1.2), left=150, right=30, top=60)
    b2 = [P2.frame([(x, f"{x:g}") for x in (0, 0.2, 0.4, 0.6, 0.8, 1)], [(y, f"{y:g}") for y in (0, 0.25, 0.5, 0.75, 1)], "x", "F" + sub("2") + sup("n") + " / F" + sub("2") + sup("p"))]
    for v, lab in ((1, "sea only: 1"), (0.25, "u only: ¼")):
        b2.append(path(P2, [(0, v), (1, v)], MUTED, 3, "10 8"))
        b2.append(text(P2.X(0.97), P2.Y(v) + (-14 if v == 1 else 34), lab, 26, MUTED, "end"))
    b2.append(P2.curve(lambda x: F2n(min(max(x, 1e-6), 0.999)) / F2p(min(max(x, 1e-6), 0.999)), INK, 6, n=600))
    b2.append(text(P2.X(0.5), 40, "ratio", 32, INK, "middle", 700))
    return svg(W, H, _panel(0, P1, "".join(b1)) + _panel(880, P2, "".join(b2)))


if __name__ == "__main__":
    OUT.mkdir(exist_ok=True)
    for name, fn in (("spinors", spinors), ("shapes", shapes), ("loop", loop), ("dis", dis), ("spectrum", spectrum), ("plane", plane), ("diagrams", diagrams), ("scenarios", scenarios), ("slac", slac), ("pdfs", pdfs), ("qx", qx), ("ud", ud), ("f2pn", f2pn)):
        (OUT / f"{name}.svg").write_text(fn())
        print("wrote", name)
    # check the sum rules of the toy
    N = 200000
    xs = [(i + 0.5) / N for i in range(N)]
    ip = sum(F2p(x) for x in xs) / N
    inn = sum(F2n(x) for x in xs) / N
    print(f"int F2p = {ip:.3f}, int F2n = {inn:.3f}, quark momentum 9/5 sum = {1.8 * (ip + inn):.3f}")
    print(f"momentum: uv {sum(xuv(x) for x in xs) / N:.3f} dv {sum(xdv(x) for x in xs) / N:.3f} "
          f"sea {sum(5 * xsea(x) for x in xs) / N:.3f} glue {sum(xglue(x) for x in xs) / N:.3f}")
    print(f"number: uv {sum(xuv(x) / x for x in xs) / N:.3f} dv {sum(xdv(x) / x for x in xs) / N:.3f}")
