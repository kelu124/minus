# minus v1.2 — from this repository to a working device

**The files in this repository are enough to have the board made.** minus is a single printed circuit board with no mechanical
assembly. Send the three files in [`hardware/production/`](hardware/production/) (Gerbers, parts list, placement) to a PCB assembly
service such as JLCPCB. Parts it does not stock are sent to it or soldered by hand. A finished board is not yet a working device: it
still needs **flashing** (one USB cable, prebuilt images) and a **probe**.

| Step | What you do | You end up with |
|------|-------------|-----------------|
| [1](#1-get-the-files) | Get the files | the repository on your computer |
| [2](#2-choose-how-to-build-it) | Choose: factory, factory + hand soldering, or all by hand | a plan |
| [3](#3-order-from-jlcpcb) | Order | boards, fully or partly assembled |
| [4](#4-get-the-parts-jlcpcb-does-not-supply) | Get the missing parts | U9 if needed, a probe, cables |
| [5](#5-solder-by-hand) | Solder what is missing | a complete board |
| [6](#6-first-checks-before-flashing) | Check with a multimeter | a board that is safe to flash |
| [7](#7-flash-both-chips) | Flash the RP2354A, then the PIC32AK | a running board |
| [8](#8-check-the-running-board) | Test from the console | a tested board |
| [9](#9-connect-the-probe-and-get-an-echo) | Connect the probe | **your first echo** |

> **No v1.2 board has been built yet.** The order settings come from the design files, and the expected test values are calculated.
> Order a few boards first (about 5), and please report what differs. Read [`SAFETY.md`](SAFETY.md) before the probe touches anyone.

## 1. Get the files

```bash
git clone https://github.com/kelu124/minus.git
```

Or use *Code → Download ZIP* on GitHub. You need no KiCad and no compiler: the production files and the firmware images are included.

## 2. Choose how to build it

| Route | You solder | Choose it if |
|-------|------------|--------------|
| **A. Factory only** | nothing | the service can get U9 (pre-order it, or send it yours); use the U.FL connectors instead of SMA |
| **B. Factory + hand** | U9 (48 pins, 0.5 mm pitch), and SMA or headers if wanted | U9 is out of stock and you have fine-pitch soldering experience |
| **C. All by hand** | 122 parts, mostly 0402 | you have a stencil and a reflow plate or oven: U8 (0.4 mm-pitch QFN) and U5 (0.4 mm-pitch ball grid) cannot be soldered with an iron |

**A is the recommended route.** On 2026-12-31 JLCPCB had no stock of U9, so today A means pre-ordering it; otherwise it is B.

For **C**, order the bare boards plus a top-side solder-paste stencil (section 3, without the assembly files), and buy the parts in
[`hardware/minUS_bom.csv`](hardware/minUS_bom.csv). Positions are on the [top render](hardware/minUS_F.png). U5 only drives the RGB LED, so it is
the one difficult part you can leave out.

## 3. Order from JLCPCB

Another assembly service works too: the files are standard Gerbers and CSV, though column names may need adapting.

| File in [`hardware/production/`](hardware/production/) | Use |
|------|-----|
| `minUS.zip` | Gerbers and drill files |
| `bom.csv` | parts list for assembly |
| `positions.csv` | placement (CPL) file |

**Board settings**

| Setting | Value | Why |
|---------|-------|-----|
| Layers, thickness | 4 layers, 1.6 mm | design; the SMA connectors clamp a 1.6 mm edge |
| Size | 85.65 × 54.03 mm | read from the Gerbers |
| Smallest track, via | 0.12 mm; 0.4 mm pad with 0.25 mm hole | almost all tracks are ≥ 0.2 mm and vias 0.6 / 0.3 mm; check whether the quote adds a charge |
| Surface finish | ENIG recommended | flat pads for the 0.4 mm-pitch U5 and U8; the design file does not set one |
| Controlled impedance | not required | none is specified in the design |
| Colour | any (v1.1 is blue, with white silkscreen) | |

**Assembly settings:** top side only (no parts underneath). Turn on "confirm parts placement" and "confirm production file".

**Before you pay**

1. Look up every line's stock. Two are at zero (section 4) and U3 is low.
2. Decide on the optional through-hole parts (CN1, H6, J3, H5, H10). Pulse-echo works without them, and leaving them out saves money.
3. In the placement preview, check pin 1 of **U1, U2, U3, U5, U6, U8, U9, D1–D3, Q1 and Q2** against the
   [top render](hardware/minUS_F.png). U3 and U6 have changed supplier number, so look at them twice.
4. Keep **R69** if one probe both sends and receives (the default). Leave it out for separate transmit and receive probes.

## 4. Get the parts JLCPCB does not supply

The full list, with a manufacturer and part number on every line, is [`hardware/minUS_bom.csv`](hardware/minUS_bom.csv).
JLCPCB stock below was read on 2026-12-31.

| Part | Status | What to do |
|------|--------|------------|
| **U9** Microchip PIC32AK1216GC41048-I/PT (C46545915) | stock 0, **required** | pre-order through JLCPCB, or buy elsewhere and send it to the assembler, or solder it by hand |
| **RF3, RF22** Amphenol 132414, SMA edge (C6363889) | stock 0, optional | skip them and use the U.FL connectors RF1/RF23, or solder by hand |
| **U3** Microchip MIC4427YMM-TR (C144222) | 84 left | order early |
| **U6** AP2112K-3.3TRG1 | in stock | C23380830, now in the files, is made by TECH PUBLIC; C51118 is the Diodes Inc. original (16 548 in stock) |
| Probe | not supplied | single element, 1–7 MHz, insulated housing; reference: 3.3 MHz, about 50 Ω ([datasheet](datasheet/minus-datasheet.pdf) Annex A) |
| Probe cable | not supplied | 50 Ω coax, U.FL (IPEX MHF1) plug to your probe's connector |
| USB-C cable, gel, 4 × M2 standoffs | not supplied | the cable must carry data |

## 5. Solder by hand

Skip this if the factory fitted everything you need. Tools: fine-tip iron, flux, thin solder, braid and magnification; hot air helps for U9.
Work unplugged, on an ESD mat, smallest parts first.

0. **Route C only:** paste through the stencil, place every surface-mount part (check pin 1 on U1–U9, D1–D3, Q1, Q2), reflow following the
   paste maker's profile, then inspect U8 and U9 for bridges.

1. **U9** (route B): TQFP-48, 0.5 mm pitch. Pin 1 is at the silkscreen dot, near R19. Tack two opposite corners,
   check the alignment on all four sides, add flux, drag-solder, then clear bridges with braid.
2. **RF3, RF22:** slide the connector over the board edge. Solder the centre pin and the ground legs on **both sides** of the board.
3. **H5, H10, J3, H6, CN1:** solder one pin, straighten, then the rest. Pin 1 is the square pad; CN1's notch matches the silkscreen.
4. Clean off the flux and look for bridges under magnification.

## 6. First checks, before flashing

You need a multimeter and a 10 kΩ resistor. **Leave the probe disconnected until section 8 passes.** CN1 and H6 pads can be probed without
a header fitted.

**Unpowered**

| Measure | Expect |
|---------|--------|
| +5 V (CN1.33) to GND (CN1.2) | not a short |
| +3.3 V (CN1.1) to GND (CN1.2) | not a short |
| Centre of RF1 to centre of RF23 | about 0 Ω (**R69**); open if you left R69 out |
| J3.5 to CN1.34, and J3.6 to CN1.39 | about 0 Ω (**J3** GPIO27, GPIO28) |

**Powered, before any firmware runs.** This checks the pull resistors added in v1.2. Hold **SW2 (BOOT)** while plugging in USB: the RP2354A stays in its bootloader and
does not drive these pins. Connect a temporary 10 kΩ resistor from H5 (TX) to GND, so that a released output reads 0 V.

| Measure to GND | Expect | Checks |
|----------------|--------|--------|
| CN1.1 | 3.3 V | U6 |
| CN1.17 (GPIO9) | above 2.4 V (a little under 3.3 V is normal) | **R70** |
| CN1.18 (GPIO8) | about 0 V | **R71** |
| CN1.36 and CN1.38 (GPIO25, GPIO23) | about 0 V | **R72, R73** |
| H5 (TX), with the 10 kΩ resistor | about 0 V | pulser off at power-up (erratum E1) |
| J3.1, J3.3, J3.4 | about 3.3 V | **J3** supply and I²C pull-ups |

**If TX reads about 5 V, unplug and do not connect a probe:** Q1 is on. Check R70, U3 and Q1. Remove the 10 kΩ resistor afterwards.

## 7. Flash both chips

You only need a data-capable USB-C cable. The RP2354A loads its firmware as a USB drive and then programs the PIC32AK itself: no Microchip
programmer is needed.

1. Hold **SW2 (BOOT)**, plug in USB, release. A drive named `RP2350` appears.
2. Copy [`firmware/rp2354/build/minus_rp.uf2`](firmware/rp2354/build/minus_rp.uf2) onto it. The drive disappears and a serial port
   appears (`/dev/ttyACM0` on Linux).
3. Open the port in any serial terminal, for example `picocom /dev/ttyACM0`. The baud rate does not matter.
4. Type `version` and compare with the newest rows of [`firmware/VERSIONS.md`](firmware/VERSIONS.md).
5. Type `pic id`. It must name the `PIC32AK1216GC41048`. If not, check U9 before going on.
6. Type `pic flash`: erase, program and verify take about a second. **LED1** then blinks.

To build the firmware yourself, see the README, ["Getting started"](README.md#getting-started).

## 8. Check the running board

On the console:

| Type | Expect | Checks |
|------|--------|--------|
| `version`, `ping`, `raw ID?` | versions, `ok`, the PIC's name | both chips and their link |
| `rgb 0 255 0` | green LED | U4, U5 |
| `i2c` | a device at `0x30` | I²C bus |
| `dac dc 2048`, then measure CN1.37 and H6.16 | about 1.65 V on both | new **DACOUT1 → GPIO26** trace; finish with `dac off` |
| `acq` | 4095 samples around 2020, no error | receive chain and ADC |
| Voltage on H5 (TX), with 10 kΩ to GND | about 0 V | pulser idle |

Do not go on if TX is not at 0 V. Reading GPIO26, 27 and 28 with the RP2354A's own ADC is not tested: no firmware command does it yet.

## 9. Connect the probe and get an echo

1. **Unplug USB.**
2. **One probe (R69 fitted):** use any one of RF1, RF23 (U.FL), RF3 or RF22 (SMA). They are the same net.
   **Two probes:** remove R69, then transmit on RF1/RF3 and receive on RF23/RF22.
   **On v1.1**, there is no R69: join TX and RX with a tee.
3. Press the U.FL plug straight down until it clicks, and lift it straight up with a tool, never by the cable. It is only made for a few
   dozen matings, so leave the pigtail in place and tape it to the board.
4. Put the probe in a glass of water facing the bottom, or on a metal block with gel. Not on a person yet.
5. Plug in USB, open the console again, then type `gain 0 1 0` and `pe`, or open [the beginner notebook](python/notebooks/00_acquisition_101.ipynb).
   Expect a large burst at the start and echoes after it: 40 µs is about 30 mm away in water.
6. With R69 fitted, repeat on the other connector (RF1, then RF23). The echoes should look the same.

## If something is wrong

| Symptom | Look at |
|---------|---------|
| No USB drive with SW2 held | charge-only cable, USBC1, U6, U8 |
| `raw ID?` gives no answer | run `pic id`; then U9 orientation and bridges, R19, R22, R23, R27 |
| A burst but no echo | gel, target, probe cable, R69; raise the `gain` |
| No burst at all | U3, Q1, Q2, R4, R5 |
| Flat trace at 0 or 4095 | U1, U2 and the U9 pins on the receive side |

Buttons: **SW1 (RST)** is reset, **SW2 (BOOT)** the bootloader, SW3 (USR BTN) the user button. On v1.1, SW1 is wrongly marked "USR BTN".
