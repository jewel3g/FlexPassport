import pcbnew, csv, json, os, xml.etree.ElementTree as ET, hashlib
root=r'E:\PCB_DESIGN\FlexPassport_RK3588_Master_RevD_8L_SYNC_TRIAL'
board_path=os.path.join(root,'FlexPassport_RK3588_Master_RevD_8L_SYNC_TRIAL.kicad_pcb')
netlist_path=os.path.join(root,'_evidence','REV_D_CONFLICT_REVIEW_NETLIST.xml')
b=pcbnew.LoadBoard(board_path); conn=b.GetConnectivity()
rows=list(csv.DictReader(open(os.path.join(root,'_evidence','REV_D_NET_CONFLICTS.csv'),encoding='utf-8-sig')))
xml=ET.parse(netlist_path).getroot()
comp={x.attrib['ref']:x for x in xml.findall('./components/comp')}
sch_net={}
for net in xml.findall('./nets/net'):
 for node in net.findall('node'): sch_net[(node.attrib['ref'],node.attrib['pin'])]=net.attrib['name']
fp={f.GetReference():f for f in b.GetFootprints()}
def mm(x): return pcbnew.ToMM(x)
out=[]
for r in rows:
 f=fp.get(r['board_ref']); p=next((x for x in f.Pads() if x.GetNumber()==r['pad']),None) if f else None
 if not p: continue
 items=list(conn.GetConnectedItems(p))
 pads=[]; tracks=[]; zones=0
 for x in items:
  if isinstance(x,pcbnew.PAD): pads.append({'ref':x.GetParentFootprint().GetReference(),'pad':x.GetNumber(),'net':x.GetNetname()})
  elif isinstance(x,pcbnew.PCB_TRACK): tracks.append({'kind':'via' if isinstance(x,pcbnew.PCB_VIA) else 'track','net':x.GetNetname(),'layer':str(x.GetLayerName()),'start':[mm(x.GetStart().x),mm(x.GetStart().y)],'end':[mm(x.GetEnd().x),mm(x.GetEnd().y)]})
  elif isinstance(x,pcbnew.ZONE): zones+=1
 c=comp.get(r['board_ref']); scval=c.findtext('value') if c is not None else None; scfp=c.findtext('footprint') if c is not None else None
 out.append({'ref':r['board_ref'],'pad':r['pad'],'board_path':f.GetPath().AsString(),'board_value':f.GetValue(),'board_footprint':str(f.GetFPID().GetLibItemName()),'schematic_value':scval,'schematic_footprint':scfp,'board_net':p.GetNetname(),'schematic_net':sch_net.get((r['board_ref'],r['pad'])),'connected_pad_count':len(pads),'external_connected_pad_count':sum(not (z['ref']==r['board_ref'] and z['pad']==r['pad']) for z in pads),'connected_pads':pads,'connected_track_count':len(tracks),'connected_tracks':tracks,'connected_zone_count':zones})
# Summarize actual electrical connectivity and identity quality
summary={'rows':len(out),'unique_refs':len(set(x['ref'] for x in out)),'board_vs_schematic_net_mismatch':sum(x['board_net']!=x['schematic_net'] for x in out),'pads_with_connected_tracks':sum(x['connected_track_count']>0 for x in out),'pads_with_connected_pads':sum(x['connected_pad_count']>0 for x in out),'pads_with_zone':sum(x['connected_zone_count']>0 for x in out),'same_ref_value_mismatch':sum((x['board_value'] or '').strip().lower()!=(x['schematic_value'] or '').strip().lower() for x in out),'same_ref_fp_mismatch':sum((x['board_footprint'] or '').strip()!=(x['schematic_footprint'] or '').split(':')[-1].split('__')[0] for x in out)}
summary['board_sha256']=hashlib.sha256(open(board_path,'rb').read()).hexdigest()
json.dump({'summary':summary,'pads':out},open(os.path.join(root,'_evidence','REV_D_CONFLICT_CONNECTIVITY_VERIFIED.json'),'w',encoding='utf-8'),indent=2)
print(json.dumps(summary,indent=2))
for x in out:
 print(f"{x['ref']}.{x['pad']} {x['board_net']} -> {x['schematic_net']} | board={x['board_value']} | sch={x['schematic_value']} | pads={x['connected_pad_count']} tracks={x['connected_track_count']} zones={x['connected_zone_count']}")


