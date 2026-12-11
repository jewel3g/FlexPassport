import os,csv,json,xml.etree.ElementTree as ET,collections
R=r'E:\PCB_DESIGN\FlexPassport_GitHub_RevD_PUBLISH\engineering\FlexPassport_RK3588_Master_RevE_8L_CONTROLLED_SOURCE_RECONSTRUCTION_TRIAL';E=R+r'\_evidence'
boardref=list(csv.DictReader(open(E+r'\CROSSREF_597_BOARD_TO_ROCKCHIP_PCB_20261211.csv',encoding='utf-8-sig')))
recon=list(csv.DictReader(open(E+r'\CROSSREF_CURRENT_COMPONENT_RECONCILIATION_20261211.csv',encoding='utf-8-sig')))
pads=list(csv.DictReader(open(E+r'\CROSSREF_CURRENT_PCB_PAD_INVENTORY_20261211.csv',encoding='utf-8-sig')))
x=ET.parse(E+r'\CROSSREF_CURRENT_NETLIST_20261211.xml').getroot();sch={c.get('ref'):{'value':c.findtext('value',''),'footprint':c.findtext('footprint',''),'tstamps':c.findtext('tstamps',''),'pins':{}} for c in x.findall('./components/comp')}
for n in x.findall('./nets/net'):
 for z in n.findall('node'):
  if z.get('ref') in sch:sch[z.get('ref')]['pins'][z.get('pin')]=n.get('name')
P=collections.defaultdict(dict)
for z in pads:
 if z['pad'] and z['net']:P[z['reference']][z['pad']]=z['net']
# direct UUID mapping: PCB instance path's leaf UUID -> schematic symbol tstamp
uuid_to_refs=collections.defaultdict(list)
for sr,s in sch.items():
 for u in s['tstamps'].replace('/',' ').replace(',',' ').split():
  if u:uuid_to_refs[u].append(sr)
def nv(v):return v.strip().replace('μ','u').replace('µ','u').replace('Ω','R').split()[0].lower() if v.strip() else ''
def nn(v):return v[3:] if v.startswith('RK_') else v
# Topology candidates: normalized values + normalized net signatures; R/C/L allow pin swap.
cands={}
for b in boardref:
 br=b['pcb_reference'];bp=P[br];bv=nv(b['pcb_value']);typ=br[0];ls=[]
 for sr,s in sch.items():
  if nv(s['value'])!=bv:continue
  sp={k:nn(v) for k,v in s['pins'].items() if v};bpn={k:nn(v) for k,v in bp.items()}
  if len(bpn)<2 or len(sp)<2:continue
  if typ in 'CRL' and len(bpn)==2 and len(sp)==2:ok=sorted(bpn.values())==sorted(sp.values())
  else:
   cm=set(bpn)&set(sp);ok=len(cm)>=2 and len(cm)==min(len(bpn),len(sp)) and all(bpn[k]==sp[k] for k in cm)
  if ok:ls.append(sr)
 cands[br]=ls
rev=collections.defaultdict(list)
for br,ls in cands.items():
 for sr in ls:rev[sr].append(br)
recby={z['reference']:z for z in recon}
rows=[]
for b in boardref:
 br=b['pcb_reference'];standard=b['identity_status']=='IDENTITY_VERIFIED_REFERENCE_VALUE_GEOMETRY';r=recby[br];path=b['pcb_path'];uu=[u for u in path.split('/') if u];hits=uuid_to_refs.get(uu[-1],[]) if uu else [];uuid=hits[0] if len(hits)==1 else ''
 same=bool(r['schematic_reference_present']);same_exact=same and int(r['pad_pairs_compared'])>0 and int(r['pad_net_differences'].count('net_match'))==0 and int(r['pad_net_matches'])==int(r['pad_pairs_compared'])
 # CSV pad_net_differences string is a list of dicts; compare counts instead of string parsing.
 same_exact=same and int(r['pad_pairs_compared'])>0 and int(r['pad_net_matches'])==int(r['pad_pairs_compared'])
 ls=cands.get(br,[]);reverse_count=len(rev[ls[0]]) if len(ls)==1 else 0
 if uuid:status='UUID_CONFIRMED';latest_ref=uuid
 elif same_exact:status='SAME_REF_ELECTRICAL_MATCH';latest_ref=br
 elif len(ls)==1 and reverse_count==1:status='TOPOLOGY_UNIQUE_MATCH';latest_ref=ls[0]
 elif len(ls)==1 and reverse_count>1:status='TARGET_COLLISION';latest_ref=ls[0]
 elif len(ls)>1:status='AMBIGUOUS_TOPOLOGY_GROUP';latest_ref=''
 elif same:status='SAME_REF_ELECTRICAL_CONFLICT';latest_ref=br
 else:status='NO_CANDIDATE';latest_ref=''
 target_collision=bool(latest_ref and latest_ref!=br and br in sch)
 safe=standard and status in ('UUID_CONFIRMED','TOPOLOGY_UNIQUE_MATCH') and not target_collision
 rows.append({'pcb_reference':br,'pcb_value':b['pcb_value'],'device_type':b['device_type'],'pcb_x_mm':b['pcb_x_mm'],'pcb_y_mm':b['pcb_y_mm'],'pcb_rotation_deg':b['pcb_rotation_deg'],'pcb_pad_count':b['pad_count'],'rockchip_standard_reference':br if standard else '', 'rockchip_identity_verified':standard,'rockchip_pad_net_mismatches':b['pad_net_mismatches'],'rockchip_pad_net_mismatch_details':b['pad_net_mismatch_details'],'latest_same_ref_present':same,'latest_same_ref_value':r['schematic_value'],'latest_same_ref_pad_net_matches':r['pad_net_matches'],'latest_same_ref_pad_net_compared':r['pad_pairs_compared'],'latest_same_ref_pad_net_differences':r['pad_net_differences'],'latest_uuid_mapped_ref':uuid,'latest_topology_candidate_refs':';'.join(ls),'latest_topology_candidate_count':len(ls),'candidate_reverse_count':reverse_count,'latest_schematic_mapping_status':status,'latest_schematic_ref_candidate':latest_ref,'standard_ref_collision_in_latest_schematic':target_collision,'safe_to_renumber_latest_schematic':safe})
base=E+r'\CROSSREF_597_VERIFIED_STANDARD_REF_TO_LATEST_SCHEMATIC_20261211'
with open(base+'.csv','w',newline='',encoding='utf-8-sig') as f:
 w=csv.DictWriter(f,fieldnames=list(rows[0]));w.writeheader();w.writerows(rows)
counts=collections.Counter(x['latest_schematic_mapping_status'] for x in rows)
summary={'live_pcb_sha256':'7ae8ecc628f995db7e7e11fdc045936b881f02ed0ba3a7950fcfef77622f925d','live_pcb_footprints':len(rows),'rockchip_standard_reference_verified':sum(x['rockchip_identity_verified'] for x in rows),'rockchip_pad_net_mismatches_total':sum(int(x['rockchip_pad_net_mismatches']) for x in rows),'latest_schematic_components':len(sch),'latest_mapping_status_counts':dict(counts),'latest_mapping_unique_total':sum(counts[k] for k in ['UUID_CONFIRMED','SAME_REF_ELECTRICAL_MATCH','TOPOLOGY_UNIQUE_MATCH']),'safe_to_renumber_latest_schematic':sum(x['safe_to_renumber_latest_schematic'] for x in rows),'unresolved_same_ref_conflicts':sum(x['latest_schematic_mapping_status']=='SAME_REF_ELECTRICAL_CONFLICT' for x in rows),'ambiguous_topology_groups':sum(x['latest_schematic_mapping_status']=='AMBIGUOUS_TOPOLOGY_GROUP' for x in rows),'no_candidate':sum(x['latest_schematic_mapping_status']=='NO_CANDIDATE' for x in rows),'live_board_modified':False}
json.dump({'summary':summary,'rows':rows},open(base+'.json','w',encoding='utf-8'),indent=2)
md=['# Verified standard-reference cross-reference — RevE','',f"Live PCB SHA-256: `{summary['live_pcb_sha256']}`",'',f"- Live PCB footprints: {len(rows)}",f"- Standard Rockchip reference identities verified by reference/value/pad geometry: {summary['rockchip_standard_reference_verified']}",f"- Latest schematic mapping unique: {summary['latest_mapping_unique_total']}",f"- UUID-confirmed: {counts['UUID_CONFIRMED']}",f"- Same-reference electrical matches: {counts['SAME_REF_ELECTRICAL_MATCH']}",f"- Unique topology/value matches: {counts['TOPOLOGY_UNIQUE_MATCH']}",f"- Safe-to-renumber latest schematic without an existing-reference collision: {summary['safe_to_renumber_latest_schematic']}",f"- Ambiguous topology groups: {counts['AMBIGUOUS_TOPOLOGY_GROUP']}",f"- Same-reference electrical conflicts: {counts['SAME_REF_ELECTRICAL_CONFLICT']}",f"- No candidate: {counts['NO_CANDIDATE']}",'','## Disposition','','Only exact reference/value/pad-geometry matches are marked as standard Rockchip identities. Electrical differences to the Rockchip board are recorded per pad. Latest schematic references are mapped only through exact UUID, exact same-reference pad-net identity, or a unique one-to-one normalized value/net topology match. All ambiguous and conflicting cases remain HOLD. No live PCB or schematic was modified.']
open(base+'.md','w',encoding='utf-8').write('\n'.join(md)+'\n')
print(json.dumps(summary,indent=2))
print('SAFE RENUMBER LIST',[(x['latest_schematic_ref_candidate'],x['rockchip_standard_reference']) for x in rows if x['safe_to_renumber_latest_schematic']])
