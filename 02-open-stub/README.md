# 02 · Open Stub · Rev B

A passive two-port notch filter for a NanoVNA. Connect one cable to each edge SMA, sweep transmission and look for a dip near **1.2 GHz**. The filter is just copper on a double-sided board. Leave the long branch open.

[KiCad 10 project](OpenStub.kicad_pro) · [Schematic](Schematic.pdf) · [Full-size SMA check](Fit.pdf) · [BOM](BOM.csv) · [Milling artwork](CAM/) · [Design checks](checks/README.md)

![Front copper from the Gerber and predicted S21 for the 33.5 mm stub](Preview.png)

Rev B uses the [double-sided FR-1 on order](https://github.com/ngrabbs/lab-log/blob/980a67d5de318d11ce7efad0af0c90677f67ebba/components/README.md#pcb-stock--2026-12-23). The [earlier FR-4 version](https://github.com/ngrabbs/rf-tinkering/tree/be17e48b1224b9c19d9980da441ceaeb94423461/02-open-stub) remains in Git history. The drawing above shows the exported bare copper. KiCad's 3D preview can obscure traces with zero mask thickness. Use the copper layers or the fit sheet to inspect the pattern.

## Check the jacks first

Print [Fit.pdf](Fit.pdf) at actual size. Verify the 50 mm scale bar, align the shoulder with the board edge and check both connectors. The photo suggests about 5.1 mm between the two outer finger centers and 3.7 mm of reach. The unmarked jack's underside and board slot still need a physical check. Check the nominal 1.6 mm jack for play on the 1.524 mm blank. Check that the center pin rests flat and the ground fingers reach both faces without forcing the jack. The center pin belongs on the trace side.

| Per jack | Electrical connection | Copper land, length × width |
|---|---|---|
| Center pin 1 | /RF on top | 4.55 × 1.50 mm |
| Two outer fingers on each face, all pin 2 | GND | 4.20 × 2.06 mm each |
| Two ground stitches | Top fingers to back plane | 1.80 mm pads, 0.80 mm holes |

The [local footprint](OpenStub.pretty/) has its origin at the board edge. Finger centerlines are provisionally ±2.54 mm from the signal. Wider ground lands centered at ±2.775 mm give solder room away from the signal. Copper starts 0.55 mm in from the edge. Check that all fingers overlap their intended lands and miss the wire holes. Keep the project and footprint folder together.

## What sets the notch

The 60 × 42 mm board has a 2.69 mm wide feed 6 mm above the lower edge. Each end narrows briefly to meet the jack. The branch runs 33.50 mm from the feed centerline to the open tip, 2.5 mm from the opposite edge. Edit the **Open stub 33.5 mm** front zone to change its length. Keep the T joined, refill both zones and run DRC before generating new artwork.

At a quarter guided wavelength, the open end transforms to a low impedance at the junction, reflecting much of the incident signal. Both center pins remain connected at DC. See [transmission line theory](https://eng.libretexts.org/Bookshelves/Electrical_Engineering/Electronics/Microwave_and_RF_Design_II_-_Transmission_Lines_%28Steer%29/02%3A_Transmission_Lines/2.04%3A_Special_Cases_of_Lossless_Terminated_Lines).

[model.py](model.py) solves the uniform line cross section in air and dielectric, estimates open-end fringing, then evaluates an ideal shunt stub. Run `python3 model.py` with NumPy and SciPy. The KiCad stack and model treat [the listed 0.060 inch thickness](https://www.ebay.com/itm/167614328006) as 1.524 mm overall. Two nominal 35 µm copper foils leave 1.454 mm of FR-1. Neither face has solder mask. Measure the blank when it arrives. If the quoted thickness refers to the core alone, recalculate with the measured separation before cutting.

**The RF properties are estimates.** The seller gives no GHz data. For a starting point, a [Kingboard FR-1 example](https://www.kblaminates.com/upload/portal/20210630/202106301749084839.pdf) lists 4.0–5.0 for relative permittivity and 0.025–0.035 for loss tangent at 1 MHz under one conditioning regime. The eBay laminate's manufacturer is unknown. Rev B uses the midpoints 4.5 and 0.03 as placeholders in KiCad. The lossless model uses only the permittivity.

| Assumed relative permittivity | Estimated impedance | Predicted first minimum |
|---|---:|---:|
| 4.0 | 52.7 Ω | 1263 MHz |
| 4.5 | 50.0 Ω | 1199 MHz |
| 5.0 | 47.7 Ω | 1144 MHz |

These three cases illustrate sensitivity. Actual values could fall outside this range. The nominal refined solution gives effective permittivity 3.366 and an end extension of 0.564 mm. The calculation omits the launches, tee discontinuity, finite ground edges, loss and radiation. Dip depth and exact frequency need measurement.

## Making a bare board

The ordered sheets measure 76.2 × 304.8 mm nominally. A 76.2 × 100 mm piece leaves 8.1 mm at each end of the 60 mm dimension when centered. Check that both bars contact the stock and the backing supports the full area. See [Bantam's FR-1 material guide](https://support.bantamtools.com/hc/en-us/articles/115001671734-FR-1-PCB-Blanks) for fixturing and dust precautions.

- Keep the 60 mm dimension along the bars. The 42 mm width fits a 51 mm gap on paper. Check fixture, tool and collet clearances independently. Generate paths from a fresh registration and surface map. CAM contains geometry only.
- Use the front artwork as seen from above. **Clear all excess top copper**, including beyond the open tip and around the entire T. A narrow isolation pass alone would leave nearby floating copper and change the response. The 1/64 inch flat tool fits the tightest gap. Reserve larger tools for broad clear areas and the outline.
- Keep the back continuous. The Gerber includes about 0.5 mm perimeter setback. For a one-sided milling setup the back foil can run to the cut edges. Check every edge for burrs and shorts. Keep breakaway tabs clear of the two connectors.
- KiCad marks four 0.80 mm holes as plated vias. For unplated holes use four short pieces of approximately 0.5 mm tinned copper wire. Solder each to both faces and trim flush. Seat each SMA fully and solder the shell contacts on both sides and the center pin on top. Leave the stub tip bare.

## First sweep

1. Disconnect the cables. Verify center to center and shell to shell continuity. Each center to shell should read open.
2. Set the [NanoVNA-F V2](https://www.sysjoint.com/NanoVNA-F_V2.html) to 300 MHz–2 GHz and calibrate at the ends of both test cables. Check a through connection for S21 near 0 dB.
3. Connect port 1 to J1 and port 2 to J2. Display S21 log magnitude. Find the first deep minimum and check that S11 rises toward 0 dB there. Narrow the span and recalibrate for a closer look.
4. Save the baseline sweep, dip frequency, depth, blank thickness and Git revision in [lab-log](https://github.com/ngrabbs/lab-log). An optional later experiment is a 32.5 mm version. The model predicts a shift upward by about 36 MHz. Keep the first build at 33.5 mm for comparison.
