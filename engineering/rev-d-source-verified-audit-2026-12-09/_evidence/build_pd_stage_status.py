import pcbnew,xml.etree.ElementTree as ET,json,csv
np=r"E:\PCB_DESIGN\FlexPassport_RK3588_Master_RevD_8L_SYNC_TRIAL\_evidence\NETLIST_RESOLVE_RECHECK_20261209.xml"
bp=r"E:\PCB_DESIGN\FlexPassport_RK3588_Master_RevD_8L_SYNC_TRIAL\FlexPassport_RK3588_Master_RevD_8L_SYNC_TRIAL.kicad_pcb"
x=ET.parse(np).getroot()
sc={}
for c in x.find("components").findall("comp"):
 r=c.get("ref")
 if r in ("U51","U52","U53","U54","U55","R5415") or r.startswith(("Q54","R54","C54")):
  sc[r]={"value":c.findtext("value",""),"footprint":c.findtext("footprint","")}
b=pcbnew.LoadBoard(bp)
board={f.GetReference():f for f in b.GetFootprints()}
rows=[]
for r,v in sorted(sc.items()):
 f=board.get(r)
 rows.append({"schematic_ref":r,"schematic_value":v["value"],"schematic_footprint":v["footprint"],"pcb_ref_present":bool(f),"pcb_value":f.GetValue() if f else "","pcb_pad_count":len(list(f.Pads())) if f else 0,"status":"PRESENT_REF_ONLY_REVIEW" if f else "MISSING_FROM_PCB"})
out=r"E:\PCB_DESIGN\FlexPassport_RK3588_Master_RevD_8L_SYNC_TRIAL\_evidence\REV_D_PD_STAGE_PLACEMENT_STATUS.csv"
with open(out,"w",newline="",encoding="utf-8-sig") as f:
 w=csv.DictWriter(f,fieldnames=list(rows[0].keys()));w.writeheader();w.writerows(rows)
data={"schematic_components_checked":len(rows),"missing_from_pcb":[r for r in rows if not r["pcb_ref_present"]],"present_by_same_ref":[r for r in rows if r["pcb_ref_present"]],"rows":rows}
open(r"E:\PCB_DESIGN\FlexPassport_RK3588_Master_RevD_8L_SYNC_TRIAL\_evidence\REV_D_PD_STAGE_PLACEMENT_STATUS.json","w",encoding="utf-8").write(json.dumps(data,indent=2))
print(json.dumps(data,indent=2))
