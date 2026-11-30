# EXP5 · Waveguide Tee Junctions: E-plane and H-plane

> Simulate the two basic three-port waveguide junctions built from WR-90:
> the **E-plane (series) tee** (EXP5A) and the **H-plane (shunt) tee** (EXP5B),
> and study how power fed into the branch arm divides between the collinear arms.

<p align="center">
  <img src="figures/EXP5A_model.png" width="48%" alt="E-plane tee model">
  <img src="figures/EXP5B_model.png" width="48%" alt="H-plane tee model">
</p>

## Aim
1. Model E-plane and H-plane tees in HFSS.
2. Plot the S-parameters when the branch arm (port 3) is excited.
3. Verify power division, phase relationship and power conservation.

## Theory
Both junctions have a main guide along *z* (ports 1 and 2) and a branch arm (port 3):

| | E-plane tee (series) | H-plane tee (shunt) |
|---|---|---|
| Branch arm direction | along the **narrow** wall, parallel to **E** (y) | along the **broad** wall, parallel to **H** (x) |
| Equivalent circuit | series junction | shunt junction |
| Outputs when port 3 is fed | equal magnitude, **180° out of phase** | equal magnitude, **in phase** |
| Ideal \|S13\| = \|S23\| | −3 dB | −3 dB |

A lossless, reciprocal three-port **cannot be matched at all ports at once**. A plain tee therefore reflects part of the power at the branch arm, and the outputs sit somewhat below −3 dB. Power conservation requires

$$|S_{13}|^2 + |S_{23}|^2 + |S_{33}|^2 = 1.$$

## Model & simulation setup

| Parameter | Value |
|---|---|
| Guide cross-section `a × b` | 22.86 × 10.16 mm (WR-90), vacuum-filled |
| Main arm | along z, length `l` = 60 mm, ports 1 and 2 at its ends |
| Branch arm | length `l/2` = 30 mm (`l` = 60 mm). +y (E-plane, 5A) or +x (H-plane, 5B) |
| Walls | *Perfect E* |
| Ports | 3 wave ports, 1 mode each (TE₁₀) |
| Solution | HFSS Terminal Network, adaptive at 15 GHz |
| Sweep | Interpolating, 4–25 GHz, 401 points |

> Plots are limited to 5–13 GHz. The ports carry only TE₁₀, so the solution stops being meaningful once TE₂₀ propagates above 13.1 GHz.

## Results
![E-plane vs H-plane tee S-parameters](figures/EXP5_E_vs_H_plane_tee.png)

**At 10 GHz:**

| Quantity | E-plane tee (5A) | H-plane tee (5B) |
|---|---|---|
| \|S13\|, \|S23\| | −4.07 dB, −4.06 dB | −4.79 dB, −4.79 dB |
| \|S33\| (branch reflection) | −6.65 dB | −4.73 dB |
| \|S11\| (collinear-arm reflection) | −11.4 dB | −13.5 dB |
| \|S12\| (port 1 → port 2) | −2.71 dB | −2.05 dB |
| Power check \|S13\|²+\|S23\|²+\|S33\|² | 0.9997 | 1.0003 |
| ∠S13 − ∠S23 | 180° | 180° (see note) |

## Observations
- **Equal power split.** In both tees the two collinear arms receive exactly the same power (|S13| = |S23| to 0.01 dB), as symmetry demands.
- **The split is below the ideal −3 dB** (−4.1 dB E-plane, −4.8 dB H-plane) because the unmatched branch arm reflects 22 % (E-plane) and 34 % (H-plane) of the incident power. The power balance comes out at 1.000, so the junction is lossless and all the "missing" power is reflection.
- **E-plane tee phase:** the outputs are 180° apart, the expected series-junction behaviour. That's why the E-arm of a magic tee is the "difference" (Δ) port.
- **Note on the H-plane phase:** an H-plane tee ideally gives in-phase outputs. Here HFSS reports 180°. In a terminal-network solution the sign of each wave port's field reference is chosen automatically, and ports 1 and 2 face opposite directions, so one of them can carry a flipped reference that adds 180°. The magic tee in [EXP6](../EXP6-Magic-Tee) shows the in-phase H-arm behaviour correctly (0.0°). To confirm here, set the mode alignment (integration line) of ports 1 and 2 to the same +y direction and re-solve.
- **Below the TE₁₀ cutoff (6.56 GHz)** nothing propagates. The sharp spikes near 5.9 GHz in the H-plane result are evanescent-field artifacts.
- In the H-plane tee, |S13| falls off above ~12 GHz as the junction's reactance and the 30 mm branch arm resonate.

## Conclusion
Both tees split power fed into the branch arm equally between the collinear arms, losing nothing (power balance = 1.000). Because the junction is unmatched, each output is 1–1.8 dB below the ideal −3 dB. The E-plane tee produces anti-phase outputs. These two junctions are the building blocks of the magic tee in EXP6.

## Files
| File | Contents |
|---|---|
| [`EXP5A.aedt`](EXP5A.aedt) | E-plane tee (design name `HFSSDesign2`) |
| [`EXP5B.aedt`](EXP5B.aedt) | H-plane tee |
| `data/EXP5x_S_matrix.csv` | full 3×3 terminal S-matrix, dB and degrees, 4–25 GHz |
| `data/EXP5A_Terminal_S_Parameter_Plot2.csv`, `data/EXP5B_Terminal_S_Parameter_Plot1.csv` | the projects' own report data. EXP5A's `Plot1` held no data and wasn't exported. |
