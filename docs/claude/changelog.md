# Changelog

Summary of every commit to this repo, newest first.
Format: `YYYY-MM-DD  <short-sha>  summary`.

Uncommitted work sits at the top under "Pending" until it lands, then it gets
the sha.

## Pending

- (none)

## Committed

- 2026-12-31  3123806  minus v1.2 (tag `v1.2`): datasheet rev 0.4, assembly.md, safety notice, manufacturer data, button labels
  - datasheet rev 0.4: v1.2 design (not built), v1.1 measurements; §6.1 changes v1.1 → v1.2, RX rating with R69, errata status, v1.2 renders, J1/J2 removed; README, firmware README, intended-use, TODO_HARDWARE, CLAUDE.md, skill and memory updated to match
  - `assembly.md` (repo → order or hand assembly → flash → test → first echo, with v1.2 board tests) + README "Assembly" section, safety notice `SAFETY.md` + datasheet section
  - hardware: `Manufacturer` + `MPN` on all 122 parts (schematic + PCB, from LCSC); `hardware/make_bom.py` → `minUS_bom.csv` with probe and cables
  - silkscreen: SW1 marked RST, USR BTN next to SW3 (owner); JLC outputs re-exported; all renders and the GIF regenerated

- 2026-12-22  9ad0172  README: show the spin GIF of the v1.2 render, link the stills

- 2026-12-21  7e82ce5  hardware: slower spin GIF under 2 MB (60 frames, 10 fps, 444 px, 1.91 MB); render_3d.py --fps/--max-mb

- 2026-12-20  660973b  hardware: render_3d.py --spin → minUS_spin.gif (angled board turning on itself); session 18 log, memory 0015

- 2026-12-20  5de76a1  log: session 17 — live viewer question, no code change

- 2026-12-20  8046f5a  memory: 0015 — silkscreen clipping in renders, how to check a JLC export against the PCB

- 2026-12-20  5b17e4b  hardware v1.2: silkscreen text rp2354A, white panel on the back (owner), outputs re-exported, renders regenerated

- 2026-12-20  a89b4da  hardware: 3D renders regenerated from the 2026-12-20 v1.2 PCB

- 2026-12-20  56c7c58  hardware v1.2: U3 → C144222, U6 → C23380830 (JLC stock), outputs re-exported by the owner; memory 0024 (order readiness), session 16 log

- 2026-12-16  3c1693e  README: badges at the top, mirroring kelu124/pic0rick (OSHWA, licenses, site build, release, contact links)
- 2026-12-15  0991170  TODO_HARDWARE.md: closed items moved to a DONE section (U3, R69–R73, DACOUT1→GPIO26, J3, SPI link); open items re-checked against the PCB/DRC

- 2026-12-15  0991170  hardware v1.2: R71/R72/R73 10 kΩ → 4.7 kΩ (C105871, same as R2/R25) in schematic, PCB and BOM, JLC outputs re-exported by the owner; proposals for the RP→PIC clock and E6 in TODO_HARDWARE.md

- 2026-12-02  c5bec39  README: photo of the built minus v1.1 (board 3), docs/images/20261119_224557.jpg, under the v1.2 render

- 2026-11-23  7fb31a0  memory 0023 (envbp sim vs firmware, repo rules), 0018 → rev 0.3a, TODO/DONE, session 14 log

- 2026-11-23  af1ec8f  .gitignore: root package.json / package-lock.json (local xpm install)

- 2026-11-23  b3b7c48  cost_bom.xls updated (owner's edit); rule: node_modules/ never committed (.gitignore + pre-commit guard + CLAUDE.md)

- 2026-11-23  7ec793a  datasheet rev 0.3a: envbp host simulation vs firmware (Fig. ext_envbp_sim, Table tab:envbpsim, analyze.py port of pe_envbp); tap count fixed 21 → 23

- 2026-11-23  ef90ac5  notebook 05_envbp_filter: offline simulation of the PIC envbp Gaussian filter on recorded envbp.npz shots (raw RF behind the envelope, dB floor, check vs firmware)

- 2026-11-22  b25cf6f  TODO_HARDWARE: JLC outputs re-exported (R69–R73, J3 in bom.csv)

- 2026-11-22  83dc9c6  hardware v1.2: J3 SAO add-on header (3V3/GND/I2C/GPIO27/28) in schematic + owner routing; renders regenerated (J3 omitted); README, TODO_HARDWARE, memory

- 2026-11-22  d99dce2  Last stale-docs pass: memory status lines, removed-folder notes, docs/bench paths, link check; resume hook injects current firmware rows

- 2026-11-22  8287ce3  Skills + memory: workshop notebook convention, average RF before envelope, Hilbert edge effect, stale-docs sweep recipe

- 2026-11-22  7a10c84  Stale-docs sweep (README, intended-use, READMEs, skill, memory index) + workshop notebook 00_acquisition_101 for beginners

- 2026-11-22  5808b02  Skills (minus-docs: npz data, step-by-step datasheet sections, notebook coverage audit; minus-firmware: envbp, campaign, E8) + memory 0022 afternoon lessons

- 2026-11-22  c789831  Datasheet rev 0.3 final (22 pages) from a 12-test campaign with the transducer (.npz), envbp band-pass envelope on the PIC (+12 dB), DAC / live-view / period-4 before-after figures, Annex fix; rp 1.1.9 / pic 1.1.6 proto 15; notebooks cover every function

- 2026-11-22  0ea951a  Datasheet rev 0.3 (link, envelope detection step by step, tof, acqos, tgc, lock check, period-4 correction) from a campaign with the transducer; data as .npz in docs/bench/2026-11-22-datasheet-ext; DAC test pending (board off USB)

- 2026-11-22  b949f31  minus.live: auto GUI backend (Qt/Tk/GTK), clear error when only agg exists (pyenv python3 showed nothing), progress lines; README launch notes

- 2026-11-22  e1a2f67  Library: close() restores fmt text so a human at the CLI sees decimals (test added, 24 tests)

- 2026-11-22  55d0df1  Morning report (docs/claude/log/2026-11-22-morning-report.md) + version mentions rp 1.1.8 / pic 1.1.5

- 2026-11-22  1552ba1  Review fixes (rp 1.1.8 / pic 1.1.5): tof/env/RELOCK standard settings, acqos margin + slow check, RDY settle after PING, SPIX 0 / ENV error paths, stale-reply drop in the library, viewer self-join; PC estimator A/B (no change); soaks 2700/2700 + 2000/2000

- 2026-11-22  5e7d73f  Live viewer (python -m minus.live window + Jupyter LiveView, notebook 04), library 1.1.7, proto 14 docs, TODO cleanup (older items closed/parked, stale hardware entries fixed)

- 2026-11-22  299a809  Proto 14 (rp 1.1.7 / pic 1.1.4): fmt b64 sample output (30 vs 110 ms per capture), tgc gain-leg steps (switch transient ~17 us), ACQ navg reset, acqos RF warning; library b64 + tgc + framing fix (split end-marker line); bench docs/bench/2026-11-22-tgc-b64

- 2026-11-22  6ae0bf3  Proto 13 (rp 1.1.6 / pic 1.1.3): ADC extras for pulse-echo — acqos 4|16 (hardware oversampling, 13/14-bit), tof (ADC comparator time of flight, 8.9 ms), env (on-PIC envelope, multi-shot average); library + fixture + notebook 02; bench docs/bench/2026-11-22-adc-extras

- 2026-11-22  3114543  Proto 12 (rp 1.1.5 / pic 1.1.2): SPIX announced on RDY, SPI mode 1 (5.7 ms per capture, 25 MHz clean), slow lock shown to be a per-PLL-lock state + boot re-lock / RELOCK (100/100 acq over 20 boots), host output 185 -> 107 ms; bench docs/bench/2026-11-22-slowlock

- 2026-11-21  1b02fb3  Memory 0022: lessons of session 13 (datasheet in the owner Trash, header names, 16 KB RAM, DMA contention, SCCP dual-16 DMA trigger PRH+2, FFT bins, KiCad-by-script checks)

- 2026-11-21  1a74291  Firmware proto 11 (rp 1.1.4 / pic 1.1.1): capture payload over SPI (frame + CRC-32, 12.5 MHz default, 10.6 ms vs 0.71 s, UART fallback, link/linktest), PIC DAC test signal on DACOUT1 (dac off|dc|tri|sine), USB strings kelu124 / minUS badge; library + fixture + notebooks re-synced; bench docs/bench/2026-11-21-spi-dac

- 2026-11-21  3c61bf2  Schematic: DACOUT1 (U9 pin 3) joined to RP_GPIO26 (U8 pin 40, ADC0) with a global label on the PIC32 sheet; PCB update + routing by the owner

- 2026-11-21  18ef70b  TODO_HARDWARE: DACOUT1 (U9 pin 3) → RP ADC0 (U8 pin 40, GPIO26) trace planned for v1.2

- 2026-11-21  47d633e  Hardware v1.2: owner-routed R69–R73, silkscreen "minUS v1.2" + TX/RX label, renders regenerated; DRC 0 unconnected / parity clean; review notes (In1 slots) in TODO_HARDWARE; datasheet figures unchanged

- 2026-11-21  add2f00  Hardware: R72/R73 10 kΩ (C25744) pull-downs on 74HC4052 S0/S1 (GPIO25/GPIO23) in schematic, footprints placed near U1 (unrouted, owner routes); TODO_HARDWARE item

- 2026-11-21  90e01f5  Hardware: U3 = MIC4427YMM / C152165 in schematic, PCB fields and production/bom.csv (E9); TODO_HARDWARE, memory 0014, datasheet E9 updated, PDF rebuilt

- 2026-11-21  fab4b9f  Hardware: R69 0 Ω TX↔RX link (fitted by default, E11) + R70/R71 10 kΩ pull-up GPIO9 / pull-down GPIO8 (E1) in schematic, footprints placed (unrouted, owner routes); TODO_HARDWARE updated

- 2026-11-21  c546417  Datasheet: released firmware rp 1.1.3; jitter campaign now labelled rp 1.1.1 (its real build, was shown as 1.1.2); rev 0.2 history row fixed at rp 1.1.2; PDF rebuilt, rev unchanged

- 2026-11-20  318a043  rp 1.1.3: `version` board line + boot banner print "minus v1.1" (minUS_08112026 dropped), uf2 rebuilt (not flashed, board absent); library 1.1.3 + fwsync; fixture and notebook 01 outputs hand-edited pending re-record; docs bumped to rp 1.1.3 (datasheet left at 1.1.2)

- 2026-11-20  cd4ab8c  Drop the minUS_08112026 name: board = minus v1.1 (board 3) in datasheet (PDF rebuilt), README, CLAUDE.md, TODOs, firmware README + source comments (no binary change, fwsync refreshed), python comments, notebook intro, skill, memory, bench READMEs; history files untouched; no version bump

- 2026-11-20  652e3eb  Gain wording in README + datasheet (title box, Features): 24 dB LNA (nominal) + 9-step switchable 0–42.5 dB op-amp gain (measured), ≈ 24–66 dB total; datasheet PDF rebuilt, no version bump

- 2026-11-20  02b183b  OSHWA mark docs/images/FR000032.svg placed next to oshw_facts.svg in README (License) and datasheet §10 (figures/FR000032.pdf via inkscape); datasheet PDF rebuilt, no version bump

- 2026-11-20  3843989  firmware/README.md rewritten for board 3 / v1.1 from the netlist: U8/U9 pin map (R22/R23/R27 0 Ω, R19 442 Ω, R18 pull-up), devkit flaws 1/2/4 marked fixed, JTAG + one-I²C-master notes kept, RP-only flashing, rp 1.1.2 command table, proto 10 link table (FPB 100 MHz, U1BRG 868) — no version bump
- 2026-11-20  80e997e  OSHWA certification FR000032: mark + UID on F.SilkS, mark kit (KiCad only), renders redone, README + datasheet (licence box oshw_facts, fixed to TAPR/CC-BY-SA) — no version bump
- 2026-11-20  d39fe5d  README: removed Tag-Connect/J1 Microchip-programmer and MPLAB X steps (v1.1: RP is the only PIC programmer), front end with BGA2817 LNA + 9 gains 0–42.5 dB, docs/costs + intended-use in the map
- 2026-11-19  6340166  docs/costs/cost_bom.xls (BOM cost sheet)
- 2026-11-19  454d31d  GitHub Pages: README published as the site on push to main (.github/workflows/pages.yml, .github/pages/build.py)
- 2026-11-19  6e15051  TODO_HARDWARE.md rewritten for minus v1.1 (open items by area, devkit list summarised)
- 2026-11-19  5786fdf  docs/intended-use.md (intended use case summary), linked from README
- 2026-11-19  e18496e  README: rev 0.2, LP5562 (no digipots), Annex A probe, known limitations (E3/E2), sync hooks, pic id output fixed
- 2026-11-19  2db5a1a  TODO: OSHWA marking (owner)
- 2026-11-19  9fdb4a3  .gitignore: ignore .vscode/
- 2026-11-19  0cc7e98  datasheet Annex A: test transducer from BiViPiezo.s1p (analyze_s1p.py, generated table + plots, VNA screenshot); mechanical paths fixed
- 2026-11-19  41dd5a6  rp 1.1.2: `rgb R G B [pct]` LP5562 brightness (default 25 %); library rgb(pct), ID? retry, fixture + notebook 01 re-run, datasheet row
- 2026-11-19  f61a323  minus v1.1: fw rp 1.1.1 / pic 1.1.0 (names, LP5562 rgb), orphan sheets removed, Python library + notebooks + tests, fwsync Claude/git hooks, E3 jitter study (400 shots, comb slips), datasheet rev 0.2 (licences, repo links)
- 2026-11-19  f47057f  repo cleanup follow-up: paths fixed after moves (docs/bench, datasheet/, flat hardware/), STEP1 folded into README, README rewritten, LICENSE.md + LICENSES/, built uf2/hex committed, dead submodules removed
- 2026-11-19  bffae57  docs: session 11 close — lessons learnt (memory 0019), skill updates (minus-firmware, minus-docs), COMMITS.md catch-up, DONE.md
- 2026-11-19  340091e  datasheet rev 0.1 of minUS_08112026 (LaTeX + PDF, measured values), fw pic 0.1.25 / rp 0.1.34 (ACQ status slow, re-shot), fine pulse-width sweep, TODO_HARDWARE TX–RX 0 Ω
- 2026-11-19  d2a1e0f  fw: period-4 fixed-pattern correction on the PIC (pic 0.1.24, `PC`), rp 0.1.33 `pc`, proto 9
- 2026-11-19  8edfc36  bench: ADC + RX-chain noise / ENOB analysis on board 3 (bench/2026-11-19-noise, memory 0017)
- 2026-11-19  35c0873  fw: `gain` (4052 mux + PIC UGE, rp 0.1.31 / pic 0.1.23, proto 8), `pe` retry on slow ADC lock (rp 0.1.32); gain sweep data + plots in bench/2026-11-19-gain
- 2026-11-19  970b172  fw: pulser PIO + `pulse`/`pe` (rp 0.1.30), ADC2 capture + AMP2 on (pic 0.1.22), proto 7; first pulse-echo data + plots in bench/2026-11-19-pe
- 2026-11-19  46d11a7  docs: session 11 — firmware bring-up on minUS_08112026 (board 3): RP + PIC flashed, link and acq ok
- 2026-11-11  8268830  docs: session 10 close — DONE.md entry, commit shas in session log
- 2026-11-11  78dc599  hardware: 3D renders (top/bottom/angled) of minUS_08112026 + `hardware/render_3d.py` + vendored EasyEDA 3D models; headers/SMA omitted, U.FL substituted
- 2026-11-08  d2b4c36  hardware: minUS_08112026 layout pass + Fabrication Toolkit outputs with LCSC numbers; DRC clean except the 2 QR codes; U3 MIC4427YMM substitution recorded (design files still list TC4427); gerber_to_order zip and PNGs removed by owner
- 2026-11-08  3cb0e33  docs: changelog/commit log — record 0694925 under Committed
- 2026-11-08  0694925  hardware: minUS_08112026 2nd iteration + review — all must-fix resolved (ICSP GPIO21/22, mux selects GPIO25/23, D2 antiparallel, ADC node on AD2AN9/ADC2, R65/R66 gone); remaining C86/C87 → ~100 pF, DNP Cf; firmware ADC2 capture TODO
- 2026-11-08  d0e73c0  docs: changelog/commit log — record f148c5e under Committed
- 2026-11-08  f148c5e  hardware: add minUS_08112026 (iteration of 07112026) + review (memory 0014: fixes landed, regression = RP GPIO21/22 taken by the gain selects → PIC ICSP pair 1 disconnected); ×1 gain via PIC UGE bit instead of a 0 Ω Rf; KiCad project touch on 07112026
- 2026-11-07  fa23f03  chore: .gitignore — ignore KiCad *-backups/*.zip in any subfolder
- 2026-11-07  af8e892  docs: memory 0014 follow-ups — C3/C32 → 10 nF, optional 100 nF DC block + bleed before D2
- 2026-11-07  5af4ffc  hardware: add minUS_07112026 (owner's new slim board: BGA2817 LNA + 74HC4052 gain mux) + review notes (memory 0014, TODO_HARDWARE, session 09 log)
- 2026-11-06  cb2e544  docs: memory 0013 — ADC tap pins along the RX chain (48-pin PIC32AK)
- 2026-11-06  378dc84  docs: MMIC LNA parked as a board-redesign candidate (TODO Next, memory 0013 status)
- 2026-11-06  9f333d3  docs: session 09 — FE-A op-amp fixes, gain switching (GPIO legs / 74HC4051), per-stage GBW limit, MMIC LNA proposal (BGA2817/BGA2869 datasheets, memory 0013)
- 2026-11-02  e5246fe  docs: session 08 part 4 — OA2 gain-control alternatives under the BOM/simplicity constraint; direction = GPIO-switched gain legs (memory 0012, TODO); J6.1 has no IPEX
- 2026-11-02  1c9ad9d  docs: fix the MCP453X row columns in pdfs/datasheets/README.md
- 2026-11-02  0412124  feat(firmware): OA2 gain control — RP `i2c` scan + `pot <0|1> [n]` (MCP4531 U11/U18), PIC `AMP2 0|1` (pic 0.1.21 / rp 0.1.29, proto 6); memory 0012 RX chain; MCP453X datasheet filed (OA2 limited to ~1 MHz by the digipot)
- 2026-11-02  e8c8c4e  feat(firmware): PIC CPU 200 MHz / ADC 250 MHz (pic 0.1.20 / rp 0.1.28) — acq default div 4 = uniform 25 Msps via DMA, tone-verified; acqil parked until PLL2; docs/memory/README updated
- 2026-11-02  963d11a  bench: 1 MHz tone test of acq/acqcpu/acqil (session 08) — 20 Msps DMA proven, acqcpu duplicates, acqil at DMA ceiling; data in bench/2026-11-02-tone/; session 07 log (PCB via/DRC check)
- 2026-10-28  ebfb38c  docs: session 06 handoff section (close of session; rp 0.1.27 / pic 0.1.19)
- 2026-10-28  6374b00  feat(firmware): `acqil` two-channel interleaved integration capture = 19.87 M 2-sums/s (pic 0.1.19 / rp 0.1.27, proto 5); docs: memory 0011/0008, spec §12, log, TODO/DONE
- 2026-10-28  d7cc0a3  docs: datasheet check — TRG1SRC 2/3 are Reserved (only TRG2SRC); 2-sum at 20 M/s not possible on one channel (memory 0011, log 06, TODO)
- 2026-10-28  77d725a  docs: changelog — record 84ea839 / d17d0fc under Committed (fix the missed edit)
- 2026-10-28  d17d0fc  docs: changelog/commit log — record 84ea839 under Committed
- 2026-10-28  84ea839  feat(firmware): `acq … in navg` input select (node / OA1OUT / OA1IN+) + op amp 1 + integration mode; bus-quiet DMA wait (the tight poll duplicated samples: DMA ceiling is 20 Msps, default div 8); `acqcpu` CPU-loop 40 Msps experiment; `ADCBB` ADC core timing test; docs: memory 0011 throughput facts, spec §11, session 06 log, TODO/DONE/TODO_HARDWARE (rp 0.1.26 / pic 0.1.18, proto 4)
- 2026-10-28  7b7dae4  feat(claude): SessionStart hook also shows the user a 'where we left off' summary (systemMessage)
- 2026-10-28  781b799  docs: park 2026-10-28 — RX-node bias question answered, R28/R36 vs D7 bias conflict added to TODO_HARDWARE, handoff
- 2026-10-28  8c0acdc  docs: FE-A (OA1) wiring analysis — RX node is OA1IN+, half-wave on single supply; TODO_HARDWARE items
- 2026-10-28  d52f25d  docs: changelog/commit log — record the 2026-10-28 commits
- 2026-10-28  d43320b  feat(pic32): CLK12 <nosc> diagnostic (pic 0.1.7 / rp 0.1.18); log trigger-period measurements and handoff
- 2026-10-28  fbea3e3  feat: acq [div [samc]] + RDY capture window timed by the RP (pic 0.1.6 / rp 0.1.17); board-2 bring-up logged; TODO_HARDWARE analog findings
- 2026-10-28  cad3e91  feat: first working RP<->PIC link and acq on board 2 — PIC UART pins fixed (pic 0.1.2), ACQ [div] with period-matched SAMC (pic 0.1.3 / rp 0.1.14, pro
- 2026-10-28  d955c6d  docs(TODO_HARDWARE): remove the Tag-Connect, use a plain 6-pin ICSP header
- 2026-10-28  2e8d175  docs: TODO_HARDWARE.md — corrections for the next devkit revision (ICSP reset path, JP1 default, SWD/J1, bus, LEDs, batch notes)
- 2026-10-28  2ab4282  docs: changelog/commit log — record the 2026-10-27 bench-debug commits; TODO RESUME HERE = replace U2
- 2026-10-28  a225141  docs: changelog — record 1185885 under Committed
- 2026-10-27  1bb6e51  docs: bench conclusion — replace U2 (log 05).
- 2026-10-27  8c472d4  docs: pair-2 ICSP test silent.
- 2026-10-27  6776397  rp2354 0.1.7: `pic pair 1|2` (ICSP via PGC2/PGD2).
- 2026-10-27  053bba5  docs: LA capture prog1 proves the entry sequence at the PIC pins.
- 2026-10-27  6fe5854  tools: `la_decode_icsp.py` (sigrok capture decoder); LA findings.
- 2026-10-27  d3b8b36  docs: bench debug log, RP SWD pad pull-up finding.
- 2026-10-27  8462b2a  rp2354 0.1.5/0.1.6: `pic mclr rise`, `pic slow|fast`, SWD pad pulls off.
- 2026-10-27  1185885  docs: R17/R18 decision — keep; optional isolation step before scoping (log 05, TODO).
- 2026-10-27  6d40b42  fix(acq): review pass — SCCP1 T32 trigger, DMA status/overrun, bounded ADRDY, Makefile dep, capped link drain, parser bounds.
- 2026-10-27  7995e59  docs: acq command, link protocol v2, bench plan (TODO/DONE/changelog/memory 0008).
- 2026-10-27  49a2f66  tools: `rpcli.py --out=FILE` + pty test; untrack host test binary.
- 2026-10-27  fbd29c7  rp2354 0.1.4: `acq` command, `acq_parse.c` + host tests, link drain-until-idle, proto 2.
- 2026-10-27  c4cf6ca  pic32 0.1.1: `ACQ` — SCCP1-triggered ADC1/AN9 + DMA0 4095-sample capture, Timer1 fill time, proto 2.
- 2026-10-27  10d72d5  pic32: PLL 160 MHz CPU / 320 MHz ADC clocks; UART baud clock fix (FUART = Fsys/2).
- 2026-10-27  f647df4  docs: acq implementation plan (`docs/claude/plans/2026-10-27-acq.md`).
- 2026-10-27  5e07f2b  docs: acq design spec approved (`docs/claude/specs/2026-10-27-acq-design.md`); log 05.
- 2026-10-27  3823ffa  MDFU bootloader assessment: complement to RP ICSP (UART + pymdfu via RP bridge), decide after ping works (log 05, TODO).
- 2026-10-27  2651219  pic32prog study: kiffie/pic32probe + pic32prog-kvh vendored as submodules under `pic32prog/`;
  write-up + applicability to our PIC32AK driver (memory 0010, TODO, DONE, log 05).
- 2026-10-26  b874cfb  SessionStart resume hook (`.claude/hooks/session-resume.sh` + `.claude/settings.json`) and
  `minus-resume` skill; TODO RESUME HERE moved to the top.

- 2026-10-26  872b0df  Bench findings persisted (MCLR 2.88 V with GPIO24 low, JP1 cut → R53 must be 0 Ω; resume
  plan in memory 0008 + TODO); `tools/rpcli.py` added; README/skill bench notes.

- 2026-10-26  5b05ef2  RP fw 0.1.3: `pic pins`, `pic mclr low|hiz` diagnostics; first on-hardware run logged
  (RP ok, `reboot dfu` ok, PIC powered but no ICSP response yet).

- 2026-10-26  f3ed78a  RP2354 ICSP programmer for the PIC32 (`pic id/image/flash/verify/erase`, `pic_icsp.c`,
  `tools/hex2c.py`, hex embedded at build time); rp fw 0.1.2; README/STEP1/skills/memory/TODO.

- 2026-10-26  a28855d  PIC32 firmware builds with XC-DSC 3.31.01: Makefile passes the DFP linker script + `-mdfp` to
  bin2hex, map-based size; STEP1/README/memory 0008/skill updated (toolchain complete, disk note).

- 2026-10-26  9638149  Programmer decision (Snap / PICkit Basic): ipecmd tool codes from the installed MPLAB X
  6.35 readme, Makefile default TOOL=SNAP, STEP1 marks MPLAB X installed + udev note.

- 2026-10-26  678fde8  STEP1/README/memory 0008: list all Microchip tools that support the PIC32AK1216GC41048
  (Snap, PICkit Basic, PICkit 4/5, ICD 4/5, ICE 4) from `Device_Support.pdf`.

- 2026-10-26  ebb3e15  Commit-log skill: fix sha row, add self-sha rule.

- 2026-10-26  e456800  Skills: `kicad-netlist-reading` fixed after a subagent retrieval test (passive-tracing
  step, path note, examples labelled); new `minus-commit-log` skill with `COMMITS.md` (every Claude
  commit + purpose).

- 2026-10-26  276750c  Add `pdfs/mplab/` (MPLAB X / IPE / MDB / debug-features / device-support guides) with
  markitdown `.md` siblings + index; pointer from `pdfs/README.md`.

- 2026-10-26  3e33b15  Add `STEP1.md` (board fixes · Ubuntu install · link test); RP CLI `version` /
  `rgb R G B` / `reboot [dfu]` (fw 0.2.0); PIC config pragmas + register names verified against
  PIC32AK-GC_DFP 1.1.53, Makefile points at the unpacked DFP; R68/R69 advice corrected (keep
  one at 1–4.7 kΩ; RP is sole digipot master); memory 0008 + log + TODO. Firmware semver
  rule (`firmware/VERSIONS.md`, `version.h` ×2: rp 0.1.1, pic 0.1.0) + memory 0009; repo skills
  `kicad-netlist-reading`, `pic32ak-xcdsc-toolchain`, `minus-firmware`.

- 2026-10-26  67576a0  Add `hardware/minUS_10102026` (+ `08102026`) KiCad devkit; `firmware/` with
  RP2354A link-test firmware (builds, pico-sdk 2.1.0) + PIC32AK UART ping/pong source
  (XC-DSC, uncompiled) + README (pin map, flaws R68/R69 · R53/MCLR · JTAG, toolchains);
  memory `0008-devkit-minUS_10102026.md` (+INDEX); session log 04; TODO; `.gitignore`.

- 2026-09-21  c8eb87d  Add `design/devkit/review-findings.md` (4-agent flaw review, ranked +
  fix tracker); apply datasheet corrections across pic32/designA/devkit/pcb-brief (VREF=AVDD,
  op-amp HP/LP 100/50 MHz + ±3mV, ENOB ~10.5, TC4427A no dead-time/8-pin, edges ~20–30ns);
  pcb-brief §0 must-fix-before-layout; memory `0007-designA-devkit.md` (+INDEX).

- 2026-09-21  a05eef6  Add standalone `design/devkit/pcb-brief.md` — one-file PCB-designer
  handoff (overview + mermaid, power/clocks, programming, inter-MCU bus, pulser, jumper-
  selected RX front-ends + gain + ADC conditioning, connectors/taps, layout, deliverables,
  refs); linked from devkit README.

- 2026-09-21  9ba7a33  `design/devkit/`: shareable **PCB designer brief** (B1–B11) — board
  scope, power/clocks, dual programming, inter-MCU bus, pulser bench, jumper-selected RX
  front-ends + gain-control + ADC input conditioning, connectors/taps, layout guidance,
  deliverables, references.

- 2026-09-21  4a272f2  ADC input conditioning (DesignA §5a: single-supply 0→VREF, mid-rail
  bias, ~2.8 Vpp fit, clamp) + TX↔ADC hardware trigger (§5b: HS-PWM/PTG, PIC-owns-TX);
  requirements **A5**+**C1c**; pic32 §4/§3d + devkit derisk rows. Mirror full PIC32AK
  **datasheet DS70005592** (36 MB) + **flash-prog-spec DS70005583** with `.md` siblings.

- 2026-09-21  a533a39  `design/devkit/`: single board, **jumper-selected** RX paths
  (JIN_*/JOUT_* route one of FE-0…FE-D from RX node to ADC node) — no mezzanine/
  daughter-cards; gain-control via on-board jumper block; down-spec to DesignA =
  depopulate losers.

- 2026-09-21  dced415  Add `design/devkit/` — **DesignA-DK** derisking board: RP2354A +
  PIC32AK6416 (64-pin/16KB), fully broken out, swappable RX front-ends (FE-0 … FE-C/D ext
  VGA), gain-control options (I²C/SPI digipot, resistor-mux, VGA Vgain), pulser bench,
  split rails, SMA taps + loopback self-test; derisk-priority + vendor-eval path.

- 2026-09-18  d66d17c  DesignA: Ubuntu CLI+Makefile toolchain (`toolchain_designA.md`:
  RP2354 pico-sdk→uf2, PIC32A XC-DSC→hex via ipecmd/PICkit) + reuse of **kelu124/pic32arick**
  blocks — push-pull pulser (IRLML6244/2244 + TC4427A), 3-op-amp gain (OA1 fixed + MCP4531
  I²C digipot OA2 + bias OA3), MD0100 T/R, 6-pin ICSP (47Ω + Tag-Connect + off-center
  friction-fit holes). BOM ≈ $4.7 active / $6.3 board (min $5.4); pic32arick → memory 0004.

- 2026-09-18  d663709  DesignA: PIC32 direct-flash (S4a + `design/pic32/pic32.md` ICSP/
  PICkit/LVP/MCLR), pulser drive-select jumper JP1 (T4a: PIC32 HS-PWM ⟷ RP2354 PIO),
  J3 ICSP header, §6b programming, and mermaid diagrams (block / programming / sequence).

- 2026-09-18  75ad246  Add `design/designA/` — **DesignA**, the cheapest *minus* build:
  RP2354A + PIC32A, unipolar 5 V N-FET pulser (options.md U0), digipot-set per-line gain,
  PIC on-die 40 Msps ADC; active-IC BOM ≈ $3.7 / board ≈ $5. RP2354A on LCSC/JLC
  (C41378174, ~$1.27); PIC32A the only non-LCSC part.

- 2026-09-18  f219638  LCSC prices for gain/LNA ICs — price table in
  `systems/afe-vga-ics.md` + refreshed `options.md` §2. AD8331 ~$14 (in stock),
  AD603 ~$9 + $5 LNA in stock, AD8338/AD8332 OOS, LMH6629/ADA4898-1/OPA847 ~$5 in stock;
  VCA810/AD8432/AFE5808/AD9276 not LCSC-stocked (Digikey).

- 2026-09-18  90cdf6a  `systems/afe-vga-ics.md`: LNA-pairing section for VGA-only parts
  (VCA810 2.4 / AD603 1.3 nV/√Hz need a <1 nV/√Hz LNA) — OPA847/LMH6629/AD8099/AD797/
  ADA4898 op-amp LNAs + AD8432 dedicated ultrasound LNA; T/R protection; integrated-LNA
  VGAs (AD8331/AD8338/AFE5808) dominate real reference designs.

- 2026-09-18  160c089  Add `systems/afe-vga-ics.md` — survey of RX gain ICs (LNA +
  variable-gain / AFE), single-channel → 8/16-channel (AD833x, AD8338, AD603/VCA810,
  AD8332/VCA26xx, AD8334/AFE5401, AFE5808/AD9276-family/MAX2082, VCA5807, AFE5832);
  linked from systems/README, by-ic.md, options.md §2.

- 2026-09-18  0bbbd34  Confirm (RP2350 datasheet) RP2354A = 2 MB in-package flash, no
  external flash chip (QSPI_IOVDD 3.3V); BOOTSEL button wires QSPI_CSn→GND via ~1kΩ
  (same as flashless RP2350A), optionally paired with a RUN reset button.

- 2026-09-18  3b3fba3  PIC32A: LCSC/JLCPCB **not stocked** (→ consigned/Digikey);
  add `6416` (64/16) flash tier; §3c **Footprint** guidance (48-pin VQFN ~6×6 mm since
  board is already QFN; shrink RP2350 to RP2350A/RP2354A QFN-60 7×7).

- 2026-09-18  bbd048a  Session 02: `activities/possibilities.md` (workshop activity
  menu); `requirements.md` §19 anti-requirements (N1–N11) + TGC dropped (F6 per-line
  settable gain, A3/A3a/P8/A1/§17); `design/pic32/` concept (PIC32A + RP2350: BOM,
  5V pulser, gain, §3c chip choice, §3d interconnect; Digikey ~$1.6–1.9, LCSC TBD);
  new rule — Markdown sibling for every PDF via markitdown (+ `.md` for all 11 PDFs).
- 2026-09-17  828d364  Record cheaper 8-bit ADC candidates (TLC5540/ADS830/AD9280) to
  verify on LCSC; ADEC remains the open cost driver. **Pushed.**
- 2026-09-17  4c6f5cb  Real LCSC prices+URLs+stock in options; ADC bottleneck (~$33
  in-stock front-end); TXRX-LINK open question. **Pushed.**
- 2026-09-17  bc967b2  options.md trade study + options_prices.csv; analysis §3b gain
  options; 5V/±5V HV options; requirements RF-ACCESS; memory 0006. **Pushed.**

## Committed

- 2026-11-20  02b183b  OSHWA mark docs/images/FR000032.svg placed next to oshw_facts.svg in README (License) and datasheet §10 (figures/FR000032.pdf via inkscape); datasheet PDF rebuilt, no version bump

- 2026-09-17  1a6975b  requirements: plan OSHWA cert + reserve silkscreen for the mark/UID.
- 2026-09-17  785d3c0  requirements v0.3 refinements: bipolar-if-cheap-±rail (T6),
  on-device DSP demo (S6), autonomous RGB LED (F11).
- 2026-09-17  d7f7b79  requirements.md v0.3: NDT/workshop-badge, 3–4 MHz, unipolar,
  A-/M-mode, coded excitation, multi-connector (SMA/header/uFL), precise-timing +
  gap-free-ADC controller, DP5 derisk-by-reuse, provided piezo, on-body safety.
- 2026-09-17  b21abac  requirements.md v0.2: RP2350 MCU + on-board USB-C bus-powered +
  DP1–DP4 (small/cheap/simple); external-ADC note; memory 0005. **Pushed.**

- 2026-09-17  6b64555  Draft root `requirements.md` (v0.1, MoSCoW + open-decision
  TBDs); cross-link from analysis.md; memory 0005 + docs. **Pushed.**

- 2026-09-17  0dea95f  Per-system "Piezo 1–5 MHz" + "ADC sampling" attributes (19
  sheets + template + quick-ref); root `analysis.md` (routes + light-BOM pulsers);
  `pdfs/datasheets/` pulser datasheets; memory 0005. **Pushed.**
- 2026-09-17  622bb3d  `systems/by-ic.md` (MSP430FR5043 + TUSS4470 cross-reference),
  Open Echo datasheet, `design/{biogap-wulpus-pro,open-echo}/` files. **Pushed.**
- 2026-09-17  6e0b07f  SIG-WUS OXP catalog snapshot (`systems/_sig-wus-oxp/`);
  FloPatch detail (FP120, CW 4 MHz, FDA/CE, Kenny 2021); SENS-U → TENA/Essity;
  BioGAP WULPUS-pro sheet; 45 MB per-file cap. **Pushed to origin/main.**
- 2026-09-17  25b8e55  Pull reference design files (`design/{un0rick,lit3rick,
  pic0rick}/` + SOURCE.md); process Weik et al. 2026 wearables review + SIG-WUS
  (Table I → `systems/literature.md`); add SENS-U/WMAUS/MoUsE/Flopatch sheets +
  memory 0004.
- 2026-09-17  0dd9e66  Add IUP + MEMS-US datasheets, `systems/literature.md` (from
  Jonveaux et al. 2022 review), and `pdfs/` + `design/` folders with store
  conventions; RP2350 datasheet added to `pdfs/`.
- 2026-09-17  bab55c6  Extend `systems/` survey (online research): Murgen, un0rick,
  lit3rick, TUSS4470 sheets; 5-branch README framing; out-of-scope (64+ elements)
  + leads-to-review sections.
- 2026-09-17  82c24e3  Add `systems/` lightweight-ultrasound survey: datasheet
  TEMPLATE.md, index README, and 7 populated sheets (EchoLite, PuLsE, USoP,
  WULPUS, WULPUS PRO, pic0rick, TinyProbe).
- 2026-09-17  beffd20  Set up Claude documentation & memory system (docs/claude/
  logs, memory store, TODO/DONE, changelog), CLAUDE.md rules, and the repo-scoped
  `minus-docs` skill.
- 2026-09-17  f3d8367  Initial commit.
