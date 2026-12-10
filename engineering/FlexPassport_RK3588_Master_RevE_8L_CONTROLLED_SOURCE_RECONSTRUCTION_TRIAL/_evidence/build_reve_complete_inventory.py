import os,sys,json,csv,hashlib,subprocess,xml.etree.ElementTree as ET
sys.path.insert(0,r'C:\Program Files\KiCad\10.0\bin')
import pcbnew
ROOT=r'E:\PCB_DESIGN\FlexPassport_RK3588_Master_RevE_8L_CONTROLLED_SOURCE_RECONSTRUCTION_TRIAL'
BOARD=os.path.join(ROOT,'FlexPassport_RK3588_Master_RevE_8L_CONTROLLED_SOURCE_RECONSTRUCTION_TRIAL.kicad_pcb')
SCH=os.path.join(ROOT,'FlexPassport_RK3588_Master_RevE_8L_CONTROLLED_SOURCE_RECONSTRUCTION_TRIAL.kicad_sch')
EV=os.path.join(ROOT,'_evidence');os.makedirs(EV,exist_ok=True)
def mm(v): return round(pcbnew.ToMM(v),6)
def sha(p):
 h=hashlib.sha256()
 with open(p,'rb') as f:
  for c in iter(lambda:f.read(1024*1024),b''):h.update(c)
 return h.hexdigest()
b=pcbnew.LoadBoard(BOARD);conn=b.GetConnectivity()
fps=[];padrows=[];tracks=[];zones=[]
for f in b.GetFootprints():
 fp={'reference':f.GetReference(),'value':f.GetValue(),'footprint_id':str(f.GetFPID().GetLibNickname())+':'+str(f.GetFPID().GetLibItemName()),'x_mm':mm(f.GetPosition().x),'y_mm':mm(f.GetPosition().y),'rotation_deg':float(f.GetOrientationDegrees()),'layer':str(f.GetLayerName()),'path':f.GetPath().AsString(),'pad_count':len(list(f.Pads())),'pads':[]}
 for p in f.Pads():
  pos=p.GetPosition();sz=p.GetSize();dr=p.GetDrillSize()
  pad={'number':p.GetNumber(),'net_code':int(p.GetNetCode()),'net':p.GetNetname(),'x_mm':mm(pos.x),'y_mm':mm(pos.y),'size_mm':[mm(sz.x),mm(sz.y)],'drill_mm':[mm(dr.x),mm(dr.y)],'shape':str(p.GetShape()),'attribute':str(p.GetAttribute())}
  items=list(conn.GetConnectedItems(p));cp=[];ct=[];cz=0
  for it in items:
   if isinstance(it,pcbnew.PAD):
    par=it.GetParentFootprint();cp.append({'reference':par.GetReference(),'pad':it.GetNumber(),'net':it.GetNetname()})
   elif isinstance(it,pcbnew.PCB_TRACK):
    ct.append({'kind':'via' if isinstance(it,pcbnew.PCB_VIA) else 'track','net':it.GetNetname(),'layer':str(it.GetLayerName()),'start_mm':[mm(it.GetStart().x),mm(it.GetStart().y)],'end_mm':[mm(it.GetEnd().x),mm(it.GetEnd().y)],'width_mm':None})
   elif isinstance(it,pcbnew.ZONE):cz+=1
  pad.update({'connected_pads':cp,'connected_tracks':ct,'connected_zones':cz})
  fp['pads'].append(pad)
  padrows.append({'reference':f.GetReference(),'value':f.GetValue(),'footprint_id':fp['footprint_id'],'footprint_path':fp['path'],'pad':p.GetNumber(),'net_code':int(p.GetNetCode()),'net':p.GetNetname(),'pad_x_mm':mm(pos.x),'pad_y_mm':mm(pos.y),'pad_size_x_mm':mm(sz.x),'pad_size_y_mm':mm(sz.y),'drill_x_mm':mm(dr.x),'drill_y_mm':mm(dr.y),'shape':str(p.GetShape()),'attribute':str(p.GetAttribute()),'connected_pad_count':len(cp),'connected_track_count':len(ct),'connected_zone_count':cz})
 fps.append(fp)
for t in b.GetTracks():
 isvia=isinstance(t,pcbnew.PCB_VIA)
 tracks.append({'kind':'via' if isvia else 'track','net_code':int(t.GetNetCode()),'net':t.GetNetname(),'layer':str(t.GetLayerName()),'start_mm':[mm(t.GetStart().x),mm(t.GetStart().y)],'end_mm':[mm(t.GetEnd().x),mm(t.GetEnd().y)],'width_mm':None,'drill_mm':mm(t.GetDrill()) if isvia else None})
for z in b.Zones():
 zones.append({'net_code':int(z.GetNetCode()),'net':z.GetNetname(),'layer':str(pcbnew.BOARD.GetStandardLayerName(z.GetLayer())),'priority':z.GetAssignedPriority() if hasattr(z,'GetAssignedPriority') else None,'filled_polygon_count':None})
copper=[str(pcbnew.BOARD.GetStandardLayerName(i)) for i in range(64) if b.IsLayerEnabled(i) and pcbnew.IsCopperLayer(i)]
metrics={'pcb_sha256':sha(BOARD),'footprint_count':len(fps),'pad_count':len(padrows),'track_segment_count':sum(x['kind']=='track' for x in tracks),'via_count':sum(x['kind']=='via' for x in tracks),'track_via_count':len(tracks),'zone_count':len(zones),'enabled_copper_layers':copper}
try:
 bb=b.GetBoardEdgesBoundingBox();metrics['board_bbox_mm']=[mm(bb.GetLeft()),mm(bb.GetTop()),mm(bb.GetRight()),mm(bb.GetBottom())]
except Exception as e:metrics['board_bbox_error']=str(e)
netxml=os.path.join(EV,'REVE_RECONSTRUCTION_BASELINE_NETLIST.xml')
cli=r'C:\Program Files\KiCad\10.0\bin\kicad-cli.exe'
res=subprocess.run([cli,'sch','export','netlist','--format','kicadxml','-o',netxml,SCH],capture_output=True,text=True)
if res.returncode!=0:raise RuntimeError('netlist export failed '+res.stderr+res.stdout)
x=ET.parse(netxml).getroot();schcomps={}
for c in x.findall('./components/comp'):
 sp=c.find('sheetpath')
 schcomps[c.get('ref')]={'reference':c.get('ref'),'value':c.findtext('value',''),'footprint':c.findtext('footprint',''),'tstamps':c.findtext('tstamps',''),'sheetpath':sp.attrib if sp is not None else {},'pins':[]}
for n in x.findall('./nets/net'):
 for node in n.findall('node'):
  if node.get('ref') in schcomps:schcomps[node.get('ref')]['pins'].append({'pin':node.get('pin'),'net':n.get('name')})
rows=[]
for ref,fp in sorted({f['reference']:f for f in fps}.items()):
 s=schcomps.get(ref);common=[]
 if s:
  sn={p['pin']:p['net'] for p in s['pins']}
  for p in fp['pads']:
   if p['number'] in sn:common.append({'pad':p['number'],'pcb_net':p['net'],'schematic_net':sn[p['number']],'net_match':p['net']==sn[p['number']]})
 rows.append({'reference':ref,'pcb_value':fp['value'],'pcb_footprint':fp['footprint_id'],'pcb_path':fp['path'],'pcb_pad_count':fp['pad_count'],'schematic_reference_present':bool(s),'schematic_value':s['value'] if s else None,'schematic_footprint':s['footprint'] if s else None,'schematic_tstamps':s['tstamps'] if s else None,'schematic_sheetpath':s['sheetpath'] if s else None,'value_match':bool(s and fp['value'].strip()==s['value'].strip()),'pad_pairs_compared':len(common),'pad_net_matches':sum(z['net_match'] for z in common),'pad_net_differences':[z for z in common if not z['net_match']],'identity_disposition':'HOLD_UNVERIFIED' if not (s and fp['path'] and fp['value'].strip()==s['value'].strip() and all(z['net_match'] for z in common)) else 'CANDIDATE_REQUIRES_ENGINEERING_REVIEW'})
for name,rows0 in [('REVE_PCB_PAD_INVENTORY.csv',padrows),('REVE_COMPONENT_RECONCILIATION.csv',rows)]:
 with open(os.path.join(EV,name),'w',newline='',encoding='utf-8-sig') as f:
  w=csv.DictWriter(f,fieldnames=list(rows0[0].keys()));w.writeheader();w.writerows(rows0)
data={'metrics':metrics,'footprints':fps,'tracks_and_vias':tracks,'zones':zones,'schematic_components':schcomps,'component_reconciliation':rows}
with open(os.path.join(EV,'REVE_COMPLETE_PCB_ELECTRICAL_INVENTORY.json'),'w',encoding='utf-8') as f:json.dump(data,f,indent=2)
print(json.dumps({'metrics':metrics,'schematic_component_count':len(schcomps),'board_refs_also_in_schematic':sum(r['schematic_reference_present'] for r in rows),'same_value':sum(r['value_match'] for r in rows),'component_paths_nonempty':sum(bool(r['pcb_path']) for r in rows),'pad_net_match_pairs':sum(r['pad_net_matches'] for r in rows),'pad_pairs_compared':sum(r['pad_pairs_compared'] for r in rows),'netlist_sha256':sha(netxml)},indent=2))
