# Lecture 19 · Hadronic reactions

Status: **planned** for Fri 18 Dec 2026, 90 min (the free slot left when Lecture 13 was squeezed in before the mock exam). Plan in `slides/lectures.yml`.
Repetition from "The QCD Lagrangian" of Lecture 18, then resonances and conservation laws in hadronic reactions. Quark-model excitations and exotic hadrons are not covered (exotics: one sentence on the ground-state table).

Render: `quarto render Lecture_19.qmd`.

## Timing

| Section | Minutes |
|---|---|
| 1 · The QCD Lagrangian at the board: quark indices f, i, α (12 complex components per flavour), gluon A^a_μ (32 fields, 16 dof), vertices, what QCD conserves | 25 |
| 2 · From QCD to hadrons: α_s runs, effective degrees of freedom, ground-state mesons and baryons (reference table) | 12 |
| 3 · Strong, electromagnetic, weak: conservation table, time scales; production strong, decays mostly weak | 8 |
| 4 · Hadron scattering and production: formation vs production, Breit–Wigner amplitude, Argand widget, σ at the peak | 20 |
| 5 · Worked problem: π⁺p → Δ⁺⁺ → π⁺p (k = 227 MeV, σ ≈ 190 mb vs about 200 mb), isospin for π⁻p (3 : 1, 1 : 2); ρ and J/ψ as homework | 15 |
| 6 · Reading reactions: two V⁰s (π⁻p → K⁰Λ), allowed-or-forbidden cards | 10 |

If short of time: shorten section 2 to the ground-state table, leave "Your turn" as homework.

## Numbers (checked)

- Δ: k = 227.2 MeV at √s = 1232 MeV, g = 2, σ_peak = 8π(ħc/k)² = 18.96 fm² = 190 mb.
- ρ: k = 361.6 MeV, g = 3, σ_peak = 112 mb.
- J/ψ: 12π/M² · B_ee B_had = 1.53 mb × 0.0597 × 0.877 ≈ 80 μb; μμ continuum 86.8 nb/s = 9.05 nb.
- Measured values quoted from memory of the PDG compilations (π⁺p ≈ 200 mb, π⁻p ≈ 70 mb at the peak): check against PDG before the lecture.

## Figures

Copied from Lecture 18 (generated there by `scripts/make_figures.py`): `vertices.svg`, `alpha-s.svg`, `qcd-antiscreening.svg`, `colour-octet.svg` (the last two not on a slide yet).

## Widgets

- `widgets/argand.html` (+ `argand-poster.png`, headless Chrome at 1920 × 1080, `?E=1200`): Breit–Wigner amplitude a = x(Γ/2)/(M − E − iΓ/2) with a P-wave width Γ(E) = Γ (k/k₀)³ (1 + k₀²R²)/(1 + k²R²) · M/E, R = 1 fm, so that σ vanishes at threshold. Argand diagram with ticks every Γ/2, σ(E) = g 4π/k² |a|² in mb, Re a and Im a. Presets: Δ(1232) in π⁺p, ρ(770) in π⁺π⁻, a narrow state. Elasticity slider x = Γ_el/Γ. URL: `preset=delta|rho|narrow`, `E`, `x`.

## Summer-programme slide (slide 2)

Checked on 18 Dec 2026 on the official pages; recheck before reuse.

| Programme | Deadline | Dates | Image in `media/` |
|---|---|---|---|
| [CERN Summer Student Programme](https://careers.cern/programmes/summer-studentship/) | 21 Jan 2027, 23:59 Geneva time (job SUMM-2027) | start 14 Jun 2027, 8–13 weeks | `summer-cern-2027.jpg`: header of the official job page (CERN publishes no poster) |
| [DESY Summer Student Programme](https://summerstudents.desy.de/) | 31 Jan 2027 | 20 Jul – 9 Sep 2027 | `summer-desy-2027.jpg`: official 2027 poster (PDF from summerstudents.desy.de) |
| [GSI/FAIR Summer Student Program](https://theory.gsi.de/stud-pro/) | 31 Jan 2027 ("till Jan. 31") | 26 Jul – 16 Sep 2027 | `summer-gsi-2027.jpg`: the official page; the poster on hgs-hire.de was unreachable (503) |
| [Swiss Summer Student Particle Physics Program](https://swiss.sspp.program.phys.ethz.ch/) (EPFL, ETH, UZH, Geneva, Bern) | 2027 call not yet open; 2026 deadline 28 Mar 2026 | 2026: 13 Jul – 13 Sep | `summer-swiss-2026.jpg`: official 2026 flyer |

## Holiday projects (slide 3) and bachelor projects (slide 4)

Slide 3 cites Mikhasenko, Stahl, Segal, Parmar, Zimmer, Kazatsky, "AI in Particle Physics Education: Research Problems and Foundational Skills", arXiv:2609.05719 ([INSPIRE 3200750](https://inspirehep.net/literature/3200750)). `media/holiday-paper-p1.jpg` is its first page; `holiday-hw2-print.jpg` (Fig. 1, 3D print of the HW2 reference solution) and `holiday-hw8-characters.jpg` (Fig. 2, HW8 hadron characters) are extracted from the PDF. Open tasks named on the slide: HW 2 (pp flux / 3D), HW 8 (hadron characters), HW 9 (W mass/width), HW 10 (nuclear podcast), as in Table I of the paper.

Slide 4: bachelor projects in the group, LHCb data analysis, FPGA readout electronics, fibre mats production.
