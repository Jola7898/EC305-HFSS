# Formula Sheet

Quick reference for every closed-form result used in the experiment write-ups.
Every one of them is implemented in [`scripts/plot_all.py`](../scripts/plot_all.py) and overlaid on the HFSS data.

Constants: $c = 299\,792\,458$ m/s, $\mu_0 = 4\pi\times10^{-7}$ H/m, $\eta_0 \approx 376.73\ \Omega$.

## Transmission lines (EXP2)
| Quantity | Expression |
|---|---|
| Propagation constant | $\gamma = \alpha + j\beta$, $\beta = 2\pi f\sqrt{\varepsilon_{\text{eff}}}/c$ |
| Microstrip ε_eff (Hammerstad) | $\dfrac{\varepsilon_r+1}{2} + \dfrac{\varepsilon_r-1}{2}\left(1+12h/W\right)^{-1/2}$ |
| Microstrip Z₀ (W/h ≥ 1) | $\dfrac{120\pi}{\sqrt{\varepsilon_{\text{eff}}}\,[W/h + 1.393 + 0.667\ln(W/h+1.444)]}$ |
| ε_eff from S21 phase | $\left(c\,\phi_{21}/(2\pi f L)\right)^2$ |
| Return loss / VSWR | $RL = -20\log_{10}\lvert\Gamma\rvert$, $\ \text{VSWR} = \dfrac{1+\lvert\Gamma\rvert}{1-\lvert\Gamma\rvert}$ |

## Rectangular waveguide (EXP3)
| Quantity | Expression |
|---|---|
| Cutoff frequency | $f_{c,mn} = \dfrac{c}{2\sqrt{\varepsilon_r}}\sqrt{(m/a)^2 + (n/b)^2}$ |
| Phase constant | $\beta = \sqrt{k^2 - k_c^2}$, $k = 2\pi f\sqrt{\varepsilon_r}/c$ |
| Evanescent decay (f < f_c) | $\alpha = \sqrt{k_c^2 - k^2}$ |
| Guide wavelength | $\lambda_g = 2\pi/\beta = \lambda/\sqrt{1-(f_c/f)^2}$ |
| Surface resistance | $R_s = \sqrt{\omega\mu_0/2\sigma}$ |
| TE₁₀ conductor loss | $\alpha_c = \dfrac{R_s}{a^3 b\,\beta k\eta}\,(2b\pi^2 + a^3k^2)$ |
| Dielectric loss | $\alpha_d = \dfrac{k^2\tan\delta}{2\beta}$ |
| Np → dB | 1 Np = 8.686 dB |

WR-90: a = 22.86 mm, b = 10.16 mm, giving TE₁₀ f_c = 6.557 GHz, a single-mode band of 6.56–13.1 GHz, and recommended use from 8.2 to 12.4 GHz.

## Junctions (EXP5, EXP6)
| Device | Key S-parameters (ideal) |
|---|---|
| E-plane tee, fed at arm 3 | $S_{13} = -S_{23}$ (anti-phase) |
| H-plane tee, fed at arm 3 | $S_{13} = S_{23}$ (in-phase) |
| Lossless check | $\sum_i \lvert S_{ij}\rvert^2 = 1$ for every column *j* |
| Magic tee | $[S] = \tfrac{1}{\sqrt2}\begin{bmatrix}0&0&1&1\\0&0&1&-1\\1&1&0&0\\1&-1&0&0\end{bmatrix}$ (ports 1, 2 collinear, 3 = H/Σ, 4 = E/Δ) |

## Patch antenna (EXP8)
| Quantity | Expression |
|---|---|
| Width | $W = \dfrac{c}{2f_0}\sqrt{\dfrac{2}{\varepsilon_r+1}}$ |
| ε_eff | $\dfrac{\varepsilon_r+1}{2} + \dfrac{\varepsilon_r-1}{2}(1+12h/W)^{-1/2}$ |
| Length extension | $\Delta L = 0.412h\,\dfrac{(\varepsilon_{\text{eff}}+0.3)(W/h+0.264)}{(\varepsilon_{\text{eff}}-0.258)(W/h+0.8)}$ |
| Length | $L = \dfrac{c}{2f_0\sqrt{\varepsilon_{\text{eff}}}} - 2\Delta L$ |
| Inset depth | $y_0 = \dfrac{L}{\pi}\cos^{-1}\sqrt{Z_0/R_{\text{edge}}}$ |
| Fractional bandwidth | $(f_H - f_L)/f_0$ at $\lvert S_{11}\rvert = -10$ dB |

## Arrays (BONUS)
| Quantity | Expression |
|---|---|
| Array factor (linear) | $AF = \sum_n e^{\,jn(kd\sin\theta + \alpha)}$ |
| Beam direction | $\sin\theta_0 = -\alpha/(kd)$ |
| Active reflection | $\Gamma_m^{\text{act}} = \sum_n S_{mn}\,a_n/a_m$ |
| Gain vs directivity | $G = e_{\text{rad}}\,D$; realised gain $= (1-\lvert\Gamma\rvert^2)\,G$ |
