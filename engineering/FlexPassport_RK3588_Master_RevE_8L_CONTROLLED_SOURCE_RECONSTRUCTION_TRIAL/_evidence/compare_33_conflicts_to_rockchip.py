import os,csv,json,xml.etree.ElementTree as ET,sys,hashlib
sys.path.insert(0,r'C:\Program Files\KiCad\10.0\bin')
import pcbnew
ROOT=r'E:\PCB_DESIGN\FlexPassport_RK3588_Master_RevE_8L_CONTROLLED_SOURCE_RECONSTRUCTION_TRIAL'
EV=ROOT+r'\_evidence'
boardp=ROOT+r'\FlexPassport_RK3588_Master_RevE_8L_CONTROLLED_SOURCE_RECONSTRUCTION_TRIAL.kicad_pcb'
refdir=ROOT+r'\reference_design\rockchip_rk3588_template'
refboard=refdir+r'\RK3588_Template_LP4XD200P232SD8_41R0X41R0_2133MHz_H1R0_V10_20211230.kicad_pcb'
refxml=refdir+r'\Rockchip_Reference_Template_Netlist_KICADXML.xml'
csvp=EV+r'\REV_D_REMAINING_IDENTITY_REVIEW_2026-12-10.csv'
def mm(x):return round(pcbnew.ToMM(x),6)
b=pcbnew.LoadBoard(boardp); rb=pcbnew.LoadBoard(refboard)
bf={f.GetReference():f for f in b.GetFootprints()};rf={f.GetReference():f for f in rb.GetFootprints()}
x=ET.parse(refxml).getroot();sc={c.get('ref'):{'value':c.findtext('value',''),'footprint':c.findtext('footprint',''),'tstamps':c.findtext('tstamps',''),'sheetpath':c.find('sheetpath').attrib if c.find('sheetpath') is not None else {}} for c in x.findall('./components/comp')}
ref_net={};ref_groups={}
for n in x.findall('./nets/net'):
 nodes={(z.get('ref'),z.get('pin')) for z in n.findall('node')}
 for node in nodes:ref_net[node]=n.get('name')
 ref_groups[n.get('name')]=nodes
board_net={};board_groups={}
for f in b.GetFootprints():
 for p in f.Pads():
  if p.GetNetname():
   key=(f.GetReference(),p.GetNumber());board_net[key]=p.GetNetname()
for key,n in board_net.items():board_groups.setdefault(n,set()).add(key)
with open(csvp,encoding='utf-8-sig',newline='') as f:refs=sorted(set(z['reference'] for z in csv.DictReader(f)))
out=[]
for ref in refs:
 f=bf.get(ref); tf=rf.get(ref); s=sc.get(ref)
 if not f:
  out.append({'reference':ref,'disposition':'HOLD_NO_BOARD_FOOTPRINT'});continue
 bpads={p.GetNumber():p for p in f.Pads()}
 tpads={p.GetNumber():p for p in tf.Pads()} if tf else {}
 row={'reference':ref,'board_value':f.GetValue(),'reference_schematic_value':s['value'] if s else None,'same_value_as_reference':bool(s and f.GetValue().strip()==s['value'].strip()),'board_fp_id':str(f.GetFPID().GetLibNickname())+':'+str(f.GetFPID().GetLibItemName()),'reference_schematic_footprint':s['footprint'] if s else None,'reference_template_board_footprint':str(tf.GetFPID().GetLibNickname())+':'+str(tf.GetFPID().GetLibItemName()) if tf else None,'same_template_board_fp_id':bool(tf and str(f.GetFPID().GetLibItemName())==str(tf.GetFPID().GetLibItemName())),'board_xy_mm':[mm(f.GetPosition().x),mm(f.GetPosition().y)],'template_xy_mm':[mm(tf.GetPosition().x),mm(tf.GetPosition().y)] if tf else None,'placement_delta_mm':[round(mm(f.GetPosition().x-tf.GetPosition().x),6),round(mm(f.GetPosition().y-tf.GetPosition().y),6)] if tf else None,'board_rotation_deg':float(f.GetOrientationDegrees()),'template_rotation_deg':float(tf.GetOrientationDegrees()) if tf else None,'board_pad_count':len(bpads),'template_board_pad_count':len(tpads) if tf else None,'template_schematic_present':bool(s),'template_board_present':bool(tf),'pad_checks':[]}
 for pn,p in bpads.items():
  key=(ref,pn);bn=p.GetNetname();rn=ref_net.get(key)
  bg=board_groups.get(bn,set()) if bn else set();rg=ref_groups.get(rn,set()) if rn else set()
  row['pad_checks'].append({'pad':pn,'board_net':bn,'rockchip_reference_net':rn,'net_label_same':bool(bn and rn and bn==rn),'board_endpoint_count':len(bg),'reference_endpoint_count':len(rg),'endpoint_sets_exact':bool(bg and rg and bg==rg),'shared_endpoints':len(bg&rg),'board_only_endpoints':len(bg-rg),'reference_only_endpoints':len(rg-bg)})
 checked=[q for q in row['pad_checks'] if q['rockchip_reference_net']]
 row['pads_compared_to_reference']=len(checked)
 row['pad_net_label_matches']=sum(q['net_label_same'] for q in checked)
 row['endpoint_sets_exact_count']=sum(q['endpoint_sets_exact'] for q in checked)
 row['all_pad_endpoint_sets_exact']=bool(checked) and row['endpoint_sets_exact_count']==len(checked)
 row['disposition']='HOLD_REVIEW_REFERENCE_TOPOLOGY_NOT_EXACT' 
 if row['same_value_as_reference'] and row['template_board_present'] and row['same_template_board_fp_id'] and row['all_pad_endpoint_sets_exact'] and row['placement_delta_mm']==[0.0,0.0] and row['board_rotation_deg']==row['template_rotation_deg']:
  row['disposition']='IDENTITY_CANDIDATE_STRONG_MATCH_REQUIRES_HUMAN_APPROVAL'
 out.append(row)
summary={'reference_count':len(out),'same_value':sum(r.get('same_value_as_reference',False) for r in out),'template_board_common':sum(r.get('template_board_present',False) for r in out),'exact_all_pad_endpoint_sets':sum(r.get('all_pad_endpoint_sets_exact',False) for r in out),'strong_candidates':sum(r.get('disposition','').startswith('IDENTITY_CANDIDATE') for r in out),'held':sum(r.get('disposition','').startswith('HOLD') for r in out)}
with open(EV+r'\REVE_33_CONFLICTS_ROCKCHIP_REFERENCE_REVIEW.json','w',encoding='utf-8') as f:json.dump({'summary':summary,'references':out},f,indent=2)
with open(EV+r'\REVE_33_CONFLICTS_ROCKCHIP_REFERENCE_REVIEW.csv','w',newline='',encoding='utf-8-sig') as f:
 fields=['reference','board_value','reference_schematic_value','same_value_as_reference','board_fp_id','reference_schematic_footprint','reference_template_board_footprint','same_template_board_fp_id','board_xy_mm','template_xy_mm','placement_delta_mm','board_rotation_deg','template_rotation_deg','board_pad_count','template_board_pad_count','pads_compared_to_reference','pad_net_label_matches','endpoint_sets_exact_count','all_pad_endpoint_sets_exact','disposition']
 w=csv.DictWriter(f,fieldnames=fields);w.writeheader()
 for r in out:w.writerow({k:r.get(k) for k in fields})
print(json.dumps(summary,indent=2))
for r in out:print(r['reference'],r.get('board_value'),r.get('reference_schematic_value'),'val',r.get('same_value_as_reference'),'templatePCB',r.get('template_board_present'),'placeΔ',r.get('placement_delta_mm'),'nets',r.get('endpoint_sets_exact_count'), '/',r.get('pads_compared_to_reference'),r.get('disposition'))
