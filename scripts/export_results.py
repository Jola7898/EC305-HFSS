"""
Export every report in every experiment's HFSS project to CSV (and a model
screenshot) using PyAEDT. Nothing is re-solved: the script only reads the
solved results stored in each <project>.aedtresults folder.

Usage (with AEDT closed):
    python scripts/export_results.py            # all projects
    python scripts/export_results.py EXP8       # just one

Requires: pip install pyaedt   and   Ansys Electronics Desktop (Student) 2025 R2
"""
import sys
from pathlib import Path

from ansys.aedt.core import Desktop, Hfss

ROOT = Path(__file__).resolve().parents[1]
EXPERIMENTS = ROOT / "experiments"
AEDT_VERSION = "2025.2"
NON_HFSS = {"RolledElectrolyticCap"}   # BONUS-Electrolytic-Capacitor exports via its own scripts


def safe(name: str) -> str:
    return "".join(c if c.isalnum() or c in "-_" else "_" for c in name).strip("_")


def fallback_export(hfss, report: str, target: Path) -> bool:
    """Re-evaluate a report's traces from the stored solution and write a CSV."""
    plot = next((p for p in hfss.post.plots if p.plot_name == report), None)
    if plot is None:
        return False
    try:
        sd = hfss.post.get_solution_data(expressions=plot.expressions,
                                         setup_sweep_name=plot.setup,
                                         report_category=plot.report_category,
                                         context=plot.context)
        if not sd:
            return False
        freq = sd.primary_sweep_values
        cols = {e: sd.data_real(e) for e in plot.expressions}
        with open(target, "w", encoding="utf-8") as fh:
            fh.write(",".join([f'"{sd.primary_sweep} [{sd.units_sweeps.get(sd.primary_sweep, "")}]"']
                              + [f'"{e} []"' for e in cols]) + "\n")
            for i, f in enumerate(freq):
                fh.write(",".join([str(f)] + [str(cols[e][i]) for e in cols]) + "\n")
        return True
    except Exception as exc:
        print(f"  report  !! fallback failed for '{report}': {exc}")
        return False


def export_project(aedt_file: Path) -> None:
    exp_dir = aedt_file.parent
    data_dir = exp_dir / "data"
    fig_dir = exp_dir / "figures"
    data_dir.mkdir(exist_ok=True)
    fig_dir.mkdir(exist_ok=True)

    # stale .lock files from a crashed session would block opening
    lock = aedt_file.with_suffix(".aedt.lock")
    if lock.exists():
        lock.unlink()

    print(f"\n=== {aedt_file.name}")
    hfss = Hfss(project=str(aedt_file), remove_lock=True)
    try:
        for report in hfss.post.all_report_names:
            prefix = aedt_file.stem
            target = data_dir / f"{prefix}_{safe(report)}.csv"
            out = hfss.post.export_report_to_csv(str(data_dir), report)
            if out and Path(out).exists():
                Path(out).replace(target)
                print(f"  report  -> {target.relative_to(ROOT)}")
            elif fallback_export(hfss, report, target):
                print(f"  report  -> {target.relative_to(ROOT)} (via solution data)")
            else:
                print(f"  report  !! could not export '{report}'")
        try:
            pic = fig_dir / f"{aedt_file.stem}_model.png"
            hfss.post.export_model_picture(full_name=str(pic), show_axis=True,
                                           show_grid=False, show_ruler=True,
                                           orientation="isometric", width=1600, height=900)
            print(f"  model   -> {pic.relative_to(ROOT)}")
        except Exception as exc:  # screenshots need a graphical session
            print(f"  model   !! screenshot failed: {exc}")
    finally:
        hfss.close_project(save=False)


def main() -> None:
    only = set(sys.argv[1:])
    files = [f for f in sorted(EXPERIMENTS.glob("*/*.aedt")) if f.stem not in NON_HFSS]
    if only:
        files = [f for f in files if f.stem in only]
    with Desktop(version=AEDT_VERSION, non_graphical=False, new_desktop=True,
                 student_version=True, close_on_exit=True):
        for f in files:
            export_project(f)


if __name__ == "__main__":
    main()
