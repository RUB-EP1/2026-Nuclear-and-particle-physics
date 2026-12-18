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
