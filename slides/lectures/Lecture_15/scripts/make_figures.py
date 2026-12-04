"""Original teaching figures for Lecture 15 (from resolution to symmetry), plain SVG.

Run from the repository root:
    python3 slides/lectures/Lecture_15/scripts/make_figures.py
No dependencies. Drawing helpers come from Lecture 11.
"""
import sys
from math import cos, pi, radians, sin, tan
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "Lecture_11" / "scripts"))
from make_figures import BLUE, GREEN, INK, MUTED, ORANGE, Plot, arrow, dot, fermion, line, svg, text, wavy  # noqa: E402

OUT = Path(__file__).resolve().parent.parent / "figures"
HBARC = 0.1973  # GeV fm
HALO = 'style="paint-order:stroke;stroke:#fff;stroke-width:10px;stroke-linejoin:round"'


def qd():
    """Two point scatterers a distance d apart: |A(q)|^2 / |A(0)|^2 = cos^2(q d / 2ħc), for three d.
    The smaller the separation, the larger the q at which the pattern first changes."""
    W, H = 1150, 720
    P = Plot(W, H, (0, 3.2), (0, 1.12), left=120, right=40, top=40, bottom=110)
    b = [P.frame([(x, f"{x:g}") for x in (0, 0.5, 1, 1.5, 2, 2.5, 3)],
                 [(y, f"{y:g}") for y in (0, 0.5, 1)],
                 "momentum transfer q (GeV)", "|A(q)|² / |A(0)|²")]
    for d, col in ((1.0, BLUE), (0.5, ORANGE), (0.25, GREEN)):
        q0 = pi * HBARC / d                       # first zero: here the two points start to show
        pts = [(q0 * i / 400, cos(q0 * i / 400 * d / (2 * HBARC)) ** 2) for i in range(401)]   # up to the first zero only
        b.append(f'<path d="M{" L".join(f"{P.X(x):.1f},{P.Y(y):.1f}" for x, y in pts)}" fill="none" stroke="{col}" stroke-width="6"/>')
        b.append(dot(P.X(q0), P.Y(0), 12, col))
        b.append(text(P.X(q0) + 18, P.Y(0.06), f"d = {d:g} fm", 30, col, "start", 700, HALO))
    b.append(text(P.X(0.06), P.Y(1.045), "q ≪ ħc/d: looks like one point", 28, MUTED, "start"))
    b.append(text(P.X(3.12), P.Y(0.86), "first dip at q = πħc/d", 30, INK, "end", 700))
    b.append(text(P.X(3.12), P.Y(0.86) + 40, "smaller d needs larger q", 28, MUTED, "end"))
    return svg(W, H, "".join(b))


YELLOW, YEDGE = "#f2c230", "#b88a00"
SHAPES = {
    "sq": lambda x, y, r: f'<rect x="{x - r:.1f}" y="{y - r:.1f}" width="{2 * r:.1f}" height="{2 * r:.1f}" rx="{0.12 * r:.1f}" fill="{BLUE}"/>',
    "ci": lambda x, y, r: f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{1.1 * r:.1f}" fill="{YELLOW}" stroke="{YEDGE}" stroke-width="3"/>',
    "tr": lambda x, y, r: (f'<polygon points="{x:.1f},{y - 1.2 * r:.1f} {x + 1.15 * r:.1f},{y + 0.85 * r:.1f} '
                           f'{x - 1.15 * r:.1f},{y + 0.85 * r:.1f}" fill="{GREEN}"/>'),
}
START = ("sq", "ci", "tr")
# (123): the object in place 1 goes to place 2, 2 to 3, 3 to 1
PERMS = {"e": (1, 2, 3), "(12)": (2, 1, 3), "(23)": (1, 3, 2), "(13)": (3, 2, 1), "(123)": (2, 3, 1), "(132)": (3, 1, 2)}


def act(name, state):
    out = [None] * 3
    for i, obj in enumerate(state):
        out[PERMS[name][i] - 1] = obj
    return tuple(out)


def row(cx, cy, state, r, gap, places=False):
    b = []
    for i, obj in enumerate(state):
        x = cx + (i - 1) * gap
        if places:
            b.append(f'<rect x="{x - gap / 2 + 8:.1f}" y="{cy - 1.6 * r:.1f}" width="{gap - 16:.1f}" height="{3.2 * r:.1f}" rx="10" '
                     f'fill="none" stroke="#c9d4dd" stroke-width="2" stroke-dasharray="7 7"/>')
            b.append(text(x, cy + 1.6 * r + 34, str(i + 1), 26, MUTED, "middle"))
        b.append(SHAPES[obj](x, cy, r))
    return "".join(b)


def s3():
    """Three objects, the six reorderings of them, and two in a row giving a third."""
    W, H = 1100, 800
    b = [text(W / 2, 40, "the state: three objects in three places", 32, MUTED, "middle"),
         row(W / 2, 125, START, 38, 120, places=True)]
    b.append(text(W / 2, 270, "the six actions", 32, MUTED, "middle"))
    for k, name in enumerate(PERMS):
        cx, cy = 225 + 345 * (k % 3), 350 + 140 * (k // 3)
        b.append(text(cx - 112, cy + 10, name, 34, INK, "end", 700, 'font-style="italic"' if name == "e" else ""))
        b.append(row(cx + 20, cy, act(name, START), 26, 74))
    y = 700
    s1 = act("(23)", START); s2 = act("(12)", s1)
    b.append(text(W / 2, y - 80, "two in a row", 32, MUTED, "middle"))
    b.append(row(130, y, START, 22, 62))
    b.append(arrow(232, y, 338, y, INK, 3, 16)); b.append(text(285, y - 22, "(23)", 30, INK, "middle", 700))
    b.append(row(440, y, s1, 22, 62))
    b.append(arrow(542, y, 648, y, INK, 3, 16)); b.append(text(595, y - 22, "(12)", 30, INK, "middle", 700))
    b.append(row(750, y, s2, 22, 62))
    b.append(text(850, y + 10, "= (123)", 34, BLUE, "start", 700))
    return svg(W, H, "".join(b))


def dis_lab():
    """e p -> e X in the lab: beam along z, proton at rest, the electron scattered by theta (drawn larger
    than 6 degrees), the virtual photon q and the hadronic system X of mass W. Four-vectors as labels."""
    W, H = 1150, 720
    vx, vy = 470, 250                       # electron vertex
    ang = radians(24)                       # drawn angle, exaggerated
    ex, ey = vx + 560 * cos(ang), vy - 560 * sin(ang)
    bx, by = 600, 560                       # hadronic blob
    b = [fermion(40, vy, vx, vy, INK, 5),
         fermion(vx, vy, ex, ey, INK, 5),
         line(vx, vy, vx + 520, vy, MUTED, 3, "10 10")]
    r = 300                                 # the angle arc
    b.append(f'<path d="M{vx + r},{vy} A{r},{r} 0 0 0 {vx + r * cos(ang):.1f},{vy - r * sin(ang):.1f}" '
             f'fill="none" stroke="{ORANGE}" stroke-width="4"/>')
    b.append(text(vx + r + 18, vy - 0.42 * r * sin(ang) + 12, "θ", 40, ORANGE, "start", 700))
    b.append(text(40, vy - 30, "e⁻,  k = (E, 0, 0, E)", 32, INK, "start", 700, HALO))
    b.append(text(700, 105, "k′ = (E′, E′ sinθ, 0, E′ cosθ)", 32, INK, "end", 700, HALO))
    b.append(wavy(vx, vy, bx - 40, by - 30, ORANGE, 11))
    b.append(text(vx - 20, (vy + by) / 2 + 20, "q = k − k′", 32, ORANGE, "end", 700, HALO))
    b.append(line(40, by, bx - 70, by, BLUE, 12))
    b.append(text(40, by + 62, "p, proton at rest:", 30, BLUE, "start", 700))
    b.append(text(40, by + 100, "p = (M, 0, 0, 0)", 30, BLUE, "start", 700))
    for k in range(5):                      # the hadrons of X
        a = radians(-28 + 14 * k)
        x0, y0 = bx + 60 * cos(a), by - 45 * sin(a)
        b.append(arrow(x0, y0, bx + 330 * cos(a), by - 230 * sin(a), GREEN, 4, 20))
    b.append(f'<ellipse cx="{bx}" cy="{by}" rx="75" ry="55" fill="#e3e9ee" stroke="{INK}" stroke-width="3"/>')
    b.append(text(bx + 370, by + 10, "X", 40, GREEN, "start", 700))
    b.append(text(bx + 370, by + 52, "W² = (p + q)²", 30, GREEN, "start", 700))
    return svg(W, H, "".join(b))


if __name__ == "__main__":
    OUT.mkdir(exist_ok=True)
    for name, fn in (("qd", qd), ("s3", s3), ("dis-lab", dis_lab)):
        (OUT / f"{name}.svg").write_text(fn())
        print("wrote", name)
