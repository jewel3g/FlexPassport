# TPS55288-Q1 firmware configuration reference

This is a calculated trial configuration for the 3 A output ceiling. Confirm the register map and timing against the exact TPS55288-Q1 datasheet revision and validate on hardware before use.

## Internal feedback and current limit

- VOUT_FS register 04h = 0x03: internal feedback ratio selection used by this design.
- IOUT_LIMIT register 02h = 0xBC: enable bit plus a 30 mV current-limit threshold.
- With a 10 mΩ sense resistor: I_LIMIT = 30 mV / 10 mΩ = 3.0 A.
- U54 pin 14 FB/INT is used as the fault-indicator output in internal-feedback mode. U54 fault and U55 FLT are monitored on U51 GPIO1.
- U54 current telemetry is read over I2C. Do not treat IOUT as an analog current-monitor pin.

## Internal-feedback voltage codes

Using the internal feedback ratio 0.0564 and the TPS55288 reference step, the starting codes are:

| Output target | REF code |
|---:|---:|
| 3.3 V | 0x007D |
| 5 V | 0x00D2 |
| 9 V | 0x019A |
| 15 V | 0x02C6 |
| 20 V | 0x03C0 |

The REF register code is a starting point for the firmware driver. Measure the actual output and apply the controller's documented register ordering, ramp and settling rules. PPS uses approximately 20 mV per code step across the 3.3 V to 20 V range.

## Suggested power sequencing

1. Confirm a valid 20 V input contract and read the available input-current/power budget.
2. Program the U54 REF target and 3 A current limit over I2C.
3. Configure U54 internal-feedback mode, switching frequency, current limit and protection settings.
4. Enable U54 and verify its status/fault state and VBUS sense.
5. Enable U55 through U51 PA_PPEXT; confirm AUXOFF indicates the path is available.
6. Only then advertise the fixed PDO/PPS capabilities supported by the current input and system-load budget.
7. On detach/fault, disable U55 first, assert U51 GPO2 to activate the U120 VBUS discharge FET, monitor PA_VBUS until below the discharge threshold, then disable/reprogram U54 and release discharge.
8. Reduce PDO/PPS capability or disable source output whenever the negotiated input contract, system load or temperature leaves insufficient headroom.

## Important limits

- J5 output remains limited to 3 A, maximum 60 W.
- The upstream input is 20 V / 5 A maximum and requires a 5 A e-marked cable and capable PD source.
- 100 W input is not a guarantee of 60 W output while the RK3588 board is under heavy load.
- U55 OVLO nominal threshold is approximately 22.08 V; calculated tolerance window is approximately 21.72 V to 22.55 V. Validate transient margin against U54's output limit and U55's operating/absolute maximum ratings.

[executed on device: DESKTOP-3RIF576 (bfbac76a-58e1-4b77-b9b1-a7b28e5214c8)]