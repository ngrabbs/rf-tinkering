# RF tinkering

KiCad projects for small RF circuits made on an Othermill. Each numbered folder contains an editable project, parts list, assembly references and milling inputs. Keep measurements, scope captures and experiments in [lab-log](https://github.com/ngrabbs/lab-log) with a link to the exact design commit.

## 01 · [Crystal 7](01-crystal-oscillator/)

A 9 V, single-transistor crystal oscillator for the 7 MHz band. The 40 × 25 mm layout uses one copper face, through-hole parts and a pair of scope test points.

[![Crystal 7 component-side preview](01-crystal-oscillator/Preview.png)](01-crystal-oscillator/)

[KiCad project](01-crystal-oscillator/Crystal7.kicad_pro) · [Schematic](01-crystal-oscillator/Schematic.pdf) · [Part fit and orientation](01-crystal-oscillator/Fit.pdf) · [Milling inputs](01-crystal-oscillator/CAM/)

Open the project in KiCad 10 with its standard libraries. The green board is a rendering. The shop build uses bare, single-sided FR-1. Generate toolpaths for the actual fixture, measured surface and installed cutter at the machine.

## 02 · [Open Stub](02-open-stub/)

A two-port microstrip notch filter for a NanoVNA sweep near 1.2 GHz. Rev B uses 0.060 inch double-sided FR-1, a 33.5 mm open branch and a continuous back plane. Check the stock thickness and edge SMA fit before milling.

[![Open Stub copper and predicted response](02-open-stub/Preview.png)](02-open-stub/)

[KiCad project](02-open-stub/OpenStub.kicad_pro) · [Schematic](02-open-stub/Schematic.pdf) · [Full-size fit check](02-open-stub/Fit.pdf) · [Milling artwork](02-open-stub/CAM/)
