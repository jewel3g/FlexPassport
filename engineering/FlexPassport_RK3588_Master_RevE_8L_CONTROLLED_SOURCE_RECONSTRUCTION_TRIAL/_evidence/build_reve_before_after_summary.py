import os,json,collections,hashlib
R=r'E:\PCB_DESIGN\FlexPassport_RK3588_Master_RevE_8L_CONTROLLED_SOURCE_RECONSTRUCTION_TRIAL';E=R+r'\_evidence';C=R+r'\candidates\rockchip_reference_core_uuid_link_trial'
def j(p):return json.load(open(p,encoding='utf-8-sig'))
base_drc=j(E+r'\REVE_BASELINE_DRC.json');cand_drc=j(C+r'\REVE_FINAL_DRC.json')
base_par=j(E+r'\REVE_BASELINE_PARITY_DRC.json');cand_par=j(C+r'\REVE_FINAL_PARITY_DRC.json')
base_erc=j(E+r'\REVE_BASELINE_ERC.json');cand_erc=j(C+r'\REVE_FINAL_ERC.json')
ddr=j(E+r'\REVE_UUID_LINKED_DDR_ENDPOINT_VALIDATION.json')
ident=j(E+r'\REVE_COMPONENT_IDENTITY_RESOLUTION_SUMMARY.json')
fp=j(E+r'\REVE_MISSING_EXTRA_FOOTPRINT_RECONCILIATION_SUMMARY.json')
uuid=j(C+r'\REVE_UUID_LINK_INTEGRITY_SUMMARY.json')
def counts(d,key):return dict(collections.Counter(z.get('type','unknown') for z in d.get(key,[])))
def erc_count(d):return sum(len(sh.get('violations',[])) for sh in d.get('sheets',[]))
def erc_types(d):return dict(collections.Counter(v.get('type','unknown') for sh in d.get('sheets',[]) for v in sh.get('violations',[])))
def shorts(d):return sum('short' in z.get('type','').lower() for z in d.get('violations',[]))
out={
'project_root':R,
'baseline_authority_board_sha256':uuid['sha256_before_after'][0],
'candidate_board_sha256':uuid['sha256_before_after'][1],
'baseline_board_drc_violations':len(base_drc['violations']),
'candidate_board_drc_violations':len(cand_drc['violations']),
'baseline_board_unconnected_items':len(base_drc['unconnected_items']),
'candidate_board_unconnected_items':len(cand_drc['unconnected_items']),
'baseline_short_violations':shorts(base_drc),
'candidate_short_violations':shorts(cand_drc),
'baseline_drc_violation_types':counts(base_drc,'violations'),
'candidate_drc_violation_types':counts(cand_drc,'violations'),
'baseline_erc_violations':erc_count(base_erc),
'candidate_erc_violations':erc_count(cand_erc),
'candidate_erc_violation_types':erc_types(cand_erc),
'baseline_schematic_parity_issues':len(base_par['schematic_parity']),
'candidate_schematic_parity_issues':len(cand_par['schematic_parity']),
'baseline_parity_types':counts(base_par,'schematic_parity'),
'candidate_parity_types':counts(cand_par,'schematic_parity'),
'footprint_reconciliation':fp,
'identity_resolution':ident,
'uuid_link_integrity':uuid,
'ddr_endpoint_validation':{k:v for k,v in ddr.items() if not k.endswith('_names')},
'full_synchronization_status':'HOLD_NOT_PASS',
'custom_usb_c_pd_integration':'NOT_STARTED_HOLD',
'no_blanket_update_pcb_from_schematic':True,
'no_legitimate_drc_suppression':True,
'no_component_additions_or_deletions':True}
json.dump(out,open(E+r'\REVE_BEFORE_AFTER_SUMMARY.json','w',encoding='utf-8'),indent=2)
print(json.dumps({k:v for k,v in out.items() if k not in ('baseline_drc_violation_types','candidate_drc_violation_types','baseline_parity_types','candidate_parity_types','footprint_reconciliation','identity_resolution','uuid_link_integrity','ddr_endpoint_validation')},indent=2))
print('BASE_PARITY',out['baseline_parity_types'])
print('CAND_PARITY',out['candidate_parity_types'])
print('BASE_DRC',out['baseline_drc_violation_types'])
print('CAND_DRC',out['candidate_drc_violation_types'])
