import pcbnew,json,os,collections,shutil,hashlib
base=r"E:\PCB_DESIGN\FlexPassport_GitHub\engineering\120x80-core-power-routing-recovery-trial7\2026-12-08"
t7=os.path.join(base,"FlexPassport_RK3588_120x80_CORE_POWER_TRIAL7.kicad_pcb")
auth=r"E:\PCB_DESIGN\RK3588_FLEX_SOC\FlexPassport_Schematic_RevA_Audit\FlexPassport_RK3588_PCB_AUTHORITY_REV_B_WORKING\FlexPassport_RK3588_RevA.kicad_pcb"
align=json.load(open(os.path.join(base,"TRIAL7_POWER_PAD_ALIGNMENT.json"),encoding="utf-8"))["net_pad_alignment"]
backup=os.path.join(base,"FlexPassport_RK3588_120x80_CORE_POWER_TRIAL7_PRE_POWER_RECOVERY.kicad_pcb")
if not os.path.exists(backup): shutil.copy2(t7,backup)
A=pcbnew.LoadBoard(auth); B=pcbnew.LoadBoard(t7)
shift=(28000000,63000000)
rk806_nets=set()
for fp in A.GetFootprints():
 if fp.GetReference()=="U2200": rk806_nets.update(p.GetNetname() for p in fp.Pads() if p.GetNetname())
exclude={"GND","VDD2_DDR_S3","VDD_DDR_S0","VDDQ_DDR_S0","VDDA_DDR_PLL_S0","VDD_GPU_S0"}
selected={n for n in rk806_nets if n not in exclude and align.get(n,{}).get("all_authority_pads_aligned",False)}
selected.update(n for n in ["VDD_NPU_S0","VDD_LOG_S0","VDD_CPU_LIT_S0","VDD_VDENC_S0"] if align.get(n,{}).get("all_authority_pads_aligned",False))
src=collections.defaultdict(list); dst=collections.Counter()
for x in A.GetTracks(): src[x.GetNetname()].append(x)
for x in B.GetTracks(): dst[x.GetNetname()]+=1
netsB=B.GetNetsByName()
report={"translation_nm":list(shift),"selected_nets":sorted(selected),"imported":{},"skipped":{},"total_items_added":0}
for n in sorted(selected):
 items=src[n]
 if not items: report["skipped"][n]="No reference track/via items"; continue
 if dst[n]: report["skipped"][n]=f"Trial 7 already has {dst[n]} track/via items; left unchanged"; continue
 if n not in netsB: report["skipped"][n]="Net absent from Trial 7"; continue
 bad=[]
 for x in items:
  pts=[x.GetStart()] if isinstance(x,pcbnew.PCB_VIA) else [x.GetStart(),x.GetEnd()]
  for p in pts:
   xx=p.x+shift[0]; yy=p.y+shift[1]
   if xx < -100000 or xx > 80100000 or yy < -100000 or yy > 120100000: bad.append((xx,yy))
 if bad: report["skipped"][n]=f"Outside board envelope: {len(bad)} endpoints"; continue
 added=0
 for x in items:
  c=x.Duplicate()
  p=x.GetStart(); c.SetStart(pcbnew.VECTOR2I(p.x+shift[0],p.y+shift[1]))
  if not isinstance(x,pcbnew.PCB_VIA):
   q=x.GetEnd(); c.SetEnd(pcbnew.VECTOR2I(q.x+shift[0],q.y+shift[1]))
  c.SetNetCode(netsB[n].GetNetCode()); B.Add(c); added+=1
 report["imported"][n]={"reference_items":len(items),"items_added":added}
 report["total_items_added"]+=added
pcbnew.SaveBoard(t7,B)
report["post_track_items"]=len(B.GetTracks())
report["post_vias"]=sum(1 for x in B.GetTracks() if isinstance(x,pcbnew.PCB_VIA))
report["post_zones"]=len(B.Zones())
report["saved_sha256"]=hashlib.sha256(open(t7,"rb").read()).hexdigest()
with open(os.path.join(base,"TRIAL7_POWER_RECOVERY_IMPORT.json"),"w",encoding="utf-8") as f:json.dump(report,f,indent=2)
print(json.dumps(report,indent=2))
