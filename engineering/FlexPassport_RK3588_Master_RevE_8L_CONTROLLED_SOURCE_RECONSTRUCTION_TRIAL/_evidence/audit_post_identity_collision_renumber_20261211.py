import os,csv,json,xml.etree.ElementTree as ET,collections
R=r'E:\PCB_DESIGN\FlexPassport_GitHub_RevD_PUBLISH\engineering\FlexPassport_RK3588_Master_RevE_8L_CONTROLLED_SOURCE_RECONSTRUCTION_TRIAL';E=R+r'\_evidence'
board=list(csv.DictReader(open(E+r'\CROSSREF_597_BOARD_TO_ROCKCHIP_PCB_20261211.csv',encoding='utf-8-sig')))
pads=list(csv.DictReader(open(E+r'\CROSSREF_CURRENT_PCB_PAD_INVENTORY_20261211.csv',encoding='utf-8-sig')))
x=ET.parse(E+r'\CROSSREF_POST_IDENTITY_COLLISION_RENUMBER_NETLIST_20261211.xml').getroot();sch={c.get('ref'):{'value':c.findtext('value',''),'footprint':c.findtext('footprint',''),'tstamps':c.findtext('tstamps',''),'pins':{}} for c in x.findall('./components/comp')}
for n in x.findall('./nets/net'):
 for z in n.findall('node'):
  if z.get('ref') in sch:sch[z.get('ref')]['pins'][z.get('pin')]=n.get('name')
P=collections.defaultdict(dict)
for z in pads:
 if z['pad'] and z['net']:P[z['reference']][z['pad']]=z['net']
def nn(v):
 if v.startswith('RK_'):v=v[3:]
 return v
def nv(v):return v.strip().replace('μ','u').replace('µ','u').replace('Ω','R').split()[0].lower() if v.strip() else ''
rows=[]
for b in board:
 ref=b['pcb_reference'];s=sch.get(ref);bp=P[ref];
 if not s:
  rows.append({'pcb_reference':ref,'pcb_value':b['pcb_value'],'rockchip_standard_reference':ref if b['identity_status']=='IDENTITY_VERIFIED_REFERENCE_VALUE_GEOMETRY' else '', 'rockchip_identity_verified':b['identity_status']=='IDENTITY_VERIFIED_REFERENCE_VALUE_GEOMETRY','latest_schematic_present':False,'latest_schematic_value':'','value_match':False,'pad_count_match':False,'pad_nets_compared':0,'pad_net_matches':0,'pad_net_mismatches':0,'electrical_status':'NO_LATEST_SCHEMATIC_REFERENCE_MATCH','mismatch_details':'[]'});continue
 sp={k:v for k,v in s['pins'].items() if v and not v.startswith('unconnected-(')};bpn={k:v for k,v in bp.items() if v}
 typ=ref[0];details=[];matches=0;compared=0
 if typ in 'CRL' and len(bpn)==2 and len(sp)==2:
  compared=2
  if sorted(nn(v) for v in bpn.values())==sorted(nn(v) for v in sp.values()):matches=2
  else:
   for k in set(bpn)|set(sp):
    if k not in bpn or k not in sp or nn(bpn[k])!=nn(sp[k]):details.append({'pad':k,'pcb_net':bpn.get(k,''),'schematic_net':sp.get(k,'')})
 else:
  for k in sorted(set(bpn)|set(sp)):
   if k in bpn and k in sp:
    compared+=1
    if nn(bpn[k])==nn(sp[k]):matches+=1
    else:details.append({'pad':k,'pcb_net':bpn[k],'schematic_net':sp[k]})
   else:details.append({'pad':k,'pcb_net':bpn.get(k,''),'schematic_net':sp.get(k,'')})
 val=nv(b['pcb_value'])==nv(s['value'])
 padcount=len(bpn)==len(sp)
 if compared and matches==compared and not details:status='ELECTRICAL_MATCH'
 elif typ in 'CRL' and len(bpn)==2 and len(sp)==2 and matches==2:status='PASSIVE_PIN_SWAP_ELECTRICALLY_EQUIVALENT'
 else:status='ELECTRICAL_MISMATCH'
 rows.append({'pcb_reference':ref,'pcb_value':b['pcb_value'],'rockchip_standard_reference':ref if b['identity_status']=='IDENTITY_VERIFIED_REFERENCE_VALUE_GEOMETRY' else '', 'rockchip_identity_verified':b['identity_status']=='IDENTITY_VERIFIED_REFERENCE_VALUE_GEOMETRY','latest_schematic_present':True,'latest_schematic_value':s['value'],'value_match':val,'pad_count_match':padcount,'pad_nets_compared':compared,'pad_net_matches':matches,'pad_net_mismatches':len(details),'electrical_status':status,'mismatch_details':json.dumps(details,separators=(',',':'))})
counts=collections.Counter(z['electrical_status'] for z in rows)
summary={'live_pcb_footprints':len(rows),'latest_schematic_components':len(sch),'exact_reference_overlap_after_renumber':sum(z['latest_schematic_present'] for z in rows),'standard_reference_identity_verified':sum(z['rockchip_identity_verified'] for z in rows),'same_ref_electrical_match':counts['ELECTRICAL_MATCH'],'same_ref_passive_pin_swap_equivalent':counts['PASSIVE_PIN_SWAP_ELECTRICALLY_EQUIVALENT'],'same_ref_electrical_mismatch':counts['ELECTRICAL_MISMATCH'],'no_latest_schematic_reference_match':counts['NO_LATEST_SCHEMATIC_REFERENCE_MATCH'],'value_mismatch_among_overlaps':sum(z['latest_schematic_present'] and not z['value_match'] for z in rows),'electrical_status_counts':dict(counts),'live_pcb_modified':False}
base=E+r'\CROSSREF_POST_IDENTITY_COLLISION_BOARD_TO_SCHEMATIC_20261211'
with open(base+'.csv','w',newline='',encoding='utf-8-sig') as f:
 w=csv.DictWriter(f,fieldnames=list(rows[0]));w.writeheader();w.writerows(rows)
json.dump({'summary':summary,'rows':rows},open(base+'.json','w',encoding='utf-8'),indent=2)
print(json.dumps(summary,indent=2))
print('MISMATCHES:')
for z in rows:
 if z['electrical_status']=='ELECTRICAL_MISMATCH' and z['latest_schematic_present']:print(z['pcb_reference'],z['pcb_value'],'->',z['latest_schematic_value'],'value_match',z['value_match'],'nets',z['mismatch_details'][:400])

