# BONUS · Rolled Aluminium Electrolytic Capacitor (1 µF) in Maxwell 3D + Q3D

> A self-directed side project outside the HFSS syllabus: a radial-lead aluminium
> electrolytic capacitor built only from simple shapes, with the anode and cathode
> foils wound into an interleaved spiral ("jelly roll"). Maxwell 3D Electrostatic
> gives the capacitance and field maps, Q3D Extractor gives the parasitic
> inductance (ESL), and together they give the impedance Bode plot.

<p align="center"><img src="figures/Ecap_model.png" width="520" alt="Maxwell model of the rolled electrolytic capacitor"></p>

## Aim
1. Model a wound electrolytic capacitor in which rolling the foils increases the plate area *A* and keeps the gap *d* small.
2. Excite the + and − pins, then solve for the electric field, the potential and the capacitance (target **1 µF**).
3. Extract the series inductance and conductor resistance from the same geometry, and plot the impedance |Z| and ∠Z against frequency.

## Theory
A parallel-plate capacitor has $C = \varepsilon_0 \varepsilon_r A / d$. Rolling two foils with a separator between them puts a large area into a small can. Each foil faces the other on **both** of its faces, so the effective area is roughly double the area of one foil:

$$C \approx \frac{\varepsilon_0 \varepsilon_r \,(2\,L_{\text{foil}}\,H)}{d}, \qquad L_{\text{foil}} = \int_0^{2\pi N} r(\theta)\,d\theta, \quad r(\theta) = r_0 + \frac{p\,\theta}{2\pi}$$

In an **electrolytic** capacitor the dielectric is a thin anodic Al₂O₃ film ($\varepsilon_r \approx 9.8$, roughly 1.4 nm per volt of forming voltage) grown on an **etched** anode foil. Etching multiplies the true surface area by a gain $g$ (typically 10–100×). Neither the nanometre-thick film nor the etch tunnels can be meshed at the mm scale. The model therefore uses a meshable gap $d_{\text{model}}$ filled with a homogenised dielectric that stores the same energy:

$$\varepsilon_{\text{eff}} = \varepsilon_{\text{Al}_2\text{O}_3} \cdot \frac{d_{\text{model}}}{t_{\text{ox}}} \cdot g$$

A real capacitor is modelled as a series **R–L–C** circuit:

$$Z(f) = \text{ESR}(f) + j\omega\,\text{ESL} + \frac{1}{j\omega C}, \qquad f_{\text{SRF}} = \frac{1}{2\pi\sqrt{\text{ESL}\cdot C}}$$

$$\text{ESR}(f) = R_{\text{metal}}(f) + R_{\text{electrolyte}} + \frac{\tan\delta_{\text{ox}}}{\omega C}, \qquad R_{\text{electrolyte}} = \frac{t_{\text{sep}}}{\sigma\,A}$$

Below $f_{\text{SRF}}$ the capacitor term dominates (−90°). At $f_{\text{SRF}}$ only ESR is left (0°). Above it, ESL dominates (+90°).

## Model & simulation setup

| Parameter | Value |
|---|---|
| Can | Aluminium, Ø 5 mm, connected to the cathode |
| Anode / cathode foils | Archimedean spirals, 2.5 turns each, 0.10 mm thick, 4 mm tall, $r_0$ = 0.70 mm, pitch 0.50 mm |
| Foil-to-foil gap | 0.15 mm, filled with `Al2O3_etched_equiv`, $\varepsilon_{\text{eff}}$ = 105 966 ($t_{\text{ox}}$ = 70 nm, i.e. a ~50 V part, $g$ = 5.05) |
| + side | Anode foil extends down to the anode collector disc, which connects to the **+ pin** |
| − side | Cathode foil extends up to the cathode disc, which connects to the can, the centre rod, a strap and the **− pin** |
| Seal | EPDM rubber plug ($\varepsilon_r$ = 3), pin pitch 2 mm |
| Excitation (Maxwell) | Voltage 10 V on `Anode_Plus`, 0 V on `Cathode_Minus`; capacitance matrix with − as ground |
| Solver (Maxwell) | 3D Electrostatic, adaptive, 1 % energy error |
| ESL extraction (Q3D) | Roll **shorted** (gap set to aluminium), current in at the + pin end face and out at the − pin end face, ACRL at 1 MHz |
| Loss model (assumed) | Electrolyte in paper σ = 0.1 S/m, separator 50 µm, oxide tan δ = 0.015 |

The model is shorter (4 mm) and has fewer turns than a real 5 × 11 mm capacitor, because the Student edition caps the mesh size. The etch gain $g$ is the only fitted number: `build_model.py` solves once, then rescales $g$ so that C lands on 1 µF.

## Results

### Electric field and potential (10 V across the pins)
| \|E\| in the mid-height cross-section | Potential in the mid-height cross-section |
|---|---|
| ![E XY](figures/Ecap_Mag_E_Cut_XY_mid.png) | ![V XY](figures/Ecap_Voltage_Cut_XY_mid.png) |

| \|E\| in the vertical cut (y = 0) | Potential in the vertical cut (y = 0) |
|---|---|
| ![E XZ](figures/Ecap_Mag_E_Cut_XZ.png) | ![V XZ](figures/Ecap_Voltage_Cut_XZ.png) |

### Impedance Bode plot
![Impedance Bode plot](figures/Ecap_impedance_bode.png)

### Summary

| Quantity | Value | Source |
|---|---|---|
| Capacitance C(+,−) | **1.000 µF** | Maxwell electrostatic |
| Equivalent permittivity $\varepsilon_{\text{eff}}$ / etch gain | 105 966 / 5.05 | fitted to 1 µF |
| Field in the foil gap | ≈ 6.7 × 10⁴ V/m (theory 10 V / 0.15 mm = 6.67 × 10⁴) | Maxwell |
| Peak field (foil edges and spiral ends) | 1.8–2.2 × 10⁵ V/m | Maxwell |
| ESL (AC, 1 MHz) / DC inductance | **4.08 nH** / 5.64 nH | Q3D |
| Conductor resistance DC / AC (1 MHz) | 1.89 mΩ / 3.66 mΩ | Q3D |
| Electrolyte resistance | 3.00 Ω (facing area 166.5 mm²) | loss model |
| Self-resonant frequency | **2.49 MHz** | $1/2\pi\sqrt{LC}$ |
| Minimum \|Z\| (= ESR) | 3.01 Ω | Bode |
| \|Z\| at 120 Hz / 10 kHz / 100 kHz | 1.32 kΩ / 16.2 Ω / 3.42 Ω | Bode |
| tan δ at 120 Hz | 0.017 | Bode |

## Observations
- **The roll works as intended.** Each foil is used on both faces, so a 2.5-turn spiral gives a facing area of 166.5 mm² inside a 5 mm can. Between the foils the field is uniform and equal to V/d. The only hot spots are at the foil edges and the ends of the spirals, where real capacitors also fail first.
- **The field stays inside the roll.** Because $\varepsilon_{\text{eff}}$ is so high, almost all the energy is stored in the gap. The field in the plug, the can and the air is orders of magnitude lower, so C depends only on the foil area and the gap.
- **Electrolytic capacitance comes from thin oxide on etched foil.** Reaching 1 µF with a mm-scale gap needs $\varepsilon_{\text{eff}} \approx 10^5$. That is exactly what a 70 nm Al₂O₃ film on foil etched about 5× over this small model area gives. A full-size 5 × 11 mm part has more foil and needs only a modest etch gain.
- **The Bode plot has the typical electrolytic shape.** It falls at −20 dB/decade with −90° phase up to about 10 kHz. It then flattens into a wide **ESR valley** around 3 Ω from about 100 kHz to 50 MHz, through the 2.49 MHz self-resonance. Above about 100 MHz the 4 nH ESL makes it inductive. The ESR (3 Ω) is much larger than the ESL's characteristic impedance, $\sqrt{L/C}$ = 0.064 Ω, so the resonance has no sharp dip.
- **ESR is set by the electrolyte, not the metal.** The foils and leads add only a few mΩ; the electrolyte-soaked paper sets the ~3 Ω floor. This is why electrolytics are paired with ceramic capacitors for high-frequency decoupling.
- **Limitations.** The electrolyte conductivity, separator thickness and oxide loss tangent are typical values, not simulated ones. Real capacitors also show extra low-frequency loss (tan δ of about 0.08–0.12 at 120 Hz on datasheets), which a constant tan δ does not capture.

## Conclusion
A wound electrolytic capacitor built from simple shapes reaches **1.000 µF** in Maxwell once the nm-scale etched oxide is homogenised into an equivalent permittivity. The field maps show the interleaved spiral working as a large-area, small-gap capacitor. Q3D gives a **4.08 nH** ESL for the 5 mm radial package. Combined with an electrolyte-dominated ESR of about 3 Ω, the impedance resonates at **2.49 MHz** and shows the broad ESR valley typical of aluminium electrolytics.

## Files
| File | Contents |
|---|---|
| [`RolledElectrolyticCap.aedt`](RolledElectrolyticCap.aedt) | AEDT project: `Rolled_Ecap_1uF` (Maxwell 3D Electrostatic) and `ESL_Q3D` (Q3D Extractor) |
| [`build_model.py`](build_model.py) | PyAEDT: builds the geometry, excitations and setup, solves, fits C to 1 µF and exports the field plots |
| [`extract_esl_q3d.py`](extract_esl_q3d.py) | PyAEDT: copies the geometry to Q3D, shorts the roll and extracts ESL and R |
| `data/Ecap_capacitance.csv` | C(+,−), $\varepsilon_{\text{eff}}$ and the geometry parameters |
| `data/Ecap_Q3D_RL.csv` | ACL, ACR, DCL, DCR between the pins |
| `data/Ecap_impedance.csv` | \|Z\|, ∠Z, ESR and ideal \|Z\| from 10 Hz to 1 GHz (written by `scripts/plot_all.py`) |
| `figures/Ecap_*.png` | Model screenshot, \|E\| and potential cuts, impedance Bode plot |

To regenerate (with AEDT closed):

```powershell
cd experiments/BONUS-Electrolytic-Capacitor
python build_model.py        # Maxwell: geometry, solve, C, field plots  (~3 min)
python extract_esl_q3d.py    # Q3D: ESL / R                               (~1 min)
cd ../..
python scripts/plot_all.py   # Bode plot + docs/results_summary.json
```
