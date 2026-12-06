"""
Make every figure in the repository from the CSVs in experiments/*/data.

    python scripts/plot_all.py

Each simulated curve is plotted against the closed-form theory where one
exists, and the key numbers quoted in the READMEs are printed at the end
(and written to docs/results_summary.json).
"""
import json
from pathlib import Path

import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
from matplotlib.colors import LinearSegmentedColormap
from PIL import Image, ImageChops

ROOT = Path(__file__).resolve().parents[1]
EXP = ROOT / "experiments"
C0, MU0, ETA0 = 299_792_458.0, 4e-7 * np.pi, 376.730313668

# ---------------------------------------------------------------- style ----
SURFACE, INK, INK2, GRID = "#fcfcfb", "#0b0b0b", "#52514e", "#e4e3df"
S1, S2, S3, S4, S5 = "#2a78d6", "#eb6834", "#1baf7a", "#eda100", "#6250d6"
THEORY = INK2
BLUE_RAMP = ["#cde2fb", "#9ec5f4", "#6da7ec", "#3987e5", "#256abf", "#184f95", "#0d366b"]

plt.rcParams.update({
    "figure.facecolor": SURFACE, "axes.facecolor": SURFACE, "savefig.facecolor": SURFACE,
    "axes.edgecolor": GRID, "axes.labelcolor": INK2, "axes.titlecolor": INK,
    "axes.titlesize": 12, "axes.titleweight": "semibold", "axes.titlelocation": "left",
    "axes.labelsize": 10, "axes.grid": True, "grid.color": GRID, "grid.linewidth": 0.6,
    "axes.spines.top": False, "axes.spines.right": False,
    "xtick.color": INK2, "ytick.color": INK2, "xtick.labelsize": 9, "ytick.labelsize": 9,
    "lines.linewidth": 1.6, "legend.frameon": False, "legend.fontsize": 9,
    "font.family": "DejaVu Sans", "figure.dpi": 110, "savefig.dpi": 160,
})
SUMMARY: dict = {}


def save(fig, path: Path, name: str) -> None:
    fig.tight_layout()
    fig.savefig(path / "figures" / f"{name}.png", bbox_inches="tight")
    plt.close(fig)
    print("  fig ->", (path / "figures" / f"{name}.png").relative_to(ROOT))


def read(path: Path) -> pd.DataFrame:
    df = pd.read_csv(path)
    df.columns = [c.strip() for c in df.columns]
    return df


def label_end(ax, x, y, text, color=INK2, dy=0):
    ax.annotate(text, (x[-1], y[-1]), xytext=(4, dy), textcoords="offset points",
                color=color, fontsize=8.5, va="center")


def trim_model_pictures() -> None:
    """Crop the white margins (and keep the Ansys badge out) of AEDT screenshots."""
    for png in EXP.glob("*/figures/*_model.png"):
        im = Image.open(png).convert("RGB")
        if im.width < 100:
            continue
        bg = Image.new("RGB", im.size, im.getpixel((5, im.height // 2)))
        box = ImageChops.difference(im, bg).getbbox()
        if box:
            pad = 20
            box = (max(box[0] - pad, 0), max(box[1] - pad, 0),
                   min(box[2] + pad, im.width), min(box[3] + pad, im.height))
            im.crop(box).save(png)


# ===================================================== EXP2 microstrip ======
def exp2() -> None:
    p = EXP / "EXP2-Microstrip-Line"
    print("EXP2")
    mag = read(p / "data/EXP2_S_Parameter_Plot1.csv")
    ph = read(p / "data/EXP2_S_Parameter_Plot3.csv")
    f = mag.iloc[:, 0].to_numpy()
    s11, s21, s22 = mag.iloc[:, 1], mag.iloc[:, 2], mag.iloc[:, 4]

    fig, ax = plt.subplots(figsize=(7.5, 4))
    ax.plot(f, s21, color=S1, marker="o", ms=4, label="|S21| (insertion)")
    ax.plot(f, s11, color=S2, marker="o", ms=4, label="|S11| (return, port 1)")
    ax.plot(f, s22, color=S3, marker="o", ms=4, label="|S22| (return, port 2)")
    ax.axhline(-10, color=THEORY, ls=":", lw=1)
    ax.text(20, -10.8, "−10 dB", color=INK2, fontsize=8, ha="right", va="top")
    ax.set(xlabel="Frequency (GHz)", ylabel="Magnitude (dB)",
           title="EXP2 · 50 Ω microstrip line on FR4: S-parameters")
    ax.legend(loc="lower left", ncol=3)
    save(fig, p, "EXP2_S_magnitude")

    # electrical length -> effective permittivity
    L, W, h, er = 40e-3, 3e-3, 1.6e-3, 4.4
    phi = -np.unwrap(ph.iloc[:, 2].to_numpy())
    eeff_sim = (phi * C0 / (2 * np.pi * f * 1e9 * L)) ** 2
    u = W / h
    eeff_th = (er + 1) / 2 + (er - 1) / 2 / np.sqrt(1 + 12 / u)
    z0_th = 120 * np.pi / (np.sqrt(eeff_th) * (u + 1.393 + 0.667 * np.log(u + 1.444)))

    fig, (a1, a2) = plt.subplots(1, 2, figsize=(10, 3.8))
    a1.plot(f, np.degrees(phi), color=S1, marker="o", ms=4, label="simulated −∠S21")
    a1.plot(f, np.degrees(2 * np.pi * f * 1e9 * np.sqrt(eeff_th) * L / C0), color=THEORY, ls="--",
            label="theory βL (Hammerstad ε_eff)")
    a1.set(xlabel="Frequency (GHz)", ylabel="Phase delay (deg)", title="Transmission phase (unwrapped)")
    a1.legend()
    a2.plot(f, eeff_sim, color=S1, marker="o", ms=4, label="extracted from ∠S21")
    a2.axhline(eeff_th, color=THEORY, ls="--", label=f"quasi-static theory = {eeff_th:.2f}")
    a2.set(xlabel="Frequency (GHz)", ylabel="ε_eff", title="Effective permittivity (dispersion)")
    a2.legend()
    save(fig, p, "EXP2_phase_and_eeff")

    SUMMARY["EXP2"] = {
        "S21_dB_at_1GHz": round(float(s21.iloc[0]), 2), "S21_dB_at_10GHz": round(float(s21.iloc[9]), 2),
        "S21_dB_at_20GHz": round(float(s21.iloc[-1]), 2), "worst_S11_dB_below_18GHz": round(float(s11[f <= 18].max()), 2),
        "eeff_theory": round(eeff_th, 3), "Z0_theory_ohm": round(z0_th, 1),
        "eeff_sim_1GHz": round(float(eeff_sim[0]), 2), "eeff_sim_10GHz": round(float(eeff_sim[9]), 2),
        "eeff_sim_20GHz": round(float(eeff_sim[-1]), 2)}


# ============================================== EXP3 rectangular guide ======
A_WG, B_WG = 22.86e-3, 10.16e-3
MODES = [("TE10", 1, 0), ("TE20", 2, 0), ("TE01", 0, 1), ("TE11/TM11", 1, 1)]


def fc(m, n, er=1.0):
    return C0 / (2 * np.sqrt(er)) * np.hypot(m / A_WG, n / B_WG)


def beta_th(f, m, n, er=1.0):
    k = 2 * np.pi * f * np.sqrt(er) / C0
    kc = np.hypot(m * np.pi / A_WG, n * np.pi / B_WG)
    return np.sqrt(np.clip(k ** 2 - kc ** 2, 0, None))


def exp3() -> None:
    p = EXP / "EXP3-Rectangular-Waveguide"
    print("EXP3")
    d = {x: read(p / f"data/EXP3{x}_gamma_modes.csv") for x in "ABC"}
    cases = {"A": ("air-filled, PEC walls", 1.0), "B": ("Teflon-filled (εr = 2.1)", 2.1),
             "C": ("air-filled, copper walls", 1.0)}
    colors = [S1, S2, S3, S4]

    # dispersion diagrams (A and B side by side)
    fig, axes = plt.subplots(1, 2, figsize=(11, 4.2), sharey=True)
    for ax, x in zip(axes, "AB"):
        df, (desc, er) = d[x], cases[x]
        f = df.Freq_GHz.to_numpy()
        for i, (name, m, n) in enumerate(MODES):
            ax.plot(f, df[f"beta_mode{i + 1}"], color=colors[i], label=f"{name}  (f_c = {fc(m, n, er) / 1e9:.2f} GHz)")
            ax.plot(f, beta_th(f * 1e9, m, n, er), color=THEORY, ls="--", lw=0.9)
        ax.plot([], [], color=THEORY, ls="--", lw=0.9, label="theory")
        ax.set(xlabel="Frequency (GHz)", title=f"EXP3{x} · WR-90, {desc}")
        ax.legend(loc="upper left")
    axes[0].set_ylabel("Phase constant β (rad/m)")
    save(fig, p, "EXP3_dispersion_air_vs_teflon")

    # attenuation of the modes below cutoff + conductor loss
    fA, fC = d["A"].Freq_GHz.to_numpy(), d["C"].Freq_GHz.to_numpy()
    w = 2 * np.pi * fC * 1e9
    k = w / C0
    b10 = beta_th(fC * 1e9, 1, 0)
    rs = np.sqrt(w * MU0 / (2 * 5.8e7))
    with np.errstate(divide="ignore", invalid="ignore"):
        ac_th = rs / (A_WG ** 3 * B_WG * b10 * k * ETA0) * (2 * B_WG * np.pi ** 2 + A_WG ** 3 * k ** 2)
    ac_th[b10 <= 0] = np.nan
    fB = d["B"].Freq_GHz.to_numpy()
    kB = 2 * np.pi * fB * 1e9 * np.sqrt(2.1) / C0
    bB = beta_th(fB * 1e9, 1, 0, 2.1)
    with np.errstate(divide="ignore", invalid="ignore"):
        ad_th = np.where(bB > 0, kB ** 2 * 0.001 / (2 * bB), np.nan)

    fig, (a1, a2) = plt.subplots(1, 2, figsize=(11, 4.2))
    for i, (name, m, n) in enumerate(MODES):
        a1.plot(fA, d["A"][f"alpha_mode{i + 1}"], color=colors[i], label=name)
    a1.set(xlabel="Frequency (GHz)", ylabel="Attenuation α (Np/m)",
           title="EXP3A · evanescent decay below cutoff")
    a1.legend()
    mC = fC > 7
    a2.plot(fC[mC], d["C"].alpha_mode1[mC], color=S1, label="EXP3C sim · copper walls (α_c)")
    a2.plot(fC[mC], ac_th[mC], color=THEORY, ls="--", lw=1, label="theory α_c, σ = 5.8×10⁷ S/m")
    mB = fB > 5
    a2.plot(fB[mB], d["B"].alpha_mode1[mB], color=S2, label="EXP3B sim · Teflon fill (α_d)")
    a2.plot(fB[mB], ad_th[mB], color=THEORY, ls=":", lw=1.2, label="theory α_d, tan δ = 0.001")
    a2.set_yscale("log")
    a2.set(xlabel="Frequency (GHz)", ylabel="TE10 attenuation α (Np/m, log)",
           title="TE10 loss: conductor vs dielectric")
    a2.legend(fontsize=8)
    save(fig, p, "EXP3_attenuation")

    # guide wavelength of TE10
    fig, ax = plt.subplots(figsize=(7.5, 4))
    for x, col in zip("AB", [S1, S2]):
        df, (desc, er) = d[x], cases[x]
        b = df.beta_mode1.to_numpy()
        f = df.Freq_GHz.to_numpy()
        msk = b > 5
        ax.plot(f[msk], 2 * np.pi / b[msk] * 1e3, color=col, label=f"λg · {desc}")
    ax.plot(fA[fA > 7], C0 / (fA[fA > 7] * 1e9) * 1e3, color=THEORY, ls="--", lw=1, label="free-space λ0")
    ax.set_ylim(0, 150)
    ax.set(xlabel="Frequency (GHz)", ylabel="Wavelength (mm)", title="EXP3 · TE10 guide wavelength λg = 2π/β")
    ax.legend()
    save(fig, p, "EXP3_guide_wavelength")

    def sim_fc(df, col):
        b = df[col].to_numpy()
        return float(df.Freq_GHz[np.argmax(b > 1)])

    SUMMARY["EXP3"] = {
        x: {name: {"fc_theory_GHz": round(fc(m, n, cases[x][1]) / 1e9, 2),
                   "fc_sim_GHz": round(sim_fc(d[x], f"beta_mode{i + 1}"), 2)}
            for i, (name, m, n) in enumerate(MODES)} for x in "ABC"}
    i10 = np.argmin(abs(fC - 10))
    SUMMARY["EXP3"]["alpha_c_10GHz"] = {"sim": round(float(d["C"].alpha_mode1[i10]), 5), "theory": round(float(ac_th[i10]), 5)}
    i10b = np.argmin(abs(fB - 10))
    SUMMARY["EXP3"]["alpha_d_10GHz"] = {"sim": round(float(d["B"].alpha_mode1[i10b]), 4), "theory": round(float(ad_th[i10b]), 4)}
    SUMMARY["EXP3"]["beta_TE10_10GHz"] = {"sim": round(float(d["A"].beta_mode1[i10]), 2),
                                          "theory": round(float(beta_th(10e9, 1, 0)), 2)}


# Ports carry only the TE10 mode, so results are meaningful only until TE20
# starts propagating at c/a = 13.1 GHz.
SINGLE_MODE = (5, 13)

# =================================================== EXP5 waveguide tees ====
def exp5() -> None:
    p = EXP / "EXP5-Waveguide-Tees"
    print("EXP5")
    tees = {"A": "E-plane (series) tee", "B": "H-plane (shunt) tee"}
    fig, axes = plt.subplots(1, 2, figsize=(11, 4.2), sharey=True)
    SUMMARY["EXP5"] = {}
    for ax, x in zip(axes, "AB"):
        df = read(p / f"data/EXP5{x}_S_matrix.csv")
        f = df.Freq_GHz
        ax.plot(f, df.dB_S13, color=S1, label="|S13| arm 3 → port 1")
        ax.plot(f, df.dB_S23, color=S2, ls=(0, (5, 2)), label="|S23| arm 3 → port 2")
        ax.plot(f, df.dB_S33, color=S3, label="|S33| arm 3 return")
        ax.plot(f, df.dB_S12, color=S5, label="|S12| through-arm coupling")
        ax.axhline(-3.01, color=THEORY, ls=":", lw=1)
        ax.text(12.9, -2.4, "−3 dB ideal split", color=INK2, fontsize=8, ha="right")
        ax.axvspan(4, fc(1, 0) / 1e9, color=GRID, alpha=0.6, lw=0)
        ax.text(5.8, -38, "below TE10\ncutoff", color=INK2, fontsize=8, ha="center")
        ax.axvspan(8.2, 12.4, color=S1, alpha=0.05, lw=0)
        ax.text(10.3, -38, "X-band\n8.2–12.4 GHz", color=INK2, fontsize=8, ha="center")
        ax.set_ylim(-40, 1)
        ax.set_xlim(*SINGLE_MODE)
        ax.set(xlabel="Frequency (GHz)", title=f"EXP5{x} · {tees[x]}")
        i = np.argmin(abs(f - 10))
        dphi = (df.deg_S13[i] - df.deg_S23[i] + 180) % 360 - 180
        SUMMARY["EXP5"][x] = {"S13_dB": round(float(df.dB_S13[i]), 2), "S23_dB": round(float(df.dB_S23[i]), 2),
                              "S33_dB": round(float(df.dB_S33[i]), 2), "S12_dB": round(float(df.dB_S12[i]), 2),
                              "S11_dB": round(float(df.dB_S11[i]), 2), "phase_S13_minus_S23_deg": round(float(dphi), 1)}
    axes[0].set_ylabel("Magnitude (dB)")
    h, l = axes[0].get_legend_handles_labels()
    fig.legend(h, l, loc="lower center", ncol=4, bbox_to_anchor=(0.5, -0.06))
    save(fig, p, "EXP5_E_vs_H_plane_tee")


# ======================================================= EXP6 magic tee =====
def exp6() -> None:
    p = EXP / "EXP6-Magic-Tee"
    print("EXP6")
    df = read(p / "data/EXP6_S_matrix.csv")
    f = df.Freq_GHz
    wrap = lambda a: (a + 180) % 360 - 180

    fig, axes = plt.subplots(2, 2, figsize=(11, 7.5))
    a = axes[0, 0]
    a.plot(f, df.dB_S13, color=S1, label="|S13|")
    a.plot(f, df.dB_S23, color=S2, ls=(0, (5, 2)), label="|S23|")
    a.plot(f, df.dB_S43, color=S5, label="|S43| (to E-arm)")
    a.set(title="Feed H-arm (port 3, Σ): equal split", ylabel="Magnitude (dB)", ylim=(-80, 2))
    a = axes[0, 1]
    a.plot(f, df.dB_S14, color=S1, label="|S14|")
    a.plot(f, df.dB_S24, color=S2, ls=(0, (5, 2)), label="|S24|")
    a.plot(f, df.dB_S34, color=S5, label="|S34| (to H-arm)")
    a.set(title="Feed E-arm (port 4, Δ): equal split", ylim=(-80, 2))
    a = axes[1, 0]
    m = f > 7
    a.plot(f[m], wrap(df.deg_S13 - df.deg_S23)[m], color=S1, label="∠S13 − ∠S23 (H-arm)")
    a.plot(f[m], np.abs(wrap(df.deg_S14 - df.deg_S24))[m], color=S2, label="|∠S14 − ∠S24| (E-arm)")
    a.set(title="Output phase difference", ylabel="Degrees", xlabel="Frequency (GHz)",
          ylim=(-20, 200), yticks=[0, 45, 90, 135, 180])
    a = axes[1, 1]
    for col, c, lab in [("dB_S11", S1, "|S11| collinear"), ("dB_S22", S2, "|S22| collinear"),
                        ("dB_S33", S3, "|S33| H-arm"), ("dB_S44", S4, "|S44| E-arm")]:
        a.plot(f, df[col], color=c, label=lab)
    a.set(title="Return loss at each port", xlabel="Frequency (GHz)", ylim=(-50, 2))
    for a in axes.flat:
        a.axvspan(4, fc(1, 0) / 1e9, color=GRID, alpha=0.6, lw=0)
        a.set_xlim(*SINGLE_MODE)
        a.legend(loc="lower right", fontsize=8)
    fig.suptitle("EXP6 · Waveguide magic tee (WR-90), single-mode band", x=0.01, ha="left", fontsize=13, fontweight="semibold", color=INK)
    save(fig, p, "EXP6_magic_tee")

    i = np.argmin(abs(f - 10))
    SUMMARY["EXP6"] = {k: round(float(df[k][i]), 2) for k in
                       ["dB_S11", "dB_S22", "dB_S33", "dB_S44", "dB_S12", "dB_S13", "dB_S23", "dB_S14", "dB_S24", "dB_S34"]}
    SUMMARY["EXP6"]["phase_S13_S23_deg"] = round(float(wrap(df.deg_S13[i] - df.deg_S23[i])), 1)
    SUMMARY["EXP6"]["phase_S14_S24_deg"] = round(float(wrap(df.deg_S14[i] - df.deg_S24[i])), 1)
    SUMMARY["EXP6"]["min_E_H_isolation_dB_8to12GHz"] = round(float(-df.dB_S34[(f >= 8) & (f <= 12.4)].max()), 1)


# ==================================================== EXP8 patch antenna ====
def exp8() -> None:
    p = EXP / "EXP8-Patch-Antenna"
    print("EXP8")
    s = read(p / "data/EXP8_S_Parameter_Plot1.csv")
    v = read(p / "data/EXP8_VSWR_Plot1.csv")
    g = read(p / "data/EXP8_Gain_Plot4.csv")
    cuts = read(p / "data/EXP8_gain_cuts_2p4GHz.csv")
    f, s11, vswr = s.iloc[:, 0].to_numpy(), s.iloc[:, 1].to_numpy(), v.iloc[:, 1].to_numpy()
    i0 = int(np.argmin(s11))
    band = f[s11 < -10]
    f_lo, f_hi = float(band.min()), float(band.max())

    fig, (a1, a2) = plt.subplots(1, 2, figsize=(11, 4))
    a1.axvspan(f_lo, f_hi, color=S1, alpha=0.08, lw=0)
    a1.plot(f, s11, color=S1, label="|S11|")
    a1.axhline(-10, color=THEORY, ls=":", lw=1)
    a1.plot(f[i0], s11[i0], "o", color=S1, ms=7, mec=SURFACE, mew=2)
    a1.annotate(f"{f[i0]:.3f} GHz, {s11[i0]:.1f} dB", (f[i0], s11[i0]), xytext=(10, -4),
                textcoords="offset points", fontsize=9, color=INK)
    a1.text(f_hi + 0.03, -11.5, f"−10 dB BW: {f_lo:.3f}–{f_hi:.3f} GHz\n({(f_hi - f_lo) * 1e3:.0f} MHz, "
            f"{(f_hi - f_lo) / f[i0] * 100:.1f} %)", fontsize=8, color=INK2, va="top")
    a1.set(xlabel="Frequency (GHz)", ylabel="|S11| (dB)", title="EXP8 · Return loss", xlim=(1.8, 3))
    a2.plot(f, vswr, color=S2, label="VSWR")
    a2.axhline(2, color=THEORY, ls=":", lw=1)
    a2.text(2.95, 2.15, "VSWR = 2", color=INK2, fontsize=8, ha="right")
    a2.annotate(f"min {vswr.min():.2f}", (f[np.argmin(vswr)], vswr.min()), xytext=(8, 10),
                textcoords="offset points", fontsize=9, color=INK)
    a2.set(xlabel="Frequency (GHz)", ylabel="VSWR", title="EXP8 · VSWR", ylim=(1, 10), xlim=(1.8, 3))
    save(fig, p, "EXP8_S11_VSWR")

    # gain vs frequency at broadside
    fig, ax = plt.subplots(figsize=(7.5, 3.8))
    ax.plot(g.iloc[:, 2], g.iloc[:, 3], color=S1, marker="o", ms=5)
    k = int(np.argmax(g.iloc[:, 3]))
    ax.annotate(f"{g.iloc[k, 3]:.2f} dBi @ {g.iloc[k, 2]:.1f} GHz", (g.iloc[k, 2], g.iloc[k, 3]),
                xytext=(10, 0), textcoords="offset points", fontsize=9, color=INK)
    ax.set(xlabel="Frequency (GHz)", ylabel="Gain (dBi)", title="EXP8 · Broadside (θ = 0°) gain vs frequency")
    save(fig, p, "EXP8_gain_vs_freq")

    # polar E/H plane cuts
    th = np.radians(cuts.Theta_deg)
    fig, ax = plt.subplots(figsize=(6, 6), subplot_kw={"projection": "polar"})
    floor = -20
    ax.plot(th, np.clip(cuts.GaindB_phi0, floor, None), color=S1, label="φ = 0° · H-plane (xz)")
    ax.plot(th, np.clip(cuts.GaindB_phi90, floor, None), color=S2, ls=(0, (5, 2)), label="φ = 90° · E-plane (yz)")
    ax.set_theta_zero_location("N")
    ax.set_theta_direction(-1)
    ax.set_rlim(floor, 6)
    ax.set_rticks([-20, -15, -10, -5, 0, 5])
    ax.set_yticklabels(["−20", "−15", "−10", "−5", "0", "5 dBi"], fontsize=8, color=INK2)
    ax.set_title("EXP8 · Gain pattern at 2.4 GHz", pad=18)
    ax.legend(loc="lower center", bbox_to_anchor=(0.5, -0.14), ncol=2)
    save(fig, p, "EXP8_radiation_pattern_polar")

    def hpbw(col):
        gg = cuts[col].to_numpy()
        t = cuts.Theta_deg.to_numpy()
        above = t[gg >= gg.max() - 3]
        return float(above.max() - above.min())

    fb = float(cuts.GaindB_phi0[cuts.Theta_deg == 0].iloc[0] - cuts.GaindB_phi0[cuts.Theta_deg.abs() == 180].iloc[0])
    er, h, f0 = 4.4, 1.6e-3, 2.4e9
    W = C0 / (2 * f0) * np.sqrt(2 / (er + 1))
    ee = (er + 1) / 2 + (er - 1) / 2 / np.sqrt(1 + 12 * h / W)
    dL = 0.412 * h * (ee + 0.3) * (W / h + 0.264) / ((ee - 0.258) * (W / h + 0.8))
    Lp = C0 / (2 * f0 * np.sqrt(ee)) - 2 * dL
    SUMMARY["EXP8"] = {"f_res_GHz": round(float(f[i0]), 3), "S11_min_dB": round(float(s11[i0]), 2),
                       "BW_lo_GHz": f_lo, "BW_hi_GHz": f_hi, "BW_MHz": round((f_hi - f_lo) * 1e3, 1),
                       "VSWR_min": round(float(vswr.min()), 3), "peak_gain_dBi": round(float(cuts.GaindB_phi0.max()), 2),
                       "HPBW_phi0_deg": hpbw("GaindB_phi0"), "HPBW_phi90_deg": hpbw("GaindB_phi90"),
                       "front_to_back_dB": round(fb, 1), "W_theory_mm": round(W * 1e3, 2),
                       "L_theory_mm": round(Lp * 1e3, 2), "eeff_theory": round(ee, 3), "dL_mm": round(dL * 1e3, 3)}


# ============================================ BONUS 5G beamforming array ====
def bonus() -> None:
    p = EXP / "BONUS-5G-Beamforming-Array"
    print("BONUS")
    s = read(p / "data/5GBeamforming_S_Parameter_Plot1.csv")
    act = read(p / "data/5GBeamforming_Active_S_Parameter_Plot1.csv")
    g = read(p / "data/5GBeamforming_Gain_Plot1.csv")
    dr = read(p / "data/5GBeamforming_Directivity_Plot1.csv")
    g.columns = ["theta", "phi", "gain"]
    dr.columns = ["theta", "phi", "dir"]

    fig, ax = plt.subplots(figsize=(7.5, 3.8))
    ax.plot(s.iloc[:, 0], s.iloc[:, 1], color=S1, label="|S11| (passive, element 1)")
    ax.plot(act.iloc[:, 0], act.iloc[:, 1], color=S2, ls=(0, (5, 2)), label="active |S1| (all ports driven)")
    ax.axvline(3.75, color=THEORY, ls=":", lw=1)
    ax.text(3.78, -0.5, "3.75 GHz design", color=INK2, fontsize=8)
    ax.set(xlabel="Frequency (GHz)", ylabel="Magnitude (dB)", title="BONUS · Array element match")
    ax.legend(loc="lower left")
    save(fig, p, "5G_S11_active")

    piv = g.pivot_table(index="theta", columns="phi", values="gain")
    gdb = 10 * np.log10(np.clip(piv.to_numpy(), 1e-4, None))
    cmap = LinearSegmentedColormap.from_list("blue_seq", BLUE_RAMP)
    fig, ax = plt.subplots(figsize=(9, 4.2))
    im = ax.pcolormesh(piv.columns, piv.index, gdb, cmap=cmap, vmin=-20, vmax=np.ceil(gdb.max()), shading="auto")
    pk = g.loc[g.gain.idxmax()]
    ax.plot(pk.phi, pk.theta, "o", ms=8, mfc="none", mec=S2, mew=2)
    ax.annotate(f"main beam θ = {pk.theta:.0f}°, φ = {pk.phi:.0f}°\n{10 * np.log10(pk.gain):.2f} dBi",
                (pk.phi, pk.theta), xytext=(300, 140), textcoords="data", ha="center", fontsize=9, color=INK,
                bbox=dict(boxstyle="round,pad=0.3", fc=SURFACE, ec=GRID),
                arrowprops=dict(arrowstyle="-", color=INK2, lw=0.8))
    ax.set(xlabel="φ (deg)", ylabel="θ (deg)", title="BONUS · Gain over the sphere at 3.75 GHz (dBi)")
    ax.invert_yaxis()
    ax.grid(False)
    fig.colorbar(im, ax=ax, label="Gain (dBi)", pad=0.01)
    save(fig, p, "5G_gain_map")

    # elevation cut through the beam peak (phi_peak and phi_peak-180 as negative theta)
    phis = np.array(sorted(g.phi.unique()))
    ph1 = phis[np.argmin(abs(phis - pk.phi))]
    ph2 = phis[np.argmin(abs(phis - (pk.phi - 180) % 360))]
    c1 = g[g.phi == ph1].sort_values("theta")
    c2 = g[g.phi == ph2].sort_values("theta")
    d1 = dr[dr.phi == ph1].sort_values("theta")
    d2 = dr[dr.phi == ph2].sort_values("theta")
    t = np.concatenate([-c2.theta[::-1], c1.theta])
    gc = 10 * np.log10(np.clip(np.concatenate([c2.gain[::-1], c1.gain]), 1e-4, None))
    dc = 10 * np.log10(np.clip(np.concatenate([d2.dir[::-1], d1.dir]), 1e-4, None))
    fig, ax = plt.subplots(figsize=(7.5, 3.8))
    ax.plot(t, dc, color=S5, ls=(0, (5, 2)), label="directivity (dBi)")
    ax.plot(t, gc, color=S1, label="gain (dBi)")
    ax.axvline(0, color=THEORY, ls=":", lw=1)
    ax.text(1, -17, "broadside", color=INK2, fontsize=8)
    ax.set(xlabel=f"θ (deg)  ·  negative side is φ = {ph2:.0f}°", ylabel="dBi", ylim=(-20, 15),
           title=f"BONUS · Elevation cut through the steered beam (φ = {ph1:.0f}°)")
    ax.legend(loc="upper left")
    save(fig, p, "5G_beam_cut")

    i = int(np.argmin(abs(s.iloc[:, 0] - 3.75)))
    SUMMARY["BONUS"] = {"S11_dB_3p75": round(float(s.iloc[i, 1]), 2), "ActiveS_dB_3p75": round(float(act.iloc[i, 1]), 2),
                        "peak_gain_dBi": round(float(10 * np.log10(pk.gain)), 2),
                        "peak_dir_dBi": round(float(10 * np.log10(dr.dir.max())), 2),
                        "beam_theta_deg": float(pk.theta), "beam_phi_deg": float(pk.phi),
                        "broadside_gain_dBi": round(float(10 * np.log10(g[(g.theta == 0)].gain.iloc[0])), 2)}


# ========================================= BONUS electrolytic capacitor ======
def ecap() -> None:
    """Impedance Bode plot of the rolled electrolytic capacitor.

    Z(f) = ESR(f) + j*w*ESL + 1/(j*w*C), with C from Maxwell (data/Ecap_capacitance.csv),
    ESL and conductor R from Q3D (data/Ecap_Q3D_RL.csv) and an electrolyte + oxide loss model.
    """
    p = EXP / "BONUS-Electrolytic-Capacitor"
    print("BONUS-ECAP")
    cap = read(p / "data/Ecap_capacitance.csv").set_index("quantity")["value"].astype(float)
    rl = read(p / "data/Ecap_Q3D_RL.csv").set_index("quantity")["value"].astype(float)
    C, ESL, R_DC, R_AC_1M = cap["C_plus_minus"], rl["ACL"], rl["DCR"], rl["ACR"]

    # loss model (assumed, typical values)
    SIGMA_EFF = 0.10   # S/m, electrolyte in separator paper
    T_SEP = 50e-6      # m, separator thickness
    TAN_D_OX = 0.015   # anodic Al2O3 loss tangent
    H, R0, PITCH, TURNS = cap["foil_height"] * 1e-3, cap["R0"] * 1e-3, cap["pitch"] * 1e-3, cap["turns"]
    th = np.linspace(0, 2 * np.pi * TURNS, 4000)
    a_facing = 2 * np.trapezoid(R0 + PITCH * th / (2 * np.pi), th) * H   # both faces of the anode foil
    r_el = T_SEP / (SIGMA_EFF * a_facing)

    f = np.logspace(1, 9, 1601)
    w = 2 * np.pi * f
    r_metal = np.sqrt(R_DC**2 + (R_AC_1M * np.sqrt(f / 1e6))**2)      # skin effect ~ sqrt(f)
    esr = r_metal + r_el + TAN_D_OX / (w * C)
    z = esr + 1j * w * ESL + 1 / (1j * w * C)
    z_ideal = 1 / (1j * w * C)
    f_srf = 1 / (2 * np.pi * np.sqrt(ESL * C))
    i_srf = int(np.argmin(abs(f - f_srf)))
    i120 = int(np.argmin(abs(f - 120)))

    pd.DataFrame({"freq_Hz": f, "absZ_ohm": abs(z), "phase_deg": np.degrees(np.angle(z)),
                  "ESR_ohm": esr, "absZ_ideal_ohm": abs(z_ideal)}).iloc[::10].to_csv(
        p / "data/Ecap_impedance.csv", index=False, float_format="%.6g")

    fig, (a1, a2) = plt.subplots(2, 1, figsize=(8.5, 6.4), sharex=True,
                                 gridspec_kw={"height_ratios": [3, 2]})
    for a in (a1, a2):
        a.set_xscale("log")
    a1.set_yscale("log")
    a1.plot(f, abs(z_ideal), color=THEORY, ls=(0, (5, 2)), label="ideal 1 µF")
    a1.plot(f, esr, color=S3, label="ESR(f)")
    a1.plot(f, abs(z), color=S1, label="|Z|  (C + ESR + ESL)")
    a1.plot(f[i_srf], abs(z[i_srf]), "o", ms=8, color=S1, mec=SURFACE, mew=2, zorder=5)
    a1.annotate(f"self-resonance {f_srf / 1e6:.2f} MHz\n|Z|min ≈ ESR = {abs(z[i_srf]):.2f} Ω",
                (f[i_srf], abs(z[i_srf])), xytext=(f[i_srf] * 2.5, abs(z[i_srf]) * 0.12),
                fontsize=8.5, color=INK, arrowprops=dict(arrowstyle="-", color=INK2, lw=0.8))
    a1.set(ylim=(1e-1, 3e4), ylabel="|Z| (Ω)",
           title=f"BONUS · Electrolytic capacitor impedance  (C = {C * 1e6:.3f} µF, ESL = {ESL * 1e9:.2f} nH)")
    a1.legend(loc="upper right")
    a2.plot(f, np.degrees(np.angle(z_ideal)), color=THEORY, ls=(0, (5, 2)), label="ideal 1 µF")
    a2.plot(f, np.degrees(np.angle(z)), color=S1, label="full model")
    a2.axhline(0, color=INK2, lw=0.8)
    a2.set(ylim=(-100, 100), yticks=[-90, -45, 0, 45, 90], ylabel="Phase of Z (°)", xlabel="Frequency (Hz)")
    a2.text(20, -80, "capacitive", color=INK2, fontsize=8)
    a2.text(2e8, 70, "inductive", color=INK2, fontsize=8)
    a2.legend(loc="center left")
    save(fig, p, "Ecap_impedance_bode")

    def z_at(fx):
        return round(float(abs(z[int(np.argmin(abs(f - fx)))])), 3)

    SUMMARY["BONUS_ECAP"] = {
        "C_uF": round(float(C * 1e6), 4), "eps_eff": round(float(cap["eps_eff"])),
        "etch_gain": round(float(cap["etch_gain"]), 3),
        "ESL_nH": round(float(ESL * 1e9), 3), "DCL_nH": round(float(rl["DCL"] * 1e9), 3),
        "R_DC_mohm": round(float(R_DC * 1e3), 3), "R_AC_1MHz_mohm": round(float(R_AC_1M * 1e3), 3),
        "R_electrolyte_ohm": round(float(r_el), 3), "facing_area_mm2": round(float(a_facing * 1e6), 1),
        "SRF_MHz": round(float(f_srf / 1e6), 3), "Zmin_ohm": round(float(abs(z[i_srf])), 3),
        "tan_delta_120Hz": round(float(esr[i120] * w[i120] * C), 4),
        "absZ_ohm_120Hz": z_at(120), "absZ_ohm_10kHz": z_at(1e4), "absZ_ohm_100kHz": z_at(1e5),
    }


# ============================================================ overview ======
def overview() -> None:
    """One collage of six headline plots for the root README."""
    picks = [("EXP2-Microstrip-Line", "EXP2_S_magnitude"), ("EXP3-Rectangular-Waveguide", "EXP3_dispersion_air_vs_teflon"),
             ("EXP5-Waveguide-Tees", "EXP5_E_vs_H_plane_tee"), ("EXP6-Magic-Tee", "EXP6_magic_tee"),
             ("EXP8-Patch-Antenna", "EXP8_radiation_pattern_polar"), ("BONUS-5G-Beamforming-Array", "5G_gain_map")]
    fig, axes = plt.subplots(2, 3, figsize=(18, 9))
    for ax, (d, n) in zip(axes.flat, picks):
        ax.imshow(Image.open(EXP / d / "figures" / f"{n}.png"))
        ax.axis("off")
    fig.tight_layout(pad=0.4)
    (ROOT / "docs").mkdir(exist_ok=True)
    fig.savefig(ROOT / "docs" / "overview.png", dpi=110)
    plt.close(fig)
    print("  fig -> docs/overview.png")


if __name__ == "__main__":
    trim_model_pictures()
    for fn in (exp2, exp3, exp5, exp6, exp8, bonus, ecap, overview):
        fn()
    out = ROOT / "docs" / "results_summary.json"
    out.write_text(json.dumps(SUMMARY, indent=2, default=float), encoding="utf-8")
    print(json.dumps(SUMMARY, indent=1, default=float))
