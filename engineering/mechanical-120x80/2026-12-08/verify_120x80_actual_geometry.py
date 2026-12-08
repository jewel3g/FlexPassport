import pcbnew,os,json,math
P=r"E:\PCB_DESIGN\RK3588_FLEX_SOC\FlexPassport_Schematic_RevA_Audit\FlexPassport_RK3588_PCB_AUTHORITY_REV_B_WORKING"
f=os.path.join(P,"FlexPassport_MECHANICAL_TEMPLATE_120x80_R5.kicad_pcb"); b=pcbnew.LoadBoard(f)
def mm(q):return [pcbnew.ToMM(q.x),pcbnew.ToMM(q.y)]
arcs=[]
for s in b.GetDrawings():
 if s.GetLayer()==pcbnew.Edge_Cuts and s.GetShape()==pcbnew.SHAPE_T_ARC:
  a=mm(s.GetStart());c=mm(s.GetEnd());cen=mm(s.GetCenter())
  r1=math.dist(a,cen);r2=math.dist(c,cen)
  arcs.append({"start":a,"end":c,"center":cen,"r_start":r1,"r_end":r2,"arc_angle_deg":s.GetArcAngle().AsDegrees() if hasattr(s.GetArcAngle(),"AsDegrees") else str(s.GetArcAngle())})
holes=[]
for f in b.GetFootprints():
 if f.GetReference().startswith("H"):
  p=list(f.Pads())[0]
  holes.append({"ref":f.GetReference(),"center":mm(f.GetPosition()),"drill_mm":mm(p.GetDrillSize()),"attribute":p.GetAttribute()})
out={"outline_bbox_mm":[pcbnew.ToMM(b.GetBoardEdgesBoundingBox().GetLeft()),pcbnew.ToMM(b.GetBoardEdgesBoundingBox().GetTop()),pcbnew.ToMM(b.GetBoardEdgesBoundingBox().GetRight()),pcbnew.ToMM(b.GetBoardEdgesBoundingBox().GetBottom())],"arcs":arcs,"holes":holes,"thickness_mm":pcbnew.ToMM(b.GetDesignSettings().GetBoardThickness()),"copper_layers":b.GetCopperLayerCount()}
json.dump(out,open(os.path.join(P,"MECHANICAL_TEMPLATE_120x80_ACTUAL_GEOMETRY.json"),"w"),indent=2); print(json.dumps(out,indent=2))
