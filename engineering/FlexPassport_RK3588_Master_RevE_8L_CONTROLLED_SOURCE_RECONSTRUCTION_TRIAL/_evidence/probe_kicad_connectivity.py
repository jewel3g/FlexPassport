import pcbnew, os
p=r'E:\PCB_DESIGN\FlexPassport_RK3588_Master_RevD_8L_SYNC_TRIAL\FlexPassport_RK3588_Master_RevD_8L_SYNC_TRIAL.kicad_pcb'
b=pcbnew.LoadBoard(p)
print('board',len(list(b.GetFootprints())),'tracks',len(list(b.GetTracks())),'zones',len(list(b.Zones())))
print('board connectivity', [x for x in dir(b) if 'connect' in x.lower()])
c=b.GetConnectivity()
print('conn type',type(c),'methods',[x for x in dir(c) if any(k in x.lower() for k in ['connect','item','net','pad'])])
f=next(x for x in b.GetFootprints() if x.GetReference()=='R1203'); pad=next(x for x in f.Pads() if x.GetNumber()=='2')
print('pad',pad.GetNetname(),'pos',pcbnew.ToMM(pad.GetPosition().x),pcbnew.ToMM(pad.GetPosition().y))
for m in ['GetConnectedItems','GetConnectedPads','GetConnectedTracks','IsConnected','GetUnconnectedCount']:
 if hasattr(c,m):
  try: print(m,getattr(c,m)(pad))
  except Exception as e: print(m,'ERR',e)
