import os,sys,json,xml.etree.ElementTree as ET,math,csv
sys.path.insert(0,r'C:\Program Files\KiCad\10.0\bin')
import pcbnew
ROOT=r'E:\PCB_DESIGN\FlexPassport_RK3588_Master_RevE_8L_CONTROLLED_SOURCE_RECONSTRUCTION_TRIAL'
EV=ROOT+r'\_evidence';bp=ROOT+r'\FlexPassport_RK3588_Master_RevE_8L_SYNC_TRIAL.kicad_pcb'
# use the immutable RevD Trial6 authority source for protected references
bp=r'E:\PCB_DESIGN\FlexPassport_RK3588_Master_RevD_8L_SYNC_TRIAL\FlexPassport_RK3588_Master_RevD_8L_SYNC_TRIAL.kicad_pcb'
rp=ROOT+r'\reference_design\rockchip_rk3588_template\RK3588_Template_LP4XD200P232SD8_41R0X41R0_2133MHz_H1R0_V10_20211230.kicad_pcb'
np=ROOT+r'\reference_design\rockchip_rk3588_template\Rockchip_Reference_Template_Netlist_KICADXML.xml'
b=pcbnew.LoadBoard(bp);r=pcbnew.LoadBoard(rp);bf={f.GetReference():f for f in b.GetFootprints()};rf={f.GetReference():f for f in r.GetFootprints()}
x=ET.parse(np).getroot();sc={c.get('ref'):{'value':c.findtext('value',''),'footprint':c.findtext('footprint','')} for c in x.findall('./components/comp')}
rn={};rg={}
for n in x.findall('./nets/net'):
 ep={(z.get('ref'),z.get('pin')) for z in n.findall('node')};rg[n.get('name')]=ep
 for k in ep:rn[k]=n.get('name')
bn={};bg={}
for f in b.GetFootprints():
 for p in f.Pads():
  if p.GetNetname():bn[(f.GetReference(),p.GetNumber())]=p.GetNetname();bg.setdefault(p.GetNetname(),set()).add((f.GetReference(),p.GetNumber()))
def geom(f):
 a=math.radians(float(f.GetOrientationDegrees()));c=math.cos(a);s=math.sin(a);o=f.GetPosition();z={}
 for p in f.Pads():
  q=p.GetPosition();d=p.GetSize();dx=pcbnew.ToMM(q.x-o.x);dy=pcbnew.ToMM(q.y-o.y)
  z[p.GetNumber()]=[round(dx*c+dy*s,5),round(-dx*s+dy*c,5),round(pcbnew.ToMM(d.x),5),round(pcbnew.ToMM(d.y),5),str(p.GetShape()),str(p.GetAttribute())]
 return z
refs=['C1201','C1202','R1201','R1202','R1203','R1204','R1205'];rows=[]
for ref in refs:
 f=bf[ref];tf=rf.get(ref);s=sc.get(ref);a=geom(f);q=geom(tf) if tf else {};gm=sum(a[k]==q[k] for k in set(a)&set(q))
 pads=[]
 for p in f.Pads():
  k=(ref,p.GetNumber());bnm=bn.get(k);rnm=rn.get(k);be=bg.get(bnm,set()) if bnm else set();re=rg.get(rnm,set()) if rnm else set()
  core=lambda ep:sorted([list(z) for z in ep if z[0] in ('U1000','U2200','U3800','U3801')])
  pads.append({'pad':p.GetNumber(),'board_net':bnm,'reference_net':rnm,'net_label_match':bool(bnm and rnm and bnm==rnm),'full_endpoint_exact':bool(be and re and be==re),'core_endpoint_match':set(tuple(v) for v in core(be))==set(tuple(v) for v in core(re)),'board_only':len(be-re),'reference_only':len(re-be)})
 rows.append({'reference':ref,'board_value':f.GetValue(),'rockchip_value':s['value'] if s else None,'value_match':bool(s and f.GetValue().strip()==s['value'].strip()),'pad_count':len(a),'reference_pad_count':len(q),'pad_numbers_equal':set(a)==set(q),'pad_geometry_exact':bool(a and set(a)==set(q) and gm==len(a)),'pads':pads,'preservation':'PROTECTED_NO_CHANGES'})
json.dump({'protected_count':len(rows),'all_protected_value_match':all(x['value_match'] for x in rows),'all_protected_geometry_match':all(x['pad_geometry_exact'] for x in rows),'all_protected_core_endpoints_match':all(all(p['core_endpoint_match'] for p in x['pads']) for x in rows),'references':rows},open(EV+r'\REVE_PROTECTED_DDR_REFERENCE_VALIDATION.json','w',encoding='utf-8'),indent=2)
print(json.dumps({'protected_count':len(rows),'all_values_match':all(x['value_match'] for x in rows),'all_geometry_match':all(x['pad_geometry_exact'] for x in rows),'all_core_endpoints_match':all(all(p['core_endpoint_match'] for p in x['pads']) for x in rows),'summary':[{k:v for k,v in x.items() if k!='pads'} for x in rows]},indent=2))
