import csv, re
from pathlib import Path
from collections import defaultdict

D = Path(__file__).resolve().parent
reg = list(csv.DictReader((D / "CROSSREF_REMAINING_84_PRODUCT_EXTENSION_AUDIT_20261211.csv").open(encoding="utf-8-sig", newline="")))
pads = list(csv.DictReader((D / "REVE_PCB_PAD_INVENTORY.csv").open(encoding="utf-8-sig", newline="")))
netlist = (D / "CROSSREF_POST_1V8_RAIL_SPLIT_RETRY_NETLIST_20261211.xml").read_text(encoding="utf-8")
byref = defaultdict(list)
for p in pads: byref[p["reference"]].append(p)
refs = [r["pcb_reference"] for r in reg]
assert len(refs) == 84 and len(set(refs)) == 84
assert all(r in byref for r in refs)
assert all(int(x["pad_count"]) == len(byref[x["pcb_reference"]]) for x in reg)
assert sum(len(byref[r]) for r in refs) == 743
summary, detail = [], []
for r in reg:
    ref = r["pcb_reference"]; ps = byref[ref]
    nets = sorted({p["net"] for p in ps if p["net"]})
    blank = sum(not p["net"] for p in ps)
    mech = ref in {"H1", "H2", "H3", "H4"}
    exact = bool(re.search(r'<comp\s+ref="' + re.escape(ref) + r'"', netlist))
    summary.append({
        "pcb_reference": ref, "pcb_value": r["pcb_value"],
        "footprint_id": ps[0]["footprint_id"], "expected_pad_count": r["pad_count"],
        "inventory_pad_rows": len(ps), "assigned_net_pads": len(ps)-blank,
        "unassigned_net_pads": blank, "assigned_nets": ";".join(nets),
        "pad_net_evidence_status": "MECHANICAL_NO_NET_EXPECTED_SOURCE_UNVERIFIED" if mech else ("ALL_PADS_HAVE_BOARD_NET_SOURCE_UNVERIFIED" if not blank else "UNASSIGNED_PADS_REQUIRE_PIN_FUNCTION_REVIEW"),
        "rockchip_reference_present": "NO", "latest_schematic_exact_reference_match": "YES" if exact else "NO",
        "authoritative_extension_source_match": "NOT_AVAILABLE"
    })
    for p in ps:
        detail.append({
            "reference":ref, "value":r["pcb_value"], "footprint_id":p["footprint_id"],
            **{k:p[k] for k in ["pad","net_code","net","pad_x_mm","pad_y_mm","pad_size_x_mm","pad_size_y_mm","drill_x_mm","drill_y_mm","shape","attribute","connected_pad_count","connected_track_count","connected_zone_count"]},
            "source":"PCB-derived inventory only; not authoritative product-extension design evidence"
        })
def write_csv(name, rows):
    with (D/name).open("w",encoding="utf-8-sig",newline="") as f:
        w=csv.DictWriter(f,fieldnames=list(rows[0])); w.writeheader(); w.writerows(rows)
write_csv("PRODUCT_EXTENSION_84_COMPONENT_SUMMARY_20261211.csv",summary)
write_csv("PRODUCT_EXTENSION_84_PAD_NET_DETAIL_20261211.csv",detail)
electronic=[x for x in summary if x["pcb_reference"] not in {"H1","H2","H3","H4"}]
incomplete=[x for x in electronic if int(x["unassigned_net_pads"])>0]
all_assigned=[x for x in electronic if int(x["unassigned_net_pads"])==0]
unassigned=sum(int(x["unassigned_net_pads"]) for x in incomplete)
lines=[
"# Product-extension 84-component audit — 2026-12-11","",
"## Scope and preservation",
"Read-only audit of the published PCB pad inventory and latest published schematic netlist.",
"- Preserve all 84 product-extension references; do not map them to Rockchip references.",
"- No renumbering, duplication, deletion, movement, footprint replacement, pad-net edits, or copper edits.",
"- This audit adds evidence only; no PCB or schematic source was modified.","",
"## Inventory results",
"- 84/84 registered product-extension references found in the PCB pad inventory.",
"- 743/743 expected pad rows match the register's per-component pad counts.",
"- Actual footprint IDs, pad numbers, geometry, net codes, net names and connectivity counts are captured in companion CSVs.",
"- Exact-reference overlap between the 84 references and the latest published schematic netlist: 0.",
"- No authoritative product-extension schematic/BOM source establishing intended pin functions is available in this project snapshot.","",
"## Electrical evidence boundary",
"Pad-net data is PCB-derived evidence, not independent proof of electrical correctness. A blank net may be intentional NC, mechanical, DNP, or a missing connection; classify only against manufacturer pin functions and the authoritative product source.","",
f"Of the 80 non-mounting-hole components, {len(all_assigned)} have a net on every inventoried pad; {len(incomplete)} have unassigned pad rows ({unassigned} pad rows total).",
"","Components with unassigned pad rows:"
]
for x in sorted(incomplete,key=lambda x:int(x["unassigned_net_pads"]),reverse=True):
    lines.append(f'- `{x["pcb_reference"]}`: {x["unassigned_net_pads"]}/{x["inventory_pad_rows"]} pads unassigned; {x["pcb_value"]}')
lines += ["","H1–H4 are mechanical mounting holes and are reported separately.","",
"## What remains blocked",
"The full 84/84 electrical identity gate is not closed. Recover the authoritative product-extension schematic/BOM and required manufacturer pin maps to verify exact part variants, pin functions, intended NC/DNP states, pad-to-net design intent, and schematic/footprint/PCB parity.",
"Do not mark any component electrically verified from PCB-derived net names alone. The PCB remains unchanged and is not certified for fabrication by this audit."]
(D/"PRODUCT_EXTENSION_84_AUDIT_FINDINGS_20261211.md").write_text("\n".join(lines)+"\n",encoding="utf-8")
print({"components":len(summary),"pad_rows":len(detail),"all_pads_assigned":len(all_assigned),"components_with_unassigned_pads":len(incomplete),"unassigned_pad_rows":unassigned,"exact_schematic_refs":sum(x["latest_schematic_exact_reference_match"]=="YES" for x in summary)})
