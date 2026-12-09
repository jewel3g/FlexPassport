import pcbnew,xml.etree.ElementTree as ET,json,re
np=r"E:\PCB_DESIGN\FlexPassport_RK3588_Master_RevD_8L_SYNC_TRIAL\_evidence\NETLIST_RESOLVE_RECHECK_20261209.xml"
bp=r"E:\PCB_DESIGN\FlexPassport_RK3588_Master_RevD_8L_SYNC_TRIAL\FlexPassport_RK3588_Master_RevD_8L_SYNC_TRIAL.kicad_pcb"
x=ET.parse(np).getroot()
sc={}
for c in x.find("components").findall("comp"):
 r=c.get("ref")
 if r in ("U51","U52","U53","U54","U55"):
  sc[r]={"value":c.findtext("value",""),"fp":c.findtext("footprint","")}
b=pcbnew.LoadBoard(bp)
board=[{"ref":f.GetReference(),"value":f.GetValue(),"pads":len(list(f.Pads()))} for f in b.GetFootprints()]
out={}
for r,v in sc.items():
 token=v["value"].split()[0].split("-")[0].lower()
 matches=[q for q in board if token and token in q["value"].lower()]
 out[r]={"part":v["value"],"same_ref_present":any(q["ref"]==r for q in board),"board_value_identity_matches":matches}
open(r"E:\PCB_DESIGN\FlexPassport_RK3588_Master_RevD_8L_SYNC_TRIAL\\_evidence\\REV_D_PD_IC_IDENTITY_ABSENCE.json","w",encoding="utf-8").write(json.dumps(out,indent=2))\nprint(json.dumps(out,indent=2))
