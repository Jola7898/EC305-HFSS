# Experiment 2: Microstrip Transmission Line

## Aim
To design a 50 ohm microstrip line on FR4 in HFSS and study its S-parameters, phase and effective permittivity from 1 to 20 GHz.

## Software
Ansys Electronics Desktop 2025 R2 (Student), HFSS

## Theory
A microstrip line is quasi-TEM. Some of the field is in the substrate and some is in the air above it, so the wave sees an effective permittivity somewhere between 1 and εr. For W/h ≥ 1 (Hammerstad):

```math
\varepsilon_{eff} = \frac{\varepsilon_r + 1}{2} + \frac{\varepsilon_r - 1}{2} \cdot \frac{1}{\sqrt{1 + 12h/W}}
```

```math
Z_0 = \frac{120\pi}{\sqrt{\varepsilon_{eff}} \ \left[ W/h + 1.393 + 0.667 \ln(W/h + 1.444) \right]}
```

The phase of S21 for a line of length L is βL = 2πf·√εeff·L/c, so εeff can also be found back from the simulated phase: εeff = (c·φ21 / 2πfL)².

## Procedure
1. Drew an FR4 substrate (εr = 4.4, tan δ = 0.02), 20 × 40 mm, 1.6 mm thick.
2. Drew the ground plane and a 3 mm wide strip (W/h = 1.875) along the 40 mm length. Assigned both as Perfect E.
3. Added a 50 ohm lumped port at each end of the line, between the strip and ground.
4. Put an air box (40 × 60 × 40 mm) around it with a radiation boundary.
5. Modal network solution, adaptive frequency 5 GHz, fast sweep from 1 to 20 GHz in 1 GHz steps.
6. Plotted S11, S21 and the phase of S21.

![model](EXP2_model.png)

## Results

![S-parameters](EXP2_S_magnitude.png)

| f (GHz) | S21 (dB) | S11 (dB) |
|---|---|---|
| 1 | -0.18 | -27.5 |
| 10 | -1.78 | -24.7 |
| 20 | -3.14 | -15.6 |

![phase and effective permittivity](EXP2_phase_and_eeff.png)

| | Theory | HFSS |
|---|---|---|
| Z0 | 50.8 ohm | S11 below -19 dB up to 18 GHz, so close to 50 ohm |
| εeff | 3.33 | 3.60 at 1 GHz, 3.83 at 10 GHz, 4.09 at 20 GHz |

## Observations
- The 3 mm strip on 1.6 mm FR4 comes out very close to 50 ohm, so the line is well matched (S11 under -19 dB up to 18 GHz). The ripple in S11 is from the small mismatch at the two port ends.
- Insertion loss goes up with frequency, from 0.18 dB at 1 GHz to around 3 dB at 20 GHz. This is mostly the dielectric loss of FR4 (tan δ = 0.02), which grows with f.
- The phase of S21 is linear with frequency, as expected for a quasi-TEM line.
- εeff increases with frequency (3.60 to 4.09). This is dispersion: at higher frequency more of the field stays in the substrate, so εeff moves towards εr = 4.4.
- At low frequency εeff is about 8% above the formula value. I think this is because the lumped ports and the fringing at the ends add some extra phase, so the line looks a bit longer than 40 mm.

## Conclusion
A 3 mm strip on 1.6 mm FR4 gives a 50 ohm microstrip line that stays matched from 1 to 18 GHz. The loss increases with frequency because of FR4. The effective permittivity matches Hammerstad's formula at low frequency and rises with frequency, which shows that microstrip is dispersive.

## Files
- `EXP2.aedt`: HFSS project
- `EXP2_S_Parameter_Plot1.csv`: S-parameters in dB (Plot2 and Plot4 have the same traces)
- `EXP2_S_Parameter_Plot3.csv`: S-parameter phase (rad)
