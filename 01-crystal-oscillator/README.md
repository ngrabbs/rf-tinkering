# Crystal 7 · Rev A

A 9 V crystal oscillator with an AC-coupled output for bench measurements. This layout adapts Fig. 1.15 in Hayward, Campbell and Larkin, *Experimental Methods in RF Design*, chapter 1, p. 1.11. Rev A adds input bypass C5, test pads and a vertical SMA jack.

[Open the project](Crystal7.kicad_pro) · [Schematic PDF](Schematic.pdf) · [Parts list](BOM.csv) · [Print the fit check](Fit.pdf) · [CAM files](CAM/)

## Before milling

Print [Fit.pdf](Fit.pdf) on US Letter at actual size. Verify the scale bar measures 50 mm. Lay the actual parts on the small component-side drawing to check spacing and measure their leads against the drill table. Check the SMA jack first. Its center pad has just 0.275 mm of radial copper before any registration error. J2 can be left unpopulated for scope measurements at TP1 and TP2.

![Component placement from above with the 9 V connector on the left](Assembly.png)

| Part | Selection and fit |
| --- | --- |
| Y1 | 7.040 MHz fundamental-mode crystal, vertical HC-49/U, 4.88 mm pitch. Check load capacitance and drive rating for the actual crystal. |
| Q1 | [onsemi 2N3904G](https://www.onsemi.com/pdf/datasheet/2n3903-d.pdf), TO-92. Form the leads to 2.54 mm pitch. In the drawing above the flat face points toward J2. Top to bottom is collector, base, emitter. The square pad is the emitter. Check the pinout of any substitute. |
| R1, R4 | 100 Ω each. All resistors use horizontal DIN0207 bodies on 7.62 mm pitch. |
| R2, R3, R5 | R2 and R3 are 10 kΩ each. R5 is 3.3 kΩ. |
| C2, C3 | 390 pF each, preferably C0G/NP0. All five capacitors are nonpolar, 2.50 mm lead pitch, up to 5 × 2.5 mm in plan. |
| C1, C4, C5 | 100 nF each. Use parts rated for at least 16 V. |
| J1 | 2-pin 2.54 mm power header. Square pad 1 is +9 V, round pad 2 is ground. No reverse-polarity protection. |
| J2 | [Amphenol 132134-11](https://www.mouser.com/datasheet/2/18/1/132134_11-2308200.pdf) vertical SMA jack. Four shell posts on a 5.08 mm square connect to ground. |
| TP1, TP2 | Optional wire loops for output and ground. |

## Othermill setup

Use 1.58 mm single-sided FR-1 with the copper up. The KiCad project uses standard through-hole pads. All tracks and the solid ground pour are on B.Cu. There are no vias, wire links or top-side connections. The shop board has unplated holes, bare copper and no silkscreen. Solder from the copper side.

1. Import the [bottom Gerber](CAM/Crystal7-B_Cu.gbl), [metric Excellon drills](CAM/Crystal7-PTH.drl) and [profile](CAM/Crystal7-Edge_Cuts.gm1) with one common origin. The PTH filename follows KiCad's pad convention. The original plots use the component-side coordinates.
2. **Mirror X exactly once for all three layers together** about the board centerline, accounting for automatic bottom-side mirroring. The raw outline runs from X 100 to 140 mm and Y −100 to −75 mm. Compare with the enlarged diagram in Fit.pdf. J2 should be on the left, the square +9 V pad above ground on the right. Confirm all holes overlay their pads before moving the job as a group.
3. Secure the sheet flat against a sacrificial backing. Inspect the swept area including the collet and clamps. Re-establish height for each tool and verify contact on connected copper before probing. Isolated traces cannot provide a return through the surrounding sheet. Remove the probe wire before spindle use.
4. Check cut width and isolation on a coupon. Use the 1/64-inch flat cutter for isolation. Preserve the large common ground and isolate each of the six other nets. Keep ground pads joined to that plane. Inspect the CAM preview for lost copper or bridges, especially between the C4 pads.
5. Use the 1/32-inch center-cutting flat mill for appropriate bores and the outside profile. Its nominal diameter is 0.79375 mm. Measure actual holes in a coupon. Larger holes require circular milling or the correct drills. A nominal 0.80 mm hole has only 0.00625 mm more diameter than the cutter.
6. Profile last. Offset to the outside of the 40 × 25 mm rectangle and add four holding tabs in CAM. Allow for the full tool diameter on every side plus a fixture margin. Check actual board thickness, backing depth, cutter reach and registration before cutting through.

| Hole diameter | Count | Parts |
| --- | ---: | --- |
| 0.80 mm | 25 | R1–R5, C1–C5, Q1, Y1 |
| 1.00 mm | 4 | J1, TP1, TP2 |
| 1.50 mm | 1 | J2 center |
| 1.70 mm | 4 | J2 shell |

## Electrical and layout checks

- KiCad 10 [ERC](checks/ERC.txt) and [refilled DRC with schematic parity](checks/DRC.txt) reported zero violations, zero warnings and no open connections. The unconnected count fell from 25 before routing to zero. The reports list excluded checks.
- The 34 drill centers match the pad flashes. The closed profile measures 40 × 25 mm. All seven copper nets match the schematic. The 0.60 mm tracks and solid ground fill have a minimum plotted inter-net gap of approximately 0.55 mm. Copper is set back at least 0.60 mm from the profile.
- An ideal 1/64-inch cutter sweep around the six non-ground nets left seven connected copper regions after drilling, one per net. This geometric check excludes runout, tool wear, surface error and any CAM-specific offsets.
- Visual review covered the filled bottom layer, ground continuity around the crystal, transistor and jack, component orientation, label spacing and 3D fit. The 3D view uses standard library models. Physical fit remains to be checked.
- A separate review flagged the absence of a 10 µF or larger input capacitor. Rev A assumes short leads to a clean supply. C5 bypasses J1 and C1 bypasses the rail after R1. Check rail noise on the bench and try bulk capacitance at the supply connector if needed.

## First power-up

With power disconnected, check the bare board for shorts between adjacent nets and continuity across the ground plane. After assembly verify J1 polarity and check for a supply short. Apply current-limited 9 V DC. Start with a high-impedance 10× probe at TP1 and a short ground at TP2. Look for a waveform near the marked crystal frequency.

J2 shares the unbuffered output with TP1. A 50 Ω termination will change the load and may change the amplitude or startup. Frequency, drive level and reliable startup still need bench verification. Record the crystal part number, supply current, output loading, amplitude and frequency in [lab-log](https://github.com/ngrabbs/lab-log) with the design commit.
