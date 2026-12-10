import pcbnew, json, os
bp=r'E:\\PCB_DESIGN\\FlexPassport_RK3588_Master_RevD_8L_SYNC_TRIAL\\FlexPassport_RK3588_Master_RevD_8L_SYNC_TRIAL.kicad_pcb'
b=pcbnew.LoadBoard(bp)
out={}
for ref in ['U1000','U2200']:
 f=next(x for x in b.GetFootprints() if x.GetReference()==ref)
 pads=[]
 for p in f.Pads():
  pos=p.GetPosition(); sz=p.GetSize()
  pads.append({'num':p.GetNumber(),'x_mm':pcbnew.ToMM(pos.x),'y_mm':pcbnew.ToMM(pos.y),'size_mm':[pcbnew.ToMM(sz.x),pcbnew.ToMM(sz.y)],'shape':str(p.GetShape()),'mask_margin_mm':(pcbnew.ToMM(p.GetLocalSolderMaskMargin()) if p.GetLocalSolderMaskMargin() is not None else None)})
 out[ref]={'value':f.GetValue(),'fp_id':str(f.GetFPID().GetLibItemName()),'rotation_deg':f.GetOrientationDegrees(),'position_mm':[pcbnew.ToMM(f.GetPosition().x),pcbnew.ToMM(f.GetPosition().y)],'pads':pads}
open(r'E:\\PCB_DESIGN\\FlexPassport_RK3588_Master_RevD_8L_SYNC_TRIAL\\_evidence\\REV_D_BOARD_CORE_PAD_GEOMETRY.json','w').write(json.dumps(out,indent=2))
print('saved', {k:len(v['pads']) for k,v in out.items()})

