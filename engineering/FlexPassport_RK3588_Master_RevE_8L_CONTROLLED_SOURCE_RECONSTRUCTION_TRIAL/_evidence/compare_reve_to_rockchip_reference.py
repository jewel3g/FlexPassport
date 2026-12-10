import xml.etree.ElementTree as ET,os,json,collections,hashlib
paths={
'rockchip_template':r'E:\PCB_DESIGN\FlexPassport_RK3588_Master_RevE_8L_CONTROLLED_SOURCE_RECONSTRUCTION_TRIAL\reference_design\rockchip_rk3588_template\Rockchip_Reference_Template_Netlist_KICADXML.xml',
'revB_master':r'E:\PCB_DESIGN\FlexPassport_RK3588_Master_RevD_8L_SYNC_TRIAL\_evidence\NETLIST_RESOLVE_RECHECK_20261209.xml',
'revD_current':r'E:\PCB_DESIGN\FlexPassport_RK3588_Master_RevD_8L_SYNC_TRIAL\_evidence\REV_D_CONFLICT_REVIEW_NETLIST.xml'}
out={}
for name,p in paths.items():
 x=ET.parse(p).getroot();cs=[]
 for c in x.findall('./components/comp'):
  val=c.findtext('value','');ref=c.get('ref')
  if any(k in val.lower() for k in ('rk3588','rk806','lpddr','dram','sdram','k4ube','emmc')) or ref in ('U27','U28','U29','U30'):
   cs.append({'ref':ref,'value':val,'footprint':c.findtext('footprint',''),'tstamps':c.findtext('tstamps',''),'sheetpath':c.find('sheetpath').attrib if c.find('sheetpath') is not None else {}})
 nets=[]
 for n in x.findall('./nets/net'):
  nodes=[(q.get('ref'),q.get('pin')) for q in n.findall('node')]
  if any((r or '').startswith('U') for r,pin in nodes) and any(k in n.get('name','').upper() for k in ('DDR','LP4','LPDDR','VDDQ','VDD2','VDD1')):
   nets.append({'name':n.get('name'),'nodes':nodes})
 out[name]={'component_count':len(x.findall('./components/comp')),'net_count':len(x.findall('./nets/net')),'core_components':cs,'ddr_power_and_signal_nets':nets}
print(json.dumps(out,indent=2))
