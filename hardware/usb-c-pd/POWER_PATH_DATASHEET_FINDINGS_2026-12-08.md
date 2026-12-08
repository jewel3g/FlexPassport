# USB-C PD/PPS power-path datasheet findings
Date: 2026-12-08
Repository: jewel3g/FlexPassport

## TPS25730A sink capability
TI's current TPS25730A datasheet identifies a 20 V / 5 A sink-capable controller. Its ADCIN3/ADCIN4 table includes a 4.5 A operating-current and 5 A maximum-current configuration (decoded values 4 and 7). TI's EVM guide also gives the decoded settings for a 5 V to 20 V sink range and 3 A operating/maximum current (ADCIN1=0, ADCIN2=7, ADCIN3=3, ADCIN4=1).

This proves the controller family has the required configuration capability. It does NOT prove the present board's resistor straps, external power-path MOSFETs, connector, cable, eFuse, copper or thermal design support 100 W. The physical schematic values and complete input path must still be audited.

Sources:
- https://www.ti.com/lit/ds/symlink/tps25730a.pdf (SLVSJG8A, Rev. A; Table 8-7 and related sink capability tables)
- https://www.ti.com/lit/ug/slvudq2a/slvudq2a.pdf (TPS25730A EVM guide, Rev. A; ADCIN configuration examples)

## TPS25947 U55 constraint
TI lists TPS25947 operating input range as 2.7 V to 23 V and continuous absolute maximum as 28 V. The family supports adjustable OVLO or fixed OVC clamp variants. The fixed OVC clamp thresholds listed by TI are 3.8 V, 5.7 V and 13.8 V, which are not a 20 V clamp setting. Therefore, if TPS259470ARPWR is retained for a programmable 20 V VBUS path, the design must use the adjustable OVLO/cutoff configuration and prove the threshold tolerance and transient envelope remain within the device's 23 V operating and 28 V absolute-maximum limits. Do not use the fixed OVC clamp mode as a 20 V protection setting. Also verify the exact suffix-specific behavior and resistor equations in the datasheet before schematic placement.

Sources:
- https://www.ti.com/lit/ds/symlink/tps25947.pdf (SLVSFC9C, Rev. C, May 2026)
- https://www.ti.com/product/TPS25947/part-details/TPS259470ARPWR

## TPS55288-Q1 reference design caution
TI's TPS55288EVM-045 reference design uses two external buck-leg MOSFETs, 4.7 uH inductor, 0.1 uF bootstrap capacitors, 10 mOhm output sense resistor and a multi-capacitor input/output network. These are reference-design starting points only. The EVM's exact operating envelope and component selections must not be copied blindly into this board; recalculate for the selected 20 V / 3 A source limit, thermal constraints, controller settings and near-equal VIN/VOUT operation.

Sources:
- https://www.ti.com/lit/ug/slvubo4b/slvubo4b.pdf (TPS55288EVM-045 user guide)
- https://www.ti.com/lit/ds/symlink/tps55288-q1.pdf (SLVSFQ7A)

## Required actions
1. Read the actual U2/TPS25730A strap resistor values and compare against the chosen ADCIN codes; verify the external input path.
2. Recalculate U2/eFuse current limit, input connector/cable rating, MOSFET SOA and thermal dissipation for 100 W.
3. For U55, select adjustable OVLO behavior, calculate threshold min/max over resistor and device tolerances, and verify VBUS overshoot and transient limits. Reconsider the device if adequate margin cannot be demonstrated.
4. For U54, derive a board-specific BOM and calculations from the EVM topology, not a copied BOM.
