# Experiment 5: E-plane and H-plane Tee

## Aim
To simulate the E-plane tee (5A) and H-plane tee (5B) made from WR-90 waveguide, and see how power fed into the branch arm splits between the two main arms.

## Software
Ansys Electronics Desktop 2025 R2 (Student), HFSS

## Theory
Both tees have a main guide (ports 1 and 2) and a branch arm (port 3).

| | E-plane tee | H-plane tee |
|---|---|---|
| Branch arm on | narrow wall (parallel to E) | broad wall (parallel to H) |
| Acts like | series junction | shunt junction |
| Outputs when port 3 is fed | equal, 180° out of phase | equal, in phase |

Ideally S13 = S23 = -3 dB. But a lossless reciprocal 3-port cannot be matched at all ports at the same time, so some power reflects at port 3 and the outputs are a bit below -3 dB. Power is still conserved:

```math
|S_{13}|^2 + |S_{23}|^2 + |S_{33}|^2 = 1
```

## Procedure
1. Drew the main WR-90 guide (22.86 × 10.16 mm) along z, 60 mm long, with ports 1 and 2 at the ends.
2. Added a 30 mm branch arm in the middle: along +y for the E-plane tee, along +x for the H-plane tee.
3. Walls as Perfect E, wave ports on all 3 arms with 1 mode (TE10).
4. Terminal network solution, adaptive at 15 GHz, interpolating sweep 4–25 GHz.
5. Plotted S13, S23, S33 and S12 with port 3 as the input.

| E-plane tee | H-plane tee |
|---|---|
| ![5A](EXP5A_model.png) | ![5B](EXP5B_model.png) |

## Results
Plots are shown only from 5 to 13 GHz. Above 13.1 GHz TE20 can propagate and the 1-mode ports are no longer valid.

![E vs H plane tee](EXP5_E_vs_H_plane_tee.png)

At 10 GHz:

| | E-plane tee | H-plane tee |
|---|---|---|
| S13, S23 | -4.07 dB, -4.06 dB | -4.79 dB, -4.79 dB |
| S33 | -6.65 dB | -4.73 dB |
| S11 | -11.4 dB | -13.5 dB |
| S12 | -2.71 dB | -2.05 dB |
| \|S13\|² + \|S23\|² + \|S33\|² | 0.9997 | 1.0003 |
| phase S13 − phase S23 | 180° | 180° (see note below) |

## Observations
- In both tees the power splits equally between ports 1 and 2 (same within 0.01 dB), as expected from symmetry.
- The outputs are lower than -3 dB (-4.1 dB for E-plane, -4.8 dB for H-plane) because port 3 is not matched. About 22% (E-plane) and 34% (H-plane) of the power is reflected. The power sum is 1.000, so nothing is lost, it is only reflected.
- In the E-plane tee the outputs are 180° apart, which is the expected series-junction behaviour.
- The H-plane tee should give in-phase outputs, but HFSS shows 180°. I think this is because ports 1 and 2 face opposite directions and HFSS picks the field direction of each port by itself, so one of them gets flipped. In the magic tee (Exp 6) the H-arm outputs come out in phase (0°) as expected. Setting the integration lines of ports 1 and 2 in the same direction should fix it.
- Below the TE10 cutoff (6.56 GHz) nothing propagates. The spikes near 5.9 GHz in the H-plane result are not real.

## Conclusion
Both tees split the power from the branch arm equally between the two main arms without loss. Since the junctions are not matched, each output is 1–1.8 dB below -3 dB. The E-plane tee gives outputs that are 180° out of phase. These two tees together make the magic tee in Experiment 6.

## Files
- `EXP5A.aedt`: E-plane tee (design name is HFSSDesign2)
- `EXP5B.aedt`: H-plane tee
- `EXP5x_S_matrix.csv`: full 3×3 S-matrix, dB and degrees, 4–25 GHz
- `EXP5A_Terminal_S_Parameter_Plot2.csv`, `EXP5B_Terminal_S_Parameter_Plot1.csv`: report data from the projects
