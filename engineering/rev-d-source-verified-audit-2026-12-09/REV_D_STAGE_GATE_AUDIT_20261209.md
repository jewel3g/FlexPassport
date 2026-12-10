# Rev D stage-gate audit — 2026-12-09

## Decision

**HOLD — no net reassignment, footprint replacement, component placement, PCB update, copper edit, zone refill, or routing was performed.** The selected Trial 6 board and all existing DDR copper remain unchanged. The authority PCB remains untouched.

This pass deepened the 60-conflict and core-footprint review. It does not declare schematic/PCB synchronization complete.

## 1. The 60 net conflicts

The parity CSV contains 60 conflicting pad records across 40 board references: 26 capacitors and 14 resistors.

These are not safe label-only changes. The same-reference component values have materially changed in many cases, and the board pads remain physically connected to copper assigned to the old nets. Examples:

- C1003 pad 1: board VDD_GPU_S0; master schematic RK_VCC4V0_SYS.
- C1019: board 22uF capacitor on VDD_CPU_BIG0_S0/GND; schematic same reference is a 1nF, 2kV safety-rated HOLD option on SHARED_LAN_BS/SHARED_CHASSIS.
- R1201–R1205: board 240R/0R links on old DDR/EMMC-related nets; master schematic uses 22R SDMMC series resistors and different signal nets.
- R1301–R1304: board 0R links; master schematic assigns 100R/10k/4.7k qualification or reset functions and different nets.
- R1316/R1318: board 0R links; master schematic uses 10k standby/recessive defaults.
- C1801/C1802: board capacitors on old USB nets; master schematic identifies 100nF, 16V TX AC-coupling HOLD options with changed signal endpoints.

**Resolution rule:** do not change pad net names while existing copper remains connected to the old net. Each affected component must be reconciled by actual schematic identity, value, footprint, pad endpoints and connected copper topology. Where a reference was repurposed, the old board component must be treated as a different physical function; it cannot be accepted just because its reference designator matches. The 40-reference register is in `REV_D_NET_CONFLICTS.csv`; the initial candidate scan is in `REV_D_NET_CONFLICT_IDENTITY_CANDIDATES.json`. The latter is heuristic only and is not an approved component remap.

## 2. RK3588 footprint gate

Rockchip RK3588 package facts from the datasheet: FCBGA1088, 23mm body, 34×34 array, 0.65mm pitch, 1,088 populated balls. The current board has 1,088 pads; all 1,088 pad numbers and centers match the Rev B footprint map. Board copper lands are 0.299974mm circles. The current library definition uses 0.34mm circles and a 0.102mm local solder-mask margin.

The datasheet provides package/ball dimensions, not a controlled PCB land-pattern approval. The board footprint's local mask margin is unset; the Rev D project rule has 0.0mm solder-mask-to-copper clearance. Therefore the present mask opening cannot be assumed to be the desired NSMD opening. A 0.30mm land with a controlled +0.05mm mask expansion is a plausible engineering candidate at 0.65mm pitch, but must be confirmed against the assembler/fabricator's BGA process and stencil/X-ray requirements.

**Status:** pad-number and pad-center geometry passes; fabrication geometry is **not approved** until the solder-mask/paste process is confirmed. Do not enlarge the pads to 0.34mm merely to match the current library; that would alter the BGA escape geometry.

## 3. RK806 footprint gate

Rockchip RK806 datasheet Rev 1.2 specifies QFN68, 7×7mm, 68 peripheral leads, 0.35mm pitch, lead width 0.10–0.20mm, lead length 0.30–0.50mm and exposed pad 5.39–5.59mm.

The board footprint has 69 electrical pads (68 pins plus EP), 0.35mm pin pitch, 0.199898mm lead-pad width, 0.8001mm lead-pad length, and a 5.599938mm square EP. The current schematic-assigned library footprint uses 0.25×0.55mm peripheral lands and a 5.49mm EP. The board's peripheral pad centers are not coincident with the library centers after accounting for the board's 180-degree rotation; the detailed audit reported only 1/69 exact center matches. The board EP is at the package center, but the peripheral pad rows are displaced relative to the library pattern. The board EP also sits at the upper edge of the datasheet's stated EP size range.

The 0.20mm pad width is at the datasheet's maximum lead width, but the datasheet package drawing does not itself qualify the PCB land length, solder-mask expansion, or exposed-pad paste segmentation. The current single large EP paste aperture is also not a qualified void-control stencil design.

**Status: NOT APPROVED.** Use the Rockchip package drawing and a controlled land-pattern/stencil definition to create or select the correct 69-pad footprint. Do not replace U2200's footprint while its fanout remains connected; its pad geometry and existing tracks must be migrated together in a later controlled routing operation.

## 4. USB-C PD/PPS stage integration gate

The Rev B master schematic contains the intended stage and its control nets, but the Trial 6 PCB has no matching footprints for the PD ICs and power-stage components. Required stage includes U51 TPS26744EAAQRHBRQ1, U52/U53 TPS2553QDBVRQ1, U54 TPS55288QWRPMRQ1, U55 TPS259470ARPWR, Q5401/Q5402, L5401, C5401–C5416 and R5401–R5417. R5415 is required in the verified PA_SYNC path.

The Rev B implementation report explicitly states that PCB placement/routing, switching-loop review, thermal analysis, final MOSFET qualification, U55 threshold validation, connector mechanical validation, and transient/ESD validation remain open. The MOSFET footprint is explicitly a trial candidate, not manufacturer-qualified. The Rev B report also calls out the need for local input/output capacitor placement, tight Kelvin ISP/ISN routing, separated AGND/PGND with the specified join point, and short SW1/SW2 switching loops.

**Status:** schematic/netlist integration exists; PCB stage integration is absent. No footprints were added and no Update PCB from Schematic was run. Prior instruction that the user will run Update PCB remains in force. Before placement, the PD stage needs a mechanical placement envelope and final qualified package/part definitions; the high-current switching stage must be placed as a coherent block rather than scattered into leftover spaces.

## 5. Preserved invariants and next gates

- Authority PCB untouched.
- Rev D board copy remains unchanged from Trial 6 source at this stage.
- Eight copper layers and existing DDR routing preserved.
- 129/129 DDR signal endpoint groups remain verified.
- No net assignments changed.
- No footprint or pad geometry changed.
- No placement, copper, zone, outline, or routing change.
- Do not run Update PCB from Schematic on the user's behalf.

Next gates:
1. Build an endpoint-level remap table for the 40 conflicting references; identify repurposed parts and stale board parts before changing any net.
2. Obtain assembler/fabricator acceptance for the RK3588 0.30mm land and explicit mask/paste parameters.
3. Rebuild RK806 land/stencil geometry from Rockchip package drawing and validate pin-1 orientation and all 68 pad centers; only then migrate the fanout in a dedicated routing step.
4. Freeze qualified PD stage package definitions and a contiguous placement envelope, then add the stage to Rev D without touching existing DDR copper.
5. After the above, perform controlled copper/routing edits and run fresh ERC, DRC, short and full endpoint-connectivity audits.
