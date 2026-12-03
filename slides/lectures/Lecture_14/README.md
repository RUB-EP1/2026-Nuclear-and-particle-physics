# Lecture 14: Deep inelastic scattering and partons

KT1 2026/27, Tuesday 1 December 2026. Thomson, *Modern Particle Physics*, Chapter 8.

**Status: given.** Plan in `slides/lectures.yml`. Inelastic scattering got its own lecture; the quark model moved to Lecture 15.

## Structure

1. From e⁻μ⁻ to e⁻p: ℳ from the diagram (Lecture 11), spinor dimensions as boxes (`spinors.svg`), the spin average, the lab frame, dσ/dΩ for a point Dirac target; a hub slide with Mott and Rutherford as limits and Rosenbluth as a generalisation; the magnetic moment (current loop with a battery, `loop.svg`); the general vertex (F₁, F₂ versus G_E, G_M); a table of the four meanings of F. One formula step per slide.
2. Recap: the Q² dependence as a picture of the target. Elastic kinematics has one variable, x = 1 (kinematics widget, elastic mode).
3. Breaking the proton, kinematics first: the e⁻p → e⁻X diagram (`dis.svg`), Q² as the virtuality, x as a number measured from the electron (SLAC-like table) and what it means (distance from elastic; momentum fraction in the parton model, then "Which parton is hit?" with ξ = x at the board), ν and y by name only, a summary table, then the spectrum with the (ν, Q²) plane, resonance region versus DIS.
4. From G_E, G_M to F₁, F₂ (title with real subscripts; the footer keeps them): the elastic cross section in Q², y form, then d²σ/dx dQ² with two structure functions; elastic as δ(1 − x). Technical, no derivation; the hadronic tensor is in the backup.
5. What F₂ becomes: point (δ(1 − x)), cloud (falls like a form factor), constituents (coherent Z² versus incoherent Σeᵢ², the Coulomb sum rule), quasi-elastic peak at x = m/M with a width set by the motion, four-scenario figure, structure widget with the full ladder.
6. Bjorken scaling and the parton model (core): the SLAC surprise, scaling means no scale, Feynman's fast proton, F₂ = x Σ e_q² q(x) (board), Callan–Gross, quick-check cards.
7. What is inside the proton (consolidation, step by step): what q(x) counts (number and momentum integrals, the static-quark example), q(x) versus x q(x) (`qx.svg`), u and d (`ud.svg`, d_v/u_v), F₂ for p and n with isospin, the ratio F₂ⁿ/F₂ᵖ (`f2pn.svg`), counting sum rules (with Gross–Llewellyn Smith), the momentum sum rule (gluons carry about half), Gottfried (d̄ > ū), PDFs and scaling violations.
8. Take-home messages, exit questions, next time. Backup: hadronic tensor, Bloom–Gilman duality, references.

## Widgets

Both are self-contained, no external requests; posters are headless-Chrome screenshots at 1920×1080.

- `widgets/structure.html`: structure explorer. One toy model with presets that form a ladder: point-like proton, smooth cloud, three static point-like quarks, bound quarks, + gluons and sea, a realistic proton, ¹²C. URL parameter `?preset=1…7`. Shown once, in section 5 (preset 3), not in the recap.
  - Elastic strength (Σeᵢ)² f² f_c², inelastic strength Σeᵢ² (1 − f²) f_c² (closure, McVoy–Van Hove), with f the cloud form factor (dipole of the chosen rms; ¹²C: harmonic oscillator, a = 1.64 fm) and f_c the constituent's own dipole form factor.
  - The inelastic strength is spread in x by a Beta distribution with mean m/M and width σ_p/M (so σ_p is a momentum spread, the same knob for quarks and for Fermi motion in carbon).
  - Gluon and sea momentum fractions are sliders; the realistic preset uses x u_v ∝ x^0.65 (1 − x)³, x d_v ∝ x^0.65 (1 − x)⁴, x q̄ ∝ x^−0.2 (1 − x)⁷, with momentum fractions 0.28, 0.115, 0.16 (sea), 0.445 (gluons). This gives ∫F₂ᵖ = 0.176 and ∫F₂ⁿ = 0.121 (data ≈ 0.18, 0.12).
  - Two panels only: the target cartoon and the spectrum (no strength-versus-Q² panel, no sum-rules panel). The legend is drawn inside the spectrum at a fixed top-right position.
  - Options: d̄ − ū with ∫ = 0.12 (E866), schematic scaling violations F₂ × (Q²/10 GeV²)^λ(x).
  - The spectrum can be shown in x, log x, ν or W; shaded: W < 2 GeV, W < M + m_π, and y > 1 at HERA.
  - Illustrative toy, not a fit; G_E = G_M and spin terms ignored.
- `widgets/kinematics.html`: e⁻p kinematics. Lab picture, the (θ, E′) plane with the elastic curve, and the (ν, Q²) plane with the elastic line Q² = 2Mν. In elastic mode the point is stuck on the curve (one variable); in inelastic mode it moves freely below it. Lines of constant W and x. URL parameter `?mode=el|in`. Default beam 5 GeV, not the Sheet 7 values.

## Figures

`scripts/make_figures.py` writes `figures/*.svg` (plain SVG, drawing helpers from Lecture 11). Run it from the repository root:

```sh
python3 slides/lectures/Lecture_14/scripts/make_figures.py
```

- `shapes.svg`: six densities ρ(r) (point, exponential, Gaussian, uniform, Fermi, two steps) above their |F|² (log) versus |q²| (linear), computed numerically by the script (Fourier–Bessel integral), same scales in every column.
- `spinors.svg`: ℳ for e⁻μ⁻ as row × matrix × column boxes.
- `loop.svg`: current loop, 1.5 V and 1.5 kΩ, μ = IA.
- `dis.svg`: e⁻p → e⁻X with the proton breaking up.
- `emu-tchannel.svg`: copied from Lecture 11.
- `spectrum.svg`: schematic W spectrum.
- `plane.svg`: the (ν, Q²) plane at E = 5 GeV: forbidden region, elastic line, resonance lines W = const (Δ, N(1520), N(1680)), W = 2 GeV, lines of constant x, and the fixed-angle path (θ = 20°) that gives the spectrum. Shown next to `spectrum.svg` on "The proton breaks up".
- `diagrams.svg`: elastic, inelastic and parton-model diagrams.
- `scenarios.svg`: F₂(x) for four scenarios, after Halzen and Martin, Fig. 9.6.
- `slac.svg`: σ/σ_Mott versus Q² at 6°, elastic (dipole) versus inelastic at W = 2, 3, 3.5 GeV. It is computed from the toy partons, not data; the notes point to the original figure.
- `pdfs.svg`: toy parton distributions.
- `qx.svg`, `ud.svg`, `f2pn.svg`: number versus momentum density, u versus d, proton versus neutron, all from the same toy partons.

The script also prints the toy's sum-rule checks.

`layout.html` and `lecture.css` are copied from Lecture 13.

## Open points

- 90 minutes is tight. The notes on the title slide list what to drop.
- Consider replacing `slac.svg` with the original Breidenbach et al. (1969) figure, if its licence allows.
- Sheet 7 (due 8 Dec) overlaps section 2 and ξ = x. The slides state these results; the sheet asks students to prove them.
