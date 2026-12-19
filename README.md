# EC305 Microwave and RF Communication Lab

HFSS simulations I did for the EC305 Microwave and RF Communication lab, plus two extra projects. Each folder has the Ansys project, the exported data, the plots and a write-up.

## Experiments

| Folder | Experiment | Result |
|---|---|---|
| [exp2](experiments/exp2) | Microstrip line on FR4 | 50 ohm line, S11 below -19 dB up to 18 GHz, εeff 3.6 to 4.1 |
| [exp3](experiments/exp3) | Rectangular waveguide (WR-90): air, Teflon, copper walls | TE10 cutoff 6.56 GHz, matches theory |
| [exp5](experiments/exp5) | E-plane and H-plane tee | Equal power split, no loss |
| [exp6](experiments/exp6) | Magic tee | 0° / 180° outputs, E-H isolation over 53 dB in X-band |
| [exp8](experiments/exp8) | Inset-fed patch antenna, 2.4 GHz | Resonance 2.38 GHz, S11 -23 dB, 3.67 dBi |
| [bonus-5g-array](experiments/bonus-5g-array) | 2×2 patch array at 3.75 GHz with beam steering | Refined: S11 below -30 dB, 9.0 dBi, with an interactive beam page |
| [bonus-capacitor](experiments/bonus-capacitor) | Rolled electrolytic capacitor (Maxwell + Q3D) | 1 µF, ESL 4.08 nH, resonance 2.49 MHz |

## Opening the projects
Open the `.aedt` file in Ansys Electronics Desktop (I used 2025 R2 Student) and run Analyze All. The solved results (`.aedtresults` folders) are not uploaded because they are around 380 MB.

## Author
Joel Sam
