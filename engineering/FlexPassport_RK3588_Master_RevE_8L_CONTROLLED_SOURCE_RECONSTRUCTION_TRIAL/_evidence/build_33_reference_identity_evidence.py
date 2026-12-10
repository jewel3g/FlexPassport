import os,sys,json,csv,xml.etree.ElementTree as ET,math
sys.path.insert(0,r'C:\Program Files\KiCad\10.0\bin')
import pcbnew
ROOT=r'E:\PCB_DESIGN\FlexPassport_RK3588_Master_RevE_8L_CONTROLLED_SOURCE_RECONSTRUCTION_TRIAL';EV=ROOT+r'\_evidence'
bp=ROOT+r'\FlexPassport_RK3588_Master_RevE_8L_CONTROLLED_SOURCE_RECONSTRUCTION_TRIAL.kicad_pcb'
rp=ROOT+r'\reference_design\rockchip_rk3588_template\RK3588_Template_LP4XD200P232SD8_41R0X41R0_2133MHz_H1R0_V10_20211230.kicad_pcb'
np=ROOT+r'\reference_design\rockchip_rk3588_template\Rockchip_Reference_Template_Netlist_KICADXML.xml'
def mm(x):return round(pcbnew.ToMM(x),6)
b=pcbnew.LoadBoard(bp);r=pcbnew.LoadBoard(rp)
bf={f.GetReference():f for f in b.GetFootprints()};rf={f.GetReference():f for f in r.GetFootprints()}
x=ET.parse(np).getroot();sc={c.get('ref'):{'value':c.findtext('value',''),'footprint':c.findtext('footprint',''),'tstamps':c.findtext('tstamps',''),'sheetpath':c.find('sheetpath').attrib if c.find('sheetpath') is not None else {}} for c in x.findall('./components/comp')}
rnet={};rg={}
for n in x.findall('./nets/net'):
 ep={(z.get('ref'),z.get('pin')) for z in n.findall('node')};rg[n.get('name')]=ep
 for k in ep:rnet[k]=n.get('name')
bnet={};bg={}
for f in b.GetFootprints():
 for p in f.Pads():
  if p.GetNetname():
   k=(f.GetReference(),p.GetNumber());bnet[k]=p.GetNetname();bg.setdefault(p.GetNetname(),set()).add(k)
def geom(f):
 a=math.radians(float(f.GetOrientationDegrees()));c=math.cos(a);s=math.sin(a);o=f.GetPosition();z={}
 for p in f.Pads():
  q=p.GetPosition();d=p.GetSize()
  dx=mm(q.x-o.x);dy=mm(q.y-o.y)
  z[p.GetNumber()]={'xy':[round(dx*c+dy*s,5),round(-dx*s+dy*c,5)],'size':[mm(d.x),mm(d.y)],'shape':str(p.GetShape()),'attribute':str(p.GetAttribute())}
 return z
with open(EV+r'\REV_D_REMAINING_IDENTITY_REVIEW_2026-12-10.csv',encoding='utf-8-sig',newline='') as f:refs=sorted(set(z['reference'] for z in csv.DictReader(f)))
out=[]
for ref in refs:
 f=bf[ref];tf=rf.get(ref);s=sc.get(ref);tg=geom(tf) if tf else {};gg=geom(f)
 gm={k for k in set(gg)&set(tg) if gg[k]==tg[k]}
 pads=[]
 for p in f.Pads():
  k=(ref,p.GetNumber());bn=bnet.get(k);rn=rnet.get(k);be=bg.get(bn,set()) if bn else set();re=rg.get(rn,set()) if rn else set()
  core=lambda ep:sorted([list(z) for z in ep if z[0] in ('U1000','U2200','U3800','U3801')])
  pads.append({'pad':p.GetNumber(),'board_net':bn,'reference_net':rn,'net_name_match':bool(bn and rn and bn==rn),'board_endpoint_count':len(be),'reference_endpoint_count':len(re),'endpoint_sets_exact':bool(be and re and be==re),'shared_endpoint_count':len(be&re),'board_only_endpoint_count':len(be-re),'reference_only_endpoint_count':len(re-be),'board_core_endpoints':core(be),'reference_core_endpoints':core(re)})
 out.append({'reference':ref,'board_value':f.GetValue(),'rockchip_value':s['value'] if s else None,'value_match':bool(s and f.GetValue().strip()==s['value'].strip()),'rockchip_footprint_property':s['footprint'] if s else None,'board_pad_count':len(gg),'reference_board_pad_count':len(tg),'pad_numbers_equal':set(gg)==set(tg),'pad_geometry_exact_count':len(gm),'pad_geometry_total_common':len(set(gg)&set(tg)),'pad_geometry_all_exact':bool(gg and set(gg)==set(tg) and len(gm)==len(gg)),'rockchip_sheetpath':s['sheetpath'] if s else None,'rockchip_symbol_uuid_path':s['tstamps'] if s else None,'pads':pads,'identity_disposition':'HOLD_UNTIL_NET_ENDPOINT_AND_PACKAGE_EVIDENCE_REVIEW'})
summary={'refs':len(out),'value_matches':sum(z['value_match'] for z in out),'pad_geometry_all_exact':sum(z['pad_geometry_all_exact'] for z in out),'all_pad_net_endpoint_sets_exact':sum(all(p['endpoint_sets_exact'] for p in z['pads']) for z in out),'pad_records':sum(len(z['pads']) for z in out),'pad_endpoint_exact_count':sum(sum(p['endpoint_sets_exact'] for p in z['pads']) for z in out)}
with open(EV+r'\REVE_33_CONFLICTS_FULL_ROCKCHIP_IDENTITY_EVIDENCE.json','w',encoding='utf-8') as f:json.dump({'summary':summary,'references':out},f,indent=2)
with open(EV+r'\REVE_33_CONFLICTS_FULL_ROCKCHIP_IDENTITY_EVIDENCE.csv','w',newline='',encoding='utf-8-sig') as f:
 w=csv.writer(f);w.writerow(['reference','board_value','rockchip_value','value_match','rockchip_footprint_property','board_pad_count','reference_pad_count','pad_numbers_equal','pad_geometry_exact_count','pad_geometry_total_common','pad_geometry_all_exact','all_pads_net_endpoint_exact','pad_details_json','rockchip_sheetpath','rockchip_symbol_uuid_path','disposition'])
 for z in out:w.writerow([z['reference'],z['board_value'],z['rockchip_value'],z['value_match'],z['rockchip_footprint_property'],z['board_pad_count'],z['reference_board_pad_count'],z['pad_numbers_equal'],z['pad_geometry_exact_count'],z['pad_geometry_total_common'],z['pad_geometry_all_exact'],all(p['endpoint_sets_exact'] for p in z['pads']),json.dumps(z['pads'],separators=(',',':')),json.dumps(z['rockchip_sheetpath']),z['rockchip_symbol_uuid_path'],z['identity_disposition']])
print(json.dumps(summary,indent=2))
for z in out:print(z['reference'],'value',z['value_match'],'geometry',z['pad_geometry_exact_count'],'/',z['pad_geometry_total_common'],'endpoint exact',sum(p['endpoint_sets_exact'] for p in z['pads']),'/',len(z['pads']),'core',[(p['pad'],p['board_core_endpoints'],p['reference_core_endpoints']) for p in z['pads'] if p['board_core_endpoints'] or p['reference_core_endpoints']])
