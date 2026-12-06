"""
ESL / metal-resistance extraction for the rolled electrolytic capacitor (Q3D).

Standard trick: above its self-resonance a capacitor behaves like a short, so
the parasitic loop is extracted with the roll *shorted* (dielectric -> aluminium).
Current enters the + pin end face and leaves the - pin end face; Q3D ACRL gives
the series inductance (ESL) and the conductor resistance (DC and AC).

Run after build_model.py (copies the geometry from that Maxwell design):
    python build_model.py
    python extract_esl_q3d.py      -> data/Ecap_Q3D_RL.csv
"""
import csv
import os

from ansys.aedt.core import Maxwell3d, Q3d

HERE = os.path.dirname(os.path.abspath(__file__))
PROJECT = os.path.join(HERE, "RolledElectrolyticCap.aedt")
OUT = os.path.join(HERE, "data", "Ecap_Q3D_RL.csv")
PIN_BOT = -5.0

m3d = Maxwell3d(project=PROJECT, design="Rolled_Ecap_1uF", version="2025.2",
                new_desktop=True, student_version=True)
if "ESL_Q3D" in m3d.design_list:
    m3d.delete_design("ESL_Q3D")
q3d = Q3d(project=m3d.project_name, design="ESL_Q3D", version="2025.2", student_version=True)
if "Shorted_Cap" not in q3d.modeler.object_names:
    q3d.copy_solid_bodies_from(m3d, assignment=["Anode_Plus", "Cathode_Minus", "Dielectric_Roll",
                                                "RubberBung"])
    q3d.modeler["Dielectric_Roll"].material_name = "aluminum"
    q3d.modeler.unite(["Anode_Plus", "Dielectric_Roll", "Cathode_Minus"])
    q3d.modeler["Anode_Plus"].name = "Shorted_Cap"
    q3d.auto_identify_nets()
    net = [b.name for b in q3d.boundaries if b.type == "SignalNet"][0]

    body = q3d.modeler["Shorted_Cap"]
    ends = [f for f in body.faces if abs(f.center[2] - PIN_BOT) < 1e-3]
    f_plus = max(ends, key=lambda f: f.center[0])
    f_minus = min(ends, key=lambda f: f.center[0])
    q3d.source(f_plus.id, name="Pin_plus", net_name=net)
    q3d.sink(f_minus.id, name="Pin_minus", net_name=net)

    setup = q3d.create_setup("ESL")
    setup.props["AdaptiveFreq"] = "1MHz"
    setup.props["AC"]["MaxPass"] = 10
    setup.props["AC"]["PerError"] = 1
    setup.props["DC"]["MaxPass"] = 10
    setup.props["DC"]["PerError"] = 1
    setup.update()
    q3d.save_project()

q3d.analyze_setup("ESL", cores=4)

quants = {}
for cat in ("ACL Matrix", "ACR Matrix", "DCR Matrix", "DCL Matrix"):
    try:
        q = q3d.post.available_report_quantities(quantities_category=cat, context="Original")
        quants[cat] = q
    except Exception as e:
        print("[warn]", cat, e)
print("[quantities]", quants)

res = {}
for cat, qs in quants.items():
    for expr in qs or []:
        data = q3d.post.get_solution_data(expressions=[expr], setup_sweep_name="ESL : LastAdaptive",
                                          context="Original")
        if data:
            _, v = data.get_expression_data(expr, formula="real", convert_to_si=True)
            res[expr.split("(")[0]] = float(list(v)[0])   # ACL / ACR / DCL / DCR
print("[result]", res)
units = {"ACL": "H", "DCL": "H", "ACR": "ohm", "DCR": "ohm"}
with open(OUT, "w", newline="") as f:
    w = csv.writer(f)
    w.writerow(["quantity", "value", "unit", "note"])
    for k in ("ACL", "ACR", "DCL", "DCR"):
        if k in res:
            w.writerow([k, f"{res[k]:.6e}", units[k], "AC values at 1 MHz; +pin -> -pin, roll shorted"])
q3d.save_project()
q3d.release_desktop(close_projects=True, close_desktop=True)


