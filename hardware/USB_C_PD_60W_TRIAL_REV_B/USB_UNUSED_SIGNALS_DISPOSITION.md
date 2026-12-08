# USB unused-signal disposition

Date: 2026-12-08
Scope: USB_C_PD_60W_TRIAL_REV_B only

## Decision
No new USB-A connector was added in this pass. The legacy J1801 USB1070-30-B symbol is DNP and belongs to an older USB3 Type-A sheet/project instance. Its existing pin mapping is already tied to legacy Type-C / SuperSpeed-related nets, so it was not safe to repurpose it as a new RK3588 USB Host port. No replacement connector footprint was selected or verified.

## Schematic changes
- Removed isolated global labels RK_USB2A1_D_N and RK_USB2A1_D_P from the RK3588 core sheet.
- Removed isolated global labels RK_USB20_HOST0_RAW_N and RK_USB20_HOST0_RAW_P from the RK3588 core sheet.
- Added No Connect markers at the corresponding RK3588 U28 USB Host1 and Host0 pins.
- Removed the isolated RK_DEBUG_VTREF global label from the debug passives sheet and marked the DNP R500 pin as No Connect.
- No power, data, or ground nets were tied together to silence ERC.
- Main PCB authority project was not modified.

## Verification
- Before cleanup: 5 ERC violations, all isolated-pin-label warnings.
- After cleanup: KiCad 10.0.8 ERC reports 0 violations.
- This is an ERC cleanup only. It does not mean a new USB-A port has been implemented or that USB Host0/Host1 are available at a connector.

## Backups
Original child sheets were preserved as:
- 020_03_RK3588_Core_devices_1.kicad_sch.pre_unused_pin_cleanup_20261208.bak
- 091_RK_GPIO_Debug_passives_1.kicad_sch.pre_unused_pin_cleanup_20261208.bak
