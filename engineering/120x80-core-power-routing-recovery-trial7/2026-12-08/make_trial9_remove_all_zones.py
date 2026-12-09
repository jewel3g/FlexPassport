import pcbnew, os, json, hashlib, shutil
base = r'E:\PCB_DESIGN\FlexPassport_GitHub\engineering\120x80-core-power-routing-recovery-trial7\2026-12-08'
src = os.path.join(base, 'FlexPassport_RK3588_CORE_DDR_POWER_TRIAL8_FINAL.kicad_pcb')
out = os.path.join(base, 'FlexPassport_RK3588_CORE_DDR_POWER_TRIAL9_NO_ZONES.kicad_pcb')
pro_src = os.path.join(base, 'FlexPassport_RK3588_CORE_DDR_POWER_TRIAL8_FINAL.kicad_pro')
pro_out = os.path.join(base, 'FlexPassport_RK3588_CORE_DDR_POWER_TRIAL9_NO_ZONES.kicad_pro')
b = pcbnew.LoadBoard(src)
counts_before = {'footprints': len(list(b.GetFootprints())), 'tracks_vias': len(list(b.GetTracks())), 'zones': len(list(b.Zones())), 'nets': len(list(b.GetNetInfo().NetsByName().items())), 'copper_layers': b.GetCopperLayerCount()}
zone_list = list(b.Zones())
for z in zone_list:
    b.Remove(z)
pcbnew.SaveBoard(out, b)
shutil.copy2(pro_src, pro_out)
b2 = pcbnew.LoadBoard(out)
counts_after = {'footprints': len(list(b2.GetFootprints())), 'tracks_vias': len(list(b2.GetTracks())), 'zones': len(list(b2.Zones())), 'nets': len(list(b2.GetNetInfo().NetsByName().items())), 'copper_layers': b2.GetCopperLayerCount()}
report = {'source':src,'output':out,'zones_removed':len(zone_list),'before':counts_before,'after':counts_after,'pcb_sha256':hashlib.sha256(open(out,'rb').read()).hexdigest(),'note':'All copper zones removed on every copper layer. Footprints, tracks/vias and net definitions retained; zone-based copper connectivity is intentionally removed.'}
with open(os.path.join(base,'TRIAL9_NO_ZONES_REPORT.json'),'w') as f: json.dump(report,f,indent=2)
print(json.dumps(report,indent=2))
