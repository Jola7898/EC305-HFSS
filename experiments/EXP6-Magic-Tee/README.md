# EXP6 · Magic Tee (Hybrid Tee)

> Combine an E-plane and an H-plane tee at the same junction of a WR-90 guide
> to make a four-port **magic tee**, then verify its sum/difference behaviour
> and the isolation between its E and H arms.

<p align="center"><img src="figures/EXP6_model.png" width="560" alt="HFSS model of the magic tee"></p>

## Aim
1. Model a magic tee in HFSS.
2. Show that a signal into the H-arm splits **in phase** and a signal into the E-arm splits **in anti-phase** between the collinear arms.
3. Measure the isolation between the E and H arms.

## Theory
The magic tee is an E-plane tee and an H-plane tee sharing one junction:

| Port | Arm | Role |
|---|---|---|
| 1, 2 | collinear arms (along z) | inputs / outputs |
| 3 | **H-arm** (along x) | Σ (sum) port |
| 4 | **E-arm** (along y) | Δ (difference) port |

For an ideal (matched) magic tee:

$$
[S] = \frac{1}{\sqrt 2}
\begin{bmatrix}
0 & 0 & 1 & 1\\
0 & 0 & 1 & -1\\
1 & 1 & 0 & 0\\
1 & -1 & 0 & 0
\end{bmatrix}
$$

- Feeding port 3 (H) gives equal, **in-phase** outputs at 1 and 2, and nothing at 4.
- Feeding port 4 (E) gives equal, **180° out-of-phase** outputs at 1 and 2, and nothing at 3.
- Ports 3 and 4 are **isolated** by symmetry: the TE₁₀ field of the H-arm has the wrong symmetry to excite the E-arm.
- Feeding ports 1 and 2 together produces their **sum** at port 3 and their **difference** at port 4. That's why magic tees are used in mixers, monopulse radar comparators and balanced amplifiers.

Collinear-arm isolation (S12 = 0) needs the E and H arms to be matched, which normally takes a tuning post or iris. This model has none.

## Model & simulation setup

| Parameter | Value |
|---|---|
| Guide cross-section `a × b` | 22.86 × 10.16 mm (WR-90), vacuum-filled |
| Arm length `l` | 100 mm (collinear guide is 2l = 200 mm) |
| Walls | *Perfect E* |
| Ports | 4 wave ports, 1 mode (TE₁₀) each |
| Solution | HFSS Terminal Network, adaptive at 15 GHz |
| Sweep | Interpolating, 4–25 GHz, 401 points |

## Results
![Magic tee S-parameters](figures/EXP6_magic_tee.png)

**At 10 GHz:**

| Quantity | Ideal | HFSS |
|---|---|---|
| \|S13\|, \|S23\| (H-arm split) | −3 dB, −3 dB | −4.82 dB, −4.81 dB |
| ∠S13 − ∠S23 | 0° | **0.0°** |
| \|S14\|, \|S24\| (E-arm split) | −3 dB, −3 dB | −3.81 dB, −3.83 dB |
| ∠S14 − ∠S24 | 180° | **180.0°** |
| \|S34\| (E–H isolation) | −∞ | **−63.1 dB** (≥ 53.8 dB across 8–12.4 GHz) |
| \|S12\| (collinear isolation) | −∞ | −6.1 dB |
| \|S11\|, \|S22\| | −∞ | −21.2 dB, −21.0 dB |
| \|S33\| (H-arm), \|S44\| (E-arm) | −∞ | −4.73 dB, −7.74 dB |

## Observations
- **Sum and difference behaviour is exact.** Across the whole single-mode band the H-arm outputs are in phase (0°) and the E-arm outputs are 180° apart, with equal amplitudes.
- **E–H isolation is excellent**: better than 54 dB throughout X-band and 63 dB at 10 GHz, set only by numerical precision. This is a symmetry property, so it doesn't depend on matching.
- **The E and H arms are not matched** (|S33| = −4.7 dB, |S44| = −7.7 dB). As a result:
  - each split is 0.8–1.8 dB below the ideal −3 dB;
  - the collinear arms are only 6 dB isolated instead of perfectly isolated.

  Adding a matching post in the H-arm and an iris in the E-arm would bring the device close to the ideal S-matrix.
- **Note:** around 9.1 GHz some traces briefly exceed 0 dB. A passive device can't do this; it's an artifact of the *interpolating* sweep around a sharp junction resonance. A discrete sweep, or a tighter interpolation error tolerance, removes it.
- Plots stop at 13 GHz: above the TE₂₀ cutoff (13.1 GHz) single-mode ports no longer describe the junction.

## Conclusion
The simulated magic tee shows the defining hybrid behaviour: in-phase splitting from the H-arm (Σ), anti-phase splitting from the E-arm (Δ), and more than 50 dB isolation between the two across X-band. The remaining departures from the ideal S-matrix all trace back to the unmatched E and H arms.

## Files
| File | Contents |
|---|---|
| [`EXP6.aedt`](EXP6.aedt) | HFSS project |
| `data/EXP6_S_matrix.csv` | full 4×4 terminal S-matrix, dB and degrees, 4–25 GHz |
| `data/EXP6_Terminal_S_Parameter_Plot1.csv` | the project's own report (return loss of all four ports) |
