# Bonus: Rolled Electrolytic Capacitor (1 µF) in Maxwell and Q3D

Another side project, not part of the lab. I wanted to see what the electric field inside an aluminium electrolytic capacitor looks like, so I built one in Maxwell 3D using simple shapes. Then I extracted its inductance in Q3D to get the impedance vs frequency.

## Aim
1. Model a radial electrolytic capacitor with the foils rolled up, which gives a large plate area A with a small gap d.
2. Apply voltage between the + and − pins and look at the electric field and potential.
3. Get the capacitance (target 1 µF), the series inductance (ESL), and plot the impedance (Bode plot).

## Software
Ansys Electronics Desktop 2025 R2 (Student): Maxwell 3D (electrostatic) and Q3D Extractor

## Theory
For parallel plates, C = ε0·εr·A / d. In a rolled capacitor the anode and cathode foils are wound together, so each foil faces the other one on both sides. The effective area is about twice the area of one foil, packed into a small can.

In a real electrolytic the dielectric is a very thin Al2O3 layer (εr ≈ 9.8, around 70 nm for a 50 V part) grown on an etched anode foil. Etching increases the surface area a lot. A 70 nm layer cannot be meshed in a mm sized model, so I used a 0.15 mm gap and gave it an equivalent permittivity that stores the same energy:

```math
\varepsilon_{eff} = \varepsilon_{Al_2O_3} \cdot \frac{d_{model}}{t_{oxide}} \cdot g
```

where g is the area gain from etching. I adjusted g until the capacitance came to 1 µF.

A real capacitor behaves like R, L and C in series:

```math
Z = ESR + j\omega L + \frac{1}{j\omega C}, \qquad f_{SRF} = \frac{1}{2\pi\sqrt{LC}}
```

Below the self-resonant frequency it acts as a capacitor (−90°), at resonance only ESR is left (0°), and above it it acts as an inductor (+90°).

## Procedure
1. Made two Archimedean spirals (polylines) for the anode and cathode foils, 2.5 turns each, half a pitch apart. Swept them along z (about 4 mm) and thickened them to 0.1 mm (aluminium).
2. Filled the space between them with a cylinder of the equivalent dielectric (Al2O3_etched_equiv) and subtracted the foils from it.
3. Anode foil extended down onto a bottom disc connected to the + pin. Cathode foil extended up onto a top disc connected to the can, a centre rod and the − pin. Can diameter 5 mm, pin spacing 2 mm.
4. Rubber plug (εr = 3) at the bottom, with both pins coming out through it.
5. Maxwell electrostatic: 10 V on the anode side (+), 0 V on the cathode side (−), capacitance matrix with − as ground.
6. Plotted |E| and voltage on a horizontal cut at mid height and a vertical cut through the pins.
7. For the inductance: copied the geometry into Q3D, made the dielectric aluminium (shorting the capacitor), and put a source on the + pin and a sink on the − pin. Solved AC RL at 1 MHz.
8. Used C from Maxwell and L, R from Q3D in the series RLC formula to plot |Z| and phase from 10 Hz to 1 GHz. For the ESR I added the electrolyte resistance, assuming a 50 µm paper separator with conductivity 0.1 S/m, and an oxide loss tangent of 0.015.

The model is shorter and has fewer turns than a real 5 × 11 mm capacitor because of the mesh limit in the student version.

![model](model.png)

## Results

| E field, top view | Voltage, top view |
|---|---|
| ![E top](E_field_top_view.png) | ![V top](voltage_top_view.png) |

| E field, side view | Voltage, side view |
|---|---|
| ![E side](E_field_side_view.png) | ![V side](voltage_side_view.png) |

![impedance Bode plot](impedance_bode.png)

| Quantity | Value |
|---|---|
| Capacitance (Maxwell) | 1.000 µF |
| εeff / etch gain g | 105966 / 5.05 |
| E field in the gap | about 6.7 × 10⁴ V/m (10 V / 0.15 mm = 6.67 × 10⁴ V/m) |
| Max E field (foil edges) | 1.8–2.2 × 10⁵ V/m |
| ESL at 1 MHz (Q3D) | 4.08 nH (5.64 nH at DC) |
| Metal resistance (Q3D) | 1.89 mΩ DC, 3.66 mΩ at 1 MHz |
| Electrolyte resistance | 3.00 Ω |
| Self-resonant frequency | 2.49 MHz |
| Minimum \|Z\| | 3.01 Ω |
| \|Z\| at 120 Hz / 10 kHz / 100 kHz | 1.32 kΩ / 16.2 Ω / 3.42 Ω |

## Observations
- In the top view you can see the spiral clearly. The field is uniform between the foils and equal to V/d. The highest field is at the foil edges and the spiral ends.
- Almost all the field is inside the roll. In the plug, can and air it is much smaller, so the capacitance only depends on foil area and gap.
- To get 1 µF with a 0.15 mm gap, εeff has to be about 10⁵. That is what a 70 nm oxide on foil etched about 5 times gives for this small model.
- The impedance falls at -20 dB/decade up to around 10 kHz (capacitive). It then becomes flat at about 3 Ω from 100 kHz to 50 MHz, including the resonance at 2.49 MHz. Above about 100 MHz it becomes inductive. There is no sharp dip at resonance because the ESR (3 Ω) is much bigger than √(L/C) = 0.064 Ω.
- The ESR mostly comes from the electrolyte. The foils and pins only add a few mΩ. This is why electrolytic caps are used together with ceramic caps for high frequency decoupling.
- The electrolyte resistance and loss tangent are assumed typical values, not simulated, and the real low frequency loss of an electrolytic (tan δ around 0.1 at 120 Hz in datasheets) is higher than what this model gives (0.017).

## Conclusion
The rolled capacitor made from simple shapes gives 1.000 µF in Maxwell when the thin etched oxide is replaced with an equivalent permittivity. The field plots show the rolled foils working as a large area, small gap capacitor. Q3D gives an ESL of 4.08 nH, and with about 3 Ω ESR the capacitor resonates at 2.49 MHz and has the wide flat ESR region typical of electrolytic capacitors.

## Files
- `RolledElectrolyticCap.aedt`: project with two designs, Rolled_Ecap_1uF (Maxwell 3D) and ESL_Q3D (Q3D)
- `capacitance.csv`: capacitance, εeff and the dimensions
- `q3d_RL.csv`: AC/DC inductance and resistance between the pins
- `impedance.csv`: |Z|, phase and ESR from 10 Hz to 1 GHz
