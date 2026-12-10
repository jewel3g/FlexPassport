import pcbnew,xml.etree.ElementTree as ET,os
r=r'E:\PCB_DESIGN\FlexPassport_RK3588_Master_RevD_8L_SYNC_TRIAL'; b=pcbnew.LoadBoard(os.path.join(r,'FlexPassport_RK3588_Master_RevD_8L_SYNC_TRIAL.kicad_pcb')); x=ET.parse(os.path.join(r,'_evidence','REV_D_CONFLICT_REVIEW_NETLIST.xml')).getroot(); c={z.attrib['ref']:z for z in x.findall('./components/comp')}
for ref in ['C1003','C1070','R1201','R1314']:
 f=next(z for z in b.GetFootprints() if z.GetReference()==ref); print(ref,'boardval',f.GetValue(),'fpid','fp' ,'path',f.GetPath().AsString(),'path methods',[m for m in dir(f.GetPath()) if 'KIID' in m or 'As' in m]); print('sch tstamp',c[ref].findtext('tstamps'),'sch sheetpath',c[ref].find('sheetpath').attrib if c[ref].find('sheetpath') is not None else None)


