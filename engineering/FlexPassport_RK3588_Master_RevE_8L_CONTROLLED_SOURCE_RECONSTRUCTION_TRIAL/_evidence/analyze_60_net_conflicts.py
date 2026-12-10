import pcbnew,xml.etree.ElementTree as ET,json,re,collections
bp=r"E:\PCB_DESIGN\FlexPassport_RK3588_Master_RevD_8L_SYNC_TRIAL\FlexPassport_RK3588_Master_RevD_8L_SYNC_TRIAL.kicad_pcb"
np=r"E:\PCB_DESIGN\FlexPassport_RK3588_Master_RevD_8L_SYNC_TRIAL\NETLIST_RESOLVE_RECHECK_20261209.xml"
rp=r"E:\PCB_DESIGN\FlexPassport_RK3588_Master_RevD_8L_SYNC_TRIAL\_evidence\REV_D_SCHEMATIC_PCB_PARITY_20261209.json"
# netlist is copied to _evidence, use it there
np=r"E:\PCB_DESIGN\FlexPassport_RK3588_Master_RevD_8L_SYNC_TRIAL\_evidence\NETLIST_RESOLVE_RECHECK_20261209.xml"
x=ET.parse(np).getroot()
sc={}
for c in x.find("components").findall("comp"):
 pins=set()
 for u in c.findall("./units/unit"):
  for p in u.findall("./pins/pin"): pins.add(p.get("num"))
 sc[c.get("ref")]={"value":c.findtext("value",""),"fp":c.findtext("footprint",""),"lib":c.find("libsource").get("part") if c.find("libsource") is not None else "","pins":pins}
b=pcbnew.LoadBoard(bp)
bf={f.GetReference():f for f in b.GetFootprints()}
j=json.load(open(rp,encoding="utf-8"))
out=[]
for issue in j.get("schematic_parity",[]):
 if issue.get("type")!="net_conflict": continue
 for item in issue.get("items",[]):
  m=re.search(r"Pad\s+([^\s]+)\s+\[([^\]]+)\]\s+of\s+([^\s]+)",item.get("description",""))
  if not m: continue
  pad,boardnet,ref=m.groups()
  f=bf.get(ref)
  if not f: continue
  bval=f.GetValue(); bpad=len(list(f.Pads()))
  # candidate schematic components with same pin count and exact/close value
  cands=[]
  for sr,sv in sc.items():
   if len(sv["pins"])!=bpad: continue
   score=0
   if sv["value"].strip().lower()==bval.strip().lower(): score+=5
   if sv["value"].strip().lower() in bval.strip().lower() or bval.strip().lower() in sv["value"].strip().lower(): score+=3
   if sv["fp"].split(":")[-1].lower() in str(f.GetFPID().GetLibItemName()).lower(): score+=2
   if score: cands.append({"ref":sr,"value":sv["value"],"fp":sv["fp"],"score":score})
  out.append({"board_ref":ref,"board_value":bval,"board_pad_count":bpad,"pad":pad,"board_net":boardnet,"same_ref_schematic":({"value":sc[ref]["value"],"fp":sc[ref]["fp"],"pin_count":len(sc[ref]["pins"])} if ref in sc else None),"alternative_identity_candidates":sorted(cands,key=lambda z:-z["score"])[:8]})
print(json.dumps(out,indent=2))
