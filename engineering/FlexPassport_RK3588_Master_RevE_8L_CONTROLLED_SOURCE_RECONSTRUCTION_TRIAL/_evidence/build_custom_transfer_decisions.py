import csv,json,pathlib
E=pathlib.Path(r"E:\PCB_DESIGN\FlexPassport_GitHub_RevD_PUBLISH\engineering\FlexPassport_RK3588_Master_RevE_8L_CONTROLLED_SOURCE_RECONSTRUCTION_TRIAL\_evidence")
def read(name):
 with (E/name).open(encoding="utf-8-sig",newline="") as f:return list(csv.DictReader(f))
ids=read("REVE_COMPONENT_IDENTITY_RESOLUTION.csv")
rec={x["reference"]:x for x in read("REVE_COMPONENT_RECONCILIATION.csv")}
coremap={"U1000":"U28","U2200":"U27","U3800":"U29","U3801":"U30"}
rows=[]
for x in ids:
 ref=x["reference"]
 if ref in coremap: continue
 if x["identity_status"]!="VERIFIED": continue
 r=rec.get(ref,{})
 present=r.get("schematic_reference_present","False").lower()=="true"
 value_match=r.get("value_match","False").lower()=="true"
 try: pad_compared=int(r.get("pad_pairs_compared","0") or "0")
 except Exception: pad_compared=0
 try: pad_matches=int(r.get("pad_net_matches","0") or "0")
 except Exception: pad_matches=0
 net_diffs=max(0,pad_compared-pad_matches)
 safe=present and value_match and net_diffs==0 and pad_compared>0 and pad_matches==pad_compared
 rows.append({"reference":ref,"h1r0_identity_verified":True,"custom_schematic_reference_present":present,"pcb_value":r.get("pcb_value"),"custom_schematic_value":r.get("schematic_value"),"custom_value_match":value_match,"pad_pairs_compared":pad_compared,"pad_net_matches":pad_matches,"pad_net_differences":net_diffs,"transfer_decision":"TRANSFER" if safe else "HOLD_NOT_VERIFIED_AGAINST_CUSTOM_SCHEMATIC","reason":"Exact custom ref/value/pad-net correspondence" if safe else "H1R0 identity alone is insufficient; custom schematic correspondence is not exact"})
out={"candidate_passive_mapping_count":len(rows),"transferable_count":sum(x["transfer_decision"]=="TRANSFER" for x in rows),"held_count":sum(x["transfer_decision"]!="TRANSFER" for x in rows),"rows":rows}
(E/"MASTER_PASSIVE_MAPPING_TRANSFER_DECISIONS.json").write_text(json.dumps(out,indent=2),encoding="utf-8")
print(json.dumps({k:v for k,v in out.items() if k!="rows"},indent=2))
for x in rows: print(x["reference"],"present",x["custom_schematic_reference_present"],"value",x["custom_value_match"],"nets",x["pad_net_matches"],"/",x["pad_pairs_compared"],"diffs",x["pad_net_differences"],x["transfer_decision"])
