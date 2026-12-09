import pcbnew, os, json, shutil, hashlib, collections
BASE=r"E:\PCB_DESIGN\FlexPassport_GitHub\engineering\120x80-core-power-routing-recovery-trial7\2026-12-08"
REF=r"E:\PCB_DESIGN\RK3588_H1R0_Exact_Reference.kicad_pcb"
OUT=os.path.join(BASE,"FlexPassport_RK3588_CORE_DDR_POWER_TRIAL8_FINAL.kicad_pcb")
PRO=os.path.join(BASE,"FlexPassport_RK3588_CORE_DDR_POWER_TRIAL8_FINAL.kicad_pro")
SRC_PRO=os.path.join(BASE,"FlexPassport_RK3588_120x80_CORE_POWER_TRIAL7.kicad_pro")
REPORT=os.path.join(BASE,"TRIAL8_CORE_DDR_POWER_BUILD_REPORT_FINAL.json")
SHIFT=pcbnew.VECTOR2I(28000000,63000000); SHIFT_MM=(28.0,63.0)
MARGIN_MM=0.5; BASE_OUTLINE=(0.0,0.0,120.0,80.0)
def mm(v): return pcbnew.ToMM(v)
def xy(p): return (mm(p.x),mm(p.y))
def rect(item):
 q=item.GetBoundingBox()
 return (mm(q.GetLeft()),mm(q.GetTop()),mm(q.GetRight()),mm(q.GetBottom()))
def hit(a,b): return not(a[2]<b[0] or a[0]>b[2] or a[3]<b[1] or a[1]>b[3])
def point_in(p,r): return r[0]<=p[0]<=r[2] and r[1]<=p[1]<=r[3]
def sha(p):
 h=hashlib.sha256()
 with open(p,"rb") as f:
  for c in iter(lambda:f.read(1024*1024),b""): h.update(c)
 return h.hexdigest()
if os.path.exists(OUT): raise RuntimeError("Output already exists; refusing to overwrite: "+OUT)
b=pcbnew.LoadBoard(REF)
all_fps=list(b.GetFootprints()); all_tracks=list(b.GetTracks()); all_zones=list(b.Zones()); all_drawings=list(b.GetDrawings())
fps={f.GetReference():f for f in all_fps}
required=("U1000","U3800","U3801","U2200","U2300","U2301","U2302")
missing=[x for x in required if x not in fps]
if missing: raise RuntimeError("Required source footprints missing: "+repr(missing))
sb=rect(fps["U1000"]); core=(sb[0]-20,sb[1]-20,sb[2]+20,sb[3]+20)
power_window=(-25.0,-65.0,55.0,45.0)
ddr_nets={p.GetNetname() for ref in ("U3800","U3801") for p in fps[ref].Pads() if p.GetNetname()}-{"GND"}
pmic_nets={p.GetNetname() for p in fps["U2200"].Pads() if p.GetNetname()}-{"GND"}
special_nets=ddr_nets|pmic_nets
core_refs={f.GetReference() for f in all_fps if hit(rect(f),core)}
ddr_refs={f.GetReference() for f in all_fps if any(p.GetNetname() in ddr_nets for p in f.Pads())}
power_refs={f.GetReference() for f in all_fps if any(p.GetNetname() in pmic_nets for p in f.Pads()) and hit(rect(f),power_window)}
keep_refs=core_refs|ddr_refs|power_refs|set(required)
keep_track_indices=set(); track_counts=collections.Counter()
for i,t in enumerate(all_tracks):
 n=t.GetNetname(); r=rect(t)
 if n in ddr_nets: keep=True; why="DDR"
 elif n in pmic_nets: keep=hit(r,core) or hit(r,power_window); why="PMIC_POWER"
 elif n=="GND": keep=hit(r,core) or hit(r,power_window); why="GND_LOCAL"
 elif isinstance(t,pcbnew.PCB_VIA): keep=point_in(xy(t.GetStart()),core); why="PROTECTED_CORE"
 else: keep=point_in(xy(t.GetStart()),core) and point_in(xy(t.GetEnd()),core); why="PROTECTED_CORE"
 if keep: keep_track_indices.add(i); track_counts[why]+=1
keep_zone_ids=set(); zone_counts=collections.Counter()
for z in all_zones:
 n=z.GetNetname()
 keep=((n=="GND") and (hit(rect(z),core) or hit(rect(z),power_window))) or ((n in special_nets) and (hit(rect(z),core) or hit(rect(z),power_window)))
 if keep: keep_zone_ids.add(id(z)); zone_counts[n]+=1
draw_counts=collections.Counter()
for d in all_drawings:
 if d.GetLayer()==pcbnew.Edge_Cuts:
  b.Remove(d); draw_counts["old_edge_removed"]+=1
 elif hit(rect(d),core) or hit(rect(d),power_window):
  d.Move(SHIFT); draw_counts["kept_local"]+=1
 else:
  b.Remove(d); draw_counts["removed_unrelated"]+=1
for i,t in enumerate(all_tracks):
 if i in keep_track_indices: t.Move(SHIFT)
 else: b.Remove(t)
for z in all_zones:
 z.UnFill()
 if id(z) in keep_zone_ids: z.Move(SHIFT)
 else: b.Remove(z)
fp_counts=collections.Counter()
for f in all_fps:
 if f.GetReference() in keep_refs: f.Move(SHIFT); fp_counts["kept"]+=1
 else: b.Remove(f); fp_counts["removed"]+=1
items=[f for f in all_fps if f.GetReference() in keep_refs]+[t for i,t in enumerate(all_tracks) if i in keep_track_indices]
bounds=[rect(x) for x in items]
geom=(min(x[0] for x in bounds),min(x[1] for x in bounds),max(x[2] for x in bounds),max(x[3] for x in bounds))
needed=(geom[0]-MARGIN_MM,geom[1]-MARGIN_MM,geom[2]+MARGIN_MM,geom[3]+MARGIN_MM)
outline=(min(0.0,needed[0]),min(0.0,needed[1]),max(120.0,needed[2]),max(80.0,needed[3]))
def add_edge(x1,y1,x2,y2):
 s=pcbnew.PCB_SHAPE(b); s.SetShape(pcbnew.SHAPE_T_SEGMENT); s.SetLayer(pcbnew.Edge_Cuts)
 s.SetStart(pcbnew.VECTOR2I(round(x1*1e6),round(y1*1e6))); s.SetEnd(pcbnew.VECTOR2I(round(x2*1e6),round(y2*1e6)))
 s.SetWidth(50000); b.Add(s)
x0,y0,x1,y1=outline
add_edge(x0,y0,x1,y0); add_edge(x1,y0,x1,y1); add_edge(x1,y1,x0,y1); add_edge(x0,y1,x0,y0)
# Zone refill deferred to KiCad CLI DRC.
pcbnew.SaveBoard(OUT,b)
if not os.path.exists(PRO): shutil.copy2(SRC_PRO,PRO)
vb=rect(fps["U1000"]); verified_core=(vb[0]-20,vb[1]-20,vb[2]+20,vb[3]+20)
verify={
 "source":REF,"output":OUT,"translation_mm":[28.0,63.0],
 "source_soc_package_bbox_mm":list(sb),"output_soc_package_bbox_mm":list(vb),
 "protected_margin_mm_each_side":20.0,"protected_region_output_mm":list(verified_core),
 "core_region_dimensions_mm":[verified_core[2]-verified_core[0],verified_core[3]-verified_core[1]],
 "copper_layers":b.GetCopperLayerCount(),"source_footprints":len(fps),
 "core_intersect_footprints":len(core_refs),"DDR_signal_nets":len(ddr_nets),
 "DDR_related_footprints":len(ddr_refs),"PMIC_nets_excluding_GND":len(pmic_nets),
 "PMIC_power_footprints_in_window":len(power_refs),"kept_footprints":len(b.GetFootprints()),
 "footprint_counts":dict(fp_counts),"kept_tracks_vias":len(b.GetTracks()),
 "track_selection_counts":dict(track_counts),"kept_zones":len(b.Zones()),
 "zone_counts":dict(zone_counts),"geometry_extents_mm":list(geom),
 "outline_clearance_margin_mm":MARGIN_MM,"new_outline_mm":[round(x,6) for x in outline],
 "new_board_dimensions_mm":[round(outline[2]-outline[0],6),round(outline[3]-outline[1],6)],
 "extensions_mm":{"left":round(-outline[0],6),"top":round(-outline[1],6),"right":round(outline[2]-120,6),"bottom":round(outline[3]-80,6)},
 "drawings":dict(draw_counts),"post_save_copper_layers":b.GetCopperLayerCount(),"pcb_sha256":sha(OUT)}
with open(REPORT,"w",encoding="utf-8") as f: json.dump(verify,f,indent=2)
print(json.dumps(verify,indent=2))
