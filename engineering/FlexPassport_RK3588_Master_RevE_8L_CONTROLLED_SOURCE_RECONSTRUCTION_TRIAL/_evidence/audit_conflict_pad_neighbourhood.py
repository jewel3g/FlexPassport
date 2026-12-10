import pcbnew,csv,json,os,math
root=r'E:\PCB_DESIGN\FlexPassport_RK3588_Master_RevD_8L_SYNC_TRIAL'
b=pcbnew.LoadBoard(os.path.join(root,'FlexPassport_RK3588_Master_RevD_8L_SYNC_TRIAL.kicad_pcb'))
rows=list(csv.DictReader(open(os.path.join(root,'_evidence','REV_D_NET_CONFLICTS.csv'),encoding='utf-8-sig')))
fps={f.GetReference():f for f in b.GetFootprints()}
tracks=list(b.GetTracks())
def mm(v): return pcbnew.ToMM(v)
def dist_point_seg(px,py,x1,y1,x2,y2):
 dx=x2-x1;dy=y2-y1
 if dx==dy==0:return math.hypot(px-x1,py-y1)
 t=max(0,min(1,((px-x1)*dx+(py-y1)*dy)/(dx*dx+dy*dy)))
 return math.hypot(px-(x1+t*dx),py-(y1+t*dy))
out=[]
for r in rows:
 f=fps.get(r['board_ref']); p=next((x for x in f.Pads() if x.GetNumber()==r['pad']),None) if f else None
 if not p: continue
 pos=p.GetPosition(); px=mm(pos.x);py=mm(pos.y); sx=mm(p.GetSize().x);sy=mm(p.GetSize().y)
 nearby=[]
 for t in tracks:
  x1,y1=mm(t.GetStart().x),mm(t.GetStart().y);x2,y2=mm(t.GetEnd().x),mm(t.GetEnd().y)
  d=dist_point_seg(px,py,x1,y1,x2,y2)
  reach=max(sx,sy)/2+mm(t.GetWidth(pcbnew.F_Cu) if isinstance(t,pcbnew.PCB_VIA) else t.GetWidth())/2+0.03
  if d<=reach:
   nearby.append({'net':t.GetNetname(),'layer':str(t.GetLayerName()),'distance_mm':round(d,4),'width_mm':round(mm(t.GetWidth(pcbnew.F_Cu) if isinstance(t,pcbnew.PCB_VIA) else t.GetWidth()),4),'via':isinstance(t,pcbnew.PCB_VIA)})
 out.append({**r,'pad_xy_mm':[round(px,5),round(py,5)],'pad_size_mm':[round(sx,5),round(sy,5)],'nearby_track_count':len(nearby),'nearby_tracks':nearby})
p=os.path.join(root,'_evidence','REV_D_NET_CONFLICT_PAD_NEIGHBOURHOOD.json')
json.dump(out,open(p,'w',encoding='utf-8'),indent=2)
print('conflict pads',len(out),'with nearby track geometry',sum(x['nearby_track_count']>0 for x in out),'without nearby track geometry',sum(x['nearby_track_count']==0 for x in out))
print('same-net-neighbourhood candidates',sum(any(t['net']==x['board_net'] for t in x['nearby_tracks']) for x in out))
print(p)

