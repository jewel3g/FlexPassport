import pcbnew,json,math
b=pcbnew.LoadBoard(r"E:\PCB_DESIGN\FlexPassport_RK3588_Master_RevD_8L_SYNC_TRIAL\FlexPassport_RK3588_Master_RevD_8L_SYNC_TRIAL.kicad_pcb")
f=next(f for f in b.GetFootprints() if f.GetReference()=="U2200")
lib=pcbnew.FootprintLoad(r"E:\PCB_DESIGN\FlexPassport_Master_Engineering_Rev01\FlexPassport_Custom.pretty","ArtInChip_QFN-68-1EP_7x7mm_P0.35mm_EP5.49x5.49mm")
a={p.GetNumber():{"xy":[(p.GetPosition().x-f.GetPosition().x)/1e6,(p.GetPosition().y-f.GetPosition().y)/1e6],"size":[p.GetSize().x/1e6,p.GetSize().y/1e6]} for p in f.Pads()}
z={p.GetNumber():{"xy":[p.GetPosition().x/1e6,p.GetPosition().y/1e6],"size":[p.GetSize().x/1e6,p.GetSize().y/1e6]} for p in lib.Pads()}
common=set(a)&set(z); best={"match":-1}
for mir in [False,True]:
 for deg in [0,90,180,270]:
  c=math.cos(math.radians(deg)); s=math.sin(math.radians(deg)); ok=0
  for n in common:
   x,y=a[n]["xy"]
   if mir:x=-x
   tx=x*c-y*s; ty=x*s+y*c
   if abs(tx-z[n]["xy"][0])<0.001 and abs(ty-z[n]["xy"][1])<0.001:ok+=1
  if ok>best["match"]:best={"match":ok,"rotation":deg,"mirror_x":mir}
out={"board_ref":"U2200","board_pad_count":len(a),"custom_library_pad_count":len(z),"common":len(common),"board_only_pads":sorted(set(a)-set(z)),"library_only_pads":sorted(set(z)-set(a)),**best,"board_pad_sizes":sorted({tuple(round(v,5) for v in x["size"]) for x in a.values()}),"custom_pad_sizes":sorted({tuple(round(v,5) for v in x["size"]) for x in z.values()})}
print(json.dumps(out,indent=2))
