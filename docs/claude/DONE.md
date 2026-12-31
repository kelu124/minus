# DONE

Completed work items, newest first. Each line: `YYYY-MM-DD — what was done`.

- 2026-12-31: `assembly.md` + README "Assembly" section (incl. v1.2 board tests), `SAFETY.md`, manufacturer + MPN fields on all parts, full parts list `hardware/minUS_bom.csv`.
- 2026-12-31: **datasheet rev 0.4** on the v1.2 design (measurements still v1.1, no v1.2 board built), README / firmware README / intended-use / TODO_HARDWARE updated to v1.2; J1/J2 probe sockets removed from the datasheet (on neither board).
- 2026-11-23: notebook `05_envbp_filter.ipynb` (offline envbp simulation on recorded shots, raw RF behind the envelope) + datasheet rev 0.3a (sim vs firmware figure/table, 23 taps); cost_bom.xls committed; node_modules/ + root package*.json ignored, pre-commit guard.
- 2026-11-22: last stale-docs pass — memory status lines (0007/0008/0013/0014/0018/0020), removed-folder notes, bench paths, link check; resume hook now injects current firmware rows instead of the devkit bench state.
- 2026-11-22: stale-docs sweep (README, intended-use, python/firmware READMEs, skill, memory index, notebook 04) + workshop notebook `00_acquisition_101.ipynb` for complete beginners (executed on board 3).
- 2026-11-22: **datasheet rev 0.3** from a 12-test campaign with the transducer (`docs/bench/2026-11-22-datasheet-ext/`, .npz):
  link, envelope detection step by step (PIC env, host Hilbert, PIC **envbp** band-pass = owner's FFT idea as a Gaussian FIR,
  +12 dB), tof, acqos (RF warning quantified), tgc at 75 µs, DAC figures (DC sweep, triangle, sine at 10 Msps), lock check,
  period-4 correction with the host-computed before/after signal and slipped captures, live-view figures; "Annex 12" fixed.
  rp 1.1.9 / pic 1.1.6 (proto 15); library envbp(); notebooks 01–04 cover every function (except pic_erase/reboot, described).
- 2026-11-22: proto 14 (rp 1.1.7 / pic 1.1.4): `fmt b64` sample output (30 vs 110 ms per capture), `tgc` time-gain steps
  (switch transient ~2 µs saturation + ~15 µs settling, masked by `Capture.tgc_valid()`), `ACQ` resets navg, `acqos` RF
  warning; library framing fix (split end-marker line leaked into the next reply); **live viewer** `minus.live` (desktop
  window ~22 frames/s pe / 43 env; Jupyter `LiveView` widget, notebook 04); library 1.1.7, 22 tests; bench
  `docs/bench/2026-11-22-tgc-b64/`, `docs/bench/2026-11-22-viewer/`.
- 2026-11-22: **ADC extras for pulse-echo** (proto 13, rp 1.1.6 / pic 1.1.3): `acqos 4|16` (hardware oversampling, 13/14-bit,
  noise ÷2.1/÷3.1, 0.74/2.3 ms window), `tof` (ADC comparator + on-PIC first crossing, one line, 8.9 ms), `env` (on-PIC envelope,
  multi-shot average, 20.7 ms single shot); library `acqos()/tof()/env()`, fixture (54 replies), notebook 02 section; bench
  `docs/bench/2026-11-22-adc-extras/`.
- 2026-11-22: proto 12 (rp 1.1.5 / pic 1.1.2): `SPIX` announced on RDY with on-the-fly CRC, SPI mode 1 → 5.7 ms per capture,
  25 MHz clean; **slow lock = per-PLL-lock state** (12/20-boot studies) + PIC boot re-lock + RP `RELOCK` → 100/100 `acq` ok over
  20 boots; link idle 50 → 2 ms and block-buffered text → `acq` 185 → 107 ms end to end; library `pic_lock()`; fixture +
  notebooks re-run (`docs/bench/2026-11-22-slowlock/`).
- 2026-11-21: **SPI capture payload link** (proto 11, rp 1.1.4 / pic 1.1.1): PIC SPI1 client frame + CRC-32, RP pulls it at
  12.5 MHz (10.6 ms vs 0.71 s), UART fallback, `link` / `linktest`; **PIC DAC test signal** `dac off|dc|tri|sine` on DACOUT1
  (PLL2 → CLKGEN7 500 MHz); USB strings kelu124 / "minUS badge"; library + fixture + notebooks (03 §5) re-synced;
  bench `docs/bench/2026-11-21-spi-dac/`. Also flashed rp 1.1.3's board-name change (now in 1.1.4) and re-recorded the fixture.
- 2026-11-20: OSHWA certification **FR000032** — mark (Stacked 12×10 mm) + UID on F.SilkS of `hardware/minUS.kicad_pcb`, mark kit in
  `hardware/certification-mark/` (KiCad only), renders redone, README + datasheet (Mechanical, License, `oshw_facts` licence box)
  updated; no firmware or datasheet revision bump (documentation only).
- 2026-11-19 (session 12): repo cleanup (flat `hardware/`, `datasheet/`, `docs/bench/`; STEP1 folded into README; licenses;
  built uf2/hex committed; orphan sheets + dead submodules removed); minus **v1.1** naming, fw rp 1.1.0→1.1.1 / pic 1.1.0
  (LP5562 `rgb`, E7 fixed); Python library + 3 executed notebooks + offline tests; fwsync check with Claude PostToolUse and git
  pre-commit hooks; E3 sample-comb jitter study (400 shots) in the datasheet (rev 0.2).
- 2026-11-19 (session 11): board 3 (minUS_08112026) bring-up — rp 0.1.29→0.1.34, pic 0.1.21→0.1.25, proto 6→10:
  PIO pulser + `pe` pulse-echo (first echoes, `bench/2026-11-19-pe/`), ADC2 capture, `gain` (4052 + UGE, sweep
  `bench/2026-11-19-gain/`), noise/ENOB analysis (`bench/2026-11-19-noise/`), period-4 pattern correction (`pc`), on-chip
  `slow` flag + re-shot, datasheet rev 0.1 (`datasheet/minUS_08112026/`), lessons in memory 0019. Commits 46d11a7…6947599+.
- 2026-11-11 — **3D renders of minUS_08112026** (session 10, memory 0015): `hardware/render_3d.py` → `minUS_F.png` / `minUS_B.png` /
  `minUS_angled.png`; vendored EasyEDA models in `hardware/3dmodels/EasyEDA/`, stock substitutes, U.FL shown, 2×N/IDC headers + SMA omitted. Commit 78dc599.
- 2026-11-02 — **OA2 gain path identified and made controllable** (session 08 part 3, memory 0012): OA2IN+ = OA1OUT, feedback =
  U11 MCP4531 rheostat / R49 1k → ×1.07–×11.07; RP `i2c` scan (0x2E/0x2F/0x60 alive) + `pot <0|1> [n]`, PIC `AMP2 0|1` (pic 0.1.21 /
  rp 0.1.29, proto 6). Found: the 10 k digipot limits OA2 to ~1 MHz (datasheet filed in pdfs/datasheets/).
- 2026-11-02 — **PIC clock raised to CPU 200 MHz / ADC 250 MHz** (pic 0.1.20 / rp 0.1.28, session 08 part 2): single-PLL
  datasheet recipe (VCO 1000, FBDIV 125, POSTDIV1 5, INTDIV 2); `acq` default div 4 = **uniform 25 Msps via DMA**, proven with
  the 1 MHz tone (`bench/2026-11-02-tone/clk200*`); ADC core 32 ns/conversion; div 8 shown to be a DMA razor edge.
- 2026-11-02 — **Known-tone test of every capture path** (session 08): 1 MHz square at RF7 → `acq 8` 20 samples/period
  (20 Msps proven), `acq 4` 20 too (DMA ceiling proven), `acqcpu` 25 ns = duplicated reads (not 40 Msps), `acqil 16`
  at the DMA ceiling (phase-luck). Data in `bench/2026-11-02-tone/`.
- 2026-10-28 — **20 M 2-sums/s reached with a two-channel interleave** (`acqil`, session 06 follow-up): ADC1 CH0 + CH1 on the same input, 2-sums each, SCCP1/SCCP2 triggers, DMA0 + DMA1, merged on the PIC; 4094 sums in 206 µs = 19.87 M/s, channel means equal to 0.1 LSB at div 16. Datasheet: TRG1SRC 2/3 Reserved, ACCNUM ≥ 4, so one channel tops at 11.4 M/s. rp 0.1.27 / pic 0.1.19, proto 5.
- 2026-10-28 — **ADC/DMA throughput understood + OA1 capture** (session 06): DMA ceiling = 20 Msps (50 ns per 16-bit transfer), tight SFR polling duplicated samples (the "26.6 Msps" was an artefact), SCCP period = div × 6.25 ns confirmed, ADC core 25.05 ns/conversion proven (`ADCBB`), `acq [div [samc [in [navg]]]]` with input select (node / OA1OUT / OA1IN+) and integration mode, op amp 1 enabled, `acqcpu` 40 Msps CPU-loop experiment (marginal). OA1OUT measured at the rail (RX node = 0.60 V clamp × 11). rp 0.1.26 / pic 0.1.18, proto 4.
- 2026-10-28 — **Board 2 bring-up complete**: `pic id` (DEVID 0x9DA2), `pic flash` (verify 0 bad), `ping` 1.2 ms, `acq` 4095 samples at 26.6 Msps effective (DMA floor), `acq [div [samc]]`, RP-timed capture window. PIC UART pins fixed (pic 0.1.2); DEVID expectation fixed (rp 0.1.11); `lb` loopback, `pic seq/rdraw/pair/slow/mclr rise` diagnostics; `tools/la_decode_icsp.py`.
- 2026-10-28 — Board 1 diagnosed: PIC32AK U2 dead (full ICSP entry proven at its pins by logic analyser, silent on two pairs); TODO_HARDWARE.md created.
- 2026-10-27 — `acq`: PIC32 fw 0.1.1 (PLL 160/320 MHz, SCCP1-triggered ADC1 AN9 + DMA0 4095-sample capture, Timer1 fill time, UART baud fix) + RP fw 0.1.4 (`acq` prints values, host-tested header parser, link drain) + `rpcli.py --out`; proto 2. Design + plan in `docs/claude/specs|plans/2026-10-27-acq*.md`. Builds; bench pending.
- 2026-10-27 — Studied kiffie/pic32probe + pic32prog-kvh (RP2040 ICSP dongle for MIPS PIC32), vendored as submodules in `pic32prog/`; write-up + applicability to our dsPIC33A-core PIC32AK in `pic32prog/README.md`, memory 0010.
- 2026-10-26 — PIC32A LCSC/JLCPCB sourcing confirmed: 48-pin PIC32AK1216GC41048-I/PT = LCSC C46545915 (devkit BOM).
- 2026-10-26 — Devkit schematic (`hardware/minUS_10102026`) read via netlist; inter-MCU pin map + RP→PIC reset/ICSP taps documented; RP2354A link-test firmware builds.
- 2026-09-17 — Surveyed gain (VGA/TGC) alternatives to AD8331 (AD8338/AD8330/AD603/
  integrated AFEs/log-amp) → analysis §3b. Built `options.md` (filtered shortlist:
  pulser/gain/ADC vs criteria) + `options_prices.csv` (LCSC qty 20–50, active parts).
  Added HV options: 5V-rail-only (no boost) and cheap ±5V via +5→−5V charge pump.
  Added memory 0006 (pricing basis) + RF-ACCESS open question in requirements.
- 2026-09-17 — requirements.md v0.3: NDT/education; **workshop-badge** for an US
  conference (muscle-monitoring topic; **piezo provided**); **3–4 MHz**; **unipolar**
  pulser; **A-/M-mode**; **programmable/coded excitation** (RP2350 PIO); transducer
  connectors **SMA + 2×1 header + uFL**; controller precise timing + gap-free ADC
  streaming; **DP5 derisk-by-reuse** of the owner's Murgen/un0rick/lit3rick/pic0rick;
  on-body-use safety; BOM as-low-as-possible. Updated memory 0005.
- 2026-09-17 — requirements.md v0.2: locked owner decisions — MCU **RP2350**, on-board
  **USB-C** bus-powered, and design principles **small/cheap/simple** (DP1–DP4). Added
  the RP2350-internal-ADC-too-slow note ⇒ external ADC required; updated §4/§10/§11/
  §12/D1–D2 and memory 0005.
- 2026-09-17 — Drafted `requirements.md` (root, v0.1): MoSCoW requirements across
  functional/performance/AFE/pulser/data/control/power/mechanical/cost/SW/openness/
  safety + verification + traceability, with §4 open-decision list (TBD-1..7).
- 2026-09-17 — Added "Piezo 1–5 MHz" + "ADC sampling" attributes to all 19 system
  sheets (+ template + quick-ref table). Wrote root `analysis.md` (integrated vs
  external-ADC routes + light-BOM pulser options). Pulled pulser datasheets into
  `pdfs/datasheets/`. Added memory 0005 (provisional direction).
- 2026-09-17 — Identified designs by key IC (`systems/by-ic.md`): MSP430FR5043
  (WULPUS family + TI EVM) and TUSS4470 (**Open Echo** + TI EVM). Added the Open
  Echo datasheet (systems/ = 19) and pulled BioGAP + Open Echo design files into
  `design/`. Checked opensourceimaging.org (only un0rick + echOpen, already covered).
- 2026-09-17 — Retrieved the SIG-WUS OXP catalog from its repo JSON (live site
  broken); snapshot → `systems/_sig-wus-oxp/` (14 platforms). Enriched FloPatch
  (FP120, CW 4 MHz, FDA K200337, Kenny 2021), corrected SENS-U (TENA/Essity), added
  BioGAP WULPUS-pro sheet (systems/ = 18). Added the 45 MB per-file cap rule.
- 2026-09-17 — Pulled design files (schematics/KiCad/gerbers/BOMs) into
  `design/{un0rick,lit3rick,pic0rick}/` with `SOURCE.md` + commit SHAs; cross-linked
  from datasheets; pic0rick article → `pdfs/`.
- 2026-09-17 — Processed the Weik et al. 2026 wearables system-architecture review
  (IEEE RBME) + SIG-WUS OXP: captured its Table I in `systems/literature.md`; added
  datasheets SENS-U, WMAUS, MoUsE, Flopatch (systems/ now 17 sheets); added
  reference memory 0004.
- 2026-09-17 — Processed 3 user-provided PDFs: added IUP and MEMS-US datasheets;
  built `systems/literature.md` from the Jonveaux et al. 2022 open-hardware review
  (Table 2 filtered to ≤32 el. + component menus). Set up `pdfs/` (indexed) and
  `design/` folders + conventions (store PDFs / design files); copied RP2350
  datasheet into `pdfs/`.
- 2026-09-17 — Extended survey with online research: added Murgen, un0rick,
  lit3rick, TUSS4470 sheets (4); framed the design space into 5 branches; recorded
  64+ element systems (ULA-OP, SARUS, open-UST) as out of scope + leads to review.
  systems/ now holds 11 sheets.
- 2026-09-17 — Surveyed 7 lightweight ultrasound systems (EchoLite, PuLsE, USoP,
  WULPUS, WULPUS PRO, pic0rick, TinyProbe); built `systems/` with datasheet
  template + one populated sheet per system + index.
- 2026-09-17 — Added repo-scoped skill `minus-docs` (`.claude/skills/`) packaging
  the documentation rules; scoped to this repo only.
- 2026-09-17 — Set up `docs/claude/` logging & memory scaffold (log, memory,
  TODO, DONE, changelog) and repo rules in `CLAUDE.md`.
