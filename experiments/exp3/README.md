# Experiment 3: Rectangular Waveguide (WR-90)

## Aim
To simulate a WR-90 rectangular waveguide and find the cutoff frequency, phase constant and attenuation of its first few modes. Three versions were made:
- 3A: air filled, perfect walls
- 3B: Teflon filled
- 3C: air filled, copper walls

## Software
Ansys Electronics Desktop 2025 R2 (Student), HFSS

## Theory
For a guide of size a × b filled with a dielectric εr, the cutoff frequency of the TEmn / TMmn mode is

```math
f_c = \frac{c}{2\sqrt{\varepsilon_r}} \sqrt{\left(\frac{m}{a}\right)^2 + \left(\frac{n}{b}\right)^2}
```

and above cutoff the phase constant is β = √(k² − kc²), with k = 2πf√εr / c. Below cutoff the mode does not propagate and decays as e^(−αz). The guide wavelength is λg = 2π/β, which is always longer than the free-space wavelength.

Conductor loss of TE10 (Rs = √(ωμ0/2σ)):

```math
\alpha_c = \frac{R_s}{a^3 b \ \beta k \eta} \left(2b\pi^2 + a^3 k^2\right) \ \ \text{Np/m}
```

Dielectric loss: αd = k² tan δ / 2β Np/m.

## Procedure
1. Drew a 22.86 × 10.16 mm box (WR-90), 100 mm long.
2. 3A: vacuum inside, walls as Perfect E.
   3B: filled with teflon_based (εr = 2.1, tan δ = 0.001).
   3C: vacuum inside with a 1 mm copper shell around it (24.86 × 12.16 mm outside, σ = 5.8e7 S/m).
3. Wave ports on both ends with 5 modes each.
4. Terminal network solution, adaptive at 15 GHz, interpolating sweep 4–20 GHz with 401 points.
5. Plotted α and β (Gamma) of all 5 modes.

| 3A | 3B | 3C |
|---|---|---|
| ![3A](EXP3A_model.png) | ![3B](EXP3B_model.png) | ![3C](EXP3C_model.png) |

## Results

![dispersion](EXP3_dispersion_air_vs_teflon.png)

The solid lines are from HFSS and the dashed lines are the formula. They overlap.

| Mode | fc theory, air | fc HFSS, air | fc theory, Teflon | fc HFSS, Teflon |
|---|---|---|---|---|
| TE10 | 6.56 GHz | 6.56 GHz | 4.52 GHz | 4.56 GHz |
| TE20 | 13.11 GHz | 13.12 GHz | 9.05 GHz | 9.04 GHz |
| TE01 | 14.75 GHz | 14.76 GHz | 10.18 GHz | 10.12 GHz |
| TE11 / TM11 | 16.15 GHz | 16.16 GHz | 11.14 GHz | 11.08 GHz |

At 10 GHz, β of TE10 (air) is 158.24 rad/m in both HFSS and theory. That gives λg = 39.7 mm, compared to λ0 = 30 mm.

![attenuation](EXP3_attenuation.png)

| TE10 loss at 10 GHz | Theory | HFSS |
|---|---|---|
| αc, copper walls (3C) | 0.01248 Np/m (0.108 dB/m) | 0.01248 Np/m |
| αd, Teflon (3B) | 0.1703 Np/m (1.48 dB/m) | 0.1697 Np/m |

![guide wavelength](EXP3_guide_wavelength.png)

## Observations
- Cutoff frequencies for the air guide match theory within 0.01 GHz. For Teflon they are within about 0.5%, probably due to the mesh.
- Only TE10 propagates between 6.56 and 13.1 GHz. This is why WR-90 is used for X-band (8.2–12.4 GHz).
- TE11 and TM11 have the same cutoff, so modes 4 and 5 lie on top of each other.
- Filling with Teflon divides every cutoff by √εr (6.56 to 4.52 GHz), increases β and makes λg shorter.
- Below cutoff α is very large (up to about 330 Np/m) and drops to zero at fc.
- Copper wall loss is high just above cutoff, has a minimum around 15–16 GHz and then rises slowly as Rs goes up with √f. HFSS matches the formula to 4 significant figures.
- The Teflon loss (about 1.5 dB/m at 10 GHz) is around 14 times the copper wall loss. So air-filled guides are better if low loss is needed.

## Conclusion
The simulated cutoff frequencies, phase constants, and conductor and dielectric losses all agree with the waveguide formulas. Filling the guide with a dielectric lowers the cutoff by √εr but adds noticeable loss. Copper walls add only about 0.1 dB/m in X-band.

## Files
- `EXP3A.aedt`, `EXP3B.aedt`, `EXP3C.aedt`: HFSS projects
- `EXP3x_gamma_modes.csv`: α (Np/m) and β (rad/m) of modes 1–5 from 4 to 20 GHz
- `EXP3x_Gamma_Plot1.csv`: Gamma report from each project. In 3B and 3C it also has some old all-zero traces from before I renamed the ports.
