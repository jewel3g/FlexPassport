import pcbnew,json,collections,os
A=pcbnew.LoadBoard(r"E:\PCB_DESIGN\RK3588_FLEX_SOC\FlexPassport_Schematic_RevA_Audit\FlexPassport_RK3588_PCB_AUTHORITY_REV_B_WORKING\FlexPassport_RK3588_RevA.kicad_pcb")
B=pcbnew.LoadBoard(r"E:\PCB_DESIGN\FlexPassport_GitHub\engineering\120x80-core-power-routing-recovery-trial7\2026-12-08\FlexPassport_RK3588_120x80_CORE_POWER_TRIAL7.kicad_pcb")
shift=(28000000,63000000)
targets={"VDD_GPU_S0","VDD_NPU_S0","VDD_LOG_S0","VDD_CPU_LIT_S0","VDD_VDENC_S0"}
def pads(board):
 d=collections.defaultdict(dict)
 for fp in board.GetFootprints():
  ref=fp.GetReference()
  for p in fp.Pads():
   n=p.GetNetname()
   if n: d[n][(ref,p.GetNumber())]=(p.GetPosition().x,p.GetPosition().y)
 return d
pa,pb=pads(A),pads(B)
u2200={p.GetNetname() for fp in A.GetFootprints() if fp.GetReference()=="U2200" for p in fp.Pads() if p.GetNetname()}
nets=sorted(targets|u2200)
out={"shift_nm":shift,"rk806_nets":sorted(u2200),"net_pad_alignment":{}}
for n in nets:
 a=pa.get(n,{})
 b=pb.get(n,{})
 common=set(a)&set(b)
 missing=sorted(set(a)-set(b))
 extra=sorted(set(b)-set(a))
 bad=[]
 for k in common:
  dx=b[k][0]-a[k][0]; dy=b[k][1]-a[k][1]
  if abs(dx-shift[0])>1000 or abs(dy-shift[1])>1000: bad.append([k,dx,dy])
 out["net_pad_alignment"][n]={"authority_pads":len(a),"trial7_pads":len(b),"common":len(common),"missing_trial7":missing[:30],"extra_trial7":extra[:30],"misaligned":bad[:30],"all_authority_pads_aligned":len(a)>0 and not missing and not bad}
path=r"E:\PCB_DESIGN\FlexPassport_GitHub\engineering\120x80-core-power-routing-recovery-trial7\2026-12-08\TRIAL7_POWER_PAD_ALIGNMENT.json"
with open(path,"w") as f:json.dump(out,f,indent=2)
print(json.dumps(out,indent=2))
