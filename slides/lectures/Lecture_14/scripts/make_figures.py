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
from math import exp, lgamma, log, log10, sqrt, tan, radians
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


if __name__ == "__main__":
    OUT.mkdir(exist_ok=True)
    for name, fn in (("spectrum", spectrum), ("diagrams", diagrams), ("scenarios", scenarios), ("slac", slac), ("pdfs", pdfs)):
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
