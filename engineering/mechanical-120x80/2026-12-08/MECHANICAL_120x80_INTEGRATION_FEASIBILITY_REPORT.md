# FlexPassport 120 x 80 mm mechanical template and integration feasibility

**Date:** 2026-12-08  
**Status:** Mechanical template verified; electronics integration blocked by protected-routing envelope  
**Authority PCB:** `FlexPassport_RK3588_RevA.kicad_pcb`  
**Mechanical template:** `FlexPassport_MECHANICAL_TEMPLATE_120x80_R5.kicad_pcb`

## Mechanical template

A separate KiCad board file was created with:

- Edge.Cuts: 120.000 mm x 80.000 mm
- Four exact 5.000 mm radius, 90-degree corner arcs
- Four standard `MountingHole:MountingHole_2.7mm` NPTH footprints
- Hole centres: (6,6), (114,6), (6,74), (114,74) mm
- Drill: 2.7 mm
- Board thickness: 1.6 mm
- Copper layers: 8

All four corner arcs were reloaded from the saved PCB and independently verified at R=5.000 mm and 90.000 degrees. All four mounting-hole footprints were reloaded and their actual drill size and positions were checked.

KiCad 10.0.8 DRC result for this mechanical template: **0 violations, 0 unconnected items**.

## Why the electronics were not merged into this outline

The current Trial 4 board contains 587 footprints, 21,583 track segments, 2,426 vias and 192 copper zones.

The protected-core IC footprints themselves occupy a smaller region, but their connected non-ground copper does not. Extracting the routed segments on nets connected to RK3588 U1000, DDR U3800/U3801 and PMIC U2200 gives an envelope of approximately:

- X: -52.142 mm to +60.198 mm
- Y: -68.580 mm to +44.512 mm
- Span: 112.340 mm x 113.092 mm

This is before courtyard and board-edge clearances. The mechanical mounting-hole centres delimit a nominal 108 mm x 68 mm rectangle. The existing protected connected copper therefore cannot remain unchanged inside the requested 120 x 80 mm board. Some shared supply nets also reach existing peripheral destinations.

Drawing the new Edge.Cuts around the existing circuit would cut through routed copper and leave part of the PCB outside the physical board. Moving the peripheral footprints alone does not solve this.

## Current decision

The mechanical template is separate and must not be merged into the authority PCB as a populated design. The existing authority and Trial 4 files remain unchanged.

To obtain a populated 120 x 80 mm board while keeping SoC/DDR/PMIC circuitry inside the new Edge.Cuts, a redesign of the core-connected copper paths is required. That work must preserve DDR topology, impedance, length matching, power integrity, reference planes and return paths. It is not safe to silently crop or translate the current tracks.

Peripherals must be placed **outside the protected core region but inside the physical Edge.Cuts**, not beyond the PCB perimeter.

## Files

- `FlexPassport_MECHANICAL_TEMPLATE_120x80_R5.kicad_pcb`
- `FlexPassport_MECHANICAL_TEMPLATE_120x80_R5.kicad_pro`
- `MECHANICAL_TEMPLATE_120x80_DRC.json`
- `MECHANICAL_TEMPLATE_120x80.svg`
- `MECHANICAL_TEMPLATE_120x80_ACTUAL_GEOMETRY.json`
- `MECHANICAL_120x80_FEASIBILITY.json`
- `create_120x80_mechanical_template.py`
- `verify_120x80_actual_geometry.py`

**No claim is made that the 80-entry peripheral inventory has been placed on this mechanical template.**
