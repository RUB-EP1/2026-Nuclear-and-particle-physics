# Lecture 16: From group theory to physical laws

KT1 2026/27, Tuesday 8 December 2026. Thomson, *Modern Particle Physics*, Chapter 9.

**Status: draft.** 42 slides, about 90 minutes. Plan in `slides/lectures.yml`.

## Structure

1. Groups, repeated: what is a group (S₃ figure from Lecture 15), Z₆ next to S₃, the two tables and the orders of elements, what defines a group, representations (definition), examples (Z₆, S₃, U(1); R(φ) as two phases in another basis).
2. Rotations and angular momentum: SO(3), reflections (det = −1), SU(2) as the double cover, generators and J², the math–physics dictionary, J = 1 in the |j,m⟩ and in the x, y, z basis, Wigner D-matrices, the spin widget from Lecture 1, adding two spins as a change of basis, one diagonal operator, states and operators.
3. Isospin: flavour rotations, u and d as |½, ±½⟩, Ξcc (one light quark), qqc: Σc triplet and Λc singlet, Clebsch–Gordan, counting dimensions, antiquarks and the pions, isospin counts light quarks, Q = I₃ + Y/2.
4. SU(3) flavour: weights and ladders, the pseudoscalar nonet, the decuplet and the Ω⁻, the octet.
5. Spin × flavour: the full baryon wavefunction and the Δ⁺⁺, mixed-symmetry states, the proton wavefunction, the magnetic moment operator and μ_p/μ_n, quick check on μ(Δ⁺⁺).

## Figures

`scripts/make_figures.py` writes `figures/*.svg` (plain SVG, drawing helpers from Lecture 11). Run from the repository root:

```sh
python3 slides/lectures/Lecture_16/scripts/make_figures.py
```

Hadrons are drawn as bags with quark balls inside (`hadron()`): quarks red, green, blue; antiquarks in the anticolours cyan, magenta, yellow with a bar over the letter; grey balls where a meson is a superposition (π⁰, η, η′); curly gluon lines between the quarks; optional spin arrows, a glow (observed highlight) and a dashed bag (not yet observed).

- `title-hadrons.svg`: p, π⁺, Ξcc⁺⁺, Ω⁻ (title slide).
- `s3-z6.svg`: triangle (S₃) and pinwheel (Z₆) with the orders of their elements.
- `o3-islands.svg`: O(3) as two disconnected pieces, rotations and det = −1.
- `tensor-blocks.svg`: D^½ ⊗ D^½ in the product basis and block-diagonal in the |J, M⟩ basis.
- `ud-doublet.svg`, `xicc.svg`, `sigmac.svg` (Σc and Λc at their masses), `pions.svg`, `isospin-ladders.svg`.
- `su3-triplets.svg`, `nonet.svg`, `octet.svg`, `decuplet.svg` (with the mass ladder, Ω⁻ highlighted).
- `delta-pp.svg`, `proton-spin.svg` (the two spin configurations of p↑ with their weights and magnetic moments).
- `s3.svg` is copied from Lecture 15.

## Widgets

- `widgets/spin-rotation.html`: copied from Lecture 1 (documentation in `Lecture_1/widgets/spin-rotation.md`). Poster: `spin-rotation-poster.png`, regenerated with headless Chrome at 1700×800.

`layout.html` and `lecture.css` are copied from Lecture 15, with a Lecture 16 block at the end of `lecture.css`.

## Conventions

- J = 1 basis ordered m = +1, 0, −1: J_z = diag(1, 0, −1), R_z(θ) = diag(e^{−iθ}, 1, e^{iθ}); Cartesian states with Condon–Shortley phases.
- Antiquark doublet (−d̄, ū) as in Thomson 9.3: π⁺ = −ud̄, π⁰ = (uū − dd̄)/√2, π⁻ = dū.
- Proton wavefunction p↑ = (φ_S χ_S + φ_A χ_A)/√2, mixed symmetry in quarks 1 and 2 (Thomson eq. 9.40).
