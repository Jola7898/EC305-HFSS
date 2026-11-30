# EXP3 · Rectangular Waveguide: Modes, Cutoff and Loss

> Simulate a standard WR-90 (X-band) rectangular waveguide in three configurations
> (**A** air-filled with ideal walls, **B** Teflon-filled, **C** air-filled with copper walls)
> and study the propagation constant $\gamma = \alpha + j\beta$ of its first five modes.

<p align="center">
  <img src="figures/EXP3A_model.png" width="32%" alt="EXP3A model">
  <img src="figures/EXP3B_model.png" width="32%" alt="EXP3B model">
  <img src="figures/EXP3C_model.png" width="32%" alt="EXP3C model">
</p>

## Aim
1. Find the cutoff frequencies of the TE₁₀, TE₂₀, TE₀₁ and TE₁₁/TM₁₁ modes and compare them with theory.
2. See how a dielectric filling changes cutoff and phase constant.
3. Quantify conductor loss (copper walls) and dielectric loss (Teflon) of the dominant TE₁₀ mode.

## Theory
For a guide of inner dimensions $a \times b$ filled with a dielectric $\varepsilon_r$:

$$f_{c,mn} = \frac{c}{2\sqrt{\varepsilon_r}}\sqrt{\left(\frac{m}{a}\right)^2 + \left(\frac{n}{b}\right)^2},
\qquad
\beta_{mn} = \sqrt{k^2 - k_{c,mn}^2},\quad k = \frac{2\pi f\sqrt{\varepsilon_r}}{c}$$

Below cutoff, β is imaginary and the mode decays as $e^{-\alpha z}$ (an *evanescent* mode). Above cutoff it propagates with guide wavelength $\lambda_g = 2\pi/\beta > \lambda$.

**Conductor loss** of TE₁₀ with wall surface resistance $R_s = \sqrt{\omega\mu_0 / 2\sigma}$:

$$\alpha_c = \frac{R_s}{a^3 b\,\beta k \eta}\left(2b\pi^2 + a^3 k^2\right) \quad \text{Np/m}$$

**Dielectric loss** (any TE/TM mode): $\alpha_d = \dfrac{k^2 \tan\delta}{2\beta}$ Np/m.

## Model & simulation setup

| Parameter | EXP3A | EXP3B | EXP3C |
|---|---|---|---|
| Inner size `a × b` | 22.86 × 10.16 mm (WR-90) | same | same |
| Length `l` | 100 mm | 100 mm | 100 mm |
| Filling | vacuum | `teflon_based` (εr = 2.1, tan δ = 0.001) | vacuum |
| Walls | *Perfect E* (lossless) | lossless outer boundary | **copper** shell, 1 mm thick (`aL × bL` = 24.86 × 12.16 mm), σ = 5.8 × 10⁷ S/m |
| Ports | 2 wave ports, 5 modes each | same | same |
| Solution type | HFSS Terminal Network, adaptive at 15 GHz | same | same |
| Sweep | Interpolating, 4–20 GHz, 401 points | same | same |

## Results

### Dispersion diagram: air vs Teflon
![EXP3 dispersion diagram](figures/EXP3_dispersion_air_vs_teflon.png)

Simulated curves (solid) sit on top of the analytical β (dashed).

| Mode | f_c theory (air) | f_c HFSS (air) | f_c theory (Teflon) | f_c HFSS (Teflon) |
|---|---|---|---|---|
| TE₁₀ | 6.56 GHz | 6.56 GHz | 4.52 GHz | 4.56 GHz |
| TE₂₀ | 13.11 GHz | 13.12 GHz | 9.05 GHz | 9.04 GHz |
| TE₀₁ | 14.75 GHz | 14.76 GHz | 10.18 GHz | 10.12 GHz |
| TE₁₁ / TM₁₁ | 16.15 GHz | 16.16 GHz | 11.14 GHz | 11.08 GHz |

At 10 GHz the air-filled TE₁₀ phase constant is **β = 158.24 rad/m** in both HFSS and theory, so λg = 39.7 mm against λ₀ = 30.0 mm.

### Attenuation
![EXP3 attenuation](figures/EXP3_attenuation.png)

| TE₁₀ loss at 10 GHz | Theory | HFSS |
|---|---|---|
| α_c (copper walls, EXP3C) | 0.01248 Np/m (0.108 dB/m) | 0.01248 Np/m |
| α_d (Teflon fill, EXP3B) | 0.1703 Np/m (1.48 dB/m) | 0.1697 Np/m |

### Guide wavelength
![EXP3 guide wavelength](figures/EXP3_guide_wavelength.png)

## Observations
- **Cutoff frequencies match theory to within 0.01 GHz** for the air-filled guide. The Teflon case is within ~0.5 %, a small mesh effect.
- **The single-mode band of WR-90 is 6.56–13.1 GHz** (TE₁₀ up to TE₂₀ cutoff), which is why X-band (8.2–12.4 GHz) uses this guide.
- **TE₁₁ and TM₁₁ are degenerate**: same cutoff, so modes 4 and 5 coincide.
- **Dielectric loading scales every cutoff by $1/\sqrt{\varepsilon_r}$** (6.56 → 4.52 GHz for εr = 2.1), raises β and shortens λg. The guide carries lower frequencies, but the single-mode bandwidth shrinks in absolute terms (4.5–9.0 GHz).
- **Below cutoff, modes are evanescent.** α is large (up to ~330 Np/m, i.e. ~2900 dB/m) and falls to zero at f_c, following $\alpha = \sqrt{k_c^2 - k^2}$.
- **Conductor loss** is very high just above cutoff, where the wave bounces almost normally between the walls. It reaches a minimum around 15–16 GHz and then rises slowly as $R_s \propto \sqrt{f}$. HFSS reproduces the analytical α_c to 4 significant figures.
- **Teflon's dielectric loss** (≈ 1.5 dB/m at 10 GHz) is about 14× the copper wall loss. That's why precision guides are air-filled.

## Conclusion
HFSS reproduces textbook waveguide theory almost exactly: cutoff frequencies, phase constants and both conductor and dielectric attenuation agree with the closed-form results. Dielectric filling lowers every cutoff by $\sqrt{\varepsilon_r}$ but adds noticeable loss, while copper walls add only ~0.1 dB/m in X-band.

## Files
| File | Contents |
|---|---|
| [`EXP3A.aedt`](EXP3A.aedt), [`EXP3B.aedt`](EXP3B.aedt), [`EXP3C.aedt`](EXP3C.aedt) | HFSS projects |
| `data/EXP3x_gamma_modes.csv` | α (Np/m) and β (rad/m) of modes 1–5, 4–20 GHz (from `scripts/export_extra.py`) |
| `data/EXP3x_Gamma_Plot1.csv` | The project's own Gamma report. In 3B/3C it also holds stale traces from before the ports were renamed (all zeros). |
