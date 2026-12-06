"""
Rolled (wound) aluminium electrolytic capacitor -- Maxwell 3D Electrostatic
==========================================================================
Builds a radial-lead, ~1 uF electrolytic capacitor from simple shapes in
Ansys Electronics Desktop (Student 2025.2) through PyAEDT, excites the + and -
pins, solves, and exports E-field plots and the capacitance.

Structure (all dims in mm)
  * Anode foil  : Archimedean spiral of Al foil (swept + thickened sheet)
  * Cathode foil: second spiral, interleaved half a pitch outward  -> "jelly roll"
  * Dielectric  : homogenised etched-Al2O3 / electrolyte-paper layer filling the roll
  * Anode foil extends DOWN onto an anode collector disc  -> + pin
  * Cathode foil extends UP onto a cathode collector disc -> Al can + centre rod -> - pin
  * Rubber bung seals the bottom, both pins exit through it

Why an "equivalent" permittivity?
  A real e-cap's dielectric is ~70 nm of anodic Al2O3 (eps_r ~ 9.8) on a foil
  whose etched surface has 30-100x the flat area. Neither the nm film nor the
  etch tunnels can be meshed in a mm-scale model, so the roll uses a 0.1 mm
  meshable gap and a homogenised permittivity that stores the same energy:
        eps_eff = eps_Al2O3 * (gap_model / t_oxide) * etch_gain
  The script solves once, then fine-tunes etch_gain so C lands on 1 uF.
"""

import csv
import math
import os

from ansys.aedt.core import Maxwell3d
from ansys.aedt.core.modules.boundary.maxwell_boundary import MatrixElectric

HERE = os.path.dirname(os.path.abspath(__file__))
PROJECT = os.path.join(HERE, "RolledElectrolyticCap.aedt")
DATA_DIR = os.path.join(HERE, "data")
FIG_DIR = os.path.join(HERE, "figures")
os.makedirs(DATA_DIR, exist_ok=True)
os.makedirs(FIG_DIR, exist_ok=True)

# ----------------------------------------------------------------- parameters
H = 4.0            # active foil height (mm)  (kept short: Student mesh limit)
T_FOIL = 0.10      # Al foil thickness
GAP = 0.15         # dielectric gap between foils (model)
PITCH = 2 * (T_FOIL + GAP)   # radial advance per turn of each spiral = 0.50
R0 = 0.70          # inner radius of anode spiral (mandrel hole inside)
TURNS = 2.5        # turns per foil
PTS_PER_TURN = 16
EXT = 0.30         # foil overhang onto its collector disc
T_DISC = 0.20      # collector disc thickness
R_CAN_IN, R_CAN_OUT = 2.40, 2.50      # 5 mm diameter can
Z_BOT = -1.60      # bottom of can / bung
PIN_R, PIN_X, PIN_BOT = 0.25, 1.00, -5.0
ROD_R = 0.30
V_PLUS = 10.0      # volts on + pin, - pin at 0 V

# dielectric physics
EPS_AL2O3 = 9.8
T_OXIDE_NM = 70.0          # ~1.4 nm/V forming -> ~50 V part
TARGET_C = 1.0e-6
etch_gain = 5.046          # tuned value (re-tuned automatically if C misses 1 uF by >2%)


def eps_eff(gain):
    return EPS_AL2O3 * (GAP * 1e-3) / (T_OXIDE_NM * 1e-9) * gain


R_ROLL = R0 + PITCH / 2 + PITCH * TURNS + 0.10   # outer radius of dielectric roll

# ----------------------------------------------------------------- launch AEDT
m3d = Maxwell3d(
    project=PROJECT,
    design="Rolled_Ecap_1uF",
    solution_type="Electrostatic",
    version="2025.2",
    non_graphical=False,
    new_desktop=True,
    student_version=True,
)
m3d.modeler.model_units = "mm"
mdl = m3d.modeler

# ----------------------------------------------------------------- materials
diel = m3d.materials.add_material("Al2O3_etched_equiv")
diel.permittivity = eps_eff(etch_gain)
rubber = m3d.materials.add_material("EPDM_rubber")
rubber.permittivity = 3.0


# ----------------------------------------------------------------- foils
def spiral_foil(name, r_start, z0, height):
    n = int(TURNS * PTS_PER_TURN) + 1
    pts = []
    for i in range(n):
        th = 2 * math.pi * TURNS * i / (n - 1)
        r = r_start + PITCH * th / (2 * math.pi)
        pts.append([r * math.cos(th), r * math.sin(th), z0])
    line = mdl.create_polyline(pts, segment_type="Spline", name=name)
    mdl.sweep_along_vector(line, [0, 0, height])
    mdl.thicken_sheet(line, T_FOIL, both_sides=True)
    obj = mdl[name]
    obj.material_name = "aluminum"
    return obj


anode_foil = spiral_foil("AnodeFoil", R0, -EXT, H + EXT)                 # z: -0.3 .. 8.0
cathode_foil = spiral_foil("CathodeFoil", R0 + PITCH / 2, 0.0, H + EXT)  # z:  0.0 .. 8.3

# ----------------------------------------------------------------- dielectric roll
roll = mdl.create_cylinder("Z", [0, 0, -EXT], R_ROLL, H + 2 * EXT, name="Dielectric_Roll",
                           material="Al2O3_etched_equiv")
core = mdl.create_cylinder("Z", [0, 0, -EXT], R0 - 0.1, H + 2 * EXT, name="core_cut")
mdl.subtract(roll, [core], keep_originals=False)
mdl.subtract(roll, [anode_foil, cathode_foil], keep_originals=True)

# ----------------------------------------------------------------- anode side (+)
an_disc = mdl.create_cylinder("Z", [0, 0, -EXT - T_DISC], R_ROLL, T_DISC, name="AnodeDisc",
                              material="aluminum")
hole = mdl.create_cylinder("Z", [0, 0, -EXT - T_DISC], 0.5, T_DISC, name="hole")
mdl.subtract(an_disc, [hole], keep_originals=False)
plus_pin = mdl.create_cylinder("Z", [PIN_X, 0, PIN_BOT], PIN_R, (-EXT - T_DISC) - PIN_BOT,
                               name="PlusPin", material="aluminum")
mdl.unite([anode_foil, an_disc, plus_pin])
anode = mdl["AnodeFoil"]
anode.name = "Anode_Plus"

# ----------------------------------------------------------------- cathode side (-)
z_cd = H + EXT
ca_disc = mdl.create_cylinder("Z", [0, 0, z_cd], R_CAN_IN, T_DISC, name="CathodeDisc",
                              material="aluminum")
can = mdl.create_cylinder("Z", [0, 0, Z_BOT], R_CAN_OUT, z_cd + T_DISC + 0.1 - Z_BOT,
                          name="Can", material="aluminum")
can_in = mdl.create_cylinder("Z", [0, 0, Z_BOT], R_CAN_IN, z_cd + T_DISC - Z_BOT, name="can_in")
mdl.subtract(can, [can_in], keep_originals=False)
rod = mdl.create_cylinder("Z", [0, 0, -1.2], ROD_R, z_cd + 1.2, name="CentreRod", material="aluminum")
bar = mdl.create_box([-PIN_X - PIN_R, -PIN_R, -1.2], [PIN_X + PIN_R + ROD_R, 2 * PIN_R, 0.2],
                     name="Strap", material="aluminum")
minus_pin = mdl.create_cylinder("Z", [-PIN_X, 0, PIN_BOT], PIN_R, -1.0 - PIN_BOT,
                                name="MinusPin", material="aluminum")
mdl.unite([cathode_foil, ca_disc, can, rod, bar, minus_pin])
cathode = mdl["CathodeFoil"]
cathode.name = "Cathode_Minus"

# ----------------------------------------------------------------- rubber bung
bung = mdl.create_cylinder("Z", [0, 0, Z_BOT], R_CAN_IN, (-EXT - T_DISC) - Z_BOT,
                           name="RubberBung", material="EPDM_rubber")
mdl.subtract(bung, [anode, cathode], keep_originals=True)

# colours / transparency for a nicer view
anode.color = (200, 60, 60)
cathode.color = (60, 90, 200)
roll.color = (240, 200, 80)
roll.transparency = 0.6
mdl["RubberBung"].color = (40, 40, 40)
mdl["RubberBung"].transparency = 0.5
cathode.transparency = 0.75   # see-through can so the roll is visible

try:  # model screenshot before the air region and cut planes exist
    m3d.post.export_model_picture(full_name=os.path.join(FIG_DIR, "Ecap_model.png"), show_axis=True,
                                  show_grid=False, show_ruler=True, orientation="isometric",
                                  width=1600, height=1200)
except Exception as e:
    print("[warn] model screenshot:", e)

region = mdl.create_region(pad_value=80)

# ----------------------------------------------------------------- excitations
m3d.assign_voltage([anode.name], amplitude=f"{V_PLUS}V", name="V_plus")
m3d.assign_voltage([cathode.name], amplitude="0V", name="V_minus")
m3d.assign_matrix(MatrixElectric(signal_sources=["V_plus"], ground_sources=["V_minus"],
                                 matrix_name="Cmatrix"))

# ----------------------------------------------------------------- cut planes (non-model)
mid = mdl.create_rectangle("XY", [-3, -3, H / 2], [6, 6], name="Cut_XY_mid", is_covered=True)
mid.model = False
side = mdl.create_rectangle("XZ", [-3, 0, -5.5], [11, 6], name="Cut_XZ", is_covered=True)
side.model = False

# ----------------------------------------------------------------- mesh control (Student limit)
try:
    m3d.mesh.assign_surface_mesh_manual([anode.name, cathode.name, roll.name], normal_dev=30,
                                        aspect_ratio=20, name="FoilSurfApprox")
except Exception as e:
    print("[warn] surface approx op:", e)

# ----------------------------------------------------------------- setup + solve
setup = m3d.create_setup("Setup1")
setup.props["MaximumPasses"] = 6
setup.props["PercentError"] = 1
setup.props["MinimumConvergedPasses"] = 2
setup.props["PercentRefinement"] = 15
setup.update()
m3d.save_project()


def solve_and_get_C():
    m3d.analyze_setup("Setup1", cores=4)
    expr = "Cmatrix.C(V_plus,V_plus)"
    data = None
    for cat in (None, "Matrix", "C"):
        try:
            data = m3d.post.get_solution_data(expressions=[expr], setup_sweep_name="Setup1 : LastAdaptive",
                                              report_category=cat)
            if data:
                break
        except Exception as e:
            print(f"[warn] category {cat}: {e}")
    # Ask for SI explicitly (units vary by version)
    _, vals = data.get_expression_data(expr, formula="real", convert_to_si=True)
    val = float(list(vals)[0])
    print(f"[result] {expr} = {val:.6e} F")
    return val


C1 = solve_and_get_C()
print(f"[pass 1] eps_eff = {eps_eff(etch_gain):.0f}, C = {C1 * 1e6:.4f} uF")

if abs(C1 - TARGET_C) / TARGET_C > 0.02:
    etch_gain *= TARGET_C / C1
    diel.permittivity = eps_eff(etch_gain)
    m3d.save_project()
    C2 = solve_and_get_C()
    print(f"[pass 2] eps_eff = {eps_eff(etch_gain):.0f}, etch_gain = {etch_gain:.3f}, C = {C2 * 1e6:.4f} uF")
    C_final = C2
else:
    C_final = C1

# ----------------------------------------------------------------- field plots
plots = []
for plane in ("Cut_XY_mid", "Cut_XZ"):
    for q in ("Mag_E", "Voltage"):
        p = m3d.post.create_fieldplot_surface([plane], q, plot_name=f"{q}_{plane}")
        plots.append((p, f"Ecap_{q}_{plane}"))

for p, name in plots:
    orient = "top" if "XY" in name else "front"
    try:
        p.export_image(os.path.join(FIG_DIR, name + ".png"), width=1600, height=1200,
                       orientation=orient)
    except Exception as e:  # image export is best-effort
        print(f"[warn] could not export {name}: {e}")

with open(os.path.join(DATA_DIR, "Ecap_capacitance.csv"), "w", newline="") as f:
    w = csv.writer(f)
    w.writerow(["quantity", "value", "unit"])
    for row in (["C_plus_minus", f"{C_final:.6e}", "F"], ["eps_eff", f"{eps_eff(etch_gain):.1f}", ""],
                ["eps_Al2O3", EPS_AL2O3, ""], ["t_oxide", T_OXIDE_NM, "nm"], ["etch_gain", f"{etch_gain:.4f}", ""],
                ["V_plus", V_PLUS, "V"], ["foil_height", H, "mm"], ["foil_thickness", T_FOIL, "mm"],
                ["gap", GAP, "mm"], ["turns", TURNS, ""], ["R0", R0, "mm"], ["pitch", PITCH, "mm"],
                ["roll_radius", f"{R_ROLL:.3f}", "mm"]):
        w.writerow(row)

m3d.save_project()
print("[done] project saved:", PROJECT)
m3d.release_desktop(close_projects=True, close_desktop=True)


