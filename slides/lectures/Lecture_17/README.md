# Lecture 17: SU(3) multiplets and the hadron zoo

KT1 2026/27, Friday 11 December 2026. Thomson, *Modern Particle Physics*, Chapter 9.

**Status: given on 11 Dec 2026: sections 1–4 and the SU(4) explanation with its 3D widget.** The decuplet and octet walks, the three-spin ladder, the proton, magnetic moments, charm baryons and the hadron classes moved to Lecture 18. QCD (degrees of freedom, Lagrangian, confinement) moved to Lecture 18. Plan in `slides/lectures.yml`.

## Timing

| Section | Minutes | Content |
|---|---|---|
| 1 · Repetition | ~26 | a representation as a closed set of states, spin widget (rotations mix m, never j; from Lecture 1/16), SU(2) irreps of every size 2j + 1, adding two spins, the 6-state product basis e₁…e₆ and its 6 × 6 rotation matrix, block-diagonal irreps, ½ ⊗ ½ = 1 ⊕ 0 sketch, singlet/triplet (AEPSHEP 2026 Lecture 1), PDG-style CG table worked at the board, Clebsch–Gordan (1 ⊗ ½ for πN), quick check ½ ⊗ ½ ⊗ ½ |
| 2 · Isospin: rotating quarks | ~21 | flavour vectors u = (1,0), d = (0,1), a rotation as a bit of u and a bit of d, isospin as the length, good and bad diquarks (½ ⊗ ½), baryons (½ ⊗ ½ ⊗ ½), antiquarks (−d̄, ū), meson triplet and singlet, all with quark pictures; [H, I] = 0 means equal masses along a multiplet (Σc triplet, the middle dot in the product basis, Λc as the other combination); check-up with four questions |
| 3 · SU(3) multiplets | ~27 | flavour rotations, strangeness (associated production) and hypercharge Y = B + S, Q = I₃ + Y/2, patterns 1 … 10, every line an SU(2) multiplet, 3 ⊗ 3, widget, 3 ⊗ 3 ⊗ 3 |
| 4 · How the multiplets were found | ~50 | zoo, beamline, bubble chambers, Δ(1232) and 3 : 1, mesons, octet; decuplet in 1962 with an empty corner (students predict Q, S, mass), too light to decay strongly (thresholds), production and decay chain, the Ω⁻ event; then the Δ⁺⁺ puzzle as a student task, lithium vs Δ⁺⁺, colour as the way out. Learning goals in the section-slide notes |
| 5 · Add charm: SU(4) in 3D | ~8 | quark tetrahedron, 4 ⊗ 4̄ = 15 ⊕ 1, su4-3d widget |
| Wrap-up | ~4 | take-home, exit questions |

Cuts for 90 minutes: drop the vector nonet, the beamline details, the multiplet-multiplier demo and the quick check (about −12 min), and carry sections 5–6 over to open Lecture 18.

## Widgets

- `widgets/tensor-product.html`: multiplies two multiplets of SU(2) (j = 0 … 2) or SU(3) (1, 3, 3̄, 6, 6̄, 8, 10) and peels the product into irreps one at a time. SU(2): columns of states per m; SU(3): weight diagram with rings for multiple states at one point, hull of each peeled irrep in its colour. Peel rule: the remaining weight maximal for 5p + 4q in Dynkin labels (positive on both simple roots). Weight multiplicities from the shell rule (hulls of (p−k, q−k)). URL: `g=su2|su3`, `a`, `b` (2j for SU(2); `1, 3, 3bar, 6, 6bar, 8, 10` for SU(3)), `peel=all|N`, `static`. Poster: 3 ⊗ 3 peeled.
- `widgets/hadron-classes.html`: the 10 meson and 24 baryon classes as bags with coloured quarks (the Lecture 16 drawing style, redrawn in JavaScript); click a class for quark content, charge partners, example masses and first observation / status. Idea from the AEPSHEP 2026 Lecture 1 widget, own drawing and data. URL: `tab=baryons`, `sel=N`, `static`. Poster: baryon tab with Ξcc selected.

- `widgets/spin-rotation.html` (+ poster): copied from Lecture 16 (originally Lecture 1).
- `widgets/decuplet-ladders.html` (section 4): start at u↑u↑u↑ = Δ⁺⁺, M = 3/2; buttons apply I±, U±, V± (u ↔ d, d ↔ s, u ↔ s) and S±, each as a sum over the three quarks; the state is shown symbolically as a sum of components u↑u↑d↓ …, each quark with its flavour and spin (normalised, with the factor), highlighted in the decuplet and on the spin ladder; 0 at an edge. Reaches all 40 states of 10 × 4, never the octet. URL: `ops=Im,Um,Sm` (p = +, m = −), `static`; `rep=8` switches to the octet starting from p↑ (used in Lecture 18 as `baryon-ladders.html`, keep the two files in sync). Poster: I₋ S₋ → Δ⁺, M = ½ (nine components).
- `widgets/ladder.html` (backup, uncounted): three spins ½ (or u, d quarks): amplitudes of the 8 product states as bars; apply S₋, S₊ (I₋, I₊ in flavour mode) and the swaps P₁₂, P₂₃, P₁₃; each step normalised with the factor shown; readouts S(S+1), M and the symmetry under each swap. Presets ↑↑↑, χ_MS, χ_MA, ↑↑↓. URL: `mode=spin|flavour`, `start=top|ms|ma|prod`, `ops=lower,p12,…`, `static`. Poster: S₋↑↑↑.
- `widgets/su4-3d.html`: rotatable 3D SU(4) weight diagrams (4, 4̄, mesons 0⁻ and 1⁻, baryons ½⁺ and 3/2⁺); axes I₃, Y, charm; colour by charm; dashed = not yet observed; click a point for quark content and mass; height switchable to the measured mass (with a 1 GeV scale bar) to show the breaking. Masses from the PDG; unobserved states (Ξcc⁺, Ξcc*, Ωcc*, Ωccc) and Ωcc carry model estimates. URL: `m=4|4bar|P|V|B12|B32`, `z=c|mass`, `phi`, `tilt`, `sel`, `nonames`, `static`. Poster: mesons 0⁻.

Posters made with headless Chrome at 1920 × 1080 (`?static`).

## Figures

`scripts/make_figures.py` writes `figures/*.svg` (no dependencies; hadron drawings and the octet, decuplet, nonet, triplet diagrams come from `Lecture_16/scripts/make_figures.py`). Run from the repository root:

```sh
python3 slides/lectures/Lecture_17/scripts/make_figures.py
```

It checks the SU(3) weight multiplicities against the dimension formula (8, 10, 27, 15, 6) before writing.

- `title-zoo.svg`: π⁺, K⁺, p, Δ⁺⁺, Ω⁻.
- `su2-sticks.svg`, `stick-product.svg` (1 ⊗ ½: columns, peeling, block-diagonal matrix).
- `su3-triplets.svg`, `su3-gallery.svg` (1, 3, 3̄, 6, 8, 10), `su3-lines.svg` (octet along I, U, V), `product-3x3.svg`, `chain-333.svg`.
- `nonet.svg`, `vector-nonet.svg`, `octet.svg`, `decuplet.svg`, `delta-pp.svg`.
- `pion-proton.svg`: σ_tot(π⁺p) and σ_tot(π⁻p) versus √s from the PDG data files in `data/` (rpp2022-pipp_total.dat, rpp2022-pimp_total.dat, downloaded 10 December 2026 from pdg.lbl.gov/2024/hadronic-xsections/); the Anderson–Fermi–Long–Nagle 1952 points highlighted.
- `beamline.svg`: schematic of a 1960s fixed-target bubble-chamber experiment.
- `omega-event.svg`: schematic topology of the first Ω⁻ event, redrawn after Barnes et al., PRL 12 (1964) 204 (not to scale); `omega-chain.svg`: the decay chain.
- `meson-classes.svg`, `baryon-classes.svg`.
- `proton-spin.svg` (section 4).
- `half-half.svg`: ½ ⊗ ½ columns and the 4 × 4 → 3 ⊕ 1 block matrix.
- `cg-table.svg`: Clebsch–Gordan coefficients for ½ × ½ and 1 × ½, redrawn in the PDG layout (values typed in, Condon–Shortley).
- `flavour-vector.svg`, `isospin-multiplets.svg`, `diquarks.svg`, `iso-baryons.svg`, `iso-antiquarks.svg`, `iso-mesons.svg`: the isospin section, with the Lecture 16 bags.
- `sigmac-multiplet.svg`: Σc triplet with I± arrows and masses, Σc⁺ and Λc⁺ written in the product basis.
- `decuplet-1962.svg`: the decuplet as known in July 1962, empty Ω corner, mass ladder with a question mark.
- `omega-thresholds.svg`: mass scale with the closed strong (S = −3) and open weak (ΔS = 1) channels of the Ω⁻.
- `pauli-puzzle.svg`, `colour-label.svg`: lithium shells against u↑u↑u↑ in the lowest level, without and with colour.
- `hypercharge.svg`: Y = 2 × mean charge of an isospin multiplet, for the quark triplet and the baryon octet.
- `spin-ladder.svg`: 2 ⊗ 2 ⊗ 2 = 4 ⊕ 2 ⊕ 2 built with S₋ and orthogonality.
- `su4-gallery.svg` (4 as a tetrahedron, 15 ⊕ 1 as a cuboctahedron) and `su4-baryons.svg` (20′ and 20, sliced by charm): fixed-angle projections of the SU(4) weights; quark corners of a regular tetrahedron, (I₃, Y·√3/2, C·√(2/3)); edges join states one root apart. The script checks the state counts (4, 16, 20, 20).
- Copied from the AEPSHEP 2026 Lecture 1 (lecturer's own): `spin-singlet-triplet.svg` (TikZ output; source not in that repository), `rho-spin.svg`, `pion-spin.svg` (cartoons); the vector-addition drawing on "Adding two spins" is inline SVG in the qmd.

## Third-party media

| File | Source | Terms |
|---|---|---|
| `figures/alvarez-72inch.jpg` | "Luis Alvarez at the 72-inch bubble chamber", 21 July 1958, Lawrence Berkeley National Laboratory, via Wikimedia Commons (DPLA), resized | Public domain (US DOE) |
| `figures/lambda-event-1959.jpg` | "Bubble chamber event. Decay of neutral lambda, anti-lambda hyperons", c. July 1959, LBNL, via Wikimedia Commons (DPLA), resized | Public domain (US DOE) |
| `figures/discoveries-per-year.png` | LHCb collaboration, LHCb-FIGURE-2026-010 (September 2026), panel as cropped for the AEPSHEP 2026 lectures | CC BY 4.0, credited on the slide |
| `figures/facility-timeline.png` | same record, not used on a slide (kept for questions) | CC BY 4.0 |
| `data/rpp2022-pi*p_total.dat` | Particle Data Group | cite PDG |

## Open points

- Ωcc status ("observed, LHCb 2026") is taken from the AEPSHEP 2026 lecture; check against the PDG before publishing.
- A photograph of the original Ω⁻ event (Brookhaven) would be good next to the schematic; no openly licensed copy found, so none is included.
- Given 11 Dec 2026: sections 1–4 and SU(4); the rest opens Lecture 18. `widgets/decuplet-ladders.html`, `ladder.html`, `hadron-classes.html` and figures such as `spin-ladder.svg`, `proton-spin.svg`, `su4-baryons.svg` are no longer used on L17 slides (except the Ladder-lab backup) but stay here as sources for Lecture 18.
- Ωcc mass in the SU(4) widget is a model value; Ωcc is drawn as observed only to match the class slide.
