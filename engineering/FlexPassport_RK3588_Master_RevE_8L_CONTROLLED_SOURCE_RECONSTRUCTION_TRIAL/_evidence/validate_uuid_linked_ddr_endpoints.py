import os,sys,json,xml.etree.ElementTree as ET,collections,hashlib
sys.path.insert(0,r'C:\Program Files\KiCad\10.0\bin')
import pcbnew
ROOT=r'E:\PCB_DESIGN\FlexPassport_RK3588_Master_RevE_8L_CONTROLLED_SOURCE_RECONSTRUCTION_TRIAL'
B=ROOT+r'\candidates\rockchip_reference_core_uuid_link_trial\FlexPassport_RK3588_Master_RevE_RK3588_REFERENCE_CORE_PARITY_TRIAL.kicad_pcb'
N=ROOT+r'\reference_design\rockchip_rk3588_template\Rockchip_Reference_Template_Netlist_KICADXML.xml'
b=pcbnew.LoadBoard(B);core={'U1000','U3800','U3801'}
board={}
for f in b.GetFootprints():
 for p in f.Pads():
  if p.GetNetname():board.setdefault(p.GetNetname(),set()).add((f.GetReference(),p.GetNumber()))
ref={}
x=ET.parse(N).getroot()
for n in x.findall('./nets/net'):
 ref[n.get('name')]={(z.get('ref'),z.get('pin')) for z in n.findall('node')}
def groups(src):
 d={}
 for name,ep in src.items():
  g=frozenset((r,p) for r,p in ep if r in core)
  if len(g)>=2 and any(r=='U1000' for r,p in g) and any(r in ('U3800','U3801') for r,p in g):
   d[g]=name
 return d
bg=groups(board);rg=groups(ref)
def kind(n):
 u=n.upper()
 if u.startswith('DDR_CH') or u.startswith('DDR_RESET') or u.startswith('DDR_ALERT'):return 'DDR_SIGNAL'
 if 'DDR' in u and any(k in u for k in ('VDD','VCC','VREF','VDDQ','VDD2','VDD1')):return 'DDR_POWER'
 return 'OTHER'
signals={g:n for g,n in bg.items() if kind(n)=='DDR_SIGNAL'}
rsignals={g:n for g,n in rg.items() if kind(n)=='DDR_SIGNAL'}
powers={g:n for g,n in bg.items() if kind(n)=='DDR_POWER'}
rpowers={g:n for g,n in rg.items() if kind(n)=='DDR_POWER'}
layers=[str(pcbnew.BOARD.GetStandardLayerName(i)) for i in range(64) if b.IsLayerEnabled(i) and pcbnew.IsCopperLayer(i)]
out={'board_sha256':hashlib.sha256(open(B,'rb').read()).hexdigest(),'enabled_copper_layers':layers,'signal_group_count_board':len(signals),'signal_group_count_reference':len(rsignals),'signal_groups_exact':len(set(signals)&set(rsignals)),'signal_groups_board_only':len(set(signals)-set(rsignals)),'signal_groups_reference_only':len(set(rsignals)-set(signals)),'power_group_count_board':len(powers),'power_group_count_reference':len(rpowers),'power_groups_exact':len(set(powers)&set(rpowers)),'signal_names_board':sorted(signals.values()),'signal_names_reference':sorted(rsignals.values()),'power_names_board':sorted(powers.values()),'power_names_reference':sorted(rpowers.values()),'all_signal_endpoint_sets_match':set(signals)==set(rsignals),'all_power_endpoint_sets_match':set(powers)==set(rpowers)}
json.dump(out,open(ROOT+r'\_evidence\REVE_UUID_LINKED_DDR_ENDPOINT_VALIDATION.json','w',encoding='utf-8'),indent=2)
print(json.dumps({k:v for k,v in out.items() if not k.endswith('_names')},indent=2))
