# Lecture 15: From resolution to symmetry

KT1 2026/27, Friday 4 December 2026. Thomson, *Modern Particle Physics*, Chapter 8 (recap), Sections 9.1 and 10.1, then Chapter 9.

**Status: draft, first part only.** 31 slides, about 60 minutes. Isospin (Thomson Ch. 9) is still to be written. Plan in `slides/lectures.yml`.

## Structure

1. Seeing small things (recap): what sets the spatial resolution (λ = hc/E), the wavelength ladder (widget), one photon or a wave (photons per second in 1 W), the three lengths of a wave (λ, packet length, coherent width), wave-packet widget, spatial resolution as a momentum transfer (Fourier transform, Bragg).
2. Q² as the invariant spatial resolution: q as a four-vector, Q² = 4EE′ sin²(θ/2), the lab versus the Breit frame (|q|² = Q² + ν²), Breit-frame widget, why the invariant.
3. Lagrangians and symmetries: why a Lagrangian, Dirac and Maxwell from 𝓛, indices as spaces, symmetries of S, Noether, the phase current, global versus local, clock-grid widget, the covariant derivative, the QED vertex and a massless photon for free, phases as conventions, groups (four rules), generators and algebra, representations and multiplets, the symmetries ahead.
4. Take-home messages.

## Widgets

All are self-contained, no external requests. Posters are headless-Chrome screenshots at 1920×1080.

- `widgets/ladder.html`: the wavelength ladder from 1 km to 1 am, with sources above the axis and objects below; objects larger than λ are highlighted. Readouts: E, λ, photons per second in 1 W, smallest object resolved. URL parameter `?lambda=` (in m).
- `widgets/packet.html`: a wave packet meets two point scatterers. Sliders for λ, the packet length ℓ‖ and the coherent width ℓ⊥ (all in units of d). The arriving field at each instant is a sum of 14 plane waves with transverse wavenumbers κ ~ N(0, 1/ℓ⊥) and frequency offsets Ω ~ N(0, c/ℓ‖), so ⟨E(x)E*(x′)⟩ = exp[−(x − x′)²/2ℓ⊥²] and the front changes shape every coherence time. Crests are drawn from the phase (relative to the axis) and fade with the amplitude, so they bend and break on the scale ℓ⊥ (speckle). The screen shows the recorded time average I(θ) ∝ 1 + V cos(2π d sinθ/λ), V = exp(−d²/2ℓ⊥²) exp(−(d sinθ)²/2ℓ‖²), and the pattern of one instant (brightness rescaled), which is well defined but wanders. The beam is wider than the picture: ℓ⊥ is a correlation length, not the beam width. `?static` freezes the packet on the scatterers at a well-lit instant (for the poster); `?lam=&lpar=&lperp=` set the sliders.
- `widgets/breit.html`: e⁻p kinematics boosted along q. Momentum arrows in the current frame and the (ν′, |q′|) plane, where every frame lies on the hyperbola of fixed Q². Buttons for the lab and the Breit frame. Beam energy set by y = 0.3. `?Q2=…&x=…&frame=breit`.
- `widgets/gauge.html`: a 7 × 4 grid of clocks (phase of ψ), link pointers (A) and squares (sum of the links around them, the flux). Global rotation, local rotation with updated links, local rotation with frozen links; a table shows what each step changed.

Posters are regenerated with

```sh
cd slides/lectures/Lecture_15/widgets
"/Applications/Google Chrome.app/Contents/MacOS/Google Chrome" --headless=new --hide-scrollbars --window-size=1920,1080 --virtual-time-budget=2500 --screenshot="$PWD/packet-poster.png" "file://$PWD/packet.html?static"
```

(likewise `ladder.html`, `breit.html?frame=breit`, `gauge.html`).

`layout.html` and `lecture.css` are copied from Lecture 14.

## Open points

- Isospin part to be added.
- Sign conventions: the covariant derivative follows Thomson 10.1 (D_μ = ∂_μ + iqA_μ); the notes relate the vertex to the −ieγ^μ of Lecture 11.
