import pcbnew, csv, json, os
root=r'E:\PCB_DESIGN\FlexPassport_RK3588_Master_RevD_8L_SYNC_TRIAL'
board=pcbnew.LoadBoard(os.path.join(root,'FlexPassport_RK3588_Master_RevD_8L_SYNC_TRIAL.kicad_pcb'))
rows=list(csv.DictReader(open(os.path.join(root,'_evidence','REV_D_NET_CONFLICTS.csv'),encoding='utf-8-sig')))
fp={f.GetReference():f for f in board.GetFootprints()}
def mm(v): return pcbnew.ToMM(v)
out=[]
for r in rows:
 f=fp.get(r['board_ref'])
 p=next((p for p in f.Pads() if p.GetNumber()==r['pad']),None) if f else None
 if not p: continue
 pos=p.GetPosition()
 connected=[]
 for t in board.GetTracks():
  if t.GetStart()==pos or t.GetEnd()==pos:
   connected.append({'kind':'via' if isinstance(t,pcbnew.PCB_VIA) else 'track','layer':str(t.GetLayerName()),'net':t.GetNetname(),'start':[mm(t.GetStart().x),mm(t.GetStart().y)],'end':[mm(t.GetEnd().x),mm(t.GetEnd().y)]})
 out.append({**r,'pad_xy_mm':[mm(pos.x),mm(pos.y)],'pad_size_mm':[mm(p.GetSize().x),mm(p.GetSize().y)],'footprint':str(f.GetFPID().GetLibItemName()) if f else None,'orientation_deg':f.GetOrientationDegrees() if f else None,'connected_copper_endpoint_count':len(connected),'connected_copper':connected})
path=os.path.join(root,'_evidence','REV_D_NET_CONFLICT_ENDPOINT_TOPOLOGY.csv')
fields=list(out[0].keys())
with open(path,'w',newline='',encoding='utf-8-sig') as h:
 w=csv.DictWriter(h,fieldnames=fields);w.writeheader()
 for x in out: w.writerow({k:(json.dumps(v) if isinstance(v,(list,dict)) else v) for k,v in x.items()})
print('rows',len(out),'pads_with_attached_copper',sum(x['connected_copper_endpoint_count']>0 for x in out),'no_endpoint_copper',sum(x['connected_copper_endpoint_count']==0 for x in out))
print('saved',path)
