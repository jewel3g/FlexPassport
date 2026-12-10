import os,sys,json,xml.etree.ElementTree as ET,math,hashlib
sys.path.insert(0,r'C:\Program Files\KiCad\10.0\bin')
import pcbnew
ROOT=r'E:\PCB_DESIGN\FlexPassport_RK3588_Master_RevE_8L_CONTROLLED_SOURCE_RECONSTRUCTION_TRIAL'
EV=ROOT+r'\_evidence'
bp=ROOT+r'\FlexPassport_RK3588_Master_RevE_8L_CONTROLLED_SOURCE_RECONSTRUCTION_TRIAL.kicad_pcb'
rp=ROOT+r'\reference_design\rockchip_rk3588_template\RK3588_Template_LP4XD200P232SD8_41R0X41R0_2133MHz_H1R0_V10_20211230.kicad_pcb'
np=ROOT+r'\reference_design\rockchip_rk3588_template\Rockchip_Reference_Template_Netlist_KICADXML.xml'
def mm(x):return pcbnew.ToMM(x)
def sha(p):return hashlib.sha256(open(p,'rb').read()).hexdigest()
b=pcbnew.LoadBoard(bp);r=pcbnew.LoadBoard(rp)
bf={f.GetReference():f for f in b.GetFootprints()};rf={f.GetReference():f for f in r.GetFootprints()}
x=ET.parse(np).getroot();schcomp={c.get('ref'):{'value':c.findtext('value',''),'footprint':c.findtext('footprint',''),'tstamps':c.findtext('tstamps',''),'sheetpath':c.find('sheetpath').attrib if c.find('sheetpath') is not None else {}} for c in x.findall('./components/comp')}
sch_net={};sg={}
for n in x.findall('./nets/net'):
 ep={(z.get('ref'),z.get('pin')) for z in n.findall('node')}
 sg[n.get('name')]=ep
 for node in ep:sch_net[node]=n.get('name')
bn={}
for f in b.GetFootprints():
 for p in f.Pads():
  if p.GetNetname():bn.setdefault(p.GetNetname(),set()).add((f.GetReference(),p.GetNumber()))
core={'U1000','U2200','U3800','U3801'}
bcore={}
for net,ep in bn.items():
 ce=frozenset((a,p) for a,p in ep if a in core)
 if len(ce)>=2:bcore.setdefault(ce,[]).append(net)
score={}
for name,ep in sg.items():
 ce=frozenset((a,p) for a,p in ep if a in core)
 if len(ce)>=2:score.setdefault(ce,[]).append(name)
ddrb={g for g,names in bcore.items() if any('DDR' in n.upper() for n in names) and any(a=='U1000' for a,p in g) and any(a in ('U3800','U3801') for a,p in g)}
ddrs={g for g,names in score.items() if any('DDR' in n.upper() or 'LP4/4X' in n.upper() for n in names) and any(a=='U1000' for a,p in g) and any(a in ('U3800','U3801') for a,p in g)}
def footprint_geom(f):
 ang=math.radians(float(f.GetOrientationDegrees()));c=math.cos(ang);s=math.sin(ang);origin=f.GetPosition();out=[]
 for p in f.Pads():
  pos=p.GetPosition();dx=mm(pos.x-origin.x);dy=mm(pos.y-origin.y)
  lx=round(dx*c+dy*s,6);ly=round(-dx*s+dy*c,6);sz=p.GetSize()
  d=p.GetDrillSize()
  mask=None
  for meth in ('GetLocalSolderMaskMargin','GetSolderMaskExpansion'):
   if hasattr(p,meth):
    try:mask=mm(getattr(p,meth)());break
    except:pass
  out.append({'pad':p.GetNumber(),'local_xy':[lx,ly],'size':[round(mm(sz.x),6),round(mm(sz.y),6)],'shape':str(p.GetShape()),'attribute':str(p.GetAttribute()),'drill':[round(mm(d.x),6),round(mm(d.y),6)],'mask_margin':mask})
 return sorted(out,key=lambda z:z['pad'])
geom=[]
for ref in ('U1000','U2200','U3800','U3801'):
 a=bf.get(ref);q=rf.get(ref);s=schcomp.get(ref)
 if not a or not q:geom.append({'reference':ref,'board_present':bool(a),'reference_board_present':bool(q)});continue
 ga=footprint_geom(a);gq=footprint_geom(q);da={z['pad']:z for z in ga};dq={z['pad']:z for z in gq};common=set(da)&set(dq)
 xy=sum(da[k]['local_xy']==dq[k]['local_xy'] for k in common)
 size=sum(da[k]['size']==dq[k]['size'] for k in common)
 shape=sum(da[k]['shape']==dq[k]['shape'] for k in common)
 drill=sum(da[k]['drill']==dq[k]['drill'] for k in common)
 geom.append({'reference':ref,'board_value':a.GetValue(),'reference_schematic_value':s['value'] if s else None,'value_match':bool(s and a.GetValue().strip()==s['value'].strip()),'board_rotation':float(a.GetOrientationDegrees()),'reference_board_rotation':float(q.GetOrientationDegrees()),'board_pad_count':len(ga),'reference_pad_count':len(gq),'common_pad_numbers':len(common),'board_only_pads':sorted(set(da)-set(dq)),'reference_only_pads':sorted(set(dq)-set(da)),'pad_local_centers_match':xy,'pad_size_match':size,'pad_shape_match':shape,'pad_drill_match':drill,'board_pad_geometry':ga,'reference_pad_geometry':gq,'reference_schematic_footprint':s['footprint'] if s else None,'reference_schematic_path':s['sheetpath'] if s else None,'reference_symbol_uuid_path':s['tstamps'] if s else None})
summary={'board_sha256':sha(bp),'reference_board_sha256':sha(rp),'board_footprints':len(bf),'reference_board_footprints':len(rf),'reference_schematic_components':len(schcomp),'core_devices':geom,'ddr_endpoint_topology':{'board_groups':len(ddrb),'reference_groups':len(ddrs),'exact_groups':len(ddrb&ddrs),'board_only':len(ddrb-ddrs),'reference_only':len(ddrs-ddrb),'board_ddr_objects':sum(1 for t in b.GetTracks() if ('DDR' in t.GetNetname().upper()))}}
with open(EV+r'\REVE_CORE_DEVICE_AND_DDR_REFERENCE_VALIDATION.json','w',encoding='utf-8') as f:json.dump(summary,f,indent=2)
print(json.dumps({'board_footprints':summary['board_footprints'],'reference_board_footprints':summary['reference_board_footprints'],'reference_schematic_components':summary['reference_schematic_components'],'ddr_endpoint_topology':summary['ddr_endpoint_topology'],'core_devices':[{k:v for k,v in z.items() if k not in ('board_pad_geometry','reference_pad_geometry')} for z in geom]},indent=2))
