# GitHub publication manifest — 2026-12-11

Branch: `identity-reconciliation-2026-12-11`
Base: `ad24a272f7e1d6272bb9d74e719bb2dd80c0f6b2`

This branch publishes the current authoritative FlexPassport RK3588 RevE engineering working files and the focused reconciliation evidence. It is an engineering/WIP publication, not a fabrication release.

## Included
- All 27 modified tracked project files: 26 schematic sheets and the current working PCB plus footprint library table.
- Rockchip 597-footprint cross-reference CSV/JSON/Markdown reports.
- The 84 PCB-only product-extension identity register (CSV/JSON/Markdown).
- Post-renumber and post-1V8-rail-split board/schematic audit CSV/JSON, netlist and ERC evidence.
- Reference renumber and 1V8 rail-split change records.
- Reproducible focused audit scripts.

## Identity status
- 513/597 PCB footprints verified against the Rockchip reference by reference, value and pad geometry.
- 508/513 additionally have exact pad-to-net parity with the Rockchip reference.
- The remaining 84 are absent from the Rockchip reference and are classified as product-extension PCB identities. None has an exact-reference entry in the current latest schematic. Their source product-extension schematic/BOM and pin-net mapping still need recovery; they are not arbitrarily renumbered.

## Electrical / PCB status
- Schematic reference alignment and the 1.8 V rail split are documented; the latest schematic ERC passed with zero violations.
- Four core-device pin maps and remaining schematic/PCB identity mappings still require engineering verification.
- The current PCB is included as a working snapshot only. No claim of full schematic synchronization, completed missing-footprint placement, DRC sign-off, or fabrication readiness is made.
- Existing PCB placement/copper was not modified during the identity reconciliation pass.

## Deliberately excluded
Temporary probe boards, rejected routing candidates, generated `.prl` state, duplicate backups, and the 318 MB raw PCB inventory JSON are excluded. They are not release project sources; focused summaries and audit artifacts are included instead.
