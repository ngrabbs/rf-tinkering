# Open Stub · Rev A verification

**Design review passed. Fabrication readiness is INCOMPLETE.** The unmarked jacks still require a physical fit check. FR-4 dust controls and actual mill clearances remain unverified. No toolpaths, fabrication order, CPL or assembly order are included. These checks cover the bare-board design and manual assembly inputs dated 2026-12-22.

## Electrical

- KiCad 10.0.0 [ERC](ERC.txt) and [refilled DRC with schematic parity](DRC.txt) report zero errors and warnings, zero unconnected items and zero parity issues. No project-specific waivers. The reports list the default ignored checks.
- Before routing there were eight open connections. Both placed connectors now match the local footprint. Reopening confirmed the /RF class with 2.93 mm width and 0.60 mm clearance. The two SMA centers share /RF and the eight shell contacts share GND. A standalone single-pin heuristic flagged the RF label at the intended open end. The exported netlist confirms both center pins on that net.
- Konnect design review completed with no findings or diagnostics, covering five schematic symbol instances including power symbols, two PCB footprints, ten pads and two nets. Its generic JLCPCB manufacturing preflight returned READY with no issues and complete DRC coverage. No vendor was selected. The target is an in-house prototype subject to the [FR-4 system guidance](https://support.bantamtools.com/hc/en-us/articles/115001684713-Installing-and-Using-the-Bantam-Tools-FR-4-Milling-System) consulted 2026-12-22.
- Model check with NumPy 2.2.3 and SciPy 1.15.2 gave 50.01 Ω and 1202.35 MHz on the first mesh, 49.99 Ω and 1202.80 MHz on a refined mesh with doubled outer boundary. No measured RF results yet.

## Visual and file checks

Inspected the schematic, refilled front and back at board and launch scale, the 3D envelope and the Gerbonara artwork with drill overlay in [Fit.pdf](../Fit.pdf). The front has one T and four ground lands. The back plane is continuous under the feed and stub. No stray islands or interrupted returns were visible. The custom 3D model only estimates the jack envelope.

The following metric files share a common origin. Geometry checks found a minimum top signal-to-ground separation of about 0.653 mm. Gerbonara warned about the position of KiCad's G90 absolute-mode statement after the drill header. The four parsed coordinates agree with the four via centers on both layers.

| CAM file | Bytes | Contents |
|---|---:|---|
| OpenStub-F_Cu.gtl | 1861 | Top copper, signal and four ground lands |
| OpenStub-B_Cu.gbl | 1386 | Back ground plane |
| OpenStub-Edge_Cuts.gm1 | 687 | Closed 60 × 42 mm outline |
| OpenStub-PTH.drl | 378 | Four 0.80 mm ground stitches |

The empty NPTH export and generic mask-inclusive job metadata are omitted. Verify the saved sources and outputs from the project folder with `shasum -a 256 -c checks/manifest.sha256`.
