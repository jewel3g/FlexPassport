import pcbnew, json, csv, os, hashlib, collections
BASE=r"E:\PCB_DESIGN\RK3588_FLEX_SOC\FlexPassport_Schematic_RevA_Audit\FlexPassport_RK3588_PCB_AUTHORITY_REV_B_WORKING"
TRIAL=os.path.join(BASE,"FlexPassport_RK3588_RevB_PERIPHERAL_RECOVERY_TRIAL3.kicad_pcb")
AUTH=os.path.join(BASE,"FlexPassport_RK3588_RevA.kicad_pcb")
OUT=os.path.join(BASE,"CONNECTIVITY_PLACEMENT_INPUT_TRIAL3.json")
CSV=os.path.join(BASE,"CONNECTIVITY_PAD_ENDPOINTS_TRIAL3.csv")
CORE={"U1000","U3800","U3801","U2200"}
def xy(p): return [round(pcbnew.ToMM(p.x),5),round(pcbnew.ToMM(p.y),5)]
def bb(b): return [round(pcbnew.ToMM(b.GetLeft()),5),round(pcbnew.ToMM(b.GetTop()),5),round(pcbnew.ToMM(b.GetRight()),5),round(pcbnew.ToMM(b.GetBottom()),5)]
def side(layer): return "F" if layer==pcbnew.F_Cu else ("B" if layer==pcbnew.B_Cu else str(layer))
def netname(x):
    try:return x.GetNetname()
    except:return ""
b=pcbnew.LoadBoard(TRIAL); a=pcbnew.LoadBoard(AUTH)
fps={f.GetReference():f for f in b.GetFootprints()}
afps={f.GetReference():f for f in a.GetFootprints()}
pads=[]; netpads=collections.defaultdict(list); fpdata=[]
for ref,f in fps.items():
    s=side(f.GetLayer())
    fpdata.append({"ref":ref,"value":f.GetValue(),"footprint":f.GetFPIDAsString(),"side":s,"xy":xy(f.GetPosition()),"rotation":round(f.GetOrientationDegrees(),3),"bbox":bb(f.GetBoundingBox(False,False)),"courtyard":None,"dnp":bool(f.IsDNP())})
    for p in f.Pads():
        n=netname(p)
        d={"ref":ref,"pad":p.GetNumber(),"net":n,"xy":xy(p.GetPosition()),"side":side(p.GetLayer()),"layers":[str(i) for i in range(64) if p.GetLayerSet().Contains(i)],"size":[round(pcbnew.ToMM(p.GetSize().x),5),round(pcbnew.ToMM(p.GetSize().y),5)],"shape":str(p.GetShape()),"type":str(p.GetAttribute())}
        pads.append(d)
        if n:netpads[n].append(d)
tracks=[]; routed=collections.defaultdict(list); vias=[]
for t in b.GetTracks():
    n=netname(t); isvia=isinstance(t,pcbnew.PCB_VIA)
    width=pcbnew.ToMM(t.GetWidth(pcbnew.F_Cu)) if isvia else pcbnew.ToMM(t.GetWidth())
    d={"net":n,"start":xy(t.GetStart()),"end":xy(t.GetEnd()),"layer":str(t.GetLayerName()),"width_mm":round(width,5),"via":isvia}
    tracks.append(d)
    if n:
        routed[n].append(d)
        if isvia:vias.append(d)
zones=[]
for z in b.Zones():
    zones.append({"net":z.GetNetname(),"layer":str(z.GetLayerName()),"bbox":bb(z.GetBoundingBox())})
edges=[]
for d in b.GetDrawings():
    if d.GetLayer()==pcbnew.Edge_Cuts:
        edges.append({"start":xy(d.GetStart()),"end":xy(d.GetEnd()),"shape":str(d.GetShape()),"width":round(pcbnew.ToMM(d.GetWidth()),5)})
core=[]
for ref in sorted(CORE):
    x=afps.get(ref); y=fps.get(ref)
    if not x or not y: core.append({"ref":ref,"status":"missing"}); continue
    core.append({"ref":ref,"same_position":x.GetPosition()==y.GetPosition(),"same_rotation":x.GetOrientationDegrees()==y.GetOrientationDegrees(),"same_pad_nets":{p.GetNumber():p.GetNetname() for p in x.Pads()}=={p.GetNumber():p.GetNetname() for p in y.Pads()},"position":xy(y.GetPosition()),"rotation":y.GetOrientationDegrees()})
# DNP peripheral refs are present but not eligible for optimization unless active; optimize added active refs only.
authority_refs=set(afps)
peripherals=[f for f in b.GetFootprints() if f.GetReference() not in authority_refs]
eligible=[f.GetReference() for f in peripherals if not f.IsDNP()]
# Existing routed nets as usable anchors; count pads with tracks and net endpoint geometry.
net_summary=[]
for n,ps in netpads.items():
    ts=routed.get(n,[])
    net_summary.append({"net":n,"pad_count":len(ps),"routed_segments":len(ts),"via_count":sum(1 for t in ts if t["via"]),"pad_refs":sorted(set(p["ref"] for p in ps))})
result={"board":TRIAL,"authority":AUTH,"board_hash":hashlib.sha256(open(TRIAL,"rb").read()).hexdigest(),"footprint_count":len(fps),"pad_count":len(pads),"track_segment_count":len(tracks),"via_count":len(vias),"zone_count":len(zones),"edge_segment_count":len(edges),"outline_bbox":bb(b.GetBoardEdgesBoundingBox()),"core_check":core,"peripheral_refs":[f.GetReference() for f in peripherals],"eligible_active_peripheral_refs":eligible,"footprints":fpdata,"pads":pads,"tracks":tracks,"vias":vias,"zones":zones,"edges":edges,"nets":net_summary}
json.dump(result,open(OUT,"w",encoding="utf-8"),indent=2)
with open(CSV,"w",newline="",encoding="utf-8") as f:
    w=csv.DictWriter(f,fieldnames=["ref","pad","net","x_mm","y_mm","side","size_x_mm","size_y_mm","shape","type","routed_segment_count","via_count"]);w.writeheader()
    for p in pads:
        ts=routed.get(p["net"],[])
        w.writerow({"ref":p["ref"],"pad":p["pad"],"net":p["net"],"x_mm":p["xy"][0],"y_mm":p["xy"][1],"side":p["side"],"size_x_mm":p["size"][0],"size_y_mm":p["size"][1],"shape":p["shape"],"type":p["type"],"routed_segment_count":len(ts),"via_count":sum(1 for t in ts if t["via"])})
print("FOOTPRINTS",len(fps),"PADS",len(pads),"TRACKS",len(tracks),"VIAS",len(vias),"ZONES",len(zones),"EDGES",len(edges))
print("CORE",json.dumps(core))
print("PERIPHERAL",len(peripherals),"ACTIVE_NEW",len(eligible),eligible)
print("ROUTED_NETS",sum(1 for n in netpads if routed.get(n)),"TOTAL_NETS",len(netpads))
print("NETS_WITH_MULTIPLE_PADS_AND_ROUTING",sum(1 for n,ps in netpads.items() if len(ps)>1 and routed.get(n)))
print("OUTPUT",OUT)
