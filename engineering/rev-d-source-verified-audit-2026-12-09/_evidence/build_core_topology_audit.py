import pcbnew,xml.etree.ElementTree as ET,json,os,hashlib
bp=r"E:\PCB_DESIGN\FlexPassport_RK3588_Master_RevD_8L_SYNC_TRIAL\FlexPassport_RK3588_Master_RevD_8L_SYNC_TRIAL.kicad_pcb"
np=r"E:\PCB_DESIGN\FlexPassport_RK3588_Master_RevD_8L_SYNC_TRIAL\_evidence\NETLIST_RESOLVE_RECHECK_20261209.xml"
x=ET.parse(np).getroot()
sch={}
for n in x.find("nets").findall("net"):
 ep=frozenset((z.get("ref"),z.get("pin")) for z in n.findall("node"))
 sch[n.get("name")]=ep
maps={"U1000":"U28","U3800":"U29","U3801":"U30","U2200":"U27"}
b=pcbnew.LoadBoard(bp); bn={}
for f in b.GetFootprints():
 for p in f.Pads():
  if p.GetNetname(): bn.setdefault(p.GetNetname(),set()).add((f.GetReference(),p.GetNumber()))
bg={}
for n,ep in bn.items():
 ce=frozenset((maps[r],p) for r,p in ep if r in maps)
 if len(ce)>=2: bg.setdefault(ce,[]).append(n)
sg={}
for n,ep in sch.items():
 ce=frozenset((r,p) for r,p in ep if r in maps.values())
 if len(ce)>=2: sg.setdefault(ce,[]).append(n)
exact=set(bg)&set(sg)
ddr_bg={g for g,names in bg.items() if any(n.startswith("DDR_") or n.startswith("DDR") for n in names) and any(r=="U28" for r,p in g) and any(r in ("U29","U30") for r,p in g)}
ddr_sg={g for g,names in sg.items() if any(n.startswith("RK_DDR_") or n.startswith("RK_DR_") or "LP4/4X" in n for n in names) and any(r=="U28" for r,p in g) and any(r in ("U29","U30") for r,p in g)}
tracks=list(b.GetTracks()); vias=[t for t in tracks if isinstance(t,pcbnew.PCB_VIA)]
ddr_tracks=[t for t in tracks if (t.GetNetname() or "").startswith("DDR_") or (t.GetNetname() or "").startswith("DDR")]
def group_rows(groups,netmap):
 rows=[]
 for g in groups:
  rows.append({"net_names":netmap[g],"core_endpoint_count":len(g),"core_endpoints":sorted(g) if len(g)<=16 else sorted(g)[:16]})
 return sorted(rows,key=lambda z:(z["core_endpoint_count"],z["net_names"]))
data={
 "board_path":bp,"master_netlist_path":np,
 "board_sha256":hashlib.sha256(open(bp,"rb").read()).hexdigest(),
 "schematic_netlist_sha256":hashlib.sha256(open(np,"rb").read()).hexdigest(),
 "component_mapping":maps,
 "board_metrics":{"footprints":len(b.GetFootprints()),"track_segments":len(tracks)-len(vias),"vias":len(vias),"track_plus_via_objects":len(tracks),"zones":len(list(b.Zones())),"rule_areas":sum(1 for a in b.GetAreaList()) if hasattr(b,"GetAreaList") else None,"copper_layers":[pcbnew.BOARD.GetStandardLayerName(i) for i in range(64) if b.IsLayerEnabled(i) and pcbnew.IsCopperLayer(i)]},
 "core_endpoint_topology":{"board_groups":len(bg),"schematic_groups":len(sg),"exact_groups":len(exact),"board_only_groups":len(set(bg)-set(sg)),"schematic_only_groups":len(set(sg)-set(bg))},
 "ddr_signal_topology":{"board_groups":len(ddr_bg),"schematic_groups":len(ddr_sg),"exact_groups":len(ddr_bg&ddr_sg),"board_only_groups":len(ddr_bg-ddr_sg),"schematic_only_groups":len(ddr_sg-ddr_bg),"ddr_track_via_objects":len(ddr_tracks),"ddr_vias":sum(1 for t in ddr_tracks if isinstance(t,pcbnew.PCB_VIA))},
 "board_only_core_groups":group_rows(set(bg)-set(sg),bg),
 "schematic_only_core_groups":group_rows(set(sg)-set(bg),sg)
}
out=r"E:\PCB_DESIGN\FlexPassport_RK3588_Master_RevD_8L_SYNC_TRIAL\_evidence\REV_D_CORE_NET_TOPOLOGY_AUDIT.json"
open(out,"w",encoding="utf-8").write(json.dumps(data,indent=2))
print(json.dumps({k:v for k,v in data.items() if k not in ["board_only_core_groups","schematic_only_core_groups"]},indent=2))
