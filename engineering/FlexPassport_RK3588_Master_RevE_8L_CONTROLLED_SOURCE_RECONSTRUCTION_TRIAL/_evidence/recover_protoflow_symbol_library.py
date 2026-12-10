import os,re,json,hashlib
ROOT=r'E:\PCB_DESIGN\FlexPassport_RK3588_Master_RevE_8L_CONTROLLED_SOURCE_RECONSTRUCTION_TRIAL'
SRC=ROOT+r'\reference_design\rockchip_rk3588_template'
files=[os.path.join(SRC,x) for x in os.listdir(SRC) if x.lower().endswith('.kicad_sch')]
def blocks(text):
 i=0;n=len(text);needle='(symbol "Protoflow:'
 while True:
  j=text.find(needle,i)
  if j<0:break
  q=j+len('(symbol "');e=text.find('"',q)
  if e<0:break
  name=text[q:e]
  depth=0;instr=False;esc=False;k=j
  while k<n:
   ch=text[k]
   if instr:
    if esc:esc=False
    elif ch=='\\':esc=True
    elif ch=='"':instr=False
   else:
    if ch=='"':instr=True
    elif ch=='(':depth+=1
    elif ch==')':
     depth-=1
     if depth==0:
      yield name,text[j:k+1];i=k+1;break
   k+=1
  else:break
defs={};dups=[];counts={}
for p in files:
 t=open(p,encoding='utf-8-sig').read();local=0
 for full,blk in blocks(t):
  name=full.split(':',1)[1]
  converted=re.sub(r'^\(symbol\s+"Protoflow:[^"]+"', '(symbol "'+name+'"',blk,count=1)
  h=hashlib.sha256(converted.encode()).hexdigest()
  if name in defs and defs[name]['hash']!=h:dups.append({'name':name,'file':p,'existing_hash':defs[name]['hash'],'new_hash':h})
  elif name not in defs:defs[name]={'block':converted,'hash':h,'source':os.path.basename(p)}
  local+=1
 counts[os.path.basename(p)]=local
out=SRC+r'\Protoflow.kicad_sym'
with open(out,'w',encoding='utf-8') as f:
 f.write('(kicad_symbol_lib (version 20231120) (generator "kicad_symbol_editor")\n')
 for name,z in sorted(defs.items()):f.write(z['block']+'\n')
 f.write(')\n')
summary={'source_sheets':len(files),'sheet_symbol_counts':counts,'unique_symbols':len(defs),'duplicate_definition_conflicts':dups,'output':out,'output_sha256':hashlib.sha256(open(out,'rb').read()).hexdigest()}
json.dump(summary,open(ROOT+r'\_evidence\REVE_PROTOFLOW_LIBRARY_RECOVERY.json','w',encoding='utf-8'),indent=2)
print(json.dumps({k:v for k,v in summary.items() if k!='duplicate_definition_conflicts'},indent=2))
if dups:print('DUPLICATE_CONFLICTS',json.dumps(dups,indent=2))
