# Verified standard-reference cross-reference — RevE

Live PCB SHA-256: `7ae8ecc628f995db7e7e11fdc045936b881f02ed0ba3a7950fcfef77622f925d`

- Live PCB footprints: 597
- Standard Rockchip reference identities verified by reference/value/pad geometry: 513
- Latest schematic mapping unique: 32
- UUID-confirmed: 4
- Same-reference electrical matches: 12
- Unique topology/value matches: 16
- Safe-to-renumber latest schematic without an existing-reference collision: 19
- Ambiguous topology groups: 153
- Same-reference electrical conflicts: 407
- No candidate: 0

## Disposition

Only exact reference/value/pad-geometry matches are marked as standard Rockchip identities. Electrical differences to the Rockchip board are recorded per pad. Latest schematic references are mapped only through exact UUID, exact same-reference pad-net identity, or a unique one-to-one normalized value/net topology match. All ambiguous and conflicting cases remain HOLD. No live PCB or schematic was modified.
