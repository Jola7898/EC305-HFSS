# EXP8 · Inset-Fed Rectangular Microstrip Patch Antenna (2.4 GHz)

> Design a rectangular patch antenna for the 2.4 GHz ISM band on FR4, feed it
> with an inset microstrip line, and characterise its return loss, bandwidth,
> VSWR, gain and radiation pattern.

<p align="center"><img src="figures/EXP8_model.png" width="620" alt="HFSS model of the patch antenna"></p>

## Aim
1. Calculate patch dimensions for 2.4 GHz with the transmission-line model.
2. Match the patch to a 50 Ω microstrip line with an inset feed.
3. Simulate |S11|, VSWR, −10 dB bandwidth, gain and the E/H-plane radiation patterns.

## Theory (transmission-line model)
With $f_0$ = 2.4 GHz, εr = 4.4 and h = 1.6 mm:

| Step | Formula | Value |
|---|---|---|
| Patch width | $W = \dfrac{c}{2f_0}\sqrt{\dfrac{2}{\varepsilon_r + 1}}$ | **38.01 mm** |
| Effective permittivity | $\varepsilon_{\text{eff}} = \dfrac{\varepsilon_r + 1}{2} + \dfrac{\varepsilon_r - 1}{2}\left(1 + \dfrac{12h}{W}\right)^{-1/2}$ | 4.086 |
| Fringing extension | $\Delta L = 0.412h\,\dfrac{(\varepsilon_{\text{eff}} + 0.3)(W/h + 0.264)}{(\varepsilon_{\text{eff}} - 0.258)(W/h + 0.8)}$ | 0.739 mm |
| Patch length | $L = \dfrac{c}{2f_0\sqrt{\varepsilon_{\text{eff}}}} - 2\Delta L$ | **29.42 mm** |
| Inset depth for 50 Ω | $y_0 = \dfrac{L}{\pi}\cos^{-1}\sqrt{Z_0/R_{\text{edge}}}$ | ≈ 10 mm (with $R_{\text{edge}}$ ≈ 300 Ω) |

The patch radiates from the two fringing-field slots at its radiating edges. The **E-plane** contains the feed direction and the **H-plane** is perpendicular to it.

## Model & simulation setup

| Parameter | Variable | Value |
|---|---|---|
| Patch width × length | `W × L` | 38.04 × 29.44 mm |
| Substrate | FR4 epoxy (εr = 4.4, tan δ = 0.02), `h` = 1.6 mm | 76.08 × 58.88 mm (2W × 2L) |
| Feed line width | `Wf` | 3 mm (≈ 50 Ω) |
| Inset gap / inset depth | `Xo` / `Yo` | 1 mm / 9.7 mm |
| Conductors | patch, feed and ground | *Perfect E* sheets |
| Excitation | lumped port at the feed edge | 50 Ω |
| Boundary | air box with *Radiation* boundary | |
| Solution | HFSS Terminal Network, adaptive at 2.4 GHz | |
| Sweeps | Interpolating 1–3 GHz (S11, VSWR); discrete 1–3 GHz in 0.2 GHz steps (gain) | |

The feed runs along *y*, so the **φ = 90° (yz) cut is the E-plane** and the **φ = 0° (xz) cut is the H-plane**.

## Results

### Return loss and VSWR
![S11 and VSWR](figures/EXP8_S11_VSWR.png)

### Radiation pattern at 2.4 GHz
<p align="center"><img src="figures/EXP8_radiation_pattern_polar.png" width="480" alt="Polar gain pattern"></p>

### Broadside gain vs frequency
![Gain vs frequency](figures/EXP8_gain_vs_freq.png)

### Summary

| Parameter | Target | HFSS |
|---|---|---|
| Resonant frequency | 2.400 GHz | **2.380 GHz** (−0.8 %) |
| \|S11\| at resonance | < −10 dB | **−22.96 dB** |
| Minimum VSWR | < 2 | **1.15** |
| −10 dB bandwidth | — | 2.355–2.405 GHz = **50 MHz (2.1 %)** |
| Peak gain (broadside) | — | **3.67 dBi** |
| HPBW, H-plane (φ = 0°) | — | 77° |
| HPBW, E-plane (φ = 90°) | — | 92° |
| Front-to-back ratio | — | 11.6 dB |

## Observations
- **Design equations work.** The transmission-line model gives W = 38.01 mm and L = 29.42 mm, matching the dimensions used (38.04 × 29.44 mm). The simulated resonance lands only 20 MHz (0.8 %) below target. The small downward shift comes from the inset notches, which lengthen the current path slightly, and from the fringing model's approximations.
- **Excellent match.** The 9.7 mm inset brings the input resistance close to 50 Ω: |S11| = −23 dB, VSWR = 1.15. The theoretical inset depth (~10 mm) agrees.
- **Narrow bandwidth (2.1 %)** is characteristic of patch antennas: a thin substrate makes a high-Q resonant cavity. A thicker or lower-εr substrate would widen it. The ISM band (2.400–2.4835 GHz) is only partly covered, so in practice the patch would be shortened by ~0.25 mm (0.8 %) to centre the response.
- **Broadside pattern.** Maximum radiation is normal to the patch (θ = 0°), with wide beams in both planes and a back lobe suppressed by 11.6 dB thanks to the finite ground plane.
- **Moderate gain (3.7 dBi).** A patch on low-loss substrate typically gives 6–7 dBi. The lossy FR4 (tan δ = 0.02) absorbs a significant share of the power. Gain peaks at 2.4 GHz and falls quickly away from resonance.

## Conclusion
An inset-fed patch designed with the transmission-line model resonates at 2.38 GHz with −23 dB return loss and VSWR 1.15. It has a 50 MHz bandwidth and radiates a broadside pattern with 3.67 dBi gain. The simulation confirms the design procedure and shows the classic patch trade-offs: narrow bandwidth, and gain limited by substrate loss.

## Files
| File | Contents |
|---|---|
| [`EXP8.aedt`](EXP8.aedt) | HFSS project (Setup1–3 at 2.4 GHz) |
| `data/EXP8_S_Parameter_Plot1.csv` | \|S11\| (dB), 1–3 GHz |
| `data/EXP8_VSWR_Plot1.csv` | VSWR |
| `data/EXP8_Terminal_Port_Zo_Plot1.csv` | port reference impedance (50 Ω) |
| `data/EXP8_Gain_Plot4.csv` | broadside gain (dBi) vs frequency |
| `data/EXP8_Gain_Plot2.csv`, `data/EXP8_Gain_Plot3.csv` | broadside gain at 2.4 GHz (linear, dB) |
| `data/EXP8_gain_cuts_2p4GHz.csv` | E- and H-plane gain cuts, θ = −180…180° (from `scripts/export_extra.py`, using a post-processing far-field sphere added at export time) |
