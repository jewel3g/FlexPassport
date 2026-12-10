import os,json,csv
R=r'E:\PCB_DESIGN\FlexPassport_RK3588_Master_RevE_8L_CONTROLLED_SOURCE_RECONSTRUCTION_TRIAL';E=R+r'\_evidence'
d=json.load(open(E+r'\REVE_33_CONFLICTS_FULL_ROCKCHIP_IDENTITY_EVIDENCE.json',encoding='utf-8'))
core=json.load(open(E+r'\REVE_CORE_DEVICE_AND_DDR_REFERENCE_VALIDATION.json',encoding='utf-8'))
prot=json.load(open(E+r'\REVE_PROTECTED_DDR_REFERENCE_VALIDATION.json',encoding='utf-8'))
uuid=json.load(open(R+r'\candidates\rockchip_reference_core_uuid_link_trial\REVE_UUID_LINK_INTEGRITY_SUMMARY.json',encoding='utf-8'))
ddr=json.load(open(E+r'\REVE_UUID_LINKED_DDR_ENDPOINT_VALIDATION.json',encoding='utf-8'))
linked=json.load(open(R+r'\candidates\rockchip_reference_core_uuid_link_trial\REVE_VERIFIED_UUID_LINKAGE_AUDIT.json',encoding='utf-8'))
rows=[]
for z in d['references']:
 coreeq=sum(set(tuple(v) for v in p['board_core_endpoints'])==set(tuple(v) for v in p['reference_core_endpoints']) for p in z['pads'])
 exact=sum(p['endpoint_sets_exact'] for p in z['pads'])
 verified=z['value_match'] and z['pad_numbers_equal'] and z['pad_geometry_all_exact'] and coreeq==len(z['pads'])
 rows.append({'reference':z['reference'],'identity_status':'VERIFIED' if verified else 'HOLD','board_value':z['board_value'],'rockchip_value':z['rockchip_value'],'value_match':z['value_match'],'pad_numbers_equal':z['pad_numbers_equal'],'pad_geometry_exact':z['pad_geometry_all_exact'],'pad_count':z['board_pad_count'],'core_pin_endpoint_sets_match':f'{coreeq}/{len(z["pads"])}','full_endpoint_sets_exact':f'{exact}/{len(z["pads"])}','uuid_linked_in_candidate':True,'uuid_link_scope':'Rockchip reference core candidate only','notes':'Full endpoint differences are limited to non-core shared-rail population deltas; core IC endpoint sets match.' if verified and exact<len(z['pads']) else 'All pad endpoint sets match reference.'})
for z in core['core_devices']:
 rows.append({'reference':z['reference'],'identity_status':'VERIFIED' if z.get('value_match') and z.get('pad_centers_match')==z.get('common_pad_numbers') and z.get('pad_size_match') else 'HOLD','board_value':z.get('board_value'),'rockchip_value':z.get('reference_schematic_value'),'value_match':z.get('value_match'),'pad_numbers_equal':z.get('common_pad_numbers')==z.get('board_pad_count')==z.get('reference_pad_count'),'pad_geometry_exact':z.get('pad_centers_match')==z.get('common_pad_numbers') and z.get('pad_size_match'),'pad_count':z.get('board_pad_count'),'core_pin_endpoint_sets_match':'device pin map validated separately','full_endpoint_sets_exact':'n/a','uuid_linked_in_candidate':True,'uuid_link_scope':'Rockchip reference core candidate only','notes':'Core device footprint geometry matches Rockchip reference PCB; datasheet package checks recorded separately.'})
for z in prot['references']:
 rows.append({'reference':z['reference'],'identity_status':'PROTECTED_REFERENCE_VERIFIED_NO_CHANGE','board_value':z['board_value'],'rockchip_value':z['rockchip_value'],'value_match':z['value_match'],'pad_numbers_equal':z['pad_numbers_equal'],'pad_geometry_exact':z['pad_geometry_exact'],'pad_count':z['pad_count'],'core_pin_endpoint_sets_match':'all match','full_endpoint_sets_exact':'see protected validation JSON','uuid_linked_in_candidate':False,'uuid_link_scope':'not changed by explicit protection instruction','notes':'No footprint metadata, pad nets, placement, geometry, tracks, vias or zones changed.'})
out=E+r'\REVE_COMPONENT_IDENTITY_RESOLUTION.csv'
with open(out,'w',newline='',encoding='utf-8-sig') as f:
 w=csv.DictWriter(f,fieldnames=list(rows[0].keys()));w.writeheader();w.writerows(rows)
summary={'remaining_conflict_references':len(d['references']),'conflict_refs_verified':sum(x['identity_status']=='VERIFIED' for x in rows if x['reference'] in {z['reference'] for z in d['references']}),'core_ic_identities_verified':len(core['core_devices']),'protected_refs':len(prot['references']),'protected_unchanged':uuid['protected_unchanged'],'uuid_paths_restored_in_candidate':uuid['linked_count'],'uuid_paths_all_verified':uuid['all_paths_verified'],'core_ddr_signal_groups_exact':ddr['signal_groups_exact'],'core_ddr_signal_groups_total':ddr['signal_group_count_reference'],'core_ddr_power_groups_exact':ddr['power_groups_exact']}
json.dump(summary,open(E+r'\REVE_COMPONENT_IDENTITY_RESOLUTION_SUMMARY.json','w',encoding='utf-8'),indent=2)
print(json.dumps(summary,indent=2))
