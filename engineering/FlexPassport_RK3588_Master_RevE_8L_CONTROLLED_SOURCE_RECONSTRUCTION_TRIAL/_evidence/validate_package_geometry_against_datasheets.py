import sys,math,json,collections
sys.path.insert(0,r'C:\Program Files\KiCad\10.0\bin')
import pcbnew
R=r'E:\PCB_DESIGN\FlexPassport_RK3588_Master_RevE_8L_CONTROLLED_SOURCE_RECONSTRUCTION_TRIAL'
paths=[R+r'\FlexPassport_RK3588_Master_RevE_8L_CONTROLLED_SOURCE_RECONSTRUCTION_TRIAL.kicad_pcb',R+r'\reference_design\rockchip_rk3588_template\RK3588_Template_LP4XD200P232SD8_41R0X41R0_2133MHz_H1R0_V10_20211230.kicad_pcb']
def mm(v):return round(pcbnew.ToMM(v),6)
def stats(f):
 a=math.radians(float(f.GetOrientationDegrees()));c=math.cos(a);s=math.sin(a);o=f.GetPosition();ps=[]
 for p in f.Pads():
  q=p.GetPosition();sz=p.GetSize();d=p.GetDrillSize();dx=mm(q.x-o.x);dy=mm(q.y-o.y)
  ps.append({'n':p.GetNumber(),'x':round(dx*c+dy*s,5),'y':round(-dx*s+dy*c,5),'sx':mm(sz.x),'sy':mm(sz.y),'shape':str(p.GetShape()),'attr':str(p.GetAttribute()),'drill':[mm(d.x),mm(d.y)],'methods':[m for m in dir(p) if any(k in m.lower() for k in ('mask','paste','layer'))]})
 xs=sorted(set(z['x'] for z in ps));ys=sorted(set(z['y'] for z in ps))
 def steps(v):return sorted(set(round(v[i+1]-v[i],5) for i in range(len(v)-1) if abs(v[i+1]-v[i])>0.001))
 ep=[z for z in ps if z['n']=='69']
 return {'count':len(ps),'local_bbox':[min(xs),min(ys),max(xs),max(ys)],'x_steps':steps(xs),'y_steps':steps(ys),'pad_sizes':{str(k):v for k,v in collections.Counter((z['sx'],z['sy']) for z in ps).items()},'shapes':dict(collections.Counter(z['shape'] for z in ps)),'attrs':dict(collections.Counter(z['attr'] for z in ps)),'pad69':ep,'mask_paste_methods':ps[0]['methods'] if ps else []}
out={}
for i,path in enumerate(paths):
 b=pcbnew.LoadBoard(path);tag='trial6' if i==0 else 'rockchip_reference'
 out[tag]={}
 for ref in ('U1000','U2200','U3800','U3801'):
  f=next((x for x in b.GetFootprints() if x.GetReference()==ref),None)
  out[tag][ref]=stats(f) if f else None
json.dump(out,open(r'E:\PCB_DESIGN\FlexPassport_RK3588_Master_RevE_8L_CONTROLLED_SOURCE_RECONSTRUCTION_TRIAL\_evidence\REVE_PACKAGE_GEOMETRY_DATASHEET_VALIDATION.json','w',encoding='utf-8'),indent=2)
print(json.dumps({tag:{ref:{'count':v['count'],'bbox':v['local_bbox'],'x_steps':v['x_steps'],'y_steps':v['y_steps'],'pad_sizes':v['pad_sizes'],'pad69':v['pad69']} for ref,v in data.items()} for tag,data in out.items()},indent=2))
