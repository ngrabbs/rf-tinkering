# 02 · Open Stub

A passive two-port notch filter for a NanoVNA. Connect one cable to each edge SMA, sweep transmission and look for a dip near **1.2 GHz**. The filter is just copper on a double-sided board. Leave the long branch open.

[KiCad 10 project](OpenStub.kicad_pro) · [Schematic](Schematic.pdf) · [Full-size SMA check](Fit.pdf) · [BOM](BOM.csv) · [Milling artwork](CAM/) · [Design checks](checks/README.md)

![Open Stub with both edge jacks, viewed from above](Preview.png)

The green mask and white lettering are for the KiCad preview. The bench design assumes bare copper. The jack bodies are approximate fit models.

## Check the jacks first

Print [Fit.pdf](Fit.pdf) at actual size. Verify the 50 mm scale bar, align the shoulder with the board edge and check both connectors. The photo suggests about 5.1 mm between the two outer finger centers and 3.7 mm of reach. The unmarked jack's underside and board slot still need a physical check. Try it on the edge of the actual blank without forcing it. The center pin belongs on the trace side.

| Per jack | Electrical connection | Copper land, length × width |
|---|---|---|
| Center pin 1 | /RF on top | 4.55 × 1.50 mm |
| Two outer fingers on each face, all pin 2 | GND | 4.20 × 2.06 mm each |
| Two ground stitches | Top fingers to back plane | 1.80 mm pads, 0.80 mm holes |

The [local footprint](OpenStub.pretty/) has its origin at the board edge. Finger centerlines are provisionally ±2.54 mm from the signal. Wider ground lands centered at ±2.775 mm give solder room away from the signal. Copper starts 0.55 mm in from the edge. Check that all fingers overlap their intended lands and miss the wire holes. Keep the project and footprint folder together.

## What sets the notch

The 60 × 42 mm board has a 2.93 mm wide feed 6 mm above the lower edge. Each end narrows briefly to meet the jack. The branch runs 34.00 mm from the feed centerline to the open tip, 2 mm from the opposite edge. Edit the **Open stub 34 mm** front zone to change its length. Keep the T joined, refill both zones and run DRC before generating new artwork.

At a quarter guided wavelength, the open end transforms to a low impedance at the junction, reflecting much of the incident signal. Both center pins remain connected at DC. See [transmission line theory](https://eng.libretexts.org/Bookshelves/Electrical_Engineering/Electronics/Microwave_and_RF_Design_II_-_Transmission_Lines_%28Steer%29/02%3A_Transmission_Lines/2.04%3A_Special_Cases_of_Lossless_Terminated_Lines).

[model.py](model.py) solves the uniform line cross section in air and dielectric, estimates open-end fringing, then evaluates an ideal shunt stub. Run `python3 model.py` with NumPy and SciPy. Assumptions for the MG Chemicals #530 blank are 1.60 mm overall, 35 µm copper each side, 1.53 mm substrate and no solder mask. The package says 1/16 inch and 1 oz. The actual dielectric constant and thickness are unknown. KiCad's default 1.60 mm preview stack includes mask and a 1.51 mm core.

| Assumed relative permittivity | Estimated impedance | Predicted first minimum |
|---|---:|---:|
| 4.0 | 51.6 Ω | 1241 MHz |
| 4.3 | 50.0 Ω | 1203 MHz |
| 4.6 | 48.5 Ω | 1167 MHz |

These are sensitivity examples. The nominal refined solution gives effective permittivity 3.243 and an end extension of 0.60 mm. The calculation omits the launches, tee discontinuity, finite ground edges, loss and radiation. Dip depth and exact frequency need measurement.

## Making a bare board

**Do not dry-mill this FR-4 on the previous FR-1 setup.** Confirm a manufacturer-supported dust containment system for the exact mill and fixture before machining. See [Bantam's FR-4 system guide](https://support.bantamtools.com/hc/en-us/articles/115001684713-Installing-and-Using-the-Bantam-Tools-FR-4-Milling-System). If the setup is unsuitable, have the two-layer board made or choose a different stock and recalculate the line.

- Keep the 60 mm dimension along the bars. The 42 mm width fits a 51 mm gap on paper. Check fixture, tool and collet clearances independently. Generate paths from a fresh registration and surface map. CAM contains geometry only.
- Use the front artwork as seen from above. **Clear all excess top copper**, including beyond the open tip and around the entire T. A narrow isolation pass alone would leave nearby floating copper and change the response. The 1/64 inch flat tool fits the tightest gap. Reserve larger tools for broad clear areas and the outline.
- Keep the back continuous. The Gerber includes about 0.5 mm perimeter setback. For a one-sided milling setup the back foil can run to the cut edges. Check every edge for burrs and shorts. Keep breakaway tabs clear of the two connectors.
- KiCad marks four 0.80 mm holes as plated vias. For unplated holes use four short pieces of approximately 0.5 mm tinned copper wire. Solder each to both faces and trim flush. Seat each SMA fully and solder the shell contacts on both sides and the center pin on top. Leave the stub tip bare.

## First sweep

1. Disconnect the cables. Verify center to center and shell to shell continuity. Each center to shell should read open.
2. Set the [NanoVNA-F V2](https://www.sysjoint.com/NanoVNA-F_V2.html) to 300 MHz–2 GHz and calibrate at the ends of both test cables. Check a through connection for S21 near 0 dB.
3. Connect port 1 to J1 and port 2 to J2. Display S21 log magnitude. Find the first deep minimum and check that S11 rises toward 0 dB there. Narrow the span and recalibrate for a closer look.
4. Save the baseline sweep, dip frequency, depth, blank thickness and Git revision in [lab-log](https://github.com/ngrabbs/lab-log). An optional later experiment is a 33 mm version. The model predicts a shift upward by about 36 MHz. Keep the first build at 34 mm for comparison.
