import sys
sys.path.insert(0, r'C:\Program Files\KiCad\10.0\bin')
import pcbnew, xml.etree.ElementTree as ET, collections, json
ROOT = r"E:\PCB_DESIGN\FlexPassport_GitHub_RevD_PUBLISH\engineering\FlexPassport_RK3588_Master_RevE_8L_CONTROLLED_SOURCE_RECONSTRUCTION_TRIAL"
BASE = "FlexPassport_RK3588_Master_RevE_8L_CONTROLLED_SOURCE_RECONSTRUCTION_TRIAL"
board = pcbnew.LoadBoard(ROOT + "\\" + BASE + ".kicad_pcb")
xml = ET.parse(ROOT + r"\_evidence\MASTER_BASELINE_NETLIST_FRESH.xml").getroot()
mapping = {"U1000":"U28","U2200":"U27","U3800":"U29","U3801":"U30"}
fps = {f.GetReference():f for f in board.GetFootprints()}
bnet = collections.defaultdict(set)
for f in board.GetFootprints():
    for pad in f.Pads():
        if pad.GetNetname():
            bnet[pad.GetNetname()].add((f.GetReference(), pad.GetNumber()))
snet = {}
for net in xml.findall("./nets/net"):
    snet[net.get("name")] = {(n.get("ref"), n.get("pin")) for n in net.findall("node")}
snet_by_pin = {}
for name, eps in snet.items():
    for ep in eps:
        snet_by_pin[ep] = (name, eps)
out = {}
for br, sr in mapping.items():
    f = fps[br]
    comp = xml.find(f"./components/comp[@ref='{sr}']")
    schpins = {}
    for net in xml.findall("./nets/net"):
        for n in net.findall("node"):
            if n.get("ref") == sr:
                schpins[n.get("pin")] = (net.get("name"), {(z.get("ref"),z.get("pin")) for z in net.findall("node")})
    bpads = {p.GetNumber():p for p in f.Pads()}
    rows=[]
    for pn in sorted(set(bpads)|set(schpins)):
        pad=bpads.get(pn); bn=pad.GetNetname() if pad else None
        be={(mapping.get(r,r),p) for r,p in bnet.get(bn,set())} if bn else set()
        sn=schpins.get(pn)
        se=sn[1] if sn else set()
        rows.append({"pin":pn,"board_net":bn,"schematic_net":sn[0] if sn else None,"endpoint_exact":bool(bn and sn and be==se),"board_endpoint_count":len(be),"schematic_endpoint_count":len(se),"board_only":sorted(be-se)[:8],"schematic_only":sorted(se-be)[:8]})
    exact=sum(x["endpoint_exact"] for x in rows)
    out[br]={"schematic_ref":sr,"board_value":f.GetValue(),"schematic_value":comp.findtext("value") if comp is not None else None,"board_pad_count":len(bpads),"schematic_pin_count":len(schpins),"pad_number_sets_equal":set(bpads)==set(schpins),"exact_endpoint_pins":exact,"total_pin_numbers":len(set(bpads)|set(schpins)),"path_before":f.GetPath().AsString(),"pin_results":rows}
    print(json.dumps({k:v for k,v in out[br].items() if k!="pin_results"},indent=2))
    print("PIN_ENDPOINT_EXACT",exact,"/",len(rows))
    print("MISMATCHES",[x for x in rows if not x["endpoint_exact"]][:12])
open(ROOT+r"\_evidence\CUSTOM_CORE_CORRESPONDENCE_AUDIT.json","w",encoding="utf-8").write(json.dumps(out,indent=2))
