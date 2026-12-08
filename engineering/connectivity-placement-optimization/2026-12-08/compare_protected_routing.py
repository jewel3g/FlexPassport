import pcbnew,hashlib,json,collections,os
P=r"E:\PCB_DESIGN\RK3588_FLEX_SOC\FlexPassport_Schematic_RevA_Audit\FlexPassport_RK3588_PCB_AUTHORITY_REV_B_WORKING"
A=os.path.join(P,"FlexPassport_RK3588_RevA.kicad_pcb")
T=os.path.join(P,"FlexPassport_RK3588_RevB_PERIPHERAL_RECOVERY_TRIAL3.kicad_pcb")
def mm(v):return round(pcbnew.ToMM(v),6)
def net(x):
 try:return x.GetNetname()
 except:return ""
def sig(b):
 ts=[]
 for t in b.GetTracks():
  isv=isinstance(t,pcbnew.PCB_VIA)
  a=(mm(t.GetStart().x),mm(t.GetStart().y));c=(mm(t.GetEnd().x),mm(t.GetEnd().y))
  w=mm(t.GetWidth(pcbnew.F_Cu)) if isv else mm(t.GetWidth())
  if c<a:a,c=c,a
  ts.append((type(t).__name__,net(t),str(t.GetLayerName()),a,c,w))
 zs=[]
 for z in b.Zones():
  q=z.GetBoundingBox()
  zs.append((z.GetNetname(),str(z.GetLayerName()),mm(q.GetLeft()),mm(q.GetTop()),mm(q.GetRight()),mm(q.GetBottom())))
 def h(x):return hashlib.sha256("\n".join(sorted(map(repr,x))).encode()).hexdigest()
 return {"track_count":len(ts),"via_count":sum(1 for t in b.GetTracks() if isinstance(t,pcbnew.PCB_VIA)),"track_hash":h(ts),"zone_count":len(zs),"zone_bbox_hash":h(zs)}
a=pcbnew.LoadBoard(A);t=pcbnew.LoadBoard(T)
x=sig(a);y=sig(t)
print("AUTH",json.dumps(x));print("TRIAL",json.dumps(y));print("ROUTING_IDENTICAL",x==y)
json.dump({"authority":x,"trial":y,"routing_identical":x==y},open(os.path.join(P,"PROTECTED_ROUTING_SIGNATURE_COMPARISON.json"),"w"),indent=2)
