# Rev P source register — 2026-10-14

- ServoCity2915-0001-0002: https://www.servocity.com/extension-spring-8mm-od-8kg-max-load-48-80mm-length/ — $5.49 each;8mm OD,48mm free/80mm maximum eye distance,8kg maximum load; spring-tempered steel. Eyes fit M4. No rate/initial tension published. Preserved manufacturer STEP at `../../rev-g-catalog/cad/vendor/2915-0001-0002.step` has1.2mm wire and4.2mm eye ID; loaded geometry is an envelope representation, not manufacturer loaded CAD.
- McMaster shoulder table: https://www.mcmaster.com/products/low-profile-shoulder-bolts/ —90323A338 is6mm diameter,20mm shoulder, M5x0.8 thread6mm,10mm head diameter/3mm height. Direct purchase: https://www.mcmaster.com/90323A338/ . Price not exposed by fetched table.
- ServoCity spacer catalogs: https://www.servocity.com/metric-spacers/ —1502-0006-0060 $1.99/4;1502-0006-0110 $2.34/4;1502-0006-0050 $1.94/4. Direct links in BOM; original stockspacer/drive sources retained from Rev O.
- Small PCB mount kits: https://www.adafruit.com/product/5248 — $1.50 each; compare https://www.adafruit.com/product/3299 $16.95 assortment. Two kits supply eight sets with4mm screws; the fetched listing does not specify spacer height. Stock control box layout still must be dry-fitted before drilling.
- Rejected stock hinge candidate: https://www.homedepot.com/p/Everbilt-2-Pack-2-in-Stainless-Steel-Non-Removable-Pin-Narrow-Butt-Door-Hinge-29197/314151585 — $5.47 pair in earlier study, but no verified hole pattern/load qualification.
- Dimensioned alternative examined: https://www.jwwinco.com/en-us/products/3.3-Hinging-latching-locking-of-doors-and-covers/Hinges/GN-237-Zinc-Die-Cast-or-Aluminum-Hinges-Countersunk-Thru-Holes-or-Threaded-Stud-Type .237-ZD-30-30-A-SR requires new mounting surfaces. DigiKey listing https://www.digikey.com/en/products/detail/j-w-winco/237-ZD-30-30-A-SR/16023499 showed$9.14 each plus separate$15.15 marketplace shipping. Not selected.
- Bent tray not selected without an economic/manufacturing case. https://sendcutsend.com/services/cnc-bending/ . No unverified bend development included in cutting ZIP.

All observations exclude tax/freight unless explicitly stated. Previous source register: `../../rev-o-fabrication/research/sources.md`. Physical fit and vendor availability are distinct from catalog geometry.

- Bossard ISO898-1 reference for steel property classes and proof stress: https://www.bossard.com/global-en/-/media/bossard-group/website/documents/technical-resources/en/f-004-en.pdf . The screen uses830MPa class10.9 proof stress conservatively, not a fatigue allowable.

## Housing clamp connection correction (P2), checked2026-10-14

Manufacturer454005 page explicitly specifies a welded3/8-inch cap nut: https://www.nvent.com/en-us/caddy/products/efs454005 . This establishes connection topology, not the assumed35mm center-to-seating-face dimension or modeled boss/closure geometry. P2 replaces the disconnected schematic pieces with a continuous assembled envelope. It is not a supplier-verified solid or a custom metal fabrication instruction.
