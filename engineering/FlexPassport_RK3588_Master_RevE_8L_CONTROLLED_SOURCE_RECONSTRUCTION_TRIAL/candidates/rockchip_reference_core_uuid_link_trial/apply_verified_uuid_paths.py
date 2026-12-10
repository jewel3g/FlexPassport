import os,sys,json,xml.etree.ElementTree as ET,hashlib
sys.path.insert(0,r'C:\Program Files\KiCad\10.0\bin')
import pcbnew
ROOT=r'E:\PCB_DESIGN\FlexPassport_RK3588_Master_RevE_8L_CONTROLLED_SOURCE_RECONSTRUCTION_TRIAL'
CAND=ROOT+r'\candidates\rockchip_reference_core_uuid_link_trial'
BASE='FlexPassport_RK3588_Master_RevE_RK3588_REFERENCE_CORE_PARITY_TRIAL'
BOARD=CAND+'\\'+BASE+'.kicad_pcb'
XML=ROOT+r'\reference_design\rockchip_rk3588_template\Rockchip_Reference_Template_Netlist_KICADXML.xml'
OUT=CAND+r'\\REVE_VERIFIED_UUID_LINKAGE_AUDIT.json'
PROTECTED=['C1201','C1202','R1201','R1202','R1203','R1204','R1205']
CONFLICTS='C1003 C1010 C1014 C1019 C1046 C1047 C1048 C1049 C1050 C1051 C1052 C1070 C1071 C1082 C1301 C1302 C1601 C1602 C1603 C1605 C1608 C1609 C1801 C1802 R1301 R1302 R1303 R1304 R1314 R1315 R1316 R1317 R1318'.split()
TARGETS=['U1000','U2200','U3800','U3801']+CONFLICTS
def sha(p):return hashlib.sha256(open(p,'rb').read()).hexdigest()
def mm(x):return round(pcbnew.ToMM(x),6)
def snapshot(b):
 out={}
 for f in b.GetFootprints():
  pads=[]
  for p in f.Pads():
   q=p.GetPosition();s=p.GetSize()
   pads.append((p.GetNumber(),p.GetNetname(),mm(q.x),mm(q.y),mm(s.x),mm(s.y),str(p.GetShape()),str(p.GetAttribute())))
  out[f.GetReference()]={'value':f.GetValue(),'pos':[mm(f.GetPosition().x),mm(f.GetPosition().y)],'rot':float(f.GetOrientationDegrees()),'path':f.GetPath().AsString(),'pads':sorted(pads)}
 tracks=[]
 for t in b.GetTracks():
  isvia=isinstance(t,pcbnew.PCB_VIA)
  tracks.append(('V' if isvia else 'T',t.GetNetname(),str(t.GetLayerName()),mm(t.GetStart().x),mm(t.GetStart().y),mm(t.GetEnd().x),mm(t.GetEnd().y),mm(t.GetDrill()) if isvia else None))
 zones=[(z.GetNetname(),str(pcbnew.BOARD.GetStandardLayerName(z.GetLayer()))) for z in b.Zones()]
 copper=[str(pcbnew.BOARD.GetStandardLayerName(i)) for i in range(64) if b.IsLayerEnabled(i) and pcbnew.IsCopperLayer(i)]
 return {'fps':out,'tracks':sorted(tracks),'zones':sorted(zones),'copper':copper,'fp_count':len(out),'pad_count':sum(len(v['pads']) for v in out.values()),'track_count':sum(x[0]=='T' for x in tracks),'via_count':sum(x[0]=='V' for x in tracks),'zone_count':len(zones)}
before_hash=sha(BOARD);b=pcbnew.LoadBoard(BOARD);pre=snapshot(b)
x=ET.parse(XML).getroot();comps={c.get('ref'):c for c in x.findall('./components/comp')}
linked=[];errors=[]
for ref in TARGETS:
 f=next((z for z in b.GetFootprints() if z.GetReference()==ref),None);c=comps.get(ref)
 if f is None or c is None:errors.append({'ref':ref,'reason':'missing board footprint or reference symbol'});continue
 sp=c.find('sheetpath');path_ts=sp.get('tstamps','') if sp is not None else ''
 symbol_ids=c.findtext('tstamps','').split()
 if not path_ts or not symbol_ids:errors.append({'ref':ref,'reason':'missing schematic instance path'});continue
 newpath=path_ts.rstrip('/')+'/'+symbol_ids[0]
 f.SetPath(pcbnew.KIID_PATH(newpath))
 linked.append({'reference':ref,'value':f.GetValue(),'path':newpath,'symbol_uuid_count':len(symbol_ids),'sheet_path':sp.get('names','')})
for ref in PROTECTED:
 if ref in pre['fps']:
  pass
pcbnew.SaveBoard(BOARD,b)
after_hash=sha(BOARD);b2=pcbnew.LoadBoard(BOARD);post=snapshot(b2)
path_verified=[]
for row in linked:
 f=next(z for z in b2.GetFootprints() if z.GetReference()==row['reference'])
 ok=f.GetPath().AsString()==row['path'];path_verified.append({'reference':row['reference'],'expected':row['path'],'actual':f.GetPath().AsString(),'verified':ok})
unchanged_nets=all(pre['fps'][r]['pads']==post['fps'][r]['pads'] for r in pre['fps'])
unchanged_positions=all(pre['fps'][r]['pos']==post['fps'][r]['pos'] and pre['fps'][r]['rot']==post['fps'][r]['rot'] for r in pre['fps'])
unchanged_protected={r:pre['fps'].get(r)==post['fps'].get(r) for r in PROTECTED}
report={'board_before_sha256':before_hash,'board_after_sha256':after_hash,'linked_count':len(linked),'linked_references':linked,'errors':errors,'path_verification':path_verified,'all_paths_verified':len(path_verified)==len(linked) and all(z['verified'] for z in path_verified),'pad_net_and_geometry_unchanged':unchanged_nets,'all_component_positions_unchanged':unchanged_positions,'protected_refs_unchanged':unchanged_protected,'all_protected_unchanged':all(unchanged_protected.values()),'board_metrics_before':{k:v for k,v in pre.items() if k!='fps'},'board_metrics_after':{k:v for k,v in post.items() if k!='fps'}}
json.dump(report,open(OUT,'w',encoding='utf-8'),indent=2)
print(json.dumps({k:v for k,v in report.items() if k not in ('linked_references','path_verification')},indent=2))
