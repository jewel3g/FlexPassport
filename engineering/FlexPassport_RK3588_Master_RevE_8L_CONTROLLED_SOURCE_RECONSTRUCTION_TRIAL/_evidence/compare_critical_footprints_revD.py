import pcbnew,json,math,os
bp=r"E:\PCB_DESIGN\FlexPassport_RK3588_Master_RevD_8L_SYNC_TRIAL\FlexPassport_RK3588_Master_RevD_8L_SYNC_TRIAL.kicad_pcb"
b=pcbnew.LoadBoard(bp)
specs=[
 ("U1000","U28",r"E:\PCB_DESIGN\FlexPassport_RK3588_Master_RevD_8L_SYNC_TRIAL\Slim_Rev12_Artwork.pretty","BGA1088C65P34X34_2300X2300X204N__U28"),
 ("U3800","U29",r"E:\PCB_DESIGN\FlexPassport_RK3588_Master_RevD_8L_SYNC_TRIAL\IMAX95_Packages.pretty","Samsung_K4UBE3D4AA_FBGA200_10x15_P0.80x0.65"),
 ("U3801","U30",r"E:\PCB_DESIGN\FlexPassport_RK3588_Master_RevD_8L_SYNC_TRIAL\IMAX95_Packages.pretty","Samsung_K4UBE3D4AA_FBGA200_10x15_P0.80x0.65"),
 ("U2200","U27",r"C:\Program Files\KiCad\10.0\share\kicad\footprints\Package_DFN_QFN.pretty","ArtInChip_QFN-68-1EP_7x7mm_P0.35mm_EP5.49x5.49mm")
]
def getpads(fp,board=False):
 d={}
 for p in fp.Pads():
  if board:
   pos=p.GetPosition(); org=fp.GetPosition(); xy=[(pos.x-org.x)/1e6,(pos.y-org.y)/1e6]
  else: xy=[p.GetPosition().x/1e6,p.GetPosition().y/1e6]
  mm=p.GetLocalSolderMaskMargin()
  d[p.GetNumber()]={"xy":xy,"size":[p.GetSize().x/1e6,p.GetSize().y/1e6],"mask":None if mm is None else mm/1e6}
 return d
foot=[]
for br,sr,ld,fn in specs:
 f=next(f for f in b.GetFootprints() if f.GetReference()==br)
 lib=pcbnew.FootprintLoad(ld,fn)
 a=getpads(f,True); z=getpads(lib,False); common=set(a)&set(z)
 best={"xy_match":-1}
 for mir in [False,True]:
  for deg in [0,90,180,270]:
   c=math.cos(math.radians(deg)); s=math.sin(math.radians(deg)); ok=0
   for n in common:
    x,y=a[n]["xy"]
    if mir:x=-x
    tx=x*c-y*s; ty=x*s+y*c
    if abs(tx-z[n]["xy"][0])<0.001 and abs(ty-z[n]["xy"][1])<0.001:ok+=1
   if ok>best["xy_match"]:best={"xy_match":ok,"rotation_deg":deg,"mirrored_x":mir}
 sizes=sum(1 for n in common if all(abs(a[n]["size"][i]-z[n]["size"][i])<0.0001 for i in [0,1]))
 masks=sum(1 for n in common if a[n]["mask"]==z[n]["mask"] or (a[n]["mask"] is not None and z[n]["mask"] is not None and abs(a[n]["mask"]-z[n]["mask"])<0.0001))
 foot.append({"board_ref":br,"schematic_ref":sr,"board_value":f.GetValue(),"schematic_footprint":fn,"board_rotation_deg":f.GetOrientationDegrees(),"board_pad_count":len(a),"library_pad_count":len(z),"common_pad_numbers":len(common),"board_only_pad_numbers":sorted(set(a)-set(z)),"library_only_pad_numbers":sorted(set(z)-set(a)),**best,"pad_size_exact_count":sizes,"mask_margin_exact_count":masks,"board_pad_sizes":sorted({tuple(round(q,5) for q in v["size"]) for v in a.values()}),"library_pad_sizes":sorted({tuple(round(q,5) for q in v["size"]) for v in z.values()}),"board_mask_margins":sorted({v["mask"] for v in a.values()},key=str),"library_mask_margins":sorted({v["mask"] for v in z.values()},key=str)})
u=next(f for f in b.GetFootprints() if f.GetReference()=="U1000")
pos=u.GetPosition(); bb=b.GetBoardEdgesBoundingBox()
body_half=11.5
board_geometry={"outline_bbox_with_stroke_mm":[round(v/1e6,4) for v in [bb.GetLeft(),bb.GetTop(),bb.GetRight(),bb.GetBottom()]],"outline_centerline_mm":[0,0,80,120],"U1000_xy_mm":[round(pos.x/1e6,4),round(pos.y/1e6,4)],"SoC_body_size_mm":[23,23],"SoC_body_edges_mm":[round(pos.x/1e6-body_half,4),round(pos.y/1e6-body_half,4),round(pos.x/1e6+body_half,4),round(pos.y/1e6+body_half,4)],"edge_margins_mm":{"left":round(pos.x/1e6-body_half,4),"right":round(80-(pos.x/1e6+body_half),4),"top":round(pos.y/1e6-body_half,4),"bottom":round(120-(pos.y/1e6+body_half),4)},"left_outline_extension_needed_for_20mm":round(max(0,20-(pos.x/1e6-body_half)),4),"copper_layers":[pcbnew.BOARD.GetStandardLayerName(i) for i in range(64) if b.IsLayerEnabled(i) and pcbnew.IsCopperLayer(i)]}
data={"footprints":foot,"board_geometry":board_geometry}
out=r"E:\PCB_DESIGN\FlexPassport_RK3588_Master_RevD_8L_SYNC_TRIAL\_evidence\REV_D_CRITICAL_FOOTPRINT_GEOMETRY.json"
open(out,"w",encoding="utf-8").write(json.dumps(data,indent=2))
print(json.dumps(data,indent=2))
