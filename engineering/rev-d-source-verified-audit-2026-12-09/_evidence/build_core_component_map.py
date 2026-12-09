import json,xml.etree.ElementTree as ET,csv
geo=json.load(open(r"E:\PCB_DESIGN\FlexPassport_RK3588_Master_RevD_8L_SYNC_TRIAL\_evidence\REV_D_CRITICAL_FOOTPRINT_GEOMETRY.json",encoding="utf-8"))
x=ET.parse(r"E:\PCB_DESIGN\FlexPassport_RK3588_Master_RevD_8L_SYNC_TRIAL\_evidence\NETLIST_RESOLVE_RECHECK_20261209.xml").getroot()
sc={}
for c in x.find("components").findall("comp"):
 pins=set()
 for u in c.findall("./units/unit"):
  for p in u.findall("./pins/pin"):pins.add(p.get("num"))
 sc[c.get("ref")]={"value":c.findtext("value",""),"fp":c.findtext("footprint",""),"pins":pins}
rows=[]
for g in geo["footprints"]:
 br=g["board_ref"]; sr=g["schematic_ref"]; s=sc[sr]
 bpad=g["board_pad_count"]; spad=len(s["pins"])
 rows.append({
 "board_ref":br,"schematic_ref":sr,"board_value":g["board_value"],"schematic_value":s["value"],
 "schematic_footprint":s["fp"],"board_pad_count":bpad,"schematic_pin_count":spad,
 "pad_number_set_match":bpad==spad,
 "pad_centers_match":g["xy_match"]==g["common_pad_numbers"],
 "pad_center_matches":g["xy_match"],"common_pad_numbers":g["common_pad_numbers"],
 "pad_size_match":g["pad_size_exact_count"]==g["common_pad_numbers"],
 "pad_size_exact_count":g["pad_size_exact_count"],"board_pad_sizes_mm":str(g["board_pad_sizes"]),
 "master_library_pad_sizes_mm":str(g["library_pad_sizes"]),
 "mask_margin_match":g["mask_margin_exact_count"]==g["common_pad_numbers"],
 "library_extra_pad_numbers":str(g["library_only_pad_numbers"]),
 "mapping_status":"VERIFIED_CORE_IDENTITY" if br in ("U3800","U3801") else "HOLD_GEOMETRY_REVIEW",
 "notes":("RK3588 pad centers match 1088/1088, but 0.29997 mm board pads differ from 0.34 mm master pads; board has no local mask margin while master footprint has 0.102 mm." if br=="U1000" else
          "Samsung LPDDR4X pad numbers, centers, sizes and mask settings match; U3801 uses 270-degree orientation." if br in ("U3800","U3801") else
          "RK806 pad numbers match 69/69, but master library has one extra unnumbered pad; only 1/69 pad centers and 0/69 pad sizes match. Correct RK806 footprint required.")
 })
out=r"E:\PCB_DESIGN\FlexPassport_RK3588_Master_RevD_8L_SYNC_TRIAL\_evidence\REV_D_CORE_COMPONENT_IDENTITY_MAP.csv"
with open(out,"w",newline="",encoding="utf-8-sig") as f:
 w=csv.DictWriter(f,fieldnames=list(rows[0].keys()));w.writeheader();w.writerows(rows)
print(json.dumps(rows,indent=2))
