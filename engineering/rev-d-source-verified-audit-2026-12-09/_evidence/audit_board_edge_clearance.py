import pcbnew,os,json
root=r'E:\PCB_DESIGN\FlexPassport_RK3588_Master_RevD_8L_SYNC_TRIAL'
p=os.path.join(root,'FlexPassport_RK3588_Master_RevD_8L_SYNC_TRIAL.kicad_pcb')
b=pcbnew.LoadBoard(p)
def mm(v): return pcbnew.ToMM(v)
edges=[]
for x in b.GetDrawings():
 if x.GetLayer()==pcbnew.Edge_Cuts:
  bb=x.GetBoundingBox()
  edges.append({'type':str(x.GetClass()),'start':[mm(x.GetStart().x),mm(x.GetStart().y)] if hasattr(x,'GetStart') else None,'end':[mm(x.GetEnd().x),mm(x.GetEnd().y)] if hasattr(x,'GetEnd') else None,'bbox':[mm(bb.GetLeft()),mm(bb.GetTop()),mm(bb.GetRight()),mm(bb.GetBottom())]})
u=next(f for f in b.GetFootprints() if f.GetReference()=='U1000')
result={'edge_items':edges,'soc_center_mm':[mm(u.GetPosition().x),mm(u.GetPosition().y)],'soc_orientation_deg':u.GetOrientationDegrees(),'soc_body_mm':[23,23],'board_bbox_mm':[min(e['bbox'][0] for e in edges),min(e['bbox'][1] for e in edges),max(e['bbox'][2] for e in edges),max(e['bbox'][3] for e in edges)]}
x0,y0,x1,y1=result['board_bbox_mm'];cx,cy=result['soc_center_mm']
result['soc_body_edge_margins_mm']={'left':cx-11.5-x0,'right':x1-(cx+11.5),'top':cy-11.5-y0,'bottom':y1-(cy+11.5)}
json.dump(result,open(os.path.join(root,'_evidence','REV_D_BOARD_EDGE_SOC_CLEARANCE.json'),'w'),indent=2)
print(json.dumps(result,indent=2))
