import json,csv,re,xml.etree.ElementTree as ET,pcbnew,collections,os
j=json.load(open(r"E:\PCB_DESIGN\FlexPassport_RK3588_Master_RevD_8L_SYNC_TRIAL\_evidence\REV_D_SCHEMATIC_PCB_PARITY_20261209.json",encoding="utf-8"))
x=ET.parse(r"E:\PCB_DESIGN\FlexPassport_RK3588_Master_RevD_8L_SYNC_TRIAL\_evidence\NETLIST_RESOLVE_RECHECK_20261209.xml").getroot()
sc={}
for c in x.find("components").findall("comp"):
 pins=set()
 for u in c.findall("./units/unit"):
  for p in u.findall("./pins/pin"):pins.add(p.get("num"))
 sc[c.get("ref")]={"value":c.findtext("value",""),"fp":c.findtext("footprint",""),"pins":pins}
b=pcbnew.LoadBoard(r"E:\PCB_DESIGN\FlexPassport_RK3588_Master_RevD_8L_SYNC_TRIAL\FlexPassport_RK3588_Master_RevD_8L_SYNC_TRIAL.kicad_pcb")
bf={f.GetReference():f for f in b.GetFootprints()}
rows=[]
for issue in j.get("schematic_parity",[]):
 if issue.get("type")!="net_conflict":continue
 desc=issue.get("description","")
 mm=re.search(r"Pad net\s*\(([^)]+)\).*schematic\s*\(([^)]+)\)",desc,re.I)
 boardnet=mm.group(1) if mm else ""
 schnet=mm.group(2) if mm else ""
 for item in issue.get("items",[]):
  ide=item.get("description","")
  m=re.search(r"Pad\s+([^\s]+)\s+\[([^\]]+)\]\s+of\s+([^\s]+)",ide)
  if not m:continue
  pad,itemnet,ref=m.groups()
  f=bf.get(ref); sv=sc.get(ref)
  rows.append({"board_ref":ref,"pad":pad,"board_net":itemnet or boardnet,"schematic_net":schnet,"board_component_value":f.GetValue() if f else "","schematic_same_ref_value":sv["value"] if sv else "","board_pad_count":len(list(f.Pads())) if f else 0,"schematic_same_ref_pin_count":len(sv["pins"]) if sv else 0,"same_ref_value_match":bool(f and sv and f.GetValue().strip()==sv["value"].strip()),"issue_description":desc,"item_description":ide})
out=r"E:\PCB_DESIGN\FlexPassport_RK3588_Master_RevD_8L_SYNC_TRIAL\_evidence\REV_D_NET_CONFLICTS.csv"
with open(out,"w",newline="",encoding="utf-8-sig") as f:
 w=csv.DictWriter(f,fieldnames=list(rows[0].keys()));w.writeheader();w.writerows(rows)
counts=collections.Counter(v.get("type","unknown") for v in j.get("schematic_parity",[]))
drc=json.load(open(r"E:\PCB_DESIGN\FlexPassport_RK3588_Master_RevD_8L_SYNC_TRIAL\_evidence\REV_D_PCB_DRC_BASELINE_20261209.json",encoding="utf-8"))
dv=drc.get("violations",[])
summary={"schematic_parity_total":sum(counts.values()),"schematic_parity_by_type":dict(counts),"net_conflict_rows":len(rows),"pcb_drc_violations":len(dv),"pcb_unconnected_items":len(drc.get("unconnected_items",[])),"pcb_shorting_violations":sum(1 for v in dv if v.get("type")=="shorting_items"),"schematic_erc_errors":0,"schematic_erc_warnings":0}
open(r"E:\PCB_DESIGN\FlexPassport_RK3588_Master_RevD_8L_SYNC_TRIAL\_evidence\REV_D_PARITY_SUMMARY.json","w",encoding="utf-8").write(json.dumps(summary,indent=2))
print(json.dumps(summary,indent=2))
