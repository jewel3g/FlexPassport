# DDR and PMIC recovery gate

The RevM.09C donor is preserved as the electrical baseline. Native KiCad connectivity reaches both ends of all 129 scoped DDR signal nets. The baseline checksum covers 4,435 signal copper primitives, including their geometry, layers, widths and via data. The processor and DRAM placements have a separate record in the audit. Scoped GND is one connected group of 538 pads.

## PMU supply

The H1R0 schematic identifies VCC1V8_PMU_DDR_S3 as a nominal 1.8 V rail. The default feed is RK806-1 U2200.25 (VOUT10) and L2208.1 on VCC_1V8_S3, then R2211. R2210 is marked DNP in the reference. Its alternate feed must remain isolated unless the population and sequencing design changes.

Native copper connectivity confirms U2200.25, L2208.1 and R2211.2 share the source-side island. On the load side, R2211.1 reaches all 16 memory VDD1 pads and their local decouplers. The isolated island consists of U1000.N28, U1000.R27, C1107.1 and C1112.1. The earlier 2/18 figure was measured from the processor island. From the regulator-side selector, the measured reach is 16/18. The intended operation is to join the two existing same-net islands while preserving the selector and both decoupling branches.

The separately stored exact H1R0 KiCad reference also measures 16/18 with the same two processor pads isolated. The gap therefore exists in that imported reference as well as RevM.09C.

## Other measured DDR supplies

| Rail | Copper reach on the measured package scope |
|---|---|
| VDD2_DDR_S3 | L2202.1 reaches 48/48 memory pads |
| VDDQ_DDR_S0 | L2204.1 reaches 10/10 processor pads |
| VDDQ_DDR | R3808.1 reaches 40/40 memory pads |
| VDD_DDR_S0 | L2200.1 reaches 12/12 processor pads |

These are same-net copper graph measurements. The audit also records the processor CK and CKE supply branches and other detected package supply islands. A connected rail fails acceptance if it has a short to another net.

## Trial disposition

The separate zone-refill DRC retained 42 total shorts, including 11 tagged to DDR-related objects. The DDR-tagged clearance count rose from 131 to 153. The refill was rejected. The donor parent remains byte-for-byte unchanged.

The donor file records eight copper layers and nominal 1.6 mm board thickness without an embedded physical stackup. Master has an embedded stackup, but thickness and layer count alone cannot qualify dielectric spacing, foil thickness, impedance, or via technology. Copper transfer and accepted locks are held until stackup equivalence, the DDR power shorts, and the isolated processor PMU branch are resolved. No power bridges, new escape vias, or stitching were committed in this pass.
