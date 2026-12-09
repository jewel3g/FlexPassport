import pcbnew, json, os, collections
auth=r"E:\PCB_DESIGN\RK3588_FLEX_SOC\FlexPassport_Schematic_RevA_Audit\FlexPassport_RK3588_PCB_AUTHORITY_REV_B_WORKING\FlexPassport_RK3588_RevA.kicad_pcb"
t7=r"E:\PCB_DESIGN\FlexPassport_GitHub\engineering\120x80-core-power-routing-recovery-trial7\2026-12-08\FlexPassport_RK3588_120x80_CORE_POWER_TRIAL7.kicad_pcb"
A=pcbnew.LoadBoard(auth); B=pcbnew.LoadBoard(t7)
targets=["VDD_GPU_S0","VDD_NPU_S0","VDD_LOG_S0","VDD_CPU_LIT_S0","VDD_VDENC_S0"]
def scan(board):
    f={x.GetReference():(x.GetPosition().x,x.GetPosition().y,x.GetOrientationDegrees()) for x in board.GetFootprints()}
    d=collections.defaultdict(lambda:{"tracks":0,"vias":0,"segments":[]})
    for x in board.GetTracks():
        n=x.GetNetname()
        if isinstance(x,pcbnew.PCB_VIA):
            d[n]["vias"]+=1
            if n in targets: d[n]["segments"].append(["V",x.GetStart().x,x.GetStart().y,x.GetDrill()])
        else:
            d[n]["tracks"]+=1
            if n in targets: d[n]["segments"].append(["T",x.GetStart().x,x.GetStart().y,x.GetEnd().x,x.GetEnd().y,x.GetWidth(),x.GetLayer()])
    return f,d
fa,da=scan(A); fb,db=scan(B)
out={"authority":{"footprints":len(fa),"track_objects":len(A.GetTracks()),"zones":len(A.Zones())},"trial7":{"footprints":len(fb),"track_objects":len(B.GetTracks()),"zones":len(B.Zones())},"core_positions":{},"power":{}}
for r in ["U1000","U3800","U3801","U2200","L2001","C2001","C2002","R2001","U2201","U2202"]:
    if r in fa and r in fb: out["core_positions"][r]={"authority":fa[r],"trial7":fb[r],"delta":[fb[r][0]-fa[r][0],fb[r][1]-fa[r][1]]}
for n in targets:
    out["power"][n]={"authority_tracks":da[n]["tracks"],"authority_vias":da[n]["vias"],"trial7_tracks":db[n]["tracks"],"trial7_vias":db[n]["vias"],"authority_items":da[n]["segments"],"trial7_items":db[n]["segments"]}
p=os.path.join(os.path.dirname(t7),"TRIAL7_INITIAL_GEOMETRY_AUDIT.json")
with open(p,"w") as f: json.dump(out,f,indent=2)
print(json.dumps(out,indent=2))
