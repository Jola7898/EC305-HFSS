# Experiment 8: Inset-Fed Microstrip Patch Antenna (2.4 GHz)

## Aim
To design a rectangular microstrip patch antenna for 2.4 GHz on FR4 with an inset feed, and find its return loss, VSWR, bandwidth, gain and radiation pattern.

## Software
Ansys Electronics Desktop 2025 R2 (Student), HFSS

## Theory / Design
Using the transmission line model with f0 = 2.4 GHz, εr = 4.4 and h = 1.6 mm:

Width:
```math
W = \frac{c}{2f_0}\sqrt{\frac{2}{\varepsilon_r + 1}} = 38.01 \text{ mm}
```

Effective permittivity:
```math
\varepsilon_{eff} = \frac{\varepsilon_r + 1}{2} + \frac{\varepsilon_r - 1}{2}\left(1 + \frac{12h}{W}\right)^{-1/2} = 4.086
```

Length extension due to fringing:
```math
\Delta L = 0.412h \ \frac{(\varepsilon_{eff} + 0.3)(W/h + 0.264)}{(\varepsilon_{eff} - 0.258)(W/h + 0.8)} = 0.739 \text{ mm}
```

Length:
```math
L = \frac{c}{2f_0\sqrt{\varepsilon_{eff}}} - 2\Delta L = 29.42 \text{ mm}
```

Inset depth for 50 ohm, y0 = (L/π)·cos⁻¹(√(Z0/Redge)), comes to about 10 mm (taking Redge ≈ 300 ohm).

## Procedure
1. Drew the FR4 substrate (εr = 4.4, tan δ = 0.02, h = 1.6 mm), size 2W × 2L = 76.08 × 58.88 mm, with the ground plane under it.
2. Drew the patch, W × L = 38.04 × 29.44 mm.
3. Drew a 3 mm feed line (about 50 ohm) and cut the inset slots (gap 1 mm, depth 9.7 mm) into the patch.
4. Assigned the patch, feed and ground as Perfect E.
5. Lumped port (50 ohm) at the edge of the feed line, and an air box with radiation boundary.
6. Terminal network solution, adaptive at 2.4 GHz. Interpolating sweep 1–3 GHz for S11 and VSWR, and discrete sweep 1–3 GHz (0.2 GHz step) for gain.
7. Plotted S11, VSWR, gain vs frequency and the radiation pattern. The feed is along y, so φ = 90° is the E-plane and φ = 0° is the H-plane.

![model](EXP8_model.png)

## Results

![S11 and VSWR](EXP8_S11_VSWR.png)

![radiation pattern](EXP8_radiation_pattern_polar.png)

![gain vs frequency](EXP8_gain_vs_freq.png)

| Parameter | Target | HFSS |
|---|---|---|
| Resonant frequency | 2.400 GHz | 2.380 GHz |
| S11 at resonance | below -10 dB | -22.96 dB |
| Minimum VSWR | below 2 | 1.15 |
| -10 dB bandwidth | | 2.355–2.405 GHz = 50 MHz (2.1%) |
| Peak gain | | 3.67 dBi |
| HPBW, H-plane (φ = 0°) | | 77° |
| HPBW, E-plane (φ = 90°) | | 92° |
| Front to back ratio | | 11.6 dB |

## Observations
- The calculated size (38.01 × 29.42 mm) is almost the same as what was used (38.04 × 29.44 mm), and the antenna resonates at 2.38 GHz, only 20 MHz below 2.4 GHz. The inset slots make the current path slightly longer, which shifts the resonance down a little.
- The 9.7 mm inset gives a good match: S11 = -23 dB, VSWR = 1.15. This is close to the calculated inset depth of about 10 mm.
- The bandwidth is narrow (2.1%), which is normal for a patch on a thin substrate. It only partly covers the 2.4–2.4835 GHz ISM band, so the patch should be made about 0.25 mm shorter to centre it.
- Maximum radiation is at broadside (θ = 0°). The beam is wide in both planes and the back lobe is 11.6 dB lower.
- Gain is 3.67 dBi, lower than the usual 6–7 dBi for a patch, because FR4 is lossy (tan δ = 0.02).

## Conclusion
The inset-fed patch designed with the transmission line model resonates at 2.38 GHz with S11 = -23 dB and VSWR = 1.15. It has 50 MHz bandwidth and a broadside pattern with 3.67 dBi gain. The bandwidth is narrow and the gain is limited by the FR4 loss, as expected for a patch antenna.

## Files
- `EXP8.aedt`: HFSS project
- `EXP8_S_Parameter_Plot1.csv`: S11 (dB), 1–3 GHz
- `EXP8_VSWR_Plot1.csv`: VSWR
- `EXP8_Terminal_Port_Zo_Plot1.csv`: port impedance (50 ohm)
- `EXP8_Gain_Plot4.csv`: broadside gain (dBi) vs frequency
- `EXP8_Gain_Plot2.csv`, `EXP8_Gain_Plot3.csv`: broadside gain at 2.4 GHz
- `EXP8_gain_cuts_2p4GHz.csv`: E-plane and H-plane gain cuts at 2.4 GHz
