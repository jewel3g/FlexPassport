import json,os,collections,math
P=r"E:\PCB_DESIGN\RK3588_FLEX_SOC\FlexPassport_Schematic_RevA_Audit\FlexPassport_RK3588_PCB_AUTHORITY_REV_B_WORKING"
d=json.load(open(os.path.join(P,"CONNECTIVITY_PLACEMENT_INPUT_TRIAL3.json"),encoding="utf-8"))
active=d["eligible_active_peripheral_refs"]
nets={n["net"]:n for n in d["nets"]}
tracks=collections.defaultdict(list)
for t in d["tracks"]:
    if t["net"]: tracks[t["net"]].append(t)
pads=collections.defaultdict(list)
for p in d["pads"]:
    if p["net"]: pads[p["ref"]].append(p)
for ref in active:
    print("\n",ref)
    for p in pads[ref]:
        n=p["net"]; ts=tracks[n]
        if not ts: continue
        x,y=p["xy"]
        near=[]
        for t in ts:
            for q in (t["start"],t["end"]):
                dist=math.hypot(x-q[0],y-q[1])
                near.append((dist,q,t["layer"],t["via"]))
        near.sort(key=lambda z:z[0])
        print(" pad",p["pad"],"net",n,"padxy",p["xy"],"tracks",len(ts),"nearest",[(round(x[0],2),x[1],x[2],x[3]) for x in near[:2]])
