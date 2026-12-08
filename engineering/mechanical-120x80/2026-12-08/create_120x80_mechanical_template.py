import pcbnew,os,json,math,hashlib
P=r"E:\PCB_DESIGN\RK3588_FLEX_SOC\FlexPassport_Schematic_RevA_Audit\FlexPassport_RK3588_PCB_AUTHORITY_REV_B_WORKING"
OUT=os.path.join(P,"FlexPassport_MECHANICAL_TEMPLATE_120x80_R5.kicad_pcb")
def u(v):return int(round(v*1e6))
def v(x,y):return pcbnew.VECTOR2I(u(x),u(y))
b=pcbnew.BOARD()
b.SetCopperLayerCount(8)
b.GetDesignSettings().SetBoardThickness(u(1.6))
# Rounded 120 x 80 mm board, origin at top-left; each corner is an exact 90-degree R5 arc.
def line(a,c):
 s=pcbnew.PCB_SHAPE(b);s.SetShape(pcbnew.SHAPE_T_SEGMENT);s.SetStart(v(*a));s.SetEnd(v(*c));s.SetLayer(pcbnew.Edge_Cuts);s.SetWidth(u(.05));b.Add(s)
def arc(a,m,c):
 s=pcbnew.PCB_SHAPE(b);s.SetShape(pcbnew.SHAPE_T_ARC);s.SetArcGeometry(v(*a),v(*m),v(*c));s.SetLayer(pcbnew.Edge_Cuts);s.SetWidth(u(.05));b.Add(s)
k=5;w=120;h=80
line((5,0),(115,0))
arc((115,0),(118.535533906,1.464466094),(120,5))
line((120,5),(120,75))
arc((120,75),(118.535533906,78.535533906),(115,80))
line((115,80),(5,80))
arc((5,80),(1.464466094,78.535533906),(0,75))
line((0,75),(0,5))
arc((0,5),(1.464466094,1.464466094),(5,0))
# Load the manufacturer's/KiCad standard NPTH mounting-hole library footprint.
libpath=r"C:\Program Files\KiCad\10.0\share\kicad\footprints\MountingHole.pretty"
lib=pcbnew.FootprintLoad(libpath,"MountingHole_2.7mm")
if lib is None: raise RuntimeError("Standard MountingHole_2.7mm footprint could not be loaded")
holes=[]
for ref,x,y in [("H1",6,6),("H2",114,6),("H3",6,74),("H4",114,74)]:
 f=pcbnew.FOOTPRINT(lib); f.SetReference(ref); f.SetValue("MountingHole_2.7mm")
 f.SetFPIDAsString("MountingHole:MountingHole_2.7mm")
 f.SetPosition(v(x,y)); b.Add(f)
 holes.append({"ref":ref,"xy_mm":[x,y],"footprint":f.GetFPIDAsString(),"drill_mm":2.7,"type":"NPTH"})
pcbnew.SaveBoard(OUT,b)
check=pcbnew.LoadBoard(OUT)
# Output exact shape endpoints and mounting hole data for auditable verification.
edge=[]
for s in check.GetDrawings():
 if s.GetLayer()==pcbnew.Edge_Cuts:
  edge.append({"shape":str(s.GetShape()),"start":[pcbnew.ToMM(s.GetStart().x),pcbnew.ToMM(s.GetStart().y)],"end":[pcbnew.ToMM(s.GetEnd().x),pcbnew.ToMM(s.GetEnd().y)],"width_mm":pcbnew.ToMM(s.GetWidth())})
res={"file":OUT,"board_size_mm":[120,80],"corner_radius_mm":5,"corner_arc_deg":90,"thickness_mm":pcbnew.ToMM(check.GetDesignSettings().GetBoardThickness()),"copper_layers":check.GetCopperLayerCount(),"mounting_holes":holes,"edge_shape_count":len(edge),"edge_shapes":edge,"footprints":len(list(check.GetFootprints())),"warning":"Mechanical template only. Not merged with circuitry because the current core-connected copper envelope does not fit the 120x80 mm target."}
json.dump(res,open(os.path.join(P,"MECHANICAL_TEMPLATE_120x80_VERIFICATION.json"),"w"),indent=2)
print(json.dumps(res,indent=2))
