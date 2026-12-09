# Trial 9 — remove all copper zones

This revision is based directly on the Trial 8 PCB and removes every copper zone on all 8 copper layers.

## Verified preservation
- Footprints: 455 before and after
- Tracks/vias: 20,548 before and after
- Net definitions: 639 before and after
- Copper layers: 8 before and after
- Copper zones: 40 before, **0 after**

No footprints, tracks, vias, net definitions, schematic files, or board outline geometry were intentionally changed. The board was saved as a separate Trial 9 file; Trial 8 remains unchanged.

## Electrical warning
Removing all zones also removes zone-based copper connections (commonly GND and power-plane connections). Net names and net assignments remain, but any electrical connection that depended on a removed zone is no longer physically present. This revision is for the requested polygon-removal inspection and is **not verified for fabrication**. A fresh refill is not performed because that would recreate the zones.
