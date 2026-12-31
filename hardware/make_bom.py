#!/usr/bin/env python3
"""Full parts list of the board: hardware/minUS_bom.csv (manufacturer + MPN for every line, plus probe and cables).

    python3 hardware/make_bom.py          # needs kicad-cli

Parts come from the schematic fields (Manufacturer, MPN, LCSC Part); items that are not on the PCB come from
bom_extras.csv. Stops with an error if a part lacks a field, or if the list differs from production/bom.csv, the file
JLCPCB gets. That one is exported by the Fabrication Toolkit plugin and is only read here."""
import csv, pathlib, re, subprocess, sys, tempfile

HERE = pathlib.Path(__file__).resolve().parent
JLC, HAND, OPT = "JLCPCB", "JLCPCB or by hand", "optional, by hand"
NOTES = {  # first designator of the line -> (assembly, note)
    "U9": (HAND, "JLC stock 0 on 2026-12-31: pre-order through JLC or source elsewhere and hand-solder"),
    "RF3": (HAND, "JLC stock 0 on 2026-12-31. Optional: the U.FL connectors RF1/RF23 carry the same signals"),
    "U3": (JLC, "JLC stock 84 on 2026-12-31: re-check"),
    "U6": (JLC, "C23380830 is the TECH PUBLIC part. The Diodes Inc. original is C51118"),
    "CN1": (OPT, "RP2354A breakout, not needed for pulse-echo"),
    "H6": (OPT, "PIC32AK breakout, not needed for pulse-echo"),
    "J3": (OPT, "Add-on (SAO) header"),
    "H5": (OPT, "TX and RX test pins"),
    # lines whose KiCad value is a part number: give the plain value
    "C1": (JLC, "330 pF"), "C2": (JLC, "470 pF"), "C3": (JLC, "10 nF"), "R1": (JLC, "2.2 kΩ"), "R2": (JLC, "4.7 kΩ"),
    "R3": (JLC, "6.8 kΩ"), "R17": (JLC, "51 Ω"), "L2": (JLC, "ferrite bead, 120 Ω at 100 MHz"),
}
COLS = ["Designator", "Qty", "Value", "Manufacturer", "MPN", "LCSC Part #", "Footprint", "Assembly", "Notes"]

def natural(ref):
    m = re.match(r"([A-Z]+)(\d+)", ref)
    return m[1], int(m[2])

with tempfile.TemporaryDirectory() as tmp:
    out = pathlib.Path(tmp) / "bom.csv"
    subprocess.run(["kicad-cli", "sch", "export", "bom", "-o", str(out), "--ref-range-delimiter", "", "--fields",
                    "Reference,Value,Manufacturer,MPN,LCSC Part,Footprint", "--labels",
                    "ref,Value,Manufacturer,MPN,LCSC Part #,Footprint", str(HERE / "minUS.kicad_sch")],
                   check=True, stdout=subprocess.DEVNULL)
    parts = list(csv.DictReader(out.open(encoding="utf-8")))

groups, errors = {}, []
for p in parts:
    lcsc = p["LCSC Part #"].strip()
    if not lcsc:
        if not p["Value"].startswith("MountingHole"):
            errors.append(f"{p['ref']}: no LCSC number")
        continue
    groups.setdefault(lcsc, []).append(p)

rows = []
for lcsc, g in groups.items():
    refs = sorted((r.strip() for p in g for r in p["ref"].split(",")), key=natural)
    for col in ("Manufacturer", "MPN"):
        vals = {p[col].strip() for p in g}
        if len(vals) != 1 or "" in vals:
            errors.append(f"{lcsc} ({', '.join(refs)}): {col} missing or inconsistent: {sorted(vals)}")
    assembly, note = NOTES.get(refs[0], (JLC, ""))
    p = g[0]
    rows.append(dict(zip(COLS, [", ".join(refs), len(refs), p["Value"], p["Manufacturer"], p["MPN"], lcsc,
                                p["Footprint"].split(":")[-1], assembly, note])))
rows.sort(key=lambda r: natural(r["Designator"].split(",")[0]))

ordered = {}
for r in csv.DictReader((HERE / "production/bom.csv").open(encoding="utf-8-sig")):
    for ref in r["Designator"].split(","):
        ordered[ref.strip()] = r["LCSC Part #"].strip()
here = {ref: r["LCSC Part #"] for r in rows for ref in r["Designator"].split(", ")}
for ref in sorted(set(ordered) | set(here), key=natural):
    if ordered.get(ref) != here.get(ref):
        errors.append(f"{ref}: schematic {here.get(ref)}, production/bom.csv {ordered.get(ref)} (re-export needed?)")
missing = set(NOTES) - {r["Designator"].split(",")[0] for r in rows}
if missing:
    errors.append(f"NOTES for unknown lines: {sorted(missing)}")
if errors:
    sys.exit("make_bom: nothing written\n  " + "\n  ".join(errors))

total = len(rows)
for x in csv.DictReader((HERE / "bom_extras.csv").open(encoding="utf-8")):
    rows.append({"Designator": x["Item"], "LCSC Part #": "", "Footprint": "", **{c: x[c] for c in COLS if c in x}})
with (HERE / "minUS_bom.csv").open("w", newline="", encoding="utf-8-sig") as f:
    w = csv.DictWriter(f, COLS); w.writeheader(); w.writerows(rows)
print(f"minUS_bom.csv: {total} lines, {len(here)} parts on the board, {len(rows) - total} separate items; "
      "matches production/bom.csv")
