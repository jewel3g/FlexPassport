# USB-C PD/PPS 60W Rev B trial delta

This directory contains a **partial change package**, not a standalone KiCad project. It contains the modified child schematic sheets, trial symbol/footprint assets, ERC evidence and engineering notes for the USB-C PD/PPS 60W work.

## Integration instructions

- Apply these files only to the matching USB_C_PD_60W_TRIAL_REV_B project.
- Do not overwrite or promote the authority schematic or PCB.
- The root schematic references other child sheets and project libraries that are not duplicated in this delta folder. Keep the existing project tree intact.
- Merge the included local library entries into the project's existing sym-lib-table and fp-lib-table; do not discard unrelated library entries.
- The MOSFET symbol/footprint is a trial candidate and is not manufacturer-qualified.
- The current ERC result is 0 errors and 5 pre-existing isolated-label warnings.
- No trial PCB placement/routing, DRC or thermal validation has been completed.

See POWER_STAGE_IMPLEMENTATION_REPORT_2026-12-08.md and POWER_STAGE_REGISTER_CONFIG_2026-12-08.md.

[executed on device: DESKTOP-3RIF576 (bfbac76a-58e1-4b77-b9b1-a7b28e5214c8)]