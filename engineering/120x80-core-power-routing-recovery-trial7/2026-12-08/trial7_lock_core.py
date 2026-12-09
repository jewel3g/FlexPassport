import pcbnew,json,os,hashlib
base=r"E:\PCB_DESIGN\FlexPassport_GitHub\engineering\120x80-core-power-routing-recovery-trial7\2026-12-08"
p=os.path.join(base,"FlexPassport_RK3588_120x80_CORE_POWER_TRIAL7.kicad_pcb")
b=pcbnew.LoadBoard(p)
locked_refs=["U1000","U3800","U3801","U2200"]
locked=[]
ddr_nets=set()
for fp in b.GetFootprints():
 if fp.GetReference() in locked_refs:
  fp.SetLocked(True); locked.append(fp.GetReference())
 if fp.GetReference() in ["U3800","U3801"]:
  for pad in fp.Pads():
   if pad.GetNetname(): ddr_nets.add(pad.GetNetname())
locked_tracks=0
for t in b.GetTracks():
 if t.GetNetname() in ddr_nets:
  t.SetLocked(True); locked_tracks+=1
pcbnew.SaveBoard(p,b)
out={"locked_footprints":locked,"lpddr_pad_net_count":len(ddr_nets),"locked_ddr_track_via_items":locked_tracks,"sha256":hashlib.sha256(open(p,"rb").read()).hexdigest()}
with open(os.path.join(base,"TRIAL7_PROTECTED_CORE_LOCK_AUDIT.json"),"w",encoding="utf-8") as f:json.dump(out,f,indent=2)
print(json.dumps(out,indent=2))
