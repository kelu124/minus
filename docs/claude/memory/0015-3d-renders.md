# 3D board renders (2026-11-11)

**How:** `python3 hardware/render_3d.py hardware/<board>` (add `--quick` for a fast draft) →
`<board>/minUS_F.png`, `minUS_B.png`, `minUS_angled.png` via `kicad-cli pcb render` (KiCad 10.0.6).
The design file is never edited; the script patches a temp copy.

**Why a script is needed:** the PCB's model paths point at the original author's Windows
library (`D:/Nzoia Systems/.../EasyEDA.3dshapes/`) or at an unset `${KICAD_3RD_PARTY}`.
Rendered as-is, the board shows bare pads only.

- EasyEDA models we have are vendored in `hardware/3dmodels/EasyEDA/` (~14 MB, collected from
  the sibling we_* repos).
- Missing EasyEDA models → closest stock KiCad model (`SUBST` table): RP2354A QFN-60 → QFN-56 7×7
  (body right, pin count not), PIC32AK → TQFP-48, TSSOP-16, SOT-23-5, SC-70-6, MSOP-8, LED 0603,
  2520 osc, 2016 inductor, U.FL (RF1/RF23 → Hirose U.FL-R-SMT-1).
- Substitutes whose native orientation differs get a `FIXUPS` entry: TSSOP-16 rot 270;
  U.FL offset (0, 0.4, 0) rot 90. U1 also had a stray duplicate model offset by 5.5 mm (dropped).
- **Owner rule:** always omit the 2×N pin headers (H6), the IDC box header (CN1) and the SMA
  edge connectors (RF3, RF22) from renders (`OMIT` list). The 1×1 headers H5/H10 have no model.
- Check new boards by cropping the render around each substituted part (orientation, pin-1 dot).

- 2026-11-22: OMIT now also matches stock KiCad `Connector_PinHeader_2.54mm:PinHeader_2x…` footprints, so the SAO header J3
  (stock `PinHeader_2x03_P2.54mm_Vertical`) is omitted like the other 2×N headers (owner, after one render with it shown). The
  `hardware/` renders show the v1.2 design; `datasheet/figures/minUS_*.png` stay the v1.1 renders (the datasheet documents
  the built v1.1 board) — do not copy new renders there until the datasheet moves to v1.2 (**done 2026-12-31, rev 0.4: copy all three after each re-render**). Full render ≈ 2 min 40 s.

- 2026-12-20: `kicad-cli pcb render` does not clip silkscreen at mask openings, so ink can look printed over pads (back panel vs USBC1 in
  `minUS_B.png`). Judge it on the Gerbers: the JLC export clips it. To check an export against the saved PCB, plot with `kicad-cli pcb export
  gerbers --subtract-soldermask --use-drill-file-origin` and compare the sorted `X…` lines with those in `production/minUS.zip`.

- 2026-12-20: `--spin [--frames N]` writes `hardware/minUS_spin.gif` (board tilted 45°, one turn about its normal, 72 frames ×
  800×600 high quality, ffmpeg palette, 20 fps). `--rotate -45,0,z` = spin about the board normal. ≈ 9 min 20 s, 5.8 MB.
- 2026-12-21: spin defaults changed (owner: slower, < 2 MB): 60 frames at 10 fps = 6 s/turn, 128 colours, no dither, auto-shrink
  from 520 px until under `--max-mb` (2) → 444 px, 1.91 MB. Size is set by PCB detail (~40 kB/frame at 520 px, 128 colours), not
  the background; 64 colours washes out the ICs.
