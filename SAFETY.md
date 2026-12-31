# minus — safety notice

**Read this before the probe touches a person.** It applies to every board version.

minus is a research and teaching board. It is **not a medical device**, has **not been tested or certified** to any medical
or electrical safety standard, and nothing it shows is a diagnosis. The workshop example, watching a muscle contract, means
holding the probe against someone's skin, so these limits matter in practice.

> **In short:** practise on water, gel or metal first. On people: healthy, consenting adults, limbs only, intact skin,
> computer on battery, short sessions, and stop if anything feels warm, tingles or hurts.

## What has and has not been checked

| Topic | Status |
|-------|--------|
| Electrical isolation | **None.** The probe connects to the board, and through USB to the computer. TX has no DC-blocking capacitor. |
| Leakage current through the probe | **Not measured.** |
| Acoustic output (pressure, intensity, mechanical and thermal index) | **Not measured.** |
| Probe surface temperature | **Not measured.** |
| Biocompatibility and cleaning of the probe | **Not assessed.** Depends on the probe you use. |
| Board v1.2 | Not built or tested yet; its protections are design intent only. |

## The hazards

**1. Electric current.** The pulser uses 5 V, but the probe is not isolated from the computer. On a mains charger, a faulty or
poor-quality supply can put current through the probe and the person. Medical equipment has to prove that this current stays
very small (for a type BF part, 100 µA in normal use and 500 µA with one fault [1]); minus has not been tested for it.

**2. Heat.** Pulses are normally very short. For scale, assuming a 50 Ω probe:

| Case | Electrical energy or power into the probe (calculated, not measured) |
|------|------|
| One default pulse (200 ns, about 248 ns effective) | about 0.12 µJ |
| Default pulses at 36 per second (the fastest live view) | about 5 µW on average |
| **Fault or wrong firmware: output stuck at +5 V** | **up to 0.5 W, continuously** |

The last case can heat a probe that conducts DC. Board v1.1 also holds TX at +5 V for a few milliseconds at each power-up
(datasheet erratum E1), so **connect and reset the board with the probe off the skin**.

**3. Ultrasound exposure.** The drive energy is small, but electrical energy does not give the pressure or intensity in
tissue, and those were not measured. **Do not claim that minus meets diagnostic limits** (for comparison, up to
720 mW/cm² and MI 1.9 in general, and only 50 mW/cm² and MI 0.23 for the eye [2]). Longer pulses, faster repetition, another
probe or an external high-voltage pulser all change the exposure.

**4. Wrong conclusions.** An echo trace can look convincing and mean nothing. Never use it to decide about anyone's health.

## Never

- on or near the **eyes**;
- on the abdomen or pelvis of anyone who is or may be **pregnant**, or on a fetus;
- on the head, neck or chest, or over the heart;
- on broken, irritated or infected skin, or inside the body;
- on anyone with a **pacemaker or other implanted electronic device**;
- on children, or on anyone who cannot give or withdraw consent;
- to diagnose, to monitor a patient, or to delay seeing a doctor.

## Before using it on a person

1. **Check the rules that apply to you.** Research on people usually needs ethics approval, and an institution or event may need
   its own safety review. The person running the session is responsible for it; this notice is not an approval.
2. **Run the laptop on battery**, charger unplugged, with nothing else connected that has a mains supply (monitor, dock,
   oscilloscope, powered hub).
3. **Check the probe:** insulated housing, no exposed metal, cracks or loose wires. Only the insulated face touches the skin.
4. **Test on a glass of water first**, for at least a minute. The probe must stay at room temperature.
5. **Keep the board out of reach**, on an insulating surface or in a case. No one touches it or its connectors while the probe is on
   someone.
6. **Explain and ask:** what it is, that it is not medical, that its output has not been measured, and that they can stop at any time.

## During the session

- Use the default pulse (`pe`) or a shorter one. Raise the **gain** or average more shots before lengthening the pulse.
- Use ultrasound gel, on a forearm or calf, a few minutes at a time.
- **Lift the probe before** plugging, unplugging, resetting or reflashing the board, and when you are not looking at the trace.
- **Stop at once** on any warmth, tingling or pain, or if the probe feels warm or the trace behaves oddly. Unplug USB first.
- Clean the probe between people, as its maker recommends, and wipe off the gel.

## If you change the design

An external pulser, a higher voltage, long or coded pulses, or a faster shot rate cancels every number above. Do not use a modified
board on people until its acoustic output, leakage current and probe temperature have been measured by someone qualified.

## Making it safer (not done yet)

Measure the acoustic output with a hydrophone, the leakage current and the probe temperature; add USB isolation, a DC-blocking capacitor on
TX and a hardware limit on pulse length. Tracked in [`TODO_HARDWARE.md`](TODO_HARDWARE.md).

## References

1. Type B/BF leakage limits, summarised from IEC 60601-1:
   [Leakage current standards simplified](https://www.mddionline.com/components/leakage-current-standards-simplified),
   [Delta: leakage current in medical power supplies](https://psu.deltaww.com/en/industry-know-how/leakage-current-considerations-for-medical-power-supplies).
2. Health Canada: [guidance on ultrasound diagnostic systems and transducers](https://www.canada.ca/en/health-canada/services/drugs-health-products/medical-devices/application-information/guidance-documents/guidance-industry-device-licence-applications-ultrasound-diagnostic-systems.html).
3. Further reading: [BMUS safety statements](https://bmus.org/policies-statements-guidelines/safety-statements), including its guideline on
   volunteers in training and live demonstrations, and Health Canada's
   [guidelines for the safe use of diagnostic ultrasound](https://www.canada.ca/en/health-canada/services/environmental-workplace-health/reports-publications/radiation/guidelines-safe-use-diagnostic-ultrasound.html).
