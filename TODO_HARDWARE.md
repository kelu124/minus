# TODO_HARDWARE — changes for the next board revision

**Built board:** minus v1.1 ("board 3"). **Current design:** v1.2, KiCad project in [`hardware/`](hardware/), not built yet.
Firmware rp 1.1.9 / pic 1.1.6. Items below come from the bench bring-up (session logs in `docs/claude/log/`,
campaigns in `docs/bench/2026-11-19-*`), the datasheet errata (E1–E12, `datasheet/minus-datasheet.pdf`) and the
design reviews (repo memory `docs/claude/memory/0014`, `0016`, `0017`, `0020`).

Legend: **[must]** blocks a function or an order · **[should]** works today with a workaround · **[nice]** convenience.
The devkit (`minUS_10102026`) list this file used to hold is summarised at the end of DONE; the full text is in git
history (this file before 2026-11-19).

Open items come first; closed ones are in [DONE](#done). "Done" for v1.2 means done in the design files: no v1.2 board
has been built or tested yet.

## Before the next order

- **[must] Part stock (JLC, 2026-12-20):** U9 PIC32AK1216GC41048-I/PT (C46545915) **0** and SMA RF3/RF22 (C6363889) **0** → source
  elsewhere, pre-order or hand-solder. U3 is now MIC4427YMM-TR (C144222, 88 in stock; C152165 had 6), U6 now C23380830 (84181; C51118
  had 0): schematic + PCB done 2026-12-20, JLC outputs re-exported (owner) and checked the same day. Re-check stock at order time. U3 fallback:
  TC4427AEOA713 (C20551, SOIC-8, footprint change).
- **[should] U6 supplier (found 2026-12-31):** C23380830, chosen on 2026-12-20 as "the same MPN", is made by **TECH PUBLIC**, not Diodes Inc.
  The original, C51118, is back in stock (JLC 16 548 on 2026-12-31). Decide before ordering; the 6.5 V / 600 mA ratings in the datasheet are
  those of the Diodes part. After a change: re-export, then `python3 hardware/make_bom.py`.
- **[should] In1 GND plane slots (review 2026-11-21, re-checked 2026-12-15):** `TRANSDUCER` (R69 → H10, 22.5 mm) and `+3V3_DVDD` (R70 feed,
  18.5 mm, crossed by SPI_CLK/CS/MOSI on F.Cu) are routed on In1.Cu, a solid GND plane → move to B.Cu. Also remove the two
  0.1 mm In1 stubs on Net-(U9-RP38/PWM4L/RC5) near (107.5, 93.6).
  Also on In1 since the 2026-11-22 routing: `RP_GPIO26` (26.2 mm) and `Transducer` (4.6 mm).
- **[should] DRC:** the two silkscreen QR codes cause all 17 remaining clearance errors (DRC 2026-12-15) — keep one, on a clear area.
  Delete the dangling stubs on OA2OUT, PIC32_ADC, AVDD; enlarge the C5 reference text.
- **[nice] J3 silkscreen:** the "3.3V" label touches the pin-1 corner of the outline (cosmetic).

## Safety (use on people, `SAFETY.md`)

- **[should] Measure** acoustic output (hydrophone), leakage current through the probe and probe surface temperature. None has been done.
- **[should] TX fault protection:** no DC-blocking capacitor on TX and no hardware limit on the pulse length, so a stuck Q1 puts +5 V DC on the
  probe (up to 0.5 W into 50 Ω). Options: series capacitor, one-shot limit, current limit.
- **[nice] USB isolation** (external isolator, or on the board).

## Signal chain

- **[should] Anti-alias filter:** C86/C87 56 pF → ~100 pF (corner ~10.6 → ~6 MHz).
- **[should] Interference lines (E5)** at 2.72 MHz (in band) and 0.49 MHz enter at the front end and are up to half the
  in-band noise at high gain. Find the source (supply / RP / LP5562 or OSC1 harmonics / layout) before the next
  layout; at least extra filtering on the LNA supply and Vmid.
- **[should] Period-4 fixed pattern (E4):** a 10.5 LSB rms pattern locked to the sample clock on external ADC inputs,
  removed in firmware (`pc`), coupling path not found. Check ADC reference/AVDD decoupling and the routing of the ADC
  node near digital lines (DMA/bus activity).
- **[nice] LNA output "tap" (E6) — proposal 2026-12-15, not applied:** AD1AN1 is not a separate tap: it is U9 pin 10, OA1's own IN+
  pin, so it cannot be dropped, and a series R there would be in the signal path. The 26 mV rms of flat, aliased noise (1.06 V
  baseline) does not reach OA1OUT. Proposal: no routing change; do not use input 1 for measurements, use input 0 (OA1OUT).
  Bench check on board 3: 470 pF (C2's part, C106207) piggybacked on R17 (`RX_NODE` → GND), corner ~13 MHz with the LNA's
  50 Ω ∥ 51 Ω (estimate, ~−0.6 dB at 5 MHz). Only if it lowers the noise on OA1OUT or stops an LNA oscillation, add an 0402
  `RX_NODE` → GND next to R17, with R29 0 Ω → 22 Ω if the LNA dislikes the capacitive load (costs ~1.7 dB).
- **[should] OA2 gain 10–20 % above nominal** (bench 2026-11-19, `docs/bench/2026-11-19-gain/`): check the 4052 Ron
  and C44 in the gain leg; consider Rf values that absorb Ron.
- **[nice] Internal AVDD channel (E10)** reads 3480 instead of 3840 codes (internal references need SAMC ≥ 3): check
  AVDD/ADC-reference filtering.
- **[nice]** DNP Cf (1–3 pF) OUT→IN− on OA1/OA2; optional 1–10 kΩ bleed at the D2 node.

## Timing and data path

- **[should] Common clock for RP and PIC (E2/E3) — proposal 2026-12-15, not applied:** the RP runs from its 12 MHz crystal (U7),
  the PIC from its FRC (±1.5 %).
  - **Route:** U8 pin 19 (GPIO15 = CLOCK GPOUT1, net `RP_GPIO15`, today only on CN1.11) → **33 Ω 0402 next to U8** (R14's part,
    C2906931) → the existing U9 pin 28 net (RC1/RP34, today only on H6.6). Join it near the via at (110.8, 96.0): ~20 mm of new track, not on In1.
  - **Firmware:** GPOUT1 = 150 MHz / 15 = 10 MHz; on the PIC, REFI1 ← RP34 through PPS (max 50 MHz) as PLL1 input, FBDIV 125 → 100. VCO
    stays 1000 MHz, CPU 200 / ADC 250 MHz. Keep the FRC as boot clock and fallback. No config-bit change (not EC mode).
  - **Test first on board 3:** one wire CN1.11 → H6.6 (33 Ω in series), then repeat `docs/bench/2026-11-19-jitter/`.
  - **What to expect:** an absolute sample rate and a fixed RP/PIC frequency ratio. It probably does **not** cure the
    whole-sample slips (14–31 % of captures) or most of the 40 ns start-phase spread: PIO synchronisation explains only ~7 ns, and
    the slips look internal to the PIC (200 MHz trigger clock vs 250 MHz ADC clock, 20 ns triggers of which the ADC takes every
    second one). Those need a firmware fix. Check the 10 MHz harmonics for new lines in the receive band.
- **[nice] Net names by direction:** `UART_TX`/`UART_RX` are RP-side names (`RP_TX_PIC_RX`, `PIC_TX_RP_RX` would be
  clearer), and `PWM_H`/`PWM_L` are swapped vs function (PWM_H drives the low-side N-FET).

## Programming, clocks, LEDs

- **[nice] Recovery ICSP header:** v1.1 has no J1; the PIC is programmed only by the RP (works: `pic flash`, ~1 s).
  A plain 6-pin 2.54 mm ICSP header (1 MCLR, 2 VDD, 3 GND, 4 PGD1, 5 PGC1, 6 NC) or test points on MCLR/PGC1/PGD1
  would allow a Microchip tool or a logic analyser for recovery.
- **[nice] OSC1 (32.768 kHz) can be DNP:** it only feeds the LP5562, and the firmware uses the LP5562 internal clock.
- **[nice]** Keep LED1 (PIC RC5 heartbeat; LED2 on the devkit) — the only PIC sign of life without the USB console.

## DONE

### In the v1.2 design files (`hardware/`)

- **[nice] Button labels (owner, 2026-12-31):** SW1 is now marked RST and "USR BTN" is next to SW3 (it was next to SW1). JLC outputs re-exported.
- **[must] U3 = MIC4427YMM (LCSC C152165) — done in the design files 2026-11-21:** schematic (value, datasheet, LCSC),
  PCB footprint fields and `hardware/production/bom.csv` now say MIC4427YMM / C152165 (was TC4427AEUA713 / C628548, out
  of stock). Same MSOP-8 footprint and pin order. Datasheet E9.
  (The stock check at order time stays open above.)
- **[should] TX at +5 V during power-up (E1) — in schematic, placed and routed (owner, 2026-11-21):** GPIO9
  (`RP2354 PIO-PWM_L` → U3 IN B → Q1 P-FET) had no pull-up, so the RP2350 pad pull-down turned Q1 on until the firmware
  idled the pins (a few ms). Added **R70 10 kΩ pull-up GPIO9 → +3V3_DVDD** and **R71 pull-down GPIO8
  (`RP2354 PIO-PWM_H`) → GND** (0402; R70 LCSC C25744 like R18, R71 **4.7 kΩ since 2026-12-15**, C105871 like R2, was 10 kΩ), sheet PULSER/PUSH_PULL; footprints placed below U3, next to its input pins 2/4.
  Routed by the owner 2026-11-21; JLC outputs re-exported 2026-11-22.
- **[should] Single-connector probe (E11) — in schematic, placed and routed (owner, 2026-11-21):** **R69 0 Ω between TX**
  (`Transducer`, Q1/Q2 drains, RF3/RF1/H5) **and RX** (`TRANSDUCER`, C45, RF22/RF23/H10), so a single-element probe works
  without an external tee. 0402, LCSC C844673 like R29, sheet RX_FRONT_END/TRANSDUCER; footprint placed below RF1.
  **R69 is fitted by default** (owner, 2026-11-21): TX and RX are joined, either connector drives and receives. RX is
  protected by C45 10 nF + D2 BAV99 (±0.6 V). Remove R69 (or mark it DNP in the BOM) for separate TX/RX probes.
  Routed by the owner 2026-11-21; JLC outputs re-exported 2026-11-22.
- **[should] Gain-mux select pull-downs — in schematic, placed and routed (owner, 2026-11-21):** **R72
  `RP_GC1` (GPIO25 → U1 S0, pin 10) → GND** and **R73 `RP_GC2` (GPIO23 → U1 S1, pin 9) → GND** (0402), sheet
  RX_FRONT_END/FE_A. Defined 74HC4052 selects (leg 0, Rf 2.2 k) while the RP is in reset/boot. **4.7 kΩ since 2026-12-15**
  (LCSC C105871 like R2/R25; was 10 kΩ), below the ~8.2 kΩ suggested for the RP2350 GPIO erratum E9. Footprints: R72 above U1, R73 between C87/C86 (nearest free spots). Routed by the owner 2026-11-21.
- **[should] DACOUT1 → RP ADC0 trace (owner) — in the schematic 2026-11-21, routed 2026-11-22 (`83dc9c6`):** U9 pin 3
  (PGC2/DACOUT1/AD1AN7/AD2AN3) to U8 pin 40 (GPIO26/ADC0), net `RP_GPIO26`, also on H6.16 and CN1.37. Lets the RP ADC read
  the PIC DAC. Checked 2026-12-15: both pads on the net, 0 unconnected, 0 parity issues, net present in the exported
  Gerbers. Firmware use is still to come: keep GPIO26 as a Hi-Z ADC input, pulls off (`docs/claude/TODO.md`, item (e)).
- **[could] SAO add-on header J3 (owner, 2026-11-22) — in the schematic (RP2354A sheet, under CN1); placed at (147.1, 126.1)
  and routed by the owner 2026-11-22** (checked: parity 0, unconnected 0, DRC counts = baseline; 3V3 = 50 mm of 0.2 mm
  from C19, ~12 mV at 100 mA; silk labels match the pads; renders regenerated, J3 model omitted like the other headers). JLC outputs re-exported by the owner 2026-11-22
  (bom.csv has J3 C492420 and R69–R73). 2×3 2.54 mm male header, Shitty Add-On v1.69bis pinout: 1 `+3V3_DVDD`, 2 GND, 3 SDA, 4 SCL, 5
  `RP_GPIO27` (ADC1), 6 `RP_GPIO28` (ADC2). GPIO27/28 instead of GPIO21/22: those reach the PIC ICSP PGC1/PGD1 through
  R22/R23 0 Ω, so an add-on would sit on `pic flash` traffic. Part PZ254V-12-6P, LCSC C492420 (same family as H6; a keyed
  shrouded BH254V-6P C492441 does not fit the gap). Free area between CN1 (ends x 139.4) and RF23/H3: x 139.5–148.3,
  y 121–130.4 mm (B.Cu `RP_GC1`/`RP_GC2` run at x 148.8/149.2 and y 130.9/131.5); e.g. pins along x centred near
  (143.9, 125.5). I²C pull-ups R15/R16 (10 k) already on the bus; add-ons must not add strong pull-ups.

### Solved in firmware on v1.1

- **[should] Faster RP↔PIC data path** — **solved in firmware on v1.1** (2026-11-21/22, proto 11–12): the existing SPI wiring
  carries the payload, 5.7 ms per capture at 12.5 MHz (25 MHz clean), JTAG off in firmware. No hardware change needed;
  keep the four SPI nets (and keep JTAG disabled) in v1.2.

### Resolved in v1.1 (from the devkit `minUS_10102026` list)

MCLR reachable by the RP (series 0 Ω, no MCLR capacitor blocking ICSP entry); RP is the only PIC programmer, no
Tag-Connect; 4052 gain selects driven by the RP (GPIO25/23); ×1 per stage via the PIC `AMPxCON1.UGE` bit (no 0 Ω
Rf needed); RX on its own net with 10 nF DC blocks and a BAV99 clamp antiparallel to GND; BGA2817 LNA terminated in
51 Ω; Vmid-biased, AC-coupled op-amp stages (the devkit's ground-referenced FE-A and RX bias conflict are gone);
ADC node on ADC2 (AD2AN9) with a buffered path; AVDD via a ferrite; digipots, external op-amps, HV parts and the
SPI MOSI/MISO coupling resistors removed; the WS2812/SK6812 pair replaced by an LP5562 driver (`rgb`, rp ≥ 1.1.1).
Board 1 (dead PIC) and board 2 were devkits; board 3 (`7D4466C63B374C98`) is the v1.1 reference unit.
