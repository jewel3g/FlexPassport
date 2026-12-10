# U51 control-signal resolution verification — 2026-12-09

Scope: USB_C_PD_60W_TRIAL_REV_B only.

## Result
The four U51 isolated-label concerns previously reported against the older Core_Recovery_TRIAL snapshot are already resolved in this Rev B trial. No speculative NC markers or new wires were added in this pass.

Fresh KiCad 10.0.8 hierarchical ERC:
- Errors: 0
- Warnings: 0
- Report: ERC_RESOLVE_RECHECK_20261209.rpt

Fresh netlist:
- NETLIST_RESOLVE_RECHECK_20261209.xml

## Verified U51 signal destinations
- U51.18 GPIO3/PA_PWM → RK_USB_PD_GPIO3_PA_PWM → U54.4 EN/UVLO. R5416.1 is on this control net; R5416.2 returns to U54_AGND as the defined enable pulldown.
- U51.21 GPIO6/PA_SYNC → RK_USB_PD_GPIO6_PA_SYNC → R5415 series path → U54.7 DITH/SYNC. C5416 is connected on the U54-side sync conditioning node.
- U51.22 GPIO7/I2C2_SCL → U54.5 SCL.
- U51.23 GPIO8/I2C2_SDA → U54.6 SDA.

U54.14 FB/INT is integrated on RK_USB_PD_POWER_FAULT_N with U51.16 and U55.4, and the 60 W power-stage connections are present in the exported netlist.

## Safety / scope
- This verification used the corrected Rev B trial folder, not the older Core_Recovery_TRIAL directory.
- No PCB file was edited, no Update PCB from Schematic was run, and no authority schematic/PCB was promoted.
- ERC is clean, but ERC cleanliness does not establish PCB synchronization, routing completion, DRC clearance, thermal performance, or hardware validation.
