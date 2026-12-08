"""Original teaching figures for Lecture 17 (baryons from quarks), plain SVG.

Run from the repository root:
    python3 slides/lectures/Lecture_17/scripts/make_figures.py
No dependencies. The hadron drawings (bags with coloured quarks) come from Lecture 16.
"""
import importlib.util
from pathlib import Path

# Load the Lecture 16 script under its own name (it imports Lecture 11's make_figures itself).
_spec = importlib.util.spec_from_file_location(
    "l16_figures", Path(__file__).resolve().parents[2] / "Lecture_16" / "scripts" / "make_figures.py")
L16 = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(L16)
B, MUTED, hadron, hname, page = L16.B, L16.MUTED, L16.hadron, L16.hname, L16.page
decuplet, octet, delta_pp, proton_spin = L16.decuplet, L16.octet, L16.delta_pp, L16.proton_spin

OUT = Path(__file__).resolve().parent.parent / "figures"


def title_baryons():
    W, H = 1300, 400
    b = []
    for x, fl, (base, sup) in ((190, "uud", ("p", "")), (650, "uuu", ("Δ", "++")), (1110, "sss", ("Ω", "−"))):
        b.append(hadron(x, 200, 140, B(fl)))
        b.append(hname(x, 390, base, "", sup, 40, MUTED))
    return page(W, H, "".join(b))


if __name__ == "__main__":
    OUT.mkdir(exist_ok=True)
    for name, fn in (("decuplet", decuplet), ("octet", octet), ("delta-pp", delta_pp),
                     ("proton-spin", proton_spin), ("title-baryons", title_baryons)):
        (OUT / f"{name}.svg").write_text(fn())
        print("wrote", name)
