import pcbnew, os, shutil, json
src = r"E:\PCB_DESIGN\FlexPassport_GitHub\engineering\120x80-core-power-routing-recovery-trial7\2026-12-08\FlexPassport_RK3588_120x80_CORE_POWER_TRIAL7.kicad_pcb"
dst = r"E:\PCB_DESIGN\FlexPassport_GitHub\engineering\120x80-core-power-routing-recovery-trial7\2026-12-08\FlexPassport_RK3588_120x80_CORE_POWER_TRIAL7_UNPROTECTED.kicad_pcb"
report = r"E:\PCB_DESIGN\FlexPassport_GitHub\engineering\120x80-core-power-routing-recovery-trial7\2026-12-08\U1000_CORE_UNPROTECT_REPORT_2026-12-09.json"
# The reference SoC bbox is expanded by 20 mm, translated to the current Trial 7 U1000 placement.
xmin, ymin, xmax, ymax = -4.563602, 30.436398, 60.563602, 95.563602
def intersects(box):
    return not (pcbnew.ToMM(box.GetRight()) < xmin or pcbnew.ToMM(box.GetLeft()) > xmax or
                pcbnew.ToMM(box.GetBottom()) < ymin or pcbnew.ToMM(box.GetTop()) > ymax)
shutil.copy2(src, dst)
b = pcbnew.LoadBoard(dst)
counts = {"footprints_unlocked":0,"tracks_vias_unlocked":0,"drawings_unlocked":0,"zones_unlocked":0}
remain = []
for f in b.GetFootprints():
    if intersects(f.GetBoundingBox(False,False)) and f.IsLocked():
        f.SetLocked(False); counts["footprints_unlocked"] += 1
for t in b.GetTracks():
    if intersects(t.GetBoundingBox()) and t.IsLocked():
        t.SetLocked(False); counts["tracks_vias_unlocked"] += 1
for d in b.GetDrawings():
    try:
        box = d.GetBoundingBox()
        if intersects(box) and d.IsLocked():
            d.SetLocked(False); counts["drawings_unlocked"] += 1
    except Exception:
        pass
for z in b.Zones():
    if intersects(z.GetBoundingBox()) and z.IsLocked():
        z.SetLocked(False); counts["zones_unlocked"] += 1
# Verify no locked object remains intersecting the requested region.
for f in b.GetFootprints():
    if intersects(f.GetBoundingBox(False,False)) and f.IsLocked(): remain.append("FP:"+f.GetReference())
for t in b.GetTracks():
    if intersects(t.GetBoundingBox()) and t.IsLocked(): remain.append("TRACK:"+t.GetNetname())
for d in b.GetDrawings():
    try:
        if intersects(d.GetBoundingBox()) and d.IsLocked(): remain.append("DRAWING")
    except Exception: pass
for z in b.Zones():
    if intersects(z.GetBoundingBox()) and z.IsLocked(): remain.append("ZONE:"+z.GetNetname())
pcbnew.SaveBoard(dst,b)
result={"source":src,"output":dst,"operation":"clear KiCad object lock flags for objects whose bounding boxes intersect the translated RK3588 core region; no geometry or connectivity intentionally changed","region_mm":{"xmin":xmin,"ymin":ymin,"xmax":xmax,"ymax":ymax,"width":xmax-xmin,"height":ymax-ymin},"copper_layers":b.GetCopperLayerCount(),"counts":counts,"remaining_locked_objects_intersecting_region":remain,"output_bytes":os.path.getsize(dst)}
with open(report,"w",encoding="utf-8") as f: json.dump(result,f,indent=2)
print(json.dumps(result,indent=2))
