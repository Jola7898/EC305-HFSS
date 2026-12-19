# Bonus: 2×2 Patch Array with Beam Steering (3.75 GHz, 5G)

> **Update (December 2026):** the original version below was badly matched. I fixed it in a [refined version](#refined-version), with an [interactive beam steering page](2x2_Beam_Steering.html).

This one was not part of the lab. I wanted to extend the Exp 8 patch into a small array for the 5G mid band (3.3–4.2 GHz) and try steering the beam by changing the phase at each port.

## Aim
1. Scale the Exp 8 patch to 3.75 GHz and put four of them in a 2×2 array.
2. Give the elements different phases and see if the beam moves away from broadside.
3. Look at the passive and active S11, gain and directivity.

## Software
Ansys Electronics Desktop 2025 R2 (Student), HFSS

## Theory
The pattern of an array = element pattern × array factor. For a linear array with spacing d and progressive phase α:

```math
AF(\theta) = \sum_{n=0}^{N-1} e^{\ jn(kd\sin\theta + \alpha)}
```

The main beam points where all the terms add up, at sin θ0 = −α / kd. So changing α steers the beam without moving the antenna. This is the basic idea behind beamforming in 5G.

When all ports are driven together, coupling between elements changes what each port sees. The active reflection coefficient of port m is

```math
\Gamma_m = \sum_n S_{mn} \frac{a_n}{a_m}
```

## Procedure
1. Patch size W × L = 24.33 × 17.8 mm on FR4 (h = 1.6 mm), each element on a 50 × 40 mm tile. I also solved a second variation with L = 18.59 mm.
2. Inset feed with a 3 mm line of length Ls/2 − L/2. The notches were drawn at fixed positions and end up 8.6 mm deep.
3. Copied the element into a 2×2 array with 50 mm (0.625 λ0) spacing in x and 40 mm (0.5 λ0) in y.
4. Lumped port on each feed, 1 W each, with phases −286.4°, −31.8°, +286.4° and +31.8°.
5. Terminal network solution, adaptive at 3.75 GHz, sweep 1.875–5.625 GHz.
6. Plotted S11, active S11, gain over the full sphere and the elevation cut through the main beam.

![model](5GBeamforming_model.png)

## Results

![S11 and active S11](5G_S11_active.png)

![gain map](5G_gain_map.png)

![beam cut](5G_beam_cut.png)

At 3.75 GHz:

| Parameter | Value |
|---|---|
| Main beam direction | θ = 22°, φ = 296° |
| Peak gain | 8.58 dBi |
| Peak directivity | 11.66 dBi |
| Gain at broadside (θ = 0°) | 5.95 dBi |
| Gain − directivity | -3.1 dB (efficiency about 49%) |
| S11 (passive) / active S11 | -2.58 dB / -2.13 dB |

## Observations
- The beam steering works. With these phases the main beam moved to θ = 22°, and the gain there is 2.6 dB higher than at broadside.
- Directivity is 11.7 dBi, about 5 dB more than a single patch (6–7 dBi). Four times the area should ideally give 6 dB more.
- Gain is 3.1 dB below directivity, so about half the power is lost in the FR4. Loss in FR4 is worse at 3.75 GHz than at 2.4 GHz. A better substrate like Rogers RO4350B would help a lot.
- The elements are badly matched at 3.75 GHz (S11 about -2.6 dB, active about -2.1 dB). There is a resonance there but it is shallow. The cause is the inset notches: they reach almost to the patch centre (8.6 mm out of 8.9 mm), where the input impedance is close to zero. Coupling is not the problem, since it is below -32 dB. Also note that HFSS gain is based on accepted power, so the mismatch would reduce the realised gain by around 4 dB more.
- The inset and patch length are retuned in the refined version below.

## Refined version

`MIMO2x2_Refined.aedt` is the same array with the matching fixed.

### What changed
| | Original | Refined |
|---|---|---|
| Inset depth | 8.6 mm, fixed position | 6.5 mm, moves with the patch |
| Patch length L | 17.8 mm | 18.42 mm |
| Conductors | Perfect E | Copper (finite conductivity) |
| Air box margin | 50 to 100 mm | 27 mm (about λ0/3) |

### Results at 3.75 GHz
| | Original | Refined |
|---|---|---|
| S11 | -2.6 dB | -33 dB or better on all four ports |
| -10 dB bandwidth | none | 3.695 to 3.81 GHz (about 3%) |
| Highest coupling | -32.6 dB | -21.5 dB |

Coupling looks higher because power now gets into the patches instead of being reflected. Adding the magnitudes of S at each port, the active S11 stays below -15 dB at 3.75 GHz for any choice of phases.

![S11 before and after](MIMO2x2_Refined_S11.png)

### Beam steering
Ports 2 and 3 are fed from the opposite edge to ports 1 and 4, so they radiate in reverse phase. With equal phases the beam splits in two. Adding 180° on ports 2 and 3 brings it back to one beam.

| Phases at ports 1, 2, 3, 4 | Beam | Peak realized gain |
|---|---|---|
| 0°, 0°, 0°, 0° | split, about ±39° | 7.4 dBi |
| 0°, 180°, 180°, 0° | straight ahead | 9.0 dBi |
| 56°, 236°, 124°, 304° (aimed 30° right) | 21° right | 7.8 dBi |
| 45°, 135°, 135°, 45° (aimed 30° up) | 24° up | 9.4 dBi |

The beam does not reach the 30° it is aimed at, because there are only two elements in each direction and each patch still radiates most strongly near broadside.

![beam cuts](MIMO2x2_Refined_beam_cuts.png)

### Interactive page
`2x2_Beam_Steering.html` lets you change the phase of each port and see the beam move. It adds up the far field of each port exported from HFSS, and matches HFSS's own combined pattern within 0.003 dB in the five cases compared. GitHub only shows the source code, so download the file and open it in a browser.

### Limits
- The mesh did not fully converge: max ΔS was 0.042 after 13 passes (45,389 elements), against a target of 0.02. More passes risk going over the Student version's 64,000 element limit. The resonance could still move by about 10 to 20 MHz.
- Total efficiency is only about 52%, mostly because of loss in the FR4.
- This is simulation only. Nothing has been built or measured.

## Conclusion
By only changing the phases of the four elements, the main beam of the 2×2 array was steered to θ = 22° with 8.6 dBi gain and 11.7 dBi directivity. The refined version fixes the matching and gives 9.0 dBi realized gain straight ahead. The next step is to replace the FR4 with a low-loss substrate.

## Files
- `5GBeamforming.aedt`: HFSS project
- `5GBeamforming_S_Parameter_Plot1.csv`: S11 (dB)
- `5GBeamforming_Active_S_Parameter_Plot1.csv`: active S11 (dB)
- `5GBeamforming_VSWR_Plot1.csv`: VSWR of port 1
- `5GBeamforming_Gain_Plot1.csv`, `5GBeamforming_Gain_Plot2.csv`: gain over θ = 0–180°, φ = 0–360°
- `5GBeamforming_Directivity_Plot1.csv`: directivity over the sphere
- `5GBeamforming_rE_Plot1.csv`: far field rE over the sphere
- `MIMO2x2_Refined.aedt`: refined HFSS project
- `MIMO2x2_Refined_S_Parameters.csv`: all S-parameters of the refined array (dB)
- `MIMO2x2_Refined_beam_cuts.csv`: realized gain cuts for the four phase settings
- `2x2_Beam_Steering.html`: interactive beam steering page
