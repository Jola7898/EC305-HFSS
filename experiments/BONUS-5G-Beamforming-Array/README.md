# BONUS · 2×2 Patch Array with Beam Steering (3.75 GHz, 5G n77/n78)

> A self-directed extension of EXP8: four inset-fed patches on FR4 arranged in a
> 2×2 array for the 5G mid-band (3.3–4.2 GHz), with phased excitation that
> steers the main beam away from broadside.

<p align="center"><img src="figures/5GBeamforming_model.png" width="560" alt="HFSS model of the 2x2 patch array"></p>

## Aim
1. Scale the EXP8 patch design to 3.75 GHz and arrange four elements in a 2×2 array.
2. Drive the elements with unequal phases and observe beam steering.
3. Compare passive and *active* reflection, gain and directivity.

## Theory
For an array, the total pattern is the element pattern times the **array factor**. For a linear array with element spacing $d$ and progressive phase $\alpha$:

$$AF(\theta) = \sum_{n=0}^{N-1} e^{\,jn(kd\sin\theta + \alpha)}$$

The main beam points where the phase terms add up, at $\sin\theta_0 = -\alpha / (kd)$. Changing $\alpha$ electronically therefore **steers the beam** without moving the antenna. This is the principle behind 5G massive-MIMO and beamforming base stations.

When all ports are driven together, mutual coupling changes what each port sees. The **active reflection coefficient** of port *m* is

$$\Gamma_m^{\text{active}} = \sum_n S_{mn}\,\frac{a_n}{a_m}$$

so a well-matched element can be mismatched in the array (or the other way round), depending on the steering phases.

## Model & simulation setup

| Parameter | Variable | Value |
|---|---|---|
| Patch width × length | `W × L` | 24.33 × 17.8 mm (a variation with L = 18.59 mm is also solved) |
| Substrate | FR4 epoxy, `h` = 1.6 mm | per-element tile `Ws × Ls` = 50 × 40 mm |
| Element spacing | `a` | 30 mm (0.375 λ₀ at 3.75 GHz) |
| Feed line width / inset length | `Wt` / `Lt` | 3 mm / `Ls/2 − L/2` |
| Excitation | 4 lumped ports, 1 W each | phases −286.4°, −31.8°, +286.4°, +31.8° |
| Solution | HFSS Terminal Network, adaptive at 3.75 GHz | |
| Sweep | 1.875–5.625 GHz | |

## Results

### Element match
![Passive and active S11](figures/5G_S11_active.png)

### Gain over the full sphere
![Gain map](figures/5G_gain_map.png)

### Elevation cut through the steered beam
![Beam cut](figures/5G_beam_cut.png)

### Summary at 3.75 GHz

| Parameter | Value |
|---|---|
| Main-beam direction | **θ = 22°, φ = 296°** (steered off broadside) |
| Peak gain | **8.58 dBi** |
| Peak directivity | **11.66 dBi** |
| Gain at broadside (θ = 0°) | 5.95 dBi |
| Radiation efficiency (gain − directivity) | −3.1 dB (≈ 49 %) |
| \|S11\| (passive) / active \|S1\| | −2.58 dB / −2.13 dB |

## Observations
- **Beam steering works.** With the unequal port phases, the main beam moves to θ = 22°, and the gain there is 2.6 dB higher than at broadside. Changing the phase set would move the beam elsewhere.
- **The array has directivity of 11.7 dBi**, roughly 5 dB more than a single patch (typically 6–7 dBi). Quadrupling the aperture would ideally add 6 dB.
- **Gain is 3.1 dB below directivity**: about half the accepted power is lost in the FR4 (tan δ = 0.02). Loss is even more significant at 3.75 GHz than at 2.4 GHz, so a low-loss RF laminate (e.g. Rogers RO4350B) would recover most of that 3 dB.
- **The elements are poorly matched** at 3.75 GHz (|S11| ≈ −2.6 dB, active ≈ −2.1 dB). There is a resonance at 3.75 GHz, but it's shallow. The inset depth and patch length need retuning for the array environment (mutual coupling at 0.375 λ spacing is strong), which is why a second patch-length variation (L = 18.59 mm) is in the project. Note that HFSS's *gain* is referenced to the power accepted by the antenna, so this mismatch reduces *realised* gain by a further ~4 dB but doesn't appear in the gain numbers above.
- **Next steps:** retune the inset for active |S11| < −10 dB, increase spacing toward 0.5 λ₀ (40 mm) to reduce coupling, and sweep the progressive phase to map the scan range.

## Conclusion
The 2×2 array shows the core idea of 5G beamforming: by setting only the relative phases of the element excitations, the main beam is steered to θ = 22° with 8.6 dBi gain and 11.7 dBi directivity. To turn this into a practical design, the elements need rematching in the array environment and the substrate should be changed from lossy FR4.

## Files
| File | Contents |
|---|---|
| [`5GBeamforming.aedt`](5GBeamforming.aedt) | HFSS project |
| `data/5GBeamforming_S_Parameter_Plot1.csv` | \|S11\| (dB) |
| `data/5GBeamforming_Active_S_Parameter_Plot1.csv` | active \|S1\| (dB) |
| `data/5GBeamforming_VSWR_Plot1.csv` | VSWR of port 1 |
| `data/5GBeamforming_Gain_Plot1.csv`, `data/5GBeamforming_Gain_Plot2.csv` | gain (linear) over θ = 0–180°, φ = 0–360° |
| `data/5GBeamforming_Directivity_Plot1.csv` | directivity (linear) over the sphere |
| `data/5GBeamforming_rE_Plot1.csv` | far-field rE (V) over the sphere |
