import json,csv,os
root=r"E:\PCB_DESIGN\FlexPassport_RK3588_Master_RevD_8L_SYNC_TRIAL"; ev=os.path.join(root,"_evidence")
def load(n):
 b=open(os.path.join(ev,n),"rb").read()
 enc="utf-16" if b.startswith((b"\xff\xfe",b"\xfe\xff")) else "utf-8-sig"
 return json.loads(b.decode(enc))
src=load("REV_D_CONFLICT_CONNECTIVITY_VERIFIED.json"); cands=load("REV_D_NET_CONFLICT_IDENTITY_CANDIDATES.json")
protected={"C1201","C1202","R1201","R1202","R1203","R1204","R1205"}; rows=[]
for x in src["pads"]:
 if x["ref"] in protected:
  rows.append({"reference":x["ref"],"pad":x["pad"],"board_net":x["board_net"],"schematic_net":x["schematic_net"],"board_value":x["board_value"],"schematic_value":x["schematic_value"],"connected_pad_count":x["connected_pad_count"],"external_connected_pad_count":x["external_connected_pad_count"],"connected_track_count":x["connected_track_count"],"connected_zone_count":x["connected_zone_count"],"disposition":"PROTECTED_NO_RELABEL_NO_PAD_NET_CHANGE_NO_FOOTPRINT_REPLACEMENT"})
groups={}
for x in cands:
 ref=x["board_ref"]
 if ref in protected: continue
 cs=x.get("alternative_identity_candidates",[]); scores=[z.get("score") for z in cs]
 unique=bool(cs) and scores.count(max(scores))==1
 v=groups.setdefault(ref,{"pad_records":0,"unique_best_candidate_records":0,"ambiguous_candidate_records":0,"same_ref_value":x.get("same_ref_schematic",{}).get("value"),"board_value":x.get("board_value")})
 v["pad_records"]+=1
 if unique:v["unique_best_candidate_records"]+=1
 else:v["ambiguous_candidate_records"]+=1
report={"date":"2026-12-10","protected_references":sorted(protected),"protected_reference_count":len(protected),"protected_pad_record_count":len(rows),"protected_pad_records":rows,"protected_policy":"Freeze the enumerated references and all their pad-net assignments, footprint identity, and connected copper. No net relabelling, pad net changes, footprint replacement, reference remapping, or schematic-to-PCB update is allowed for these references during this phase.","remaining_identity_review":{"reference_count":len(groups),"pad_record_count":sum(v["pad_records"] for v in groups.values()),"references":groups,"automatically_approved_remaps":0,"reason":"No schematic-instance UUID/path linkage exists for affected board footprints. Candidate score ties are not physical identity proof. No remaining component may be remapped from this evidence alone."},"board_sha256_before_after":"fc33e8a100ecf04f8eda362e7494b9465bb34a5b53d53803eb87450e5302e966","board_or_schematic_modified":False}
out=os.path.join(ev,"REV_D_PROTECTED_DDR_REFERENCE_REGISTER_2026-12-10.json"); json.dump(report,open(out,"w",encoding="utf-8"),indent=2)
csvp=os.path.join(ev,"REV_D_REMAINING_IDENTITY_REVIEW_2026-12-10.csv")
with open(csvp,"w",newline="",encoding="utf-8-sig") as f:
 w=csv.writer(f); w.writerow(["reference","pad_records","board_value","same_ref_schematic_value","unique_best_candidate_records","ambiguous_candidate_records","disposition"])
 for ref,v in sorted(groups.items()):w.writerow([ref,v["pad_records"],v["board_value"],v["same_ref_value"],v["unique_best_candidate_records"],v["ambiguous_candidate_records"],"HOLD_NO_PROVEN_IDENTITY"])
print(json.dumps({"register":out,"protected_refs":len(protected),"protected_pad_records":len(rows),"remaining_refs":len(groups),"remaining_pad_records":sum(v["pad_records"] for v in groups.values()),"remaining_unique_best_records":sum(v["unique_best_candidate_records"] for v in groups.values()),"remaining_ambiguous_records":sum(v["ambiguous_candidate_records"] for v in groups.values()),"csv":csvp},indent=2))
