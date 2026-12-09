import pcbnew,collections,json
p=r'E:\PCB_DESIGN\FlexPassport_GitHub\engineering\120x80-core-power-routing-recovery-trial7\2026-12-08\FlexPassport_RK3588_120x80_CORE_POWER_TRIAL7.kicad_pcb'
b=pcbnew.LoadBoard(p); d=collections.defaultdict(list)
for z in b.Zones(): d[z.GetNetname()].append(z.GetLayerName())
for n in ['VDD_CPU_LIT_S0','VDD_0V75_S0','VDDA_0V85_S0','VCC_1V8_S0','PMIC_SW2','VCC_1V8_S3','VDD_NPU_S0','VDD_LOG_S0','VDD_VDENC_S0','VDD_GPU_S0','GND']:
 print(n, len(d[n]), d[n])
