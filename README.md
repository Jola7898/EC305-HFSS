# EC305 · Microwave & RF Communication: HFSS Lab

![Ansys HFSS](https://img.shields.io/badge/Ansys%20HFSS-2025%20R2%20Student-ffb71b)
![Python](https://img.shields.io/badge/Python-3.10%2B-3776ab)
![PyAEDT](https://img.shields.io/badge/PyAEDT-1.11-2a78d6)
![Experiments](https://img.shields.io/badge/experiments-6%20%2B%202%20bonus-1baf7a)

Full-wave electromagnetic simulations for the **EC305 Microwave and RF Communication** lab, built in **Ansys HFSS**.
They cover transmission lines, waveguides, waveguide junctions and antennas.
Each experiment folder has the HFSS project, the exported result data, publication-quality plots, and a write-up that compares simulation against theory.

![Overview of results](docs/overview.png)

## Experiments

| # | Experiment | What it shows | Headline result |
|---|---|---|---|
| [EXP2](experiments/EXP2-Microstrip-Line) | **Microstrip line** on FR4 | S-parameters, phase delay, dispersion | 50 Ω line, \|S11\| < −19 dB to 18 GHz; ε_eff 3.6 → 4.1 (dispersion) |
| [EXP3](experiments/EXP3-Rectangular-Waveguide) | **Rectangular waveguide** (WR-90): air / Teflon / copper | Mode cutoff, dispersion, conductor and dielectric loss | TE₁₀ f_c = 6.56 GHz (theory 6.56); α_c matches theory to 4 s.f. |
| [EXP5](experiments/EXP5-Waveguide-Tees) | **E-plane and H-plane tees** | Power division at waveguide junctions | Equal split (\|S13\| = \|S23\|), lossless (Σ\|S\|² = 1.000) |
| [EXP6](experiments/EXP6-Magic-Tee) | **Magic tee** | Sum (Σ) / difference (Δ) hybrid | 0° / 180° outputs; E–H isolation > 53 dB over X-band |
| [EXP8](experiments/EXP8-Patch-Antenna) | **Inset-fed patch antenna**, 2.4 GHz | Return loss, bandwidth, pattern, gain | f_r = 2.38 GHz, \|S11\| = −23 dB, BW 50 MHz, 3.67 dBi |
| [BONUS](experiments/BONUS-5G-Beamforming-Array) | **2×2 patch array**, 3.75 GHz (5G) | Beam steering by phased excitation | Beam steered to θ = 22°, 8.6 dBi gain, 11.7 dBi directivity |
| [BONUS](experiments/BONUS-Electrolytic-Capacitor) | **Rolled Al electrolytic capacitor** (Maxwell 3D + Q3D) | Wound-foil E-field, capacitance, ESL, impedance Bode plot | C = 1.000 µF, ESL = 4.08 nH, self-resonance 2.49 MHz, ESR ≈ 3 Ω |

Every write-up follows the same structure: **Aim → Theory → Model & setup → Results → Observations → Conclusion → Files**.
The formulas are collected in [`docs/theory.md`](docs/theory.md), and every number quoted in the write-ups is in [`docs/results_summary.json`](docs/results_summary.json).

## Repository layout

```
EC305-Microwave-RF-HFSS/
├── README.md
├── docs/
│   ├── theory.md               ← formula sheet for all experiments
│   ├── overview.png            ← collage at the top of this page
│   └── results_summary.json    ← every number quoted in the write-ups
├── experiments/
│   └── EXPx-<name>/
│       ├── README.md           ← lab write-up
│       ├── EXPx.aedt           ← HFSS project
│       ├── data/*.csv          ← exported traces
│       └── figures/*.png       ← model screenshot + plots
└── scripts/
    ├── export_results.py       ← PyAEDT: export every HFSS report → CSV, plus model screenshot (HFSS projects only)
    ├── export_extra.py         ← PyAEDT: α/β per mode, full S-matrices, pattern cuts
    └── plot_all.py             ← matplotlib: all figures, theory overlays, summary JSON
```

## Reproducing the results

The solved field data (`*.aedtresults`, about 380 MB) is **not** in the repo. Only the project files are. To regenerate everything:

1. Open each `.aedt` in Ansys Electronics Desktop and run **Analyze All**. The Student edition is enough.
2. Close AEDT, then export the data and draw the plots:

```powershell
pip install -r requirements.txt
python scripts/export_results.py     # reports -> data/*.csv, model screenshots
python scripts/export_extra.py       # extra quantities (alpha/beta, S-matrices, pattern cuts)
python scripts/plot_all.py           # figures + docs/results_summary.json
```

`plot_all.py` needs only the CSVs already committed here, so you can restyle the plots without HFSS installed.

## Tools
- **Ansys Electronics Desktop 2025 R2 (Student)**: HFSS modal and terminal network solutions; Maxwell 3D Electrostatic and Q3D Extractor for the capacitor bonus
- **PyAEDT** for scripted data export
- **NumPy / pandas / matplotlib** for analysis and plotting

## Author
Joel Sam · EC305 Microwave and RF Communication
