# Experiment 6: Magic Tee

## Aim
To simulate a magic tee (E-plane and H-plane tee at the same junction) in WR-90 and check its sum/difference behaviour and the isolation between the E and H arms.

## Software
Ansys Electronics Desktop 2025 R2 (Student), HFSS

## Theory
Ports used:

| Port | Arm |
|---|---|
| 1, 2 | collinear (main) arms |
| 3 | H-arm (sum port) |
| 4 | E-arm (difference port) |

S-matrix of an ideal magic tee:

```math
[S] = \frac{1}{\sqrt{2}}
\begin{bmatrix}
0 & 0 & 1 & 1 \\
0 & 0 & 1 & -1 \\
1 & 1 & 0 & 0 \\
1 & -1 & 0 & 0
\end{bmatrix}
```

- Input at port 3 (H): equal outputs at 1 and 2, in phase, nothing at 4.
- Input at port 4 (E): equal outputs at 1 and 2, 180° out of phase, nothing at 3.
- Ports 3 and 4 are isolated from each other because of symmetry.

Getting S12 = 0 also needs the E and H arms to be matched, which normally needs a post or iris. I did not add one here.

## Procedure
1. Drew the collinear WR-90 guide (22.86 × 10.16 mm) along z, 200 mm long.
2. Added the H-arm along x and the E-arm along y at the centre, each 100 mm long.
3. Walls as Perfect E, wave ports on all 4 arms (1 mode each).
4. Terminal network solution, adaptive at 15 GHz, interpolating sweep 4–25 GHz.
5. Plotted the S-parameters for input at port 3 and at port 4, and S34.

![model](EXP6_model.png)

## Results

![magic tee](EXP6_magic_tee.png)

At 10 GHz:

| | Ideal | HFSS |
|---|---|---|
| S13, S23 | -3 dB, -3 dB | -4.82 dB, -4.81 dB |
| phase S13 − phase S23 | 0° | 0.0° |
| S14, S24 | -3 dB, -3 dB | -3.81 dB, -3.83 dB |
| phase S14 − phase S24 | 180° | 180.0° |
| S34 (E-H isolation) | -∞ | -63.1 dB (at least 53.8 dB over 8–12.4 GHz) |
| S12 | -∞ | -6.1 dB |
| S11, S22 | -∞ | -21.2 dB, -21.0 dB |
| S33, S44 | -∞ | -4.73 dB, -7.74 dB |

## Observations
- The H-arm outputs are in phase (0°) and the E-arm outputs are 180° apart, with equal amplitude, across the whole band. So the sum and difference action works.
- Isolation between E and H arms is more than 54 dB over X-band and 63 dB at 10 GHz. This comes from symmetry, so it does not depend on matching.
- The E and H arms are not matched (S33 = -4.7 dB, S44 = -7.7 dB). Because of this, each output is 0.8–1.8 dB below -3 dB and the isolation between ports 1 and 2 is only 6 dB. A matching post in the H-arm and an iris in the E-arm would make it closer to the ideal.
- Near 9.1 GHz some curves go slightly above 0 dB, which is not possible for a passive device. This comes from the interpolating sweep near a sharp resonance. A discrete sweep should remove it.
- The plot stops at 13 GHz because TE20 starts above 13.1 GHz.

## Conclusion
The magic tee splits in phase from the H-arm and 180° out of phase from the E-arm. It has over 50 dB isolation between the E and H arms in X-band. The other differences from the ideal S-matrix are due to the E and H arms not being matched.

## Files
- `EXP6.aedt`: HFSS project
- `EXP6_S_matrix.csv`: full 4×4 S-matrix, dB and degrees, 4–25 GHz
- `EXP6_Terminal_S_Parameter_Plot1.csv`: return loss of all four ports
