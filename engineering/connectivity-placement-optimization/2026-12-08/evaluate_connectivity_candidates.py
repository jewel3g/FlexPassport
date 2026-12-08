import pcbnew,math,json,os,collections
P=r"E:\PCB_DESIGN\RK3588_FLEX_SOC\FlexPassport_Schematic_RevA_Audit\FlexPassport_RK3588_PCB_AUTHORITY_REV_B_WORKING"
BOARD=os.path.join(P,"FlexPassport_RK3588_RevB_PERIPHERAL_RECOVERY_TRIAL3.kicad_pcb")
OUT=os.path.join(P,"CONNECTIVITY_CANDIDATE_EVALUATION_TRIAL3.json")
b=pcbnew.LoadBoard(BOARD)
def mm(v):return pcbnew.ToMM(v)
def xy(p):return (mm(p.x),mm(p.y))
def bbox(f):
    bb=f.GetBoundingBox(False,False)
    return (mm(bb.GetLeft()),mm(bb.GetTop()),mm(bb.GetRight()),mm(bb.GetBottom()))
def overlap(a,c,g=.35):return not(a[2]+g<=c[0] or c[2]+g<=a[0] or a[3]+g<=c[1] or c[3]+g<=a[1])
def segdist(p,a,c):
    vx=c[0]-a[0];vy=c[1]-a[1];den=vx*vx+vy*vy
    t=0 if den==0 else max(0,min(1,((p[0]-a[0])*vx+(p[1]-a[1])*vy)/den))
    return math.hypot(p[0]-(a[0]+t*vx),p[1]-(a[1]+t*vy))
fps={f.GetReference():f for f in b.GetFootprints()}
group={"U2009","L2002","NT2001","C2028","C2029","C2030","C2031","C2032","C2033","R2017","R2018","R2021"}
anchor=xy(fps["J2006"].GetPosition())
cent=(sum(xy(fps[r].GetPosition())[0] for r in group)/len(group),sum(xy(fps[r].GetPosition())[1] for r in group)/len(group))
vec=(anchor[0]-cent[0],anchor[1]-cent[1])
# only the MODEM block's non-ground nets are used as the electrical objective
netpads=collections.defaultdict(list)
for f in b.GetFootprints():
 for p in f.Pads():
  n=p.GetNetname()
  if n and n not in ("GND",""):netpads[n].append((f.GetReference(),xy(p.GetPosition())))
def mst(points):
 if len(points)<2:return 0.0
 used={0}; best=[float("inf")]*len(points)
 for i in range(1,len(points)):best[i]=math.dist(points[0][1],points[i][1])
 total=0
 while len(used)<len(points):
  k=min((i for i in range(len(points)) if i not in used),key=lambda i:best[i])
  total+=best[k];used.add(k)
  for j in range(len(points)):
   if j not in used:best[j]=min(best[j],math.dist(points[k][1],points[j][1]))
 return total
modem_nets=sorted(n for n,ps in netpads.items() if any(r in group for r,p in ps))
fixed=[f for r,f in fps.items() if r not in group]
outline=b.GetBoardEdgesBoundingBox(); ob=(mm(outline.GetLeft()),mm(outline.GetTop()),mm(outline.GetRight()),mm(outline.GetBottom()))
current_boxes={r:bbox(f) for r,f in fps.items()}
results=[]
for factor in (0,.15,.30,.45,.60,.75,1.0):
 dx=vec[0]*factor;dy=vec[1]*factor
 boxes={r:(bb[0]+dx,bb[1]+dy,bb[2]+dx,bb[3]+dy) for r,bb in current_boxes.items() if r in group}
 coll=[]
 for r,bb in boxes.items():
  if bb[0]<ob[0]+1.8 or bb[1]<ob[1]+1.8 or bb[2]>ob[2]-1.8 or bb[3]>ob[3]-1.8:coll.append("EDGE:"+r)
  for f in fixed:
   if f.GetLayer()!=fps[r].GetLayer():continue
   if overlap(bb,current_boxes[f.GetReference()],.45):coll.append("FP:"+r+"/"+f.GetReference())
 moved=list(boxes.items())
 for i,(r,bb) in enumerate(moved):
  for s,cc in moved[i+1:]:
   if fps[r].GetLayer()==fps[s].GetLayer() and overlap(bb,cc,.45):coll.append("PAIR:"+r+"/"+s)
 total=0; pernet={}
 for n in modem_nets:
  ps=[]
  for ref,p in netpads[n]:
   q=(p[0]+dx,p[1]+dy) if ref in group else p
   ps.append((ref,q))
  v=mst(ps);pernet[n]=round(v,3);total+=v
 # Count existing track crossings is not meaningful for unrouted nets; report actual direct-track anchors separately.
 results.append({"translation_fraction_to_J2006":factor,"translation_mm":[round(dx,3),round(dy,3)],"estimated_modem_net_MST_mm":round(total,3),"net_MST_mm":pernet,"courtyard_edge_conflicts":sum(x.startswith("EDGE:") for x in coll),"same_side_footprint_conflicts":sum(x.startswith(("FP:","PAIR:")) for x in coll),"conflicts":coll[:30],"feasible":not coll})
print("MODEM_GROUP_CENTROID",cent,"J2006_ANCHOR",anchor,"VECTOR",vec)
for x in results:print(x["translation_fraction_to_J2006"],"MST",x["estimated_modem_net_MST_mm"],"edge",x["courtyard_edge_conflicts"],"fp",x["same_side_footprint_conflicts"],"feasible",x["feasible"],"delta",x["translation_mm"])
json.dump({"board":BOARD,"outline_bbox_mm":ob,"group":sorted(group),"anchor_ref":"J2006","anchor_xy_mm":anchor,"centroid_xy_mm":cent,"vector_mm":vec,"routed_signal_nets_in_group":0,"note":"All non-GND MODEM nets have zero existing track segments; MST is pad-to-pad ratsnest estimate only, not routed length.","candidates":results},open(OUT,"w",encoding="utf-8"),indent=2)
print("OUTPUT",OUT)
