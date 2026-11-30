# EXP2 · Microstrip Transmission Line

> Design and simulate a 50 Ω microstrip line on FR4 and study its S-parameters,
> phase delay and effective permittivity from 1 to 20 GHz.

<p align="center"><img src="figures/EXP2_model.png" width="620" alt="HFSS model of the microstrip line"></p>

## Aim
1. Model a microstrip line on an FR4 substrate in Ansys HFSS.
2. Obtain |S11|, |S21| and ∠S21 across 1–20 GHz.
3. Compare the line's effective permittivity and characteristic impedance with closed-form (Hammerstad) design equations.

## Theory
A microstrip is a quasi-TEM line: part of the field is in the substrate and part in the air above, so the wave sees an **effective permittivity** between 1 and εr. For $W/h \ge 1$ (Hammerstad):

$$\varepsilon_{\text{eff}} = \frac{\varepsilon_r + 1}{2} + \frac{\varepsilon_r - 1}{2}\,\frac{1}{\sqrt{1 + 12h/W}}$$

$$Z_0 = \frac{120\pi}{\sqrt{\varepsilon_{\text{eff}}}\,\left[W/h + 1.393 + 0.667\ln(W/h + 1.444)\right]}$$

A matched line of length $L$ ideally has $|S_{11}| \to -\infty$ dB and $S_{21} = e^{-\gamma L}$. Its phase delay is $\beta L = 2\pi f \sqrt{\varepsilon_{\text{eff}}}\,L / c$, so $\varepsilon_{\text{eff}}$ can be recovered from the simulated phase:

$$\varepsilon_{\text{eff}} = \left(\frac{c\,\phi_{21}}{2\pi f L}\right)^2$$

## Model & simulation setup

| Parameter | Value |
|---|---|
| Substrate | FR4 epoxy, εr = 4.4, tan δ = 0.02 |
| Substrate height `hs` | 1.6 mm |
| Substrate size `ax × ay` | 20 × 40 mm |
| Strip width `tw` | 3 mm (W/h = 1.875) |
| Line length | 40 mm |
| Conductors | Strip and ground as *Perfect E* sheets |
| Excitation | Two 50 Ω **lumped ports** (one at each end, strip to ground) |
| Boundary | Radiation box `rx × ry × rz` = 40 × 60 × 40 mm |
| Solution type | HFSS Modal Network |
| Adaptive frequency | 5 GHz |
| Sweep | Fast, 1–20 GHz, 1 GHz step |

## Results

### S-parameters
![EXP2 S-parameter magnitude](figures/EXP2_S_magnitude.png)

| f (GHz) | \|S21\| (dB) | \|S11\| (dB) |
|---|---|---|
| 1 | −0.18 | −27.5 |
| 10 | −1.78 | −24.7 |
| 20 | −3.14 | −15.6 |

### Phase delay and effective permittivity
![EXP2 phase and effective permittivity](figures/EXP2_phase_and_eeff.png)

| Quantity | Theory | Simulated |
|---|---|---|
| Z₀ | 50.8 Ω | well matched to 50 Ω: \|S11\| < −19 dB up to 18 GHz |
| ε_eff | 3.33 (quasi-static) | 3.60 @ 1 GHz → 3.83 @ 10 GHz → 4.09 @ 20 GHz |

## Observations
- **Good match.** With W = 3 mm on 1.6 mm FR4 the line comes out very close to 50 Ω (Hammerstad gives 50.8 Ω), so |S11| and |S22| stay below −19 dB up to 18 GHz. The ripple in |S11| comes from the small residual mismatch at the two port transitions interfering along the line.
- **Insertion loss grows with frequency**, from 0.18 dB at 1 GHz to about 3.1–3.7 dB near 18–20 GHz. FR4's dielectric loss ($\alpha_d \propto f\,\tan\delta$, with tan δ = 0.02) dominates, plus conductor and radiation loss at the higher frequencies.
- **The phase is linear in frequency**, as expected for a quasi-TEM line. The slope is slightly steeper than the quasi-static prediction:
  - the extracted ε_eff rises with frequency (3.60 → 4.09). That is **microstrip dispersion**: as frequency rises, more of the field concentrates in the substrate, so ε_eff creeps up toward εr = 4.4.
  - the ~8 % offset at low frequency isn't dispersion. Extracting from ∠S21 lumps in the extra phase from the lumped-port feeds and end fringing, so the effective electrical length is a bit longer than the 40 mm physical length.

## Conclusion
A 3 mm wide strip on 1.6 mm FR4 gives a ~50 Ω microstrip line that is well matched across 1–18 GHz. Insertion loss rises roughly linearly with frequency because of FR4's dielectric loss. The effective permittivity agrees with Hammerstad's quasi-static value at low frequency and rises with frequency, showing the dispersive nature of microstrip.

## Files
| File | Contents |
|---|---|
| [`EXP2.aedt`](EXP2.aedt) | HFSS project |
| [`data/EXP2_S_Parameter_Plot1.csv`](data/EXP2_S_Parameter_Plot1.csv) | dB S-parameters (Plots 2 and 4 in the project hold the same traces) |
| [`data/EXP2_S_Parameter_Plot3.csv`](data/EXP2_S_Parameter_Plot3.csv) | S-parameter phase (rad) |
