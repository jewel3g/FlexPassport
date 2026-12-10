# Rev D — 40-reference identity and endpoint connectivity audit
Date: 2026-12-10  
Tool: KiCad 10.0.8 PCB API + exported schematic XML netlist  
Disposition: **HOLD — no safe component remap is currently provable**

## Scope and immutable baseline
Reviewed all 60 conflicting pad records across 40 PCB references in the selected Trial 6 board copy. The PCB was loaded read-only for connectivity analysis. No board, schematic, footprint, pad net, track, via, zone, outline, placement, or routing edit was made.

PCB SHA-256 before/after audit: `fc33e8a100ecf04f8eda362e7494b9465bb34a5b53d53803eb87450e5302e966`.

## Findings
- 60/60 conflicting pad nets differ from the exported current schematic netlist.
- 58/60 same-reference component values differ between the PCB footprint and schematic symbol.
- 60/60 affected PCB footprints have an empty KiCad schematic-instance path; there is no UUID/path link to establish that the footprint is the same physical component instance as the symbol sharing its reference text.
- Heuristic identity candidates are non-discriminating: 59/60 pad records have eight equally scored candidates (score 8); the remaining record has four equally scored candidates (score 3). No unique candidate can be approved from this evidence.
- KiCad connectivity API results: 19/60 pads have other connected pads on the same copper net; 8/60 have connected track objects; 10/60 have connected zones. These categories overlap.

## Critical live-copper examples
- C1201.1 and C1202.1: VDDQ_DDR_S0 copper; each reports 33 other connected pads, 140 connected tracks and 2 zones.
- R1201.2, R1202.2 and R1203.2: VDDQ_DDR_S0 copper; each reports 33 other connected pads, 140 connected tracks and 2 zones.
- R1204.1: VDDQ_DDR_CK_S0, 4 other connected pads and 46 tracks.
- R1205.1: VDDQ_DDR_CKE_S3, 4 other connected pads and 43 tracks.
- R1205.2: VDD2_DDR_S3, 89 other connected pads, 264 tracks and 1 zone.
- C1019.2, C1602.2 and C1801.2 are on GND copper connected to 407 other pads and 4 zones each.

The full per-pad connectivity, including connected pads, tracks, zones, current board net, schematic net and component values, is in `REV_D_CONFLICT_CONNECTIVITY_VERIFIED.json`. The executable audit is `audit_conflict_connectivity_verified.py`.

## Resolution decision
No reference was reassigned and no pad net was changed. A text-only remap would disconnect or mislabel existing copper, and the 129/129 previously verified DDR signal endpoint groups must remain preserved. The candidate scan cannot determine whether a PCB component is an obsolete part, a repurposed reference, or the intended schematic component because the footprint instance paths are empty and the alternatives tie.

Before editing, establish the exact source schematic/BOM revision that generated this Trial 6 PCB, or approve a controlled rebuild of the 40 affected component identities against the current schematic. For each affected component, the next change must explicitly specify physical identity, pad mapping, target nets, attached copper disposition, and any required reroute. Do not blanket-update the PCB from schematic.

## Gate status
- Identity resolution: **BLOCKED — 0 uniquely proven remaps**.
- Endpoint connectivity audit: **COMPLETE — 60 pads inspected**.
- PCB geometry/copper preservation: **PASS — SHA-256 unchanged**.
- Full schematic/PCB synchronization: **NOT PASS**.


## User-directed protected-reference decision — 2026-12-10
The user explicitly directed that the following seven enumerated references remain unchanged: **C1201, C1202, R1201, R1202, R1203, R1204 and R1205**. Although the request described these as “six references”, the enumerated list contains seven; all seven have been protected.

Protection applies to the complete component identity and every pad:
- No net relabelling.
- No pad-net reassignment.
- No footprint replacement or reference remapping.
- No schematic-to-PCB update affecting these references.
- Preserve existing tracks, vias, zones and connected copper.
- Keep them excluded from all automated/controlled identity-remap proposals unless the user later changes this instruction.

The generated register REV_D_PROTECTED_DDR_REFERENCE_REGISTER_2026-12-10.json records **7 protected references / 12 conflicting pad records**, with per-pad board/schematic net and value comparison plus connected-pad/track/zone counts.

## Independent review of the remaining conflicts
The protected references were excluded from a separate review of the remaining **33 references / 48 conflicting pad records**. The existing identity-candidate evidence produced **0 uniquely best candidate records and 48 ambiguous records**. This means no remaining component can safely be reassigned from the present evidence: candidate-score ties do not establish physical component identity, and the affected footprints still lack schematic-instance UUID/path linkage.

A filtered review is saved as REV_D_REMAINING_IDENTITY_REVIEW_2026-12-10.csv. The protected-reference register and this filtered review are evidence artifacts only. **No PCB or schematic changes were made.** No remap was guessed or applied.

## Updated gate status
- Protected-reference policy: **RECORDED — 7 references / 12 pad records**.
- Protected copper and labels: **UNCHANGED**.
- Remaining identity review: **COMPLETE AS AN EVIDENCE REVIEW — 33 references / 48 pad records**.
- Proven remaining remaps: **0**.
- PCB SHA-256: unchanged at fc33e8a100ecf04f8eda362e7494b9465bb34a5b53d53803eb87450e5302e966.
- Full schematic/PCB synchronization: **NOT PASS — identity authority/linkage remains unresolved**.

Next safe requirement: obtain the exact schematic/BOM revision that generated the Trial 6 board, or provide verified per-component physical identity mapping. Until then, preserve all copper and leave all 33 remaining identities on HOLD.
