import os,re,json,csv,collections,gzip
ROOT=r'E:\PCB_DESIGN\FlexPassport_RK3588_Master_RevE_8L_CONTROLLED_SOURCE_RECONSTRUCTION_TRIAL'
EV=ROOT+r'\_evidence'
inv=json.load(gzip.open(EV+r'\REVE_COMPLETE_PCB_ELECTRICAL_INVENTORY.json.gz','rt',encoding='utf-8'))
board={f['reference']:f for f in inv['footprints']}
current=inv['schematic_components']
sources=[
('RevD_RevA02_baseline',EV+r'\REVE_BASELINE_PARITY_DRC.json'),
('Rockchip_reference_candidate',ROOT+r'\candidates\rockchip_reference_core_parity_trial\ROCKCHIP_REFERENCE_PARITY_DRC.json')]
rows=[]
for label,p in sources:
 d=json.load(open(p,encoding='utf-8-sig'))
 for z in d['schematic_parity']:
  typ=z['type']
  if typ=='missing_footprint':
   m=re.match(r'Missing footprint\s+(\S+)\s*\((.*)\)',z['description'])
   ref=m.group(1) if m else None;val=m.group(2) if m else ''
   rows.append({'source':label,'class':'MISSING_FROM_PCB','reference':ref,'schematic_value':val,'board_value':None,'board_pad_count':None,'board_position_mm':None,'board_net_summary':None,'present_in_legacy_schematic':bool(ref in current),'protected':ref in ('C1201','C1202','R1201','R1202','R1203','R1204','R1205'),'disposition':'HOLD_NO_FOOTPRINT_ADDITION','reason':'No placement/assembly/BOM authority approved; do not add automatically.'})
  elif typ=='extra_footprint':
   it=z.get('items',[{}])[0];desc=it.get('description','');m=re.search(r'Footprint\s+(\S+)',desc);ref=m.group(1) if m else None
   f=board.get(ref,{})
   nets=collections.Counter(p['net'] for p in f.get('pads',[]) if p.get('net'))
   rows.append({'source':label,'class':'EXTRA_ON_PCB','reference':ref,'schematic_value':None,'board_value':f.get('value'),'board_pad_count':f.get('pad_count'),'board_position_mm':[f.get('x_mm'),f.get('y_mm')] if f else [it.get('pos',{}).get('x'),it.get('pos',{}).get('y')],'board_net_summary':dict(nets.most_common(8)),'present_in_legacy_schematic':bool(ref in current),'protected':ref in ('C1201','C1202','R1201','R1202','R1203','R1204','R1205'),'disposition':'HOLD_NO_FOOTPRINT_DELETION','reason':'Existing physical footprint/copper may serve custom circuitry; no deletion without schematic/BOM/placement evidence.'})
for label,_ in sources:
 subset=[z for z in rows if z['source']==label]
 print(label,collections.Counter(z['class'] for z in subset))
out=EV+r'\REVE_MISSING_EXTRA_FOOTPRINT_RECONCILIATION.csv'
with open(out,'w',newline='',encoding='utf-8-sig') as f:
 fields=list(rows[0].keys());w=csv.DictWriter(f,fieldnames=fields);w.writeheader()
 for z in rows:
  w.writerow({k:json.dumps(v,separators=(',',':')) if isinstance(v,(dict,list)) else v for k,v in z.items()})
summary={}
for label,_ in sources:
 subset=[z for z in rows if z['source']==label]
 summary[label]={'missing':sum(z['class']=='MISSING_FROM_PCB' for z in subset),'extra':sum(z['class']=='EXTRA_ON_PCB' for z in subset),'no_additions_or_deletions':True,'hold_count':len(subset)}
json.dump(summary,open(EV+r'\REVE_MISSING_EXTRA_FOOTPRINT_RECONCILIATION_SUMMARY.json','w',encoding='utf-8'),indent=2)
print(json.dumps(summary,indent=2))
