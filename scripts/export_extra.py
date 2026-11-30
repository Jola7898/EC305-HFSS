"""
Extract quantities that the saved HFSS reports don't contain but that the
write-ups need, straight from the solved results (nothing is re-solved):

  * EXP3x  - complex propagation constant (alpha and beta) of the first 5 modes
  * EXP5x, EXP6 - full terminal S-matrix, magnitude (dB) and phase (deg)
  * EXP8   - E-plane / H-plane gain cuts at 2.4 GHz for polar plots

Usage (with AEDT closed):  python scripts/export_extra.py [EXP3A EXP8 ...]
"""
import csv
import sys
from pathlib import Path

from ansys.aedt.core import Desktop, Hfss

ROOT = Path(__file__).resolve().parents[1]
EXPERIMENTS = ROOT / "experiments"
CATEGORIES = ("Terminal Solution Data", "Modal Solution Data")


def write_csv(path: Path, header, columns) -> None:
    with open(path, "w", newline="", encoding="utf-8") as fh:
        w = csv.writer(fh)
        w.writerow(header)
        w.writerows(zip(*columns))
    print(f"  extra   -> {path.relative_to(ROOT)}")


def sweep_data(hfss: Hfss, exprs, sweep="Setup1 : Sweep"):
    for cat in CATEGORIES:
        try:
            sd = hfss.post.get_solution_data(expressions=exprs, setup_sweep_name=sweep,
                                             report_category=cat)
            if sd:
                return sd
        except Exception:
            continue
    raise RuntimeError(f"no solution data for {exprs[:2]}...")


def propagation_constant(hfss: Hfss, out: Path) -> None:
    port = hfss.ports[0]
    exprs = [f"{part}(Gamma({port}:{m}))" for m in range(1, 6) for part in ("re", "im")]
    sd = sweep_data(hfss, exprs)
    header = ["Freq_GHz"] + [f"{'alpha' if e.startswith('re') else 'beta'}_mode{e.split(':')[1][0]}"
                             for e in exprs]
    write_csv(out, header, [sd.get_expression_data(exprs[0])[0]] + [sd.get_expression_data(e)[1] for e in exprs])


def s_matrix(hfss: Hfss, out: Path) -> None:
    n = len(hfss.ports)
    pairs = [(i, j) for i in range(1, n + 1) for j in range(1, n + 1)]
    exprs = [f"{fn}(St({i},{j}))" for i, j in pairs for fn in ("dB", "ang_deg")]
    sd = sweep_data(hfss, exprs)
    header = ["Freq_GHz"] + [f"{'dB' if fn == 'dB' else 'deg'}_S{i}{j}"
                             for i, j in pairs for fn in ("dB", "ang_deg")]
    write_csv(out, header, [sd.get_expression_data(exprs[0])[0]] + [sd.get_expression_data(e)[1] for e in exprs])


def gain_cuts(hfss: Hfss, out: Path, freq="2.4GHz", setup="Setup1 : LastAdaptive") -> None:
    # The project's own sphere only samples theta = 0, so add a full-pattern
    # sphere to this (unsaved) session. Far fields are post-processed from the
    # stored solution, so no re-solve is needed.
    sphere = "PatternCuts"
    if sphere not in hfss.field_setup_names:
        hfss.insert_infinite_sphere(theta_start=-180, theta_stop=180, theta_step=1,
                                    phi_start=0, phi_stop=90, phi_step=90, name=sphere)
    cols, header = [], ["Theta_deg"]
    for phi in ("0deg", "90deg"):
        sd = hfss.post.get_solution_data(
            expressions=["dB(GainTotal)"], setup_sweep_name=setup,
            report_category="Far Fields", context=sphere,
            primary_sweep_variable="Theta",
            variations={"Freq": [freq], "Phi": [phi], "Theta": ["All"]})
        if not cols:
            cols.append(sd.get_expression_data("dB(GainTotal)")[0])
        cols.append(sd.get_expression_data("dB(GainTotal)")[1])
        header.append(f"GaindB_phi{phi[:-3]}")
    write_csv(out, header, cols)


JOBS = {
    "EXP3A": [(propagation_constant, "EXP3A_gamma_modes.csv")],
    "EXP3B": [(propagation_constant, "EXP3B_gamma_modes.csv")],
    "EXP3C": [(propagation_constant, "EXP3C_gamma_modes.csv")],
    "EXP5A": [(s_matrix, "EXP5A_S_matrix.csv")],
    "EXP5B": [(s_matrix, "EXP5B_S_matrix.csv")],
    "EXP6": [(s_matrix, "EXP6_S_matrix.csv")],
    "EXP8": [(gain_cuts, "EXP8_gain_cuts_2p4GHz.csv")],
}


def main() -> None:
    only = set(sys.argv[1:]) or set(JOBS)
    files = [f for f in sorted(EXPERIMENTS.glob("*/*.aedt")) if f.stem in only and f.stem in JOBS]
    with Desktop(version="2025.2", non_graphical=True, new_desktop=True,
                 student_version=True, close_on_exit=True):
        for f in files:
            print(f"\n=== {f.name}")
            hfss = Hfss(project=str(f), remove_lock=True)
            try:
                for fn, name in JOBS[f.stem]:
                    try:
                        fn(hfss, f.parent / "data" / name)
                    except Exception as exc:
                        print(f"  extra   !! {name}: {exc}")
            finally:
                hfss.close_project(save=False)


if __name__ == "__main__":
    main()
