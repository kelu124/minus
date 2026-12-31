# 0024 — v1.2 order readiness (2026-12-20)

**Status:** current (as of 2026-12-20) · type: project

**v1.2 can be fabricated, but not fully assembled by JLC yet; no v1.2 board has been built or tested.**

- **Blocking (JLC stock 0 on 2026-12-20):** U9 PIC32AK1216GC41048-I/PT C46545915 (no other 48-pin listing) and the SMAs RF3/RF22
  C6363889. Sourcing not decided.
- **Swapped (owner approved):** U3 MIC4427YMM C152165 → C144222 (`-TR`, 88 in stock); U6 AP2112K-3.3TRG1 C51118 → C23380830 (84181).
  Same footprints. JLC outputs re-exported by the owner 2026-12-20 17:47 and checked: BOM has both numbers, copper unchanged.
- **Correction 2026-12-31:** C23380830 is a **TECH PUBLIC** AP2112K, not the Diodes Inc. part; C51118 (Diodes) is back in stock (16 548). Owner to
  decide. Same day: U9 and the SMAs still 0, U3 84. A same MPN on LCSC does not mean the same maker: check the brand too.
- **Parts data (2026-12-31):** every fitted part has `Manufacturer` and `MPN` = the LCSC record of its `LCSC Part` (schematic and PCB). When an LCSC
  number changes, change all three, then run `python3 hardware/make_bom.py` (writes `minUS_bom.csv`, fails if it differs from `production/bom.csv`).
- **Latest export 2026-12-20 17:59** (front text "rp2354A", white panel on the back): checked against the saved PCB, only silkscreen changed.
- **Recommended, not decided:** move the In1 tracks off the GND plane first; order ~5 boards for validation before any volume.
- **Before ordering:** re-check stock; check U3/U6 pin 1 in the JLC placement preview.
- **How to apply:** stock is per LCSC number, so a 0 may only mean another listing of the same MPN has the stock: search by MPN too.
  Compare re-exported Gerbers with the lines sorted: KiCad can reorder nets, which looks like a copper change in a plain diff.

Related: [[0006-pricing-basis]], `TODO_HARDWARE.md`, log 2026-12-20 session 16.
