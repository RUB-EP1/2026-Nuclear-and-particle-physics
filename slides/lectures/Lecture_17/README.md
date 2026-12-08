# Lecture 17: Baryons from quarks

KT1 2026/27, Friday 11 December 2026. Thomson, *Modern Particle Physics*, Chapters 9–10.

**Status: draft, first part only.** 11 slides, about 30 minutes, carried over from Lecture 16 (which stopped after the meson nonet). QCD (Thomson Ch. 10) still to be written. Not yet linked from the course index. Plan in `slides/lectures.yml`.

## Structure

1. SU(3) baryons: 3 ⊗ 3 ⊗ 3 = 10 ⊕ 8 ⊕ 8 ⊕ 1, the decuplet and the Ω⁻, the octet.
2. Spin × flavour: the full baryon wavefunction and the Δ⁺⁺, mixed-symmetry spin and flavour states, the proton wavefunction, the magnetic moment operator and μ_p/μ_n, quick check on μ(Δ⁺⁺).
3. Take-home messages.

## Figures

`scripts/make_figures.py` writes `figures/*.svg`, using the hadron drawings of Lecture 16 (loaded from `Lecture_16/scripts/make_figures.py`). Run from the repository root:

```sh
python3 slides/lectures/Lecture_17/scripts/make_figures.py
```

- `title-baryons.svg`: p, Δ⁺⁺, Ω⁻ (title slide).
- `decuplet.svg` (mass ladder, Ω⁻ highlighted), `octet.svg`.
- `delta-pp.svg`, `proton-spin.svg` (the two spin configurations of p↑ with their weights and magnetic moments).

`layout.html` and `lecture.css` are copied from Lecture 16.

## Conventions

- Proton wavefunction p↑ = (φ_S χ_S + φ_A χ_A)/√2, mixed symmetry in quarks 1 and 2 (Thomson eq. 9.40).
