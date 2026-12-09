import json,os,collections
P=r"E:\PCB_DESIGN\RK3588_FLEX_SOC\FlexPassport_Schematic_RevA_Audit\FlexPassport_RK3588_PCB_AUTHORITY_REV_B_WORKING"
d=json.load(open(os.path.join(P,"CONNECTIVITY_PLACEMENT_INPUT_TRIAL3.json"),encoding="utf-8"))
active=set(d["eligible_active_peripheral_refs"]); bynet=collections.defaultdict(list)
for p in d["pads"]:
 if p["net"]:bynet[p["net"]].append(p)
track=collections.Counter(t["net"] for t in d["tracks"] if t["net"])
for ref in sorted(active):
 print("\n"+ref)
 for p in [x for x in d["pads"] if x["ref"]==ref and x["net"]]:
  others=sorted(set(x["ref"] for x in bynet[p["net"]] if x["ref"]!=ref))
  core=[x for x in others if x not in active and x not in set(d["peripheral_refs"])]
  per=[x for x in others if x in active or x in d["peripheral_refs"]]
  print(p["pad"],p["net"],"other_core",",".join(core[:8]),"other_periph",",".join(per[:8]),"segments",track[p["net"]])
