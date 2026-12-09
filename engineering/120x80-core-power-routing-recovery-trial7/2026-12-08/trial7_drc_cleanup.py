import pcbnew,json,os,re,collections,hashlib
base=r"E:\PCB_DESIGN\FlexPassport_GitHub\engineering\120x80-core-power-routing-recovery-trial7\2026-12-08"
boardpath=os.path.join(base,"FlexPassport_RK3588_120x80_CORE_POWER_TRIAL7.kicad_pcb")
drc=json.load(open(os.path.join(base,"TRIAL7_DRC_FULL.json"),encoding="utf-8"))
imp=json.load(open(os.path.join(base,"TRIAL7_POWER_RECOVERY_IMPORT.json"),encoding="utf-8"))
imported=set(imp["imported"]); bad_nets=set()
pat=re.compile(r"\(nets (.+?) and (.+?)\)$")
for v in drc["violations"]:
 if v.get("type")=="shorting_items":
  m=pat.search(v.get("description",""))
  if m: bad_nets.update(n for n in m.groups() if n in imported)
bad_uuids=set()
for v in drc["violations"]:
 if v.get("type") in ("track_dangling","via_dangling"):
  for item in v.get("items",[]):
   if item.get("uuid"): bad_uuids.add(item["uuid"])
B=pcbnew.LoadBoard(boardpath)
items=list(B.GetTracks())
before=collections.Counter(x.GetNetname() for x in items)
removed=collections.Counter()
for x in items:
 n=x.GetNetname(); u=x.m_Uuid.AsString()
 if n in bad_nets:
  B.Delete(x); removed[n]+=1
 elif n in imported and u in bad_uuids:
  B.Delete(x); removed[n+":dangling"]+=1
pcbnew.SaveBoard(boardpath,B)
del B
C=pcbnew.LoadBoard(boardpath)
after=collections.Counter(x.GetNetname() for x in C.GetTracks())
out={"shorting_nets_removed":sorted(bad_nets),"removed_counts":dict(removed),"removed_total":sum(removed.values()),"remaining_bad_net_items":{n:after[n] for n in bad_nets},"track_items_after":len(C.GetTracks()),"vias_after":sum(1 for x in C.GetTracks() if isinstance(x,pcbnew.PCB_VIA)),"saved_sha256":hashlib.sha256(open(boardpath,"rb").read()).hexdigest()}
with open(os.path.join(base,"TRIAL7_DRC_REGRESSION_CLEANUP.json"),"w",encoding="utf-8") as f:json.dump(out,f,indent=2)
print(json.dumps(out,indent=2))
