## T21 checked photo wiring diagram - 2026-12-01

Replaces the rejected generated wiring illustration with a deterministic four-sheet wiring diagram over original board photographs. Adds all 29 labeled connections, fuse/TVS/diode/service-plug wiring, actual NC switch lead colors, antenna connection, wire list, source references and a combined review image. Photos and measured endpoint anchors are retained in Git. CAD, firmware and printer files are unchanged.

Validation: independent electrical-net comparison, six injected wiring-error rejections, every wire drawn once, 23 locked photo-pad coordinates, every rendered wire endpoint checked, source-photo hashes checked, and one explicit UART crossover with no cross-net overlap or endpoint short. All rendered sheets and overview are visually inspected. The rebuilt build package includes the new guide. Actual continuity/polarity, received-part identity, motor direction, switch trips and commissioning remain physical assembly checks.

## T21 photo pad guide - 2026-12-01

Adds original manufacturer board photos with measured pad callouts, connection summary and soldering instructions. The generated photo-wiring draft misrouted connections and is rejected; only the checked, deterministic photo pad map is included in the build package. Original photos and their source URLs are retained, with no supplier HTML. Callouts were compared against visible silkscreen and manufacturer pinouts; layout and package hashes are checked. CAD, firmware and printer files are unchanged. Physical assembly and commissioning remain required.

## T21 wiring manual - 2026-11-30

Adds a two-page printable wiring manual with terminal names, wire IDs, common-ground connections, diode polarity, NC switch contacts and USB service instructions. The deterministic source and rendered sheets are included in the current build package. Connections were checked against the current wiring plan and both pages visually inspected. CAD, firmware and the printer handoff are unchanged; physical commissioning remains required.

## T21 documentation correction — 2026-11-30

The mechanical assembly and Hall-installation guides now specify the same3.3V supply and directD9(GPIO9) connection as the M6 wiring table and installation BOM. Removes stale5V/buffer instructions inherited from M5. Electronics assembly now links the wiring,mechanical,setup and commissioning sequence. Native CAD,printed files and firmware are unchanged. Local links,Hall supply consistency and the rebuilt current build package are checked;physical validation status is unchanged.

## T21 — directly wired Feather, no terminal carrier — 2026-11-30

Removes the Adafruit2926 terminal carrier, its M3 hardware stack and the Feather’s plug-in headers. The existing5885 Feather mounts on its two2.5mm USB-end holes with M2x12 screws; two RF-end support pads stay unfastened. One mount floats for expansion. Six soldered leads connect power, common ground,3.3V,TX,RX andD9. Two floor tie slots restrain the loom. A $0.75 locking inline5V service plug permits USB recovery without desoldering; its second contact is unused/insulated and ground stays continuous. The carrier removal saves $14.20 net in merchandise; three boards are $193.53 and the board/antenna/diode/pigtail/service-plug set is $205.52 before freight/tax and retained parts.

The 98 ×158 ×75.85mm shell, drivetrain, one spring, eight magnets and limit-switch arrangement are retained. Matching native/STEP/STL files, four-STL printer ZIP, BOM, wiring/assembly guides and desktop/owner-private phone viewers are updated. Firmware and its compiled images are unchanged: Matter, signed Wi-Fi OTA and the two-second Hall no-motion fallback remain.

Validation:99 native/export/contact checks,53 controller mount/service checks,15 Hall checks,eight compact-housing checks and150 floor sections pass. No unclassified collision in the90-pose motion sweep or321 lid-removal poses. USB,solder reserves,stock hole axes,short M2 screw stacks,thermal float and representative local wire/coax routes pass. Full source mesh fidelity and viewer controls pass; the updated desktop cutaway was inspected. The unchanged firmware passes46 release checks and38 motion/control scenarios. A final-hash guard prevents an older export check from approving a regenerated native model. Native SHA256:`2389742a3e72326ea401b90b35b5d6c99a8a939b67882b1321803784507cc288`.

Physical received-board/connector variation,soldering,printed fit/creep,roof access,actual endpoint settings,hot operation,radio and real OTA/rollback remain commissioning tests. No physical qualification or purchase is claimed. Site source`071abca36775f2f4c335a93b974c5cd8598a97b1`published successfully with owner-only access. Existing user edits and prior milestones remain intact.

## T20 / M6 — stock electronics and signed Wi-Fi OTA — 2026-11-30

Replaces the custom M5 PCB with an Adafruit 5885 ESP32-S3 Feather (8MB), an assembled Adafruit 2926 terminal carrier, Pololu 1364 SMC G2 24v12 and Pololu 2858 fixed 5V regulator. Stock-board pricing is $208.48; antenna, diode and signal-pigtail pack bring the replacement electronics subtotal to $219.72 before freight/tax and retained parts. No PCB fabrication or SMT assembly order remains. The old M5 sources are marked superseded and excluded from the current package; the user's local M5.ses edit is preserved.

The 98 × 158 × 75.85mm envelope is retained. Six board screws use manufacturer mounting holes; each board has a fixed and floating mount. Solder reserves, USB plug access and the antenna/coax route are included. The manufacturer's SMC STEP is retained. The redundant external bulk capacitor is removed; the fuse and TVS remain. The four-STL printer ZIP contains the new chassis, matching lid and unchanged switch collars. The motor, axle, bearing, wheel and single spring are unchanged.

M6 preserves the motion/fault logic and eight-pulse pulley monitoring while moving independent NC limits, calibrated 4A hardware current limiting and the 250ms command timeout into the stock motor controller. Its USB setup tool verifies configuration readback and preserves the actual factory temperature fields. No guessed ambient/case temperature trip is added. Signed, password-protected OTA uses two 3,866,624-byte slots and boot rollback. The 1,834,464-byte application and factory merged image use the compiled partition addresses; verification caught and corrected the stock Arduino merge recipe's hardcoded app offset. Credentials/private keys stay outside Git.

Validation: 98 native/STEP/STL/contact checks, 50 stock-controller fit/service checks, 15 Hall checks, eight compact-housing checks, 150 floor sections, 90 combined motion poses and 321 lid-service poses pass. Exact exported meshes, constant orbit zoom and mobile gesture logic pass; the current desktop cutaway/closed views were inspected in a browser. Host tests cover 38 motion/control scenarios, protocol/CRC behavior and four USB-configuration cases; 46 firmware release checks pass, including actual binary offsets, signatures and corrupt-image rejection. Assumption-based load/power checks retain the full-stall bound. Native SHA256: `bf62f902f4529c8480a52309aac66c6ba94344828d4f38c53b9dfe619ff963f8`.

Physical validation is still required: received-module and Hall-layout variation, actual print fit/creep, roof clearance, switch endpoint angles and stopping distance, current accuracy/chopping, Wi-Fi/Matter reception, hot operation and actual OTA/rollback. The modules' room-temperature ratings are not a whole-device 60°C qualification. No purchase has been made. The existing owner-private phone Site was updated successfully; its source commit is `54a14d475a1dd1df8558a1c1cff1416f9fe4508c` and deployment receipt is retained in mechanical/output/mobile_private/deployment.json. Prior milestones and published history remain intact.

## T19 — compact controller housing — 2026-11-30

Chassis 98 × 158 × 75.85 mm, previously 112 × 162 × 75.85 mm: 14.66% less envelope volume and 10.71% less chassis/lid material. PCB moves 8 mm inward; right wall moves 6 mm inward; unused front floor shortens 4 mm. Capacitor rotates crosswise beneath the motor. Local harnesses and tie slots follow the tighter layout. Retains 10 mm floor, 7 mm sidewalls, 3 mm removable lid, all purchased parts, PCB/firmware and the two switch-collar prints. Use the new chassis and narrower lid together.

Validation: 98 native/STEP/STL/contact checks, 34 controller/service checks, 15 pickup checks, 9 compact-housing checks and the motion sweep pass with no unclassified collision. Lid removal clears 321 sampled poses. 150 actual floor sections retain the conservative net-section basis; front washer edge ligament is 3.56 mm. Populated board depth is 13 mm plus 7 mm reserve; capacitor-to-motor clearance is 4.31 mm. Four STLs fit a 200 mm bed with brim; desktop/phone geometry and controls verified. Assumption-based load screens pass. Physical strength, radio, print fit and hot operation remain unqualified. Roof clearance, received Hall-board layout and actual endpoint angles remain commissioning checks.

Native SHA256 `7e30dbe01f075d56aa90022a32cabd637ba2bfef31b9246d0f03f1f29d0ca44b`. Previous milestones remain in Git.

## T18.2 — Hall element offset from spring pin — 2026-11-30

The former sensing center at X=-2.25 mm left spring steel in front of part of the sensor package face. The new center is X=-6 mm, with the same 4.3 mm sensor-to-magnet gap. The board turns 12 degrees on its existing M2 mounting hole; the TO92 leads receive one controlled form. The eight bare magnets follow the new radius and phase. No additional support, screw, glue or printed part is introduced. All four printable STLs and stock load-bearing parts are unchanged.

A new full-face sensor-to-magnet corridor test, with 0.5 mm side allowance, fails on the old arrangement because it intersects the spring bolt and passes on the revised one. All six spring-rocking samples also exclude the bolt, sleeve, washers, nut and coil from that corridor. Native/export collision checks, 90 combined linkage/release poses, full magnet sweep, independent sensor and controller checks, lid service and digital delivery checks pass. Native SHA: 929430c2ff33fa86cf0c8bc978394e22b63f63482d170ed5ddfa70beb6fb5483. Full-mesh desktop/mobile previews and front/oblique pickup review images are regenerated.

This geometric check excludes steel from the direct sensing gap; it does not prove magnetic immunity to nearby steel. Actual board layout, available lead length and forming, installed eight-pulse behavior, maximum-speed operation and hot testing remain commissioning requirements. The firmware and PCB are unchanged.

## T18.1 / M5.4 — wireless controls and one cable entry — 2026-11-30

User revised the installation to wireless controls and unplugging wall power for physical motor disconnection. Removes the second housing inlet and panel socket. A stock KPJX-CM-4S inline socket mates the unmodified factory adapter outside the housing; its jacket clamp accepts the selected 6 mm four-core cable. Power and local Hall/limit leads share one short rear conduit loom. No control wires run to the wall; J3 is unused and J4 has an insulated service jumper. The factory AC cord covers the long route. Pico control is documented through a Caséta hub and a future Home Assistant installation, with no extra opener radio.

Firmware accepts a fresh remote command after the existing boot inhibit. Faults stay latched until power cycle; power restoration alone never causes motion. The physical limit circuits, current/encoder/runtime checks and documented driver protection remain. No numerical external-NTC cutoff is introduced. PCB routing and Gerbers remain unchanged; the wireless firmware and release binaries are rebuilt.

Fresh review corrected actual XIAO/driver header pin positions, the antenna connector anchor, complete lid withdrawal and terminal service assumptions. Terminals are bench-prewired before mounting; installed wire-exit and bench-tool spaces pass independent checks. The rejected panel connector is absent from the final head and BOM. Final native SHA: `791223b1296d9bf08f6c98cd59459712a0c85209d31e7812e65e59fa33bab3e0`. 98 native/STEP/STL checks, 397 nominal pair tests and 363 lid-removal poses pass. Motion/full-magnet sweep, controller fit, added-load/power and four-part print-bed checks pass. Nine Python tests, 38 controller scenarios and 48 release checks pass. Desktop and mobile views retain the complete mesh; physical fit, actual wire flexibility/strain relief, RF, hot operation and final site endpoint settings remain commissioning requirements.

## T18 / M5.4 — controller inside the ASA opener — 2026-11-30

Moves the unchanged M5.3 PCB and firmware into a vertical side bay in the opener. The housing is 22 mm wider; length, height, drivetrain and clamp geometry are retained. The PCB uses one fixed and one floating mount, insulating spacers and captive nyloc nuts. The 3 mm drop-in lid remains nonstructural and removable without disconnecting the spring. All four printable parts fit a 200 × 200 mm bed; the two switch-collar STLs are unchanged.

Power comes from a factory-enclosed Mean Well GST160A12-R7B adapter and grounded AC cord. A stock Kycon receptacle feeds the local fuse, driver, capacitor, TVS and PCB tap. Five low-voltage wires connect the existing wall OPEN/CLOSE and physical STOP controls. Hall and endpoint wiring stays local. A Molex cabled antenna mounts on the ASA wall. No mains wiring is fabricated inside the housing, and no undocumented temperature cutoff is introduced.

Validation: 97 native/STEP/STL checks, 395 nominal collision pairs, 303 lid-removal samples, 90 linkage/release poses and full magnet-sweep checks pass on native SHA ce655feebc6981b5978c66d92cb20c193d306fd4fa3dedf8f4e2f7c4536060d9. Independent controller checks cover native PCB mounting holes/components, solder/USB/service clearances, floating hardware travel and thermal-expansion allowance. Added mass, pitch/roll loads, current capacity and voltage drop are screened. Nine Python tests, 37 controller scenarios and 48 release checks pass; PCB manufacturing and firmware binary hashes are unchanged. Full-detail preview geometry and controls pass their verification harnesses.

This is a digitally checked prototype, not a physically proven mechanism. Actual print fit, hot operation, RF reception and Hall switching still require commissioning. Existing site roof clearance and switch endpoint angles remain unmeasured. The installation BOM and wiring guide replace the previous wall-mounted-controller arrangement. Supplier HTML snapshots have been removed from current files; published Git history is retained at the user's request.

## Stable project layout — 2026-11-30

Active mechanical and electronic work now lives in `mechanical/` and `electronics/`; earlier material is under `archive/`. The current CAD uses stable `assembly.FCStd` and `assembly.step` names. The printer handoff is `mechanical/print/opener-print-files.zip`. Active source includes its build inputs and helpers, so regeneration no longer imports archived revision folders.

Validation: native CAD, exports, firmware builds and current documentation links pass checks after relocation. All 165 saved part meshes and all four STLs match the previous geometry exactly. The hosted viewer HTML is byte-identical. Mechanical behavior and thermal settings are unchanged.

## M5.3 documented thermal protection —2026-11-30

User rejected undocumented thermal thresholds. Withdraws both historical65°C/50°C and proposed75°C/65°C external-NTC settings;no substitute numerical case-temperature cutoff/reset is implemented. ExternalNTC remains diagnostic with electrical fault checks. TI-documentedDRV8874 thermal shutdown/nFAULT remains active;firmware still latches driver faults and requires localSTOP acknowledgement/cooldown/fresh command,never automatic restart. Neither chipTSD nor an externalNTC reading is treated as a complete-enclosure operating rating.

Controller source/compiled firmware,manifests,tests and release package updated together.37host controller scenarios and11Python tests cover no inventedNTC cutoff,latched driver fault,recovery and retained stopping/current/encoder behavior. PCB/manufacturing geometry unchanged;targeted controls and manufacturing-hash verification used. Wiring comparison and repeatable pinned toolchain setup are recorded. Opener-board placement/wireless control remain proposed,not implemented. No hardware thermal test or60°C complete-assembly qualification claimed.

## T17.2 screw-mounted Hall board — 2026-11-30

Replaces the glued bare pickup with purchased Waveshare9522(49E+LM393). OneM2x14 screw enters upward through an unused4mm factory hole in both steel plies;one large lower washer,2mm nylon spacer and upperM2 locknut secure the board. No new bracket holes or printed supports. Form the TO92 leads once to point its sensing face at the magnets. Eight magnets and the3wire digital interface remain;magnet radius follows the revised sensor location. All four ASA STLs match53bb204 byte-for-byte.

Validation:97 native/STEP/STL/fit/lid checks and14 independent sensor-mount checks pass;90 combined linkage/release poses and full magnet sweep pass. Full mobile mesh and825 logic-harness poses pass. Validation evidence is in the T17 output reports and SENSOR_BOARD.md. Supplier board dimensions conflict and a hole-to-sensor drawing is unavailable;CAD uses a conservative29.2x15.5mm adjustable board envelope. The actual module temperature grade,current draw,magnetic switching on steel and full-speed/hot pulse performance require commissioning. This is an implemented prototype layout,not a production-qualified sensor substitution. Existing drivetrain strength limitations remain. Native CAD/STEP,BOM,printer ZIP and preview are maintained together;prior design preserved in53bb204.

## T17.1 open wheel end — 2026-11-30

Removed the full transverse top rail and its plastic pickup pad at the user's request. Hall pickup now sits on the existing upper stock steel bracket in a small1.6mm neutral-cure electronics-RTV bed;no extra printed support,metal bracket or fastener. The same eight bare4x2mm magnets move outward from50.7mm to58.5mm radius,keeping the4.3mm nominal axial sensing gap and eight pulses/revolution. Leads fan out behind the sensor body and route around the steel edge. Actual adhesive retention and magnetic operation on the steel bracket require physical commissioning.

Native CAD,assembly STEP,print masters/STLs,BOM,render and minimum printer ZIP updated. Only01_chassis.stl changes;the other three printer files match preserved T17 byte-for-byte. All92 native/export/rail-removal/bond/contact/lid checks,90 linkage/release poses and full magnet sweep pass,as do print support-access screens. Aligned sensor/magnet case clearance remains at least4.27mm across sampled rocking poses. Load-bearing stock meshes and every load-calculation parameter match T17;the removed rail was not credited in those net-section/floor calculations. The inherited prototype capacity limitations remain. T17 is preserved in commit07f7eea;no user GUI-native edits were overwritten.

## T17 bearing-mounted steel spring anchor — 2026-11-30

New preserved experiment on `codex/t17-bearing-spring`;T16.1 native and exports unchanged. Removes both printed front spring posts and captive-nut ceilings. Uses actual manufacturer CAD for goBILDA1401-0043-0032 clamp and two1137-0002-0001 steel grid plates. Existing factory holes align;each plate needs one straight stem-tip cut. Two M4x10 screws with reused0.5mm head washers attach directly to the clamp. M3x50 replaces45mm spring tie. Cartridge placement preserves nearly the same bearing overhang;wheel/Nub/screws move0.25mm with a matching stock shim. Original60mm shaft and2/4mm race spacers remain. Recessed lower washers,5mm floor spacers and rerouted Hall leads/capacitor complete the changed assembly. Supplier clamp topology refined without material-volume change so STEP round-trip validity passes.

Validation:89 native/STEP/STL/contact/factory-hole/thread-core/lid checks,221 nominal pair tests,303 lid-removal poses,90 linkage/release poses and full magnet sweep pass. Four STLs pass200mm-bed/closed-solid/support-access screens. Full mobile mesh630790triangles retained;VM gesture/785pose checks pass. Separate load review covers full1.373Nm stall with54.05N traction,net perforated sections,70/30 independent-ply sharing,plate deflection,shaft D-section inertia,bearing reactions,clamp frame/threads,floor pitch/roll/yaw,screw shear/bending and eccentric washer pressure. Review regressions pass.

Status:**prototype fit package;no capacity sign-off**. About448N front-bearing demand and313MPa required shaft proof strength at1.5static factor are calculations,not supplier ratings. Stock bearing/shaft/clamp capacities,usable full tap depth and hot ASA local contact/creep remain undocumented;capacity guarantees and fatigue life cannot be inferred. Physical proof/hand-thread-insertion/hot-soak checks are documented. No new front-anchor site measurements remain;inherited actual linkage endpoint angles and switch commissioning remain unmeasured/unproven. Rubber tire contact is intentional;rocking sweep includes disengagement and is a clearance envelope,not a set of contact equilibria. New printer ZIP is four STLs plus one README. Owner-private phone site updated to T17;only viewer assets uploaded.

## T14 printer handoff without magnet capsules — 2026-11-29

Omits`08_magnet_capsule.stl`and its eight copies from the active printer-only
ZIP at the user's request. It now contains seven unchanged STL files (one copy
each) and one short instruction sheet. ZIP integrity,exact contents and retained
STL byte identity pass. The original full reference archive/native CAD remains
preserved with the prior encapsulated pickup;this is a print-selection change,
not a newly qualified bare-magnet encoder. Bare-magnet retention and actual Hall
sensor gap must be checked during installation. Housing/limit-mount geometry
and existing physical commissioning status remain unchanged.

## T14 minimal printer handoff — 2026-11-29

Adds`print/window_opener_ASA_for_printer.zip`containing only eight current STL
files and one22-line plain-text print guide. Nine archive entries,15 printed
pieces;no CAD references,BOM,render images,design history or validation reports.
All eight STL hashes match the existing full handoff. Existing100% structural
infill/orientations remain;small brackets/collars select100%within their prior
60–100%range. ZIP integrity,contents and byte identity verified. Source generator,
concise guide and external audit manifest are retained in Git;the original full
package is preserved. No geometry or physical-validation status changes.

## T14 front collar mount multi-angle close-ups — 2026-11-29

Presentation-only follow-up to`35427be`. Adds four actual-CAD-mesh images:
front quarter,opposite side,underside fasteners and unobstructed pin contact.
The first three retain the existing collar/yoke;the fourth hides collar/upper
yoke. Housing and Hall bracket are omitted for visibility,without exploded
part offsets. Images are camera crops of intact geometry,not new CAD sections.
All four1100×900images were visually inspected. Hash checks preserve native CAD,
assembly STEP,model meshes and all eight printable STLs. Existing prototype
fit/load/motion checks and unresolved physical commissioning remain unchanged.

## T14 stock steel pin holders — 2026-11-04

Branch `codex/t14-crosspin-clamp`,follow-up to `c51a6d4`. Replaces both ASA
cross-pin cheeks with two stock WDS611-2005 high-tensile steel swing bolts:
5mm bore,10OD×5mm eye,M5stem,25mm center-to-tip and14mm thread. Stems bolt
through the12mm printed jaw using recessed15ODwashers and M5plain nuts.
The pin shortens to a5mm×35mm McMaster92981A911 shoulder screw;its M4plain
nut retains it on the metal shoulder. No printed pin bearing or structural
printed thread. All custom fabricated parts remain ASA. Eye supplier main
geometry is modeled with a conservative neck envelope,not exact vendor CAD.

Blind roof pockets clear the stock nuts/tips. A broad8mm front underside rib
and explicit spring-washer relief recover the spring bridge section. The
spring seat/preload,drive and Hall positions stay fixed. Only02_roof and
04_front_jaw STLs change;the other six are byte-identical to`c51a6d4`.
Matching native/STEP/STL,source/parameters,BOM,assembly/printing instructions,
interactive single-model view,actual-CAD images and printer ZIP are updated.
WDSUSitempage lists$11.12 per eye ($22.24pair),before destination shipping/tax;
no delivered checkout quote or purchase.

All120 native/export/interface checks pass;273 nominal exact-solid pairs show
no unclassified collision. All90 linkage/release poses pass. Minimum sampled
roof-to-eye-tip clearance1.52mm;roof-to-eye-nut3.54mm. Net CAD section integration
includes slots,holes,recesses,rib and washer relief. At209N spring load,the
roof central-load bound is5.015MPa (actual eccentric3.799MPa),jaw combined
screen3.727MPa and eye-washer ASA bearing2.814MPa. The5mm pin calculation uses
the33mm outside-face support span and minimum4.928mm catalog diameter:
305.6MPa maximum/458.4MPa brief sensitivity,below the retained483MPa assumed
screen. Independent review caught and resolved the first pocket/large-eye
alternatives and reproduced the final global calculations. Viewer packaging,
8,460 transformed point poses and120 fixed-scale camera poses pass.

Digital prototype validation only. Eye nominal section/bearing/thread and pin
tensile-based screens are not peak curved-eye/neck,yield,fatigue or supplierWLL
qualification. Actual supplier neck/tolerances,casting/gap/flat fit,printed-hole
alignment,tool access,clamp seating,hot ASA creep/washer indentation and nut
retention after cycling remain physical commissioning checks. Retained T13
roof/endpoint measurements are still unconfirmed. No supplier upload,order or
remote push;earlier milestones and native models remain preserved.

## T14 printed/metal material display clarified — 2026-11-04

Presentation-only follow-up on `codex/t14-crosspin-clamp`. The cross-pin in the
narrow yoke gap is already stock steel,McMaster92981A779. The static renderer
had incorrectly tinted every `ASA_`-prefixed component as plastic,including
this stock pin. Uses blue for actual prints and silver for stock fasteners;
adds a viewer legend explaining that the printed cheeks are outside the gap.
The5mm metal pin and0.34mm nominal clearance remain unchanged.

All26 native CAD,geometry source/parameters,model meshes,print and STEP files
are byte-identical to `8131794`. Targeted viewer/material checks pass;updated
review images and printer ZIP carry the corrected palette. Existing digital
mechanical checks and unresolved physical commissioning remain unchanged.
No supplier upload,order or remote push.

## T14 printed front clevis and stock cross-pin — 2026-11-04

Branch `codex/t14-crosspin-clamp`. Replaces the two oversized nested washer
stacks and vertical clamp screws with thick ASA cheeks and one stock5mm×50mm
shoulder pin,McMaster92981A779. One M4 plain nut and metal-only threadlocker
retain its5mm threaded end;the spring seats the capture vertically. No thin
plastic keeper or custom metal part. The pin fits the measured5.34mm gap with
0.34mm nominal total clearance. Its stationZ=-45.31 leaves1mm rear margin on
the existing model's28mm flat face. A casting relief clears the existing gear
head. Hall sensor location is retained on a separately fastened printed boss.

Only04_front_jaw and06_pickup_bracket STLs change;the other six match `ac0d041`
byte-for-byte. The exposed wheel remains. Eight fewer modeled stock components;
eight STL files/15 printed pieces total. Updated source/native CAD,assembly and
print STEP/STL,parts lists,assembly/printing instructions,load/access reports,
interactive model,actual-CAD detail images and printer ZIP. Prior washer-clamp
milestone `ac0d041` remains in Git.

All108 independent native/export/interface checks pass;244 nominal exact-solid
pairs have no unclassified collision. The straight pin insertion and socket
corridors clear modeled parts. All90 sampled linkage/release poses pass;spring
length,drive axes and sensor locations stay unchanged. Viewer packaging,8,190
point poses and120 fixed-scale camera poses pass. The hand load screen includes
the spring's fore/aft and transverse offsets and the casting-relieved cheek
section. At209N spring load,it predicts435N cross-pin reaction,5.29MPa cheek
bearing,2.58MPa shear-out and298MPa steel-pin bending. Independent review
corrected the obsolete transverse-support formula;the conservative plate
envelope is5.76MPa at209N and8.65MPa at313.6N,within stated6/10MPa assumptions.
The corrected calculation was independently rechecked with no important issue. This is a digital working-prototype release,not physical qualification.
Actual pin/gap/print fit,hot loaded seating and creep,retaining-nut security,
real casting shape and retained T13 endpoint/roof measurements still need
commissioning. Stock catalog dimensions/strength checked;no fresh price or
shipping quote,no supplier upload,order or remote push.

## T14 exposed wheel / guard removed — 2026-11-04

On `codex/t14-asa-box`,removes the separate printed wheel guard at the user's
request,including its two M4×30 screws,two locknuts and four washers. Fills its
two now-unused mounting holes in the10mm chassis floor. The housing ends behind
the tire;the stock bearing support and all drive/spring/sensing datums remain
unchanged. Seven remaining non-chassis STL files are byte-identical to the prior
release. Deletes obsolete03_nose STL/STEP files from the current printer handoff;
the previous version remains in Git.

Saved matching native/STEP assembly,chassis print exports,single-model viewer,
assembled/cutaway images,BOM,print/assembly instructions and printer ZIP. Eight
unique STL files/15 printed pieces remain. Five new custom ASA parts use about
0.67kg at nominal solid volume before supports,versus about0.8kg with the guard.
All101 CAD/export/interface checks pass;280 nominal exact-solid pairs and90
sampled linkage/release poses have no checked interference. Viewer packaging,
8,550 transformed point poses and120 camera poses pass. Physical validation is
unchanged:actual printed/hot-loaded fit and retained T13 roof clearance and
endpoint-angle measurements still require commissioning. Local milestone only;
no supplier upload,order or remote push.

## T14 hinge-fastener length correction — 2026-11-04

On `codex/t14-asa-box`,shortens all four GN237 hinge screws from M4×30 to
M4×25 DIN7991. Nominal exposed thread drops from9mm to4mm beyond each
locknut. Other main fasteners checked against their actual installed stacks;
roof screws project2mm beyond captive nuts and need their25mm length through
the12mm roof. The spring adjuster retains setup/preload adjustment reserve.
No printed part changes:all nine STL files remain byte-identical to the initial
T14 release. Existing metal and T13 milestones remain preserved.

Updated native/STEP assembly,viewer/images,BOM,assembly instructions,printer ZIP
and matching reports. All104 CAD/export/fit checks pass,including19 added
fastener length/projection checks;325 nominal solid pairs and90 sampled
linkage/release poses have no checked interference. Viewer packaging,8,955
pose checks and120 fixed-scale camera poses pass. Physical print fit,hot loaded
retention and the retained T13 roof clearance/endpoint-angle measurements still
require commissioning;this correction does not change physical validation status.
Local milestone only;no order,upload or push.

## T14 printed ASA structural-box prototype — 2026-11-03

Branch: `codex/t14-asa-box`. Separate working-prototype variant requested by the user;preserves the T9 metal design and fit-copy package and T13 limit mechanism. Replaces the fabricated base/front jaw/rear hanger and outer guards with six new ASA prints:a10mm-floor/7mm-wall tray,a12mm structural roof with a wide spring bridge,a low front guard,a12mm front jaw,a concave27.4mm rear saddle/gusseted hinge pad,and a revised Hall-bracket foot. Two retained T13 collar halves and eight retained M5.2 magnet capsules complete the printer package. All custom fabricated parts are ASA;stock motor,axle,bearing/motor clamps,hinge,U-bolt,spring,conduit fitting and steel fasteners/washers remain bought components. No custom metal keeper:two stock37OD fender washers bridge the existing steel yoke. Six roof screws/captive nuts replace structural snap fits and printed threads. Four recessed12OD steel washers spread spacer loads into the floor without moving shaft datums.

The largest print footprint is90×164.5mm,plus5mm brim each side on a200mm bed. Nine unique STL files/16 printed pieces are in the printer ZIP,with quantities,oriented STEP references,support/settings and assembly instructions,hardware BOM and actual-CAD assembled/cutaway images. Structural parts require solid infill;this is not the old sparse-infill dry-fit copy. Nominal solid ASA usage for the six new custom pieces is about0.8kg before supports. New M4 floor screws retain4mm nominal thread insertion. The larger18OD×1.6mm spring-top washer and raised0.4mm seat retain21mm loaded spring length. Motor/bearing axes and sensing locations are preserved;Hall mounting foot and clamp bolt station are coordinated with the washer stack.

Validated85 independent native/STEP/STL/interface/preservation checks;325 nominal exact-solid pair tests have no unclassified collisions. Six internal release samples and90 combined illustrative linkage/release poses have no checked interference. Full pulley/magnet rotational envelopes clear the new housing. Minimum sampled roof-to-jaw gap2.1206mm,motor-to-roof1.0832mm,tire-to-nose6.6mm. All print meshes are closed and all jobs fit the200mm bed. GPU buffer packaging retains exact triangle indices;8,955 affine point-pose checks and120 fixed-camera orbit checks pass. Bundled viewer embeds its runtime,mesh buffers and current CAD poster;ZIP CRC/content hashes and local links pass. Browser interaction could not be tested because local browser control was disabled in Work settings;the actual CAD meshes were rendered offline. Native SHA256`b8bfeaa2703b403536c330f87bba9baf8047843cd1109ed08def83990aaaad2f`. Printer ZIP889,641bytes,SHA256`42ab84b1127773a789ad1ac7b6cd9b495c0473bc75143ed8960346d635d78ab5`.

Independent review corrected the bridge net-section calculation to15.5mm. With assumed hot ASA modulus500MPa and assumed6MPa sustained/10MPa brief screening limits,the209N spring case gives5.835MPa bridge bending and0.692mm deflection;other screened jaw/hinge/bearing cases pass their stated assumptions. These are simple hand-calculation screens,not FEA,published hot creep limits or physical proof. Source material data and all assumptions are linked in the load report.

Physical commissioning remains:printer/material layer quality and warpage,loaded warm retention,clamp grip,actual Hall gap/runout,wiring,limit positions/stopping,and motor temperatures. The inherited T13 roof gap and actual endpoint angles remain unmeasured. Existing motor/controller safeguards are retained;no140°F motor rating or ASA lifetime qualification is claimed. This releases a completed digital working-prototype package,not a physically proven installation or CNC machining preflight. No supplier upload,purchase or remote push. Original user changes to M5.ses remain untouched.

## T12/T13 portable mobile preview — 2026-10-28

Preview-only follow-up on `codex/t13-rotating-dual-limits`. Gives the model an explicit stage above controls at narrow widths with a 320px minimum height. Both review pages now embed the vendored Three.js runtime, motion code, metadata and indexed mesh buffers using pinned esbuild0.28.2. Removes module-import and mesh-fetch dependencies from these HTML files. An embedded actual-CAD portrait image stays visible until a successful first frame; controls start disabled, and script-blocked previews show the image with a status message. WebGL initialization/context-loss failures also retain the image. The fast retained GPU renderer and fixed orbit scale remain.

Validated exact embedded binary/poster bytes and standalone script syntax for both versions; all mesh packaging checks, 13,230 motion point checks and 240 camera poses pass. Browser viewport checks at390×844 and360×780 show the model before controls, functioning endpoint controls, no horizontal overflow and no warning/error logs. Script-free copies show the embedded image and disabled controls. Desktop rendering is checked after resetting viewport overrides. Screenshots and targeted reports are saved. These are responsive desktop-browser tests; the exact mobile app script failure from the user's screenshot was not reproduced and physical-phone rendering is not claimed.

Native CAD, source model geometry, manufacturing/print files, BOM and control design remain unchanged. T13 roof-gap measurement and its other physical fit/stopping checks remain unresolved as recorded in its design milestone. No fabrication approval, vendor upload or remote push.

## T13 rotating dual-limit collar study — 2026-10-28

Branch: `codex/t13-rotating-dual-limits`. Implements the user's rod-mounted dual-position concept: two stock sealed NC Omron D2HW-C222M long-lever switches, one on each half of an ASA split collar around the measured21.5mm rod. Each lever approaches the existing cover underside at a different endpoint. Removes T12's tall fixed carrier, stock metal edge clamp,1/4-inch carrier screw and M6 washer. Four identicalM3x16 fixings serve two collar joints and two switch seats; no new machined metal or cover holes. Two print halves fit200mm bed:78.70×32.88×17.0 and61.36×32.39×17.0mm. Approximate printed solid volume12.003cm³ versusT12's19.121cm³. Mechanical envelope depth along the rod19.35mm versus81.79mm; other envelope axes increase, so no all-axis shrink claim. More small hardware/wire component groups are modeled; no claim of fewer total pieces. T12 remains preserved, and onlyT13 is shown in its current viewer.

Validated: all15 generator checks pass at117 nominal poses in1°steps, with no checked rigid mount, OEM lead, fastener or contact-adjusted lever interference. Both endpoint depressions3.49623mm trip the selected switch, release at midstroke and retain1.00377mm above maximum total-travel position. Separate constant-diameter service-loop check passes59 poses in2°steps without checked mechanism collision or non-neighboring self-crossing. The loop's moving end follows the collar and its far end stays fixed; actual smooth routing/fatigue is not qualified. Nominal local lead-route screen, including40mm dressing/splice allowance, needs at most249.84mm of the300mm factory leads. These are envelope/length screens, not a claim that the wire stretches or has qualified cycle life.

All49 independent native/STEP/print/preservation checks pass, including118 inherited component geometries/poses and five preserved source fingerprints. Native SHA256`00073851095ab013b90864263f705b182e2fffeac46add353b82b7416d102233`. Saved matching native and assembly/reference STEP, two closed printable STL/STEP masters, fit-print ZIP, source/parameters, native wire-motion helper, BOM and66-row complete candidate parts list, single-model GPU viewer, verification reports and delivery hashes.152 CAD mesh groups /645,848 triangles retained,6,840 GPU-matrix point checks and120 camera-orbit poses pass. Browser endpoint A/B states and empty warning/error logs verified; final60-frame orbit averages0.767ms CPU with16.668ms between frames, zero pose updates or geometry rebuilds during orbit. Review image saved. Viewer preserves fixed zoom/center during orbit and two independent NC inputs; no controller/PCB/firmware change. Original T9 SendCutSend/base fit-print and M5.2 pickup sources remain unchanged.

Candidate stock budget$414.68 using retained prices/allowances, $5.96 belowT12; stock plus PCB estimate$467.68–507.68 before shipping,tax,fabrication and printing. This is not a refreshed delivered quote. Original global buying ledger remainsT12; T13's separate candidate list prevents mixing alternatives. No order,upload or push.

Physical fit remains unconfirmed: inherited roof underside is42mm above rod center (31.25mm above its top), not a user measurement; the37mm axial gap is a different datum. Actual OPEN/CLOSE angles, nonlocal cover outline, collar grip/paint/roundness, print tolerances, wire slack/flex life, hot ASA retention and stopping margin require installation checks. The inherited−68°..48°range is illustrative; ±2mm switch trim does not validate an arbitrary actual span. Requested vertical roof-gap measurement remains pending. This releases a completed digital concept study, not fabrication approval or a physically proven mechanism.

## T12 fixed-scale camera orbit — 2026-10-28

Preview-only follow-up on `codex/t12-threejs-preview`. Removes automatic rotated-bounds refitting on each draw. Initial load, explicit view presets and focus-mode changes fit once; orbit, animation, part selection and visibility toggles preserve the world-space target and zoom. Scroll still zooms; resize preserves the vertical view span and updates aspect. Panning now converts pixels to world units using the actual view scale.

Verified 120 asymmetric-model orbit poses retain identical orthographic extents and target, explicit zoom halves the view span, resize preserves vertical scale, and a view preset can refit. Browser drag retained half-height92.61128218242455 and target[-27.5,22.5,137.5] exactly; scroll changed half-height to24.888627495573292. Browser warning/error logs empty; review screenshot saved. All8 mesh packaging/preservation checks still pass. CAD, manufacturing files and physical validation status unchanged; no remote push.

## T12 Three.js preview renderer — 2026-10-28

Branch: `codex/t12-threejs-preview`. Preview-only update; native model, CAD generator/parameters, assembly/reference STEP, print files, BOM and control design remain byte-identical to T12 milestone `c902a02`. Replaces the CPU per-triangle frame builder with locally bundled Three.js r180 WebGL2 rendering, indexed GPU buffers and per-part affine matrices. Camera orbit does not rebuild geometry or update mechanical poses. All 142 CAD components / 684,082 triangles retained; no decimation. Both interactive and static render pages use the new path, with locally served binary mesh data and no CDN dependency. Fixed animation accumulation/slider resolution so high-frame-rate playback advances rather than rounding small steps to zero. Geometry stays on GPU; rendering stops when idle and animation stops when backgrounded.

Validation: all 8 packaging/preservation checks pass; every triangle index is exact, float32 vertex error at most 0.000007618 mm. 6,390 matrix-transformed point checks at five linkage angles and three hinge positions agree with the inherited equations within 5.06e-12 mm. Eighteen page links/assets, local module syntax, endpoint A/B states, animation advancement, pointer orbit, cover/overview controls and browser warnings/errors checked. Local 12-frame legacy orbit averaged 496.1 ms CPU draw time; final 60-frame Three.js orbit averaged 0.84 ms CPU and 16.667 ms between frames (~60 fps), without pose updates or geometry rebuilding. Timings are same-browser local observations and exclude isolated asynchronous GPU execution. New review image and machine-readable evidence saved; physical mechanism/endpoint/hot-commissioning limitations remain unchanged. Local milestone only, no upload, purchase or push.

## T12 clamp-on endpoint switches — 2026-10-28

Branch: `codex/t12-clamp-on-limits`. Replaces drilled T11 saddles with one unmodified stock McMaster 88715T713 metal edge clamp and one keyed ASA carrier. Existing 5 mm flange gains no new holes or wire pass-through. Two smaller Omron D2HW-C222M sealed gold NC long-lever switches operate on the existing arm; downward leads route around the edge. Both switches adjust independently ±2 mm. Stock included clamp screw, 1/4-20 carrier screw and M3 switch hardware; no new custom metal. Supplied one-piece print bounds 52.0 × 91.5 × 54.92 mm, supports required, fits a 200 mm bed. T11 preserved. The clamp-on assembly adds width/depth; no overall size reduction is claimed.

Verified: all 52 independent native/export/preservation checks pass, including 118 inherited component shapes and nominal poses, supplier clamp volume, both clamp jaw contacts, unchanged flange topology, matching assembly/reference STEP, closed print and print orientation. Generator checks new fixed assemblies, wires and contact-adjusted levers against modeled structure and linkage at 117 illustrative positions, 1° apart, without checked unintended interference. Both endpoint UI states, Python/JS syntax, 12 local viewer links, 69-row procurement parity and browser warning/error logs pass; review image saved. Current stock merchandise budget $420.64 includes $4.62 explicit small-hardware allowances and retained historical prices; it is not a refreshed delivered quote. PCB estimate, shipping, tax, fabrication and printing remain additional. Original T9 SendCutSend/base fit-print and M5.2 electronics/encoder geometry preserved. Local milestone only; no order, supplier upload or remote push.

Physical validation remains: actual OPEN/CLOSE rod angles and stopping margin, arm profile/radius/thickness, local flange orientation and unobstructed clamp seating, wire dressing/strain relief, print fit and hot ASA creep/retention. The inherited −68°..48° sweep is illustrative, not measured endpoint travel. Switch cases use manufacturer drawing envelopes; sampled CAD validity does not prove actual mechanism fit or powered stopping performance.

## T11 compact axial limit-switch mounts — 2026-10-27

Branch: `codex/t11-compact-limit-mounts`. Turns the existing two stock Omron D2VW-01L2-1MS switches axially into the measured 37 mm cover-to-arm gap. Their 33 mm cases leave 4 mm nominal axial clearance; existing roller levers reach the existing arm. Removes all four long T10 standoffs and the custom metal extension plate. Two identical ASA saddles, each 17.85 × 33 × 18 mm with 3.2 mm walls and rounded roots, bolt directly to the stationary cover with M3 hardware. Cover installation adds four M3 holes and one 8 mm lead pass-through; the other bundle clears the existing edge nominally. Leads route behind the cover. New mounting fasteners/prints remain outside the previously quoted subtotal. No additional SendCutSend parts; original drive/base manufacturing and fit-print files are unchanged. T10 remains preserved.

Verified: 47 native/export/preservation/print/motion checks pass. All 118 inherited components retain their geometry and nominal poses. Assembly and mount STEP exports match the native model; both installed saddles match the single print master; the printable STL is closed and fits a 200 mm bed. New static components, fastener seats and wire envelopes have no checked pairwise interference. At 117 illustrative positions, 1° apart, new mounts clear the modeled linkage, inherited operator and fixed structure; contact-adjusted rollers/levers do not penetrate the arm. Mechanical switch/mount envelope is 52.70 × 35.35 × 95.48 mm, versus T10 60.47 × 43.55 × 131.24 mm (wire routing excluded in both). Python/JS syntax, 12 local viewer links, both endpoint UI states and no browser warning/error logs verified; final rendered review saved. Source hashes preserved. Local milestone only; no order, upload or push.

Unresolved physical validation: actual OPEN/CLOSE angles and stopping margin, arm profile/radius/thickness, local flange orientation/rod station and nonlocal cover shape remain site assumptions beyond measured rod OD 21.5 mm, gap 37 mm and cover thickness 5 mm. The inherited -68°..48° range remains illustrative. Printer accuracy, actual switch travel/contact/runout, installation/wrench/lead access, wire bend suitability and ASA hot creep/fastener retention require commissioning. These are compact model/export checks, not a physically proven mechanism or production approval.

## T10 existing-arm endpoint-switch model — 2026-10-27

Branch: codex/t10-endpoint-switches. Separate native FreeCAD/STEP assembly extends T9 mechanics and the M5.2 eight-magnet pickup. Corrects the context rod from assumed16 mm to user-measured21.5 mm and places the existing swing-arm outer face37 mm axially from the fixed cover inner face. User-reported5 mm cover thickness and51 mm local flange size included; the latter's plane orientation and nonlocal cover/arm profiles remain context assumptions. No new rotating tab or rod clamp. Two catalog Omron D2VW-01L2-1MS switches actuate on the existing arm. A uses two35 mm M3 stock standoffs; B uses two40 mm standoffs and one39.5×43×3.175 mm flat6061 extension. New hardware is M3. BOM supplement and flat DXF/STEP are included; additions are explicitly outside the prior price subtotal.

Verified:37 native/export/datum/motion checks pass;59 illustrative linkage poses in2° steps have no checked new-static-hardware collision with either arm cheek, pin or solved lead screw. Added mounts clear checked fixed context and corrected rod. Native/assembly STEP solid count, volume, center and bounds agree; individual mount reference STEPs agree; closed millimetre DXF independently reconstructs the extension's flat STEP. All inherited mesh parts retained. Source T9 native, M5.2 installed assembly/mesh and original fit-base STL hashes preserved; T9 metal/print manufacturing files unchanged. Python/JS syntax and local artifact links pass. Browser endpoint A/B roller state and rendering inspected, no console errors; review screenshot saved. No order, upload or remote push.

Unresolved physical validation: actual open/closed rod angles and stopping margin, actual arm radius/profile/thickness and flange outline/rod station, switch operating tolerance/runout, drill/wrench/wire access and switch fastener commissioning. The inherited-68°..48° range is illustrative; A/B are not assigned actual OPEN/CLOSE. Contact uses conservative dimensional envelopes and sampled geometry, not a continuous sweep or vendor internal-switch model. The model is not a physically proven mechanism or a fabrication approval. The user can inspect the added mounts without changing the existing base fit-print order.

## Existing swing-arm endpoint actuator concept — 2026-10-27

User photo identifies the existing screw-driven rotating swing arm as the preferred limit-switch actuator. Updated the mounting record to reuse it, eliminating the proposed separate rod clamp/tab if endpoint sweep and roller contact permit. Two adjustable cover-mounted switch brackets remain to be selected. Recorded site dimensions retained. No geometry or manufacturing changes; physical endpoint poses, bracket reach, overtravel/endpoint hold and stopping clearance remain unchecked. Documentation-only local revision.

## Endpoint switch mount measurements — 2026-10-27

Recorded user-reported 21.5 mm rotating output rod OD, 5 mm flange thickness, 51 mm flange height, 37 mm left space and approximately 12 inches right space in research/limit-switch-mount-2026-10-27. Rod OD supersedes the 16 mm photo-derived context assumption; the measured 27 mm worm housing is a different component. A subsequent user clarification photo establishes the left 37 mm as exposed axial rod length between the existing rotating arm/collar and the stationary cover plate, replacing the initial lateral-space interpretation. Right-side end datums remain unconfirmed. No geometry regeneration or production/print file changes. Existing switches, M3 hardware and wiring are listed; rod clamp/tab and cover brackets remain unselected and outside the current price. JSON/docs and purchasing-list presence checked; no physical fit or motion validation. Local history only.

## T9-F1 printer handoff — 2026-10-27

Added START_HERE.txt with exact print quantities, supplied orientations, 200 × 200 mm bed fit, slicer starting settings, support-removal guidance and the unloaded fit-check procedure. The ZIP includes the instructions and all six STL choices, with one required base and optional attachment copies, spring dummy and calibration coupon. Added quantities to the manifest and removed references to unpackaged repository extras from the ZIP README links. Geometry and production manufacturing files are unchanged. ZIP integrity, manifest hashes and packaged local links checked; no physical print or slicer profile has been validated. Existing physical fit checks remain required. Local branch: codex/t9-print-fit-check; no upload, order or push.

## T9-F1 disposable metal-base fit print —2026-10-25

User requested a printable copy to check fit before ordering metal,and explicitly excluded the outer covers. User chose200×200mm bed. Separateprototype underprototypes/t9-fit-print/:primarybaseSTL77.5×162.5×64.666mm,alreadyformed/floor-down,with5mmbrimfits87.5×172.5mm. OptionalSTLs:rearhanger,frontplate,keeper,rigid21mmspringplaceholder and100mmcalibrationcoupon. No outercoverSTLs.

Base andthreeattachmentcopies preserveexactfinishedT9metalgeometry,includingthickness,bends,holes,countersinks andslots. No resizingorholediameterchanges. NativeFreeCADfitparts/installedreference,STEPs,printSTLs,generator/parameters,smallprintZIP,instructions,physicalfitrecord andbase-onlyinteractivepreview saved together. Springplaceholderisadimensionallycorrectunloadeddummy;real154.8Nspringpreload andpoweredmotoroperation areexcluded. PLA/PETG/ASAstaticroomtemperaturefitcopydoesnotreplaceheat-resistantguardsorstructuralmetal.

55read-onlynative/export/200mmbedchecks pass;exactCADsymmetricdifferenceagainstfinishedmetalreferencespasses,STLsclosed/volume/boundsmatch,andproductionnative/referencehashespreserved. Requiredresearch/verify_exports.py supports --fit-print for this package;existingT9verificationstillpasses. Nominalprintedfitdoesnotprovesupplierbendtolerances,physicalprintaccuracy,strengthorheatsuitability. T9andM5.2productionCAD/SendCutSend/firmwareunchanged;noorder/push. Branchcodex/t9-print-fit-check.

## T9 / M5.2 eight-pulse pulley pickup —2026-10-25

User requested higher pulley resolution. Eight stockN802magnets atR48/45°spacing replace one;the existing10pack supplies8used/2spare. One Hall sensor,PCB,wiring,bracket,limits and2sno-pulse timeout retained. Existing capsule STL prints8times. NativeFreeCADinstalledscene/STEP/mesh and45°paperplacementtemplate updated together;priorM5.1release/native preserved in commit e06a7f7. No SendCutSend or base/cover geometry changes.

Eightpulses/turn (~392 over49turns),45°percount;firmware displaysrawpulses and revolutions=count/8. Still single-channel,command-inferred direction,endpoint-homed diagnostic position;noMatterpercentage. Check8distinct pulses and8released gaps per fullturn on installedsteel before motor use. This is improved resolution,not direction sensing or physicalvalidation.

35hostscenarios/11circuit-release tests;zeroKiCadERC/DRC/unconnected/parity,59hardware+48releasechecks;21pickupnative/exportchecks;fullwheelannulus and27window/slotposes954pairs clear. Source/binaryhashes and preservedT9export checks pass. Magnet centers36.74mm apart,edges28.24mm;actualfield,bond,runout,printcreep,current,heat,stops andnetworkpairing retain physicalacceptance requirements. No stockcostincrease:$418.08;PCB53–93estimate,471.08–511.08 beforefreight/tax/metal/printing. ExtraASA/epoxyusageonly. No order/push. Currentpackage:controls/thread-m5/release/M5.2-build-package.zip.

## T9 / M5.1 Wi-Fi controller with actual-pulley pickup — 2026-10-25

User explicitly selected Matter over Wi-Fi. Rebuilt the pinned ESP32-C6 firmware with Bluetooth commissioning and no embedded Wi-Fi credentials. Local tap OPEN/CLOSE and separate hardware STOP remain independent of network connectivity. Firmware uses 2,706,332 bytes (86% flash),139,252 bytes static RAM (42%);34 host control scenarios and10 circuit/release tests pass. Native PCB remains unchanged:zero ERC/DRC/unconnected/parity violations,59 hardware/export and48 release checks pass.

Completed the actual-pulley pickup using stock DRV5033AJQLPG Hall sensor and Eclipse N8024×3mm magnet,one bypass capacitor,two ASA prints and three extra field wires. One left front-jaw screw becomes stock M4×25;a secondary washer/nut retains the indexed print above the already-tightened structural nut. No primary motor/clamp preload through plastic. One pulse per wheel revolution;direction inferred during RUN. Two-second pulse-loss fault;endpoint-only diagnostic calibration invalidated by non-endpoint stops,faults,observed idle pulses and reset. No Matter percentage positioning. Independent limits remain required.

Native FreeCAD pickup and installed scene,matching STEP/STL,source/parameters,interactive review,instructions and purchase ledger are released together.106 pickup solid/rotation/slot/release checks,19 native/export checks,and27 window-slot poses/954pairs have no checked interference. Preserved T9 native SHA256 c24d8b186bb3c2a4c9807e7ec981096445e89d859aafa106c7bad8215a1668b2 and all SendCutSend/existing ASA exports remain unchanged;repository export verification passes. Prior M5.0 Thread revision remains in commit1a46a51.

Independent final review corrected an important clearance datum:2.5mm is carrier-to-capsule;Hall case is recessed0.8mm,so its nominal gap is3.3mm. Instructions and magnetic-gap screen now include that recess. Full-travel coverage was added. No deferred minors. Actual pulley flare face/runout is still represented by a photo-derived proxy;adjustable installation and physical pulse/clearance acceptance are required. Sensorfield on steel,bond,printedcreep,loaded timing,current/chop calibration,railramps,traction,stopping,heat,RF and Googlepairing have not been physically proven. No140°Fwhole-devicequalification.

Stock merchandise including pickup/extra wire/epoxy $418.08;PCB minimum lot estimated $53–93: $471.08–511.08 before freight,tax,custom metal and printing. User chose estimate rather than JLC sign-in;factory matching/placement approval and exact delivered pricing are not falsely claimed. McMaster shipping intentionally unconfirmed. No order or remote push. Complete build ZIP:controls/thread-m5/release/M5.1-build-package.zip.

## T9 mechanics / M5 custom controller prototype —2026-10-25

Added100×55mm two-layerKiCad carrier with49factorySMTplacements/23SKUs, stockXIAO ESP32-C6/Pololu4035/RECOM, and realcompiledMatter-over-Thread firmware. TapOPEN/CLOSE plus separateNCSTOP, hardwareselectedendpointgating,latchedfault/endpointedges,current/temperature/timeinhibits and offline manual control. Optional actual-pulley quadrature interface/counter is disabled until its physical mount and extra cable are resolved; no uncalibrated GoogleHomepercentage. Electronics remain at shaded wall box. T9FreeCAD/STEP/SendCutSend/ASAfiles are byte-for-byte unchanged.

Independent review corrected out-of-rangeVREF, briefSTOPhandling and an unsupported80mAno-currentthreshold. FinalnominalVREF3.468V/chop3.870A;400mAlogicbudget yields4.590Ainputscreen under stated engineering sensitivities. Actual chop/current, rail ramp, stopping distance, RF reach, Googlepairing and closed-box heat remain physical acceptance checks; current regulation above4A is not vendor-guaranteed. Firmware2699256bytes85%flash/139212bytes42%staticRAM,26hostcontrolscenarios/eightcircuittests,zeroERC/DRC/parity and59hardwareplus48releasechecks pass. Nativeelectronics,exports,BOM/CPL,binaries,sources and review kept together.

User chose PCB estimate instead ofJLCaccountlogin:lot5bare/2SMTassembled$53–93 before freight;allstock$388.42. No exact94131PCBfreight,updatedDigiKeytariffs or total delivered quote;McMastershippingintentionallyunconfirmed. PCBfactorymatching/orientationapprovalnotperformed. User reports distantStreamer/goodWiFi;MatteroverWiFi recommended,choicepending,currentbinaryremainsThread. No order or push. See controls/thread-m5/README.md and PROGRESS.md. This is a desktop prototype, not a physically proven/certified mechanism.

## T9 mechanics / M4.1 buildable control assembly — 2026-10-25

Continued the approved maintained manual control through pad-level integration. Replaced the incorrectly sized quarter-board envelope with stock Adafruit1609 (81.28×50.8mm), added a MCP6002 dual analog buffer,220Ω output isolators and local bypass capacitor. RP2040 ADC loading no longer directly disturbs the1M/1M current divider or the NTC node. Current gain remains nominal until physical calibration; manufacturer's typical op-amp bias is not represented as a guaranteed worst case.

Delivered source-derived component/cut/jumper tables, assembly SVG/JSON, independently reconstructed source-copper topology, 3D wall-box keepouts including raised jack, motor-disabled diagnostic firmware and a staged physical commissioning procedure/result sheet. Two existing M3 screws secure the board on4.8mm nut-stack spacers; buy two additional identical M3 nuts. Stock parts$372.72, +$2.13 over M4.0 and +$19.92 over M3; same vendor groups. Prior freight/tariff allowances yield only a$455.83 planning figure, not a new delivered quote. Motor/head CAD/SCS/print geometry unchanged. Physical soldering, flashing, current calibration, installed endpoints and hot operation are not claimed performed. 56 software/regression tests and317 targeted release checks pass. No order or push.

## T9 mechanics / M4 maintained manual controls — 2026-10-24

User approved maintained OPEN–OFF–CLOSE with endpoint stops, travel timeout and jam stopping. T9 native, all mechanical exchanges, metal profiles and print files remain unchanged; no CAD regeneration. M4 adds a wall QT Py RP2040, hardware HCT enable AND, current sensing, board temperature bead, 1-second watchdog and deployable CircuitPython runtime/project files. OFF/selected NC stop electrically; observed limit edges, jam, driver fault and 40-second timeout latch until OFF. Reset with selected switch does not restart. Runtime/cooling accounting spans repeated jogs; a 60-second boot/reset inhibit prevents power cycling around it. Slow I/O is rejected before output updates. 49 deterministic core/adapter tests and targeted electrical/placement/purchasing/packaging checks pass, including the review-found reset and sampling cases. Control and buying pages were inspected in the browser.

Corrects DRV8874 IMODE to hard ground for fixed-off-time regulation at continuous enable; carrier default cycle-by-cycle mode is superseded. Replaces the momentary toggle and small regulator, retaining existing suppliers, box, proto board and six-wire conduit. New parts total $370.59, +$17.79. $453.70 is a planning figure using previous freight/tariff allowances; M4 DigiKey costs are not a refreshed delivered quote. Physical assembly, current calibration, real endpoint overtravel/stopping and hot-duty tests remain unperformed; no unattended smart-home or 140°F-room qualification. No order/push.

## T9 starting-reserve calculation correction — 2026-10-24

Documentation/calculation correction only. Include the 4.4 A driver current limit and solve zero-speed cable/driver voltage drop at capacity, rather than using voltage at the required load. Brief opening-start torque reserve is 45.6% nominal, 31.0% with 10% external loss, and 5.1% in the stacked hot/low-voltage/loss sensitivity. Running speed/current/heat are unchanged. Current-limit −10% sensitivity is explicit. This supersedes the prior load-point stall extrapolation used as reserve. Native CAD, geometry, purchased parts, prices and manufacturing files remain unchanged. Physical traction, stopping and heat qualification remain unproven pending assembly.

# Model milestones

## T9 / M3 / VE2 functional value release — 2026-10-24

Branch `codex/dimensional-torque-audit`. Ranked all54originalVE1purchase lines and recorded38functional candidate comparisons. User acceptedabout30–35secondtravelinstead oftheprevious19–25secondcandidate. SelectedPololu4742motor/4035current-limiteddriver,MeanWellGST60A12-P1Jsupply,Switchcraft721A5Ajack,5Afuse,Hammond1591DBKFRABSbox andtwoLoctite222MScapsules. Stockmotor37mmclamp/10mmrisers/M4x20screwsaccountfor7mmeccentricoutput;axlebearings/tire/shaft/coupling/spring/hinge/interfacesretained. MechanicalM4/M5standardization preserved.

Native T9,assemblySTEP,sourceparameters/reviewmesh andupdatedS01SendCutSendbase haveanR8free-cornerround raisingmotorclearancefrom0.683to1.265mm. No hole,bend,springseat orcoverfixing moves;othermetal andASAgeometry retainedbyte-for-byte. All18geometric/exportchecks passincludingninecombinedhinge/slotcases;changedinterfaceaudit,numericalspeed/current/heatcalculations and12PH/ENmanualfaultlogiccasesalso pass. These are digitalchecks,notphysicalvalidation. Pololumotorhasnopublishedambientrating;do notinheritoldmotor60°C. ExplicitM3commissioninglimitsincluderunning<=1.375A,briefbreakaway,case/head-air<55°C,wall-boxair<40°C,driverboard<70°C,>=60srest andendpoint/traction/hotsoaktests. Stackedhot/low-voltagestartcasehaslimitedtorquemargin andisdisclosedinthecomparison. No140°Froomorunattendedqualification.

PricesandshippingstatusareintheversionedVE2ledger;McMasterfreight remainsunconfirmedatuserrequest. Tax,custommetal/printing,tools andwall-specificfixingsareoutsidecomparison. Quote-onlycartchanges;noorder,payment,quoteemail,pushorremotecreated. T8.1 native SHA256 remains965b2b63f9716f836ffa5f7921fbf25ea119a1b6739fb69b7df3ca04bb4690e8. Previousnativefiles/tagsremainpreserved. T9generatorguardsagainstoverwritingnativeGUIedits.

Current VE2 pricing: **$352.80 stock merchandise; $435.91 including stated shipping allowances and estimated tariffs**, $85.86 below VE1 before changed or unknown freight differences. ServoCity and Pololu were requoted for 94131. Tax, intentionally unconfirmed McMaster freight, fabrication and printing are additional.

## Fixed-design McMaster consolidation comparison — 2026-10-24

Procurement study only on `codex/dimensional-torque-audit`; no BOM,cart,circuit,native CAD or manufacturing change. Ten nominally interchangeable standard hardware lines cost$85.11 in McMaster minimum packs versus$6.86 individually at BelMetric. Same54 required pieces,585 purchased pieces. Two finishing washers remain unmatched to the existing seat/stack; a ten-line move removes no supplier. Alternative stock$506.38; comparable total$590.82 plus changed BelMetric and McMaster freight,or$600.02 using BelMetric's previous$9.20 rate as a sensitivity. Current route remains$521.77 plus intentionally unconfirmed McMaster freight. Tax,custom metal and printing are additional.

Even optimistically removing BelMetric entirely and assigning zero cost to its two missing finishing washers yields a$589.12 lower bound plus McMaster freight:$67.35 above current before freight differences. This is not a qualified six-supplier basket. Surface/framing hinge checks did not establish the current30x30/18x18mm interface; microload switch candidate uses different mounting/terminals; nearest four-pin supply candidate is$89.97 before freight,versus current$60.13 including tariff,and its pinout is not assumed compatible. Motor,wheel/hub and2991 driver interfaces retained. No extra generic electrical purchases could eliminate the remaining DigiKey circuit-parts shipment based on the matches established.

Saved live catalog/pack evidence,per-line CSV,JSON,reproducible arithmetic and linked comparison page under `procurement/2026-10-24/mcmaster-consolidation/`. No private shipping data,quote email,payment entry or order. Native hash remains `965b2b63f9716f836ffa5f7921fbf25ea119a1b6739fb69b7df3ca04bb4690e8`; existing physical commissioning and supplier preflight remain unchanged.

## TME live-price correction — 2026-10-24

Documentation only. The retained Chrome TME tab became accessible without user verification. Live US quantity-one GST120A12-R7B price is $61.46 including duties, superseding the cached $44.71 source and its indicative $59.61 with freight. The live supply alone costs $1.33 more than the existing DigiKey supply-plus-tariff amount, so that sourcing route is rejected. No user security action remains pending; no combined TME quote or saving is claimed. Updated sourcing review and buying-page notice, saved live DOM/screenshot evidence. Existing VE1 prices, BOM, circuit, native CAD and manufacturing files remain unchanged. No purchases or private contact transmissions.

## Exact-part delivered-price follow-up — 2026-10-24

Branch: `codex/dimensional-torque-audit`. Documentation/procurement review only; no new model release. Compared the same GST120A12-R7B at DigiKey, Newark, TME, Jameco, Mouser and TRC, plus exact limit switches, the fuse holder, hinge shipping and existing consolidated groups. Newark cart confirms $49.78 plus $9.99 freight before tax, only $0.36 below the incremental DigiKey supply-plus-tariff cost; it adds a supplier. TME's current published US freight is $14.90, superseding an old $9.90 search result. Its live cart is blocked by website security verification, so no combined TME savings are counted. Its cheaper Hammond box listing shows zero US-page stock. No speculative substitution is released.

Current VE1 list, quantities, imports, $428.13 merchandise and $521.77 comparable subtotal remain. Tax, intentionally unconfirmed McMaster freight, fabrication and printing are additional. Saved comparison and privacy-safe Newark cart evidence in `procurement/2026-10-24/deal-check/`; linked the review from the reproducible buying page. Native T8.1, circuit and manufacturing outputs unchanged; existing physical commissioning and supplier preflight remain. No orders, quote emails or remote push.

## Procurement VE1 — wire, packaging and shipping reduction — 2026-10-24

Branch: `codex/dimensional-torque-audit`. Procurement and documentation milestone; native T8.1 CAD, all geometry sources and manufacturing exports remain unchanged. Current native SHA256 remains `965b2b63f9716f836ffa5f7921fbf25ea119a1b6739fb69b7df3ca04bb4690e8`. Existing measured interfaces and unresolved physical commissioning/preflight requirements are retained.

Replaces DigiKey cut-wire purchases with configured McMaster spools:50 conductor-ft16AWG and125 conductor-ft22AWG for$33.23 versus$94.98. Both replacements are stranded tinned copper with220F/104.4C PVC insulation; nominal six-wire area is20.1% of the existing9.906mm-ID conduit. Short Qualtek1/8in and1/4in refill packs cost$3.12 and share DigiKey's main shipment, eliminating two$16.98 independent package charges. The same Pololu2991 is now purchased directly for$6.45 freight instead of$9.95 through DigiKey. No changes to motor, driver model, supply, fuse, switch, limits, schematic or mechanical components. Corrects conduit ordering to25feet at$1.02/ft and the current ServoCity bearing purchase URL.

Current stock parts$428.13; confirmed freight$62.55; DigiKey estimated tariff$31.09. Comparable subtotal$521.77 versus$624.11, a$102.34 reduction before tax, McMaster shipping, fabrication and printing. McMaster's revised11-line merchandise basket is$134.85; freight intentionally remains unconfirmed at the user's request and may change with the added spools. DigiKey destination checkout19lines shows$215.28 including its Winco shipping, tariff and estimated tax. No orders or quote emails sent.

Updated current buying JSON/CSV/Markdown/HTML, DigiKey import, M2 purchasing BOM/instructions and download copies. Reproducible procurement overlay and targeted arithmetic, quantities, circuit-selection, wire, privacy, local-link and native-preservation checks live in `procurement/2026-10-24/value-engineering/`. Supplier evidence is saved without personal contact/address data. CAD validity, nominal wire area and catalog thermal ratings are not physical proof of installation, stopping, traction or hot operation.

## Rev T8.1 dimensional, torque and heat corrections — 2026-10-24

Branch: `codex/dimensional-torque-audit`. Supersedes T8 sizing/heat figures below while retaining the stock 437 RPM motor, all purchased SKUs and $495.96 stock subtotal. Native SHA256: `965b2b63f9716f836ffa5f7921fbf25ea119a1b6739fb69b7df3ca04bb4690e8`.

Corrected purchased motor shaft to 16.2 mm exposed length / 12 mm flat / 19.2 mm tip projection from gearbox face. Tip, coupler and mount locations remain unchanged. Native CAD and matching STEP/viewer/packages regenerated. Four custom DXFs are byte-identical to e96ca87; quote and finished custom STEP solid differences are zero within numerical tolerance. Measured site interfaces, 28 mm yoke land / 22 mm keeper and rear clear-tube station match the current native.

Independent torque/work calculations give 0.747 N·m opening breakaway, 0.673 N·m clear closing breakaway and 0.249 N·m at the 1 L running reference. Rated 0.314 N·m gives 26% reference reserve; 1.1 L plus 5% external loss leaves 8.8%. The 1.2 L / 10% loss sensitivity exceeds continuous rated torque. The rope's smaller actual groove radius makes the full-outer-radius calculation conservative; whole-stroke load remains unmeasured. Corrected voltage/speed model gives 19.1 seconds nominal and approximately 19–25 seconds across stated sensitivities; startup current sensitivity corrected to 7.27 A. No larger motor is selected solely because reserve is 26%.

Corrected static screens use the actual 3 mm hinge pin / 12 mm knuckle span, extended base rear bend and 52.4 mm wheel-contact height. Rear-bend gross K2 demand is 129.1 MPa; bearing-bolt uplift screen 554 N. Hinge room-temperature force guides are not combined-moment capacity approval. Replaced winding-only heat interpretation with whole-motor input-minus-output sensitivities: 342–840 J for 30 seconds plus startup, assumed 211 g uniform bulk rise 3.6–8.8°C. Neither is a winding hotspot bound or hot-duty qualification.

Validation: current-native mechanical jobs, sampled motion, independent measurement trace, corrected envelope, drive arithmetic and export/package checks recorded in `output/delivery_checks.json`. Prior 45 native milestones preserved. Physical grip, full-stroke load, received-part alignment/endplay, stopping margin and hot operation remain assembly/commissioning checks. Upper yoke/building/linkage context is still photo-derived; 34.7 mm region is conservatively represented by 35.78 mm obstacle envelope. Supplier bend/tool preflight remains external. No purchase, upload, push or whole-device 140°F qualification.

## Rev T8 compact faster drive and manual M2 — 2026-10-24

Branch: `codex/compact-manual-drive`. Replaces the prior research-only motor recommendation with an integrated437RPM ServoCity638282 drive.15seconds remains a goal. Based on49pulley turns,water-derived starting/running references and20ft wire drop,nominal travel is18.77seconds;low-speed/low-voltage sensitivity23.05seconds. Whole-stroke force and travel time remain physical measurements.

Both motor and axle cartridge now use identical32mm stock clamps,3mm spacers andM4x12 floor screws. Mechanical purchase lines28→26;57required pieces retained. Metal base/rear hinge/U-bolt station and twoASA halves extend15mm to clear the longer motor and lugs. Front approved jaw profiles retain measured4.48x16.51mm yoke/28mm flatland. Tire,stock60mm axle,coupler and independent purchased bearing cartridge retained. Spring nominal21mm,20mm stop;sampled release range-.2..+.3degree. Native,source parameters/generator,STEP/DXF/STL,manifest,packages,manual-control documents and vendor baskets saved together.

Validation:current native104components;21initial reports plus new motor-envelope and drive-sizing checks;19mechanical jobs with9combined adjustment cases pass. Delivery integrity verifies33release and180site-pose samples,matching supplier/print ZIP contents,70local links,3JavaScript blocks,and45preserved prior native hashes. Rear lug-to-wall nominal11.1002mm,can-to-floor8mm;motor/shaft/clamp seats/coaxiality and screw engagements pass. M2 truth-table checks12toggle/limit cases;hardware itself is untested. Viewer HTML parsed;browser visual inspection was blocked by browser security policy and is not claimed.

Purchasing:stock subtotal$495.96 before unquoted fabrication,printing,tax andfreight;separateWinco freight publicly lists$16.90. Motor and all drive stock consolidate inServoCity;DigiKeyelectrical,PololuandWinco separately fulfilled,plusAndyMark/McMaster/BelMetric. Sevenfulfillment groups. Prices retain their individual evidence dates;no live carts,orders or supplier preflight performed. OldT7/M1 files/baskets remain preserved and superseded for this motor.

Limits/risks:requiredmu~0.403 atminimumsampled73.05Nnormal has noreserve;realrim/tiregrip must be commissioned. Actual shaft/clamp/tube/yoke grip,runout,wire routing and fullsite motion remain installed checks. M2brakes onrelease/limit andlimits startingcurrent approximately,but has noautomaticjam/thermalshutdown. Motor ambient maximum60C/140F leaves noreserve at140F roomair.30s+start heat/solar/expansion sensitivities are documented;hotsoak/logged operation below initial55Ccase/air criterion is required. No whole-device140F rating or physicallyproven mechanism is claimed. Supplier bend/tool access and finalquote remain external preflight. No push/remote repository.


## Stroke time clarified as a goal — 2026-10-24

The user clarified that 15 seconds is a goal, not a hard limit. Updated the
requirements, candidate comparison and buyer notices accordingly. Prefer the
compact ServoCity 638284/current-tire arrangement for integration; a modest
overrun alone is not grounds for a larger motor, tire or enclosure. No new
numerical maximum is assumed. Torque, short-cycle heat, mount/shaft fit and
power/control integration still require checks. Native CAD, supplier exports
and stocked selections are unchanged; no new purchasing release is claimed.

## Fast-motor catalog screen — 2026-10-24

Archived the ServoCity 612 and 437 RPM HD specification sheets and screened
speed, torque, temperature and interfaces against the water tests. The compact
612 RPM candidate gives a nominal 13.69-second steady-speed reference, but its
lower speed tolerance, rated torque, voltage losses and heat leave the complete
10–15 second installation unqualified. A 24 V Saturn with a 3 in tire offers
more torque reserve and requires geometry/electrical changes. Neither is a new
buying release. Sources, reproducible calculations and limitations are saved in
`research/fast-drive-2026-10-23/CANDIDATE_SCREEN.md`. Native CAD and manufacturing
exports are unchanged. No new physical validation or measurements are claimed.

## Opening starting and running loads separated — 2026-10-24

The user reports 3 L to start opening and just barely over 1 L to keep moving.
Interpreted as extra water under the preceding bucket protocol, these are about
6.61 lbf / 29.42 N starting pull and slightly over 2.20 lbf / 9.81 N running pull.
Opening from closed is inferred from the prior requested test. Current tire
starting torque is 0.747 N·m; the running reference is 0.249 N·m, not an exact
upper bound. The 2.7 L clear near-open closing and 4 L metal-contact release
readings remain separate. Motor sizing must distinguish startup from running
speed/torque; 10 lbf throughout the stroke remains an optional sensitivity, not
measured demand. Measurement records, calculations and buyer notices updated and
checked. Full travel maxima, closing running force and final stopping position
remain unverified. No CAD, fabrication geometry, stock selection or price change.

## Clear-travel near-open breakaway — 2026-10-24

With metal contact eliminated, the user reports starting movement near open at
2.7 L. Continuing the preceding 1 L-per-bucket/add-water procedure is the stated
interpretation: about 5.95 lbf/26.48 N differential pull, corresponding to
0.673 N·m motor starting torque at the existing tire. Closing direction is
inferred from the preceding test; the latest wording did not explicitly repeat
added-versus-total volume. Both assumptions are recorded. This is a clear-travel
breakaway point, not measured running force or a maximum over the whole stroke.
The 8.82 lbf contact-release reading remains separate. Requirements, measurement
records, calculation outputs and buying notices are updated; CAD, supplier
geometry, stock selections and prices remain unchanged.

## End-of-travel metal contact identified — 2026-10-24

The user observed that metal-on-metal contact causes the sticking at approximately
the end of gear travel and does not intend to pass it. Reclassified the confirmed
4L differential/8.82lbf closing-breakaway point as release from end contact, not
normal operating resistance. Preserve the observation without requiring that force
throughout the stroke or sizing a motor to push into contact.49turns locates the
observed contact position; the powered open limit must trigger earlier and leave
clearance for stopping overrun. Clear-travel force measurements,final limit
position and stopping motion remain pending.10lbf stays a sensitivity case only.
Requirements,buying notices and calculation interpretations are updated; previous
CAD and supplier geometry remain preserved and no faster-drive release is claimed.

## Closing-breakaway differential confirmed — 2026-10-24

The user clarified1L initially in each bucket,then4L added to one side before
closing started from the difficult open position. Accepted approximate net water
difference is5L minus1L =4L,or8.82lbf/39.23N. At current wheel dimensions,this is
0.996N·m motor starting torque,assuming equal container masses cancel and no
additional hand tension. Initial1L per side supplied sufficient cord grip; this
does not establish the rubber drive tire's coefficient of friction. It is a
breakaway point,not measured running force or whole-travel maximum. The10lbf
provisional sensitivity case remains. Requirements,measurement record and buyer
notices are updated; motor/base/control release remains pending. No CAD,
fabrication geometry,stock selection or price change.

## First water-weight reading — 2026-10-24

Recorded the user's4L closing-breakaway reading at the difficult open position
in`research/fast-drive-2026-10-23/force_measurements.json`. Water alone is8.82lbf;
if4L is the difference between freely suspended containers,the current tire
would require0.996N·m. Differential volume,container mass difference and additional
hand tension remain unconfirmed,so this is a raw reading,not accepted net force.
The provisional10lbf sensitivity case and purchasing hold remain. No CAD,
fabrication geometry,selected parts or prices changed.

## Observed49-turn opening travel — 2026-10-24

The user counted49full pulley rotations to the reported full-open position,
stopping when gear friction became too high to overcome. This supersedes the
15–20turn estimate. The usable endpoint versus a binding condition is not yet
established; force readings near closed/open in both directions are pending.
Do not treat the hand's rope-seating tension as measured net driving force.

For the unchanged126mm pulley and50.8mm tire,10–15seconds requires729–486loaded
motorRPM. At the provisional10lbf differential pull,shaft output would be86–58W;
actual force is unmeasured,so these are sensitivity requirements,not an electrical
purchase rating. The earlier260RPM Saturn candidate is also too slow for49turns
with the current wheels. Requirements,calculations and buying-page hold notices
are updated. T7 CAD, supplier/print geometry and all earlier milestones remain
preserved. No replacement motor or faster-drive fabrication release yet.

## Faster-stroke requirements — 2026-10-23

The user requires10–15seconds,estimates15–20pulley revolutions,and raised possible
hand pull to10lbf. The rope must be pulled down to seat it,so hand pull is not a
measurement of differential turning force. A two-weight rope test is documented;
the user will confirm travel count and can test force without buying a scale.
Use20turns and10lbf as conservative provisional cases,not verified measurements.

New requirements/calculations are in`research/fast-drive-2026-10-23/`. The old
motor recommendation is superseded for speed. Buying pages now flag the previous
$326.57 basket and T7 fabrication files as awaiting a coordinated faster-drive
revision. No replacement motor or electrical kit is released, and native CAD and
fabrication/print geometry remain unchanged. A24V Saturn candidate has a published
rated point in the required performance range but needs new interfaces and fault
current control; catalog feasibility does not constitute integration approval.

## Temperature requirement clarification — 2026-10-23

The user clarified that the space may top out near 140°F and that 150°F is not
a hard necessity. The motor audit now treats 140°F as an unmeasured peak estimate,
not a guaranteed maximum, and 150°F only as an optional conservative stress case.
ServoCity's published 60°C limit is at the review estimate with no headroom;
those candidates are no longer rejected solely for lacking a 150°F rating.
Selected motor, prices, CAD and fabrication geometry remain unchanged. The
selected motor's ambient/duty rating is still unpublished. Existing conservative
65.6°C wire-resistance calculations remain in place. Documentation, buying-list
notes and machine-readable screening results are updated together.

## T7 motor selection audit — 2026-10-23

Documentation and BOM-note supplement on `codex/purchase-consolidation`; no new
geometry release. Six 12 V geared motors were compared using rated torque and
loaded speed, not stall advertising. Estimated 5 lbf rope pull requires 0.565 N·m
at the 50.8 mm drive wheel. Selected E-S 270:1 motor provides 1.353 N·m at 14 RPM,
a 2.40× rated reserve; its exact archived drawing matches the checked nominal
T7 interfaces. A $11.90 DigiKey DFRobot alternative has enough nominal torque
but 1.56× reserve and unvalidated substitution interfaces. ServoCity and McMaster
have suitable higher-torque low-speed alternatives but require different mounts
and electrical review. The earlier Pololu-only price example is superseded.

Sources, calculations, dimension/electrical comparisons and physical limits are
recorded in `research/motor-sizing-2026-10-23/AUDIT.md`. Hot-service qualification
remains incomplete: selected motor ambient/duty limits are unpublished; the two
ServoCity candidates specify only 60°C maximum operating ambient. Existing
modeled traction at assumed friction0.4 has only 1.064× reserve in its lowest
normal-force case. Neither motor reserve nor valid CAD proves actual grip or
150°F operation. Native hash and every supplier/print geometry file remain
unchanged; approved stock subtotal remains $326.57. No order or remote push.

Validation: sixteen targeted source/unit/interface/document checks pass. The
current delivery checks and 48-line purchasing verification pass; all 34 native
and exchange geometry files and both fabrication/print archive contents match
the released T7 milestone. These checks do not establish physical or thermal
qualification.

## T7 purchasing P1 — 2026-10-23

Branch: `codex/purchase-consolidation`; milestone tag: `rev-t7-purchase-p1`.
This purchasing/documentation milestone preserves T7 native CAD and every STEP,
DXF and print-geometry file. Native SHA256 remains
`bffbfa0f3dc17b951c01d6e1188632b32c4e22438ba3a09703bdef77f56c86fc`.

The user confirmed 28 mm usable lower-yoke flat, matching the existing model;
the 22 mm keeper has 6 mm total spare length (modeled margins 1 mm and 5 mm).
The user approved retaining the simple fabricated attachment plates. A stock
McMaster 8896T104 U-bolt replaces the Ace purchase with matching mounting
interfaces, removing one shipment. Stock McMaster M16 fittings/locknuts and
25 ft UV-resistant flexible nylon conduit close the former conduit sourcing gap.
The existing larger conduit display proxy remains; replacement body, nut and
thread envelopes are independently checked against the native assembly.

Current buying documents consolidate 48 purchase lines into seven fulfillment
groups across six storefronts. Stock subtotal is $326.57 before fabrication,
printing, shipping and tax; Winco separately lists $16.90 marketplace freight.
Prices/stock were refreshed from supplier listings. The user's 20 ft switch
route updates manual M1 to 75 ft of total conductor. The 25 ft conduit covers
the main route and 5 ft reserve, not every possible limit branch. Exact DigiKey
cut-length/cut-tape order identifiers are included in its upload CSV. No order,
cart change, supplier upload or remote push was performed.

Validation: 13 purchasing-interface checks, manual M1 connectivity/price/document
checks, T7 delivery/export-package checks and purchasing-ledger consistency
checks pass. Source generators reproduce matching BOMs, shopping pages and CSVs.
No CAD regeneration was needed. Manual M1 remains attended hold-to-run. Endpoint
locations, wall fixings, received-part inspection, actual grip/wobble, loaded
motor voltage and hot-duty/ASA creep remain physical commissioning checks;
a checked digital prototype is not a physically proven mechanism.


## T7 — measured mounting geometry — 2026-10-23

Branch: `codex/t7-measured-fit`; milestone tag: `rev-t7-measured-fit`.
Native SHA256: `bffbfa0f3dc17b951c01d6e1188632b32c4e22438ba3a09703bdef77f56c86fc`.
All 44 earlier native files, including T6 and R2, retain their recorded hashes. Before generation, Git status was clean and the T6 native hash matched its released milestone; no GUI edits were overwritten. T7 uses read-only T6 native solids plus a new reproducible measured-fit generator.

Applied user dimensions: pulley 126 mm OD / 23.62 mm overall width / 9.93 mm groove opening; bare tube 27 mm; local yoke/tube hardware envelope 34.7 mm; lower-yoke strip 16.51 mm wide / 4.48 mm thick; leg top 26.85 mm below tube center; collar gap 5.34 mm. The 25 mm front station starts at the tube-side flared rim, giving 36.81 mm from the pulley midplane. Clear rear tube begins 90 mm behind that rim; current rear clamp center remains 46.69 mm inside it. The approximate 12 inch continuation is not treated as a precise cap location.

Drive and metal floor rise 1.3662 mm; front jaws shift 5.81 mm rearward, lower jaw drops 1.33 mm and keeper drops 0.85 mm. The base spring slot and printed opening follow the new front station, and the superseded roof opening is closed. Rear hanger bend development changes for the measured tube/raised hinge. S03/S04 retain flat cutting profiles with corrected assembly origins. Regenerated native, assembly/part STEP, flat DXF, print STEP/STL, ZIP packages, BOM, assembly instructions and single-model viewer match. Four custom metal parts/two ASA halves, stock selections and M4/M5 hardware remain unchanged.

Validated 3,060 nominal pair screens per setup across all nine combined hinge/spring setup cases, 63 release-pose checks and 180 window/site-pose checks without unintended intersections above the 0.05 mm³ screen. Independent measured-interface, stock bore/axis/foot seating, screw/washer/thread-core, hinge slot/washer land, cover-retention/removal/tool-access, sheet bend/relief/print, load/thermal dimensional, native/STEP/DXF/STL export and final ZIP/link/JavaScript checks pass. Native keeper/collar clearance is 2.165 mm; front M4 projection past nuts is 3.47 mm; tire overhang only 0.89 mm per side. UI endpoints were inspected with structure/covers toggled; viewer is left in nominal cutaway. One unattributed MutationObserver host-console error is recorded separately; no such code is present in the viewer source, and rendering/controls worked.

This is a checked digital prototype, not a physically qualified mechanism. Surrounding carrier/roof/swivel/linkage geometry and endpoints retain photo-derived assumptions; the old swivel-pad proxy partly conflicts with the reported clear interval and is conservatively retained as an obstacle. Rear mount is beyond it. Actual wobble/centering, grip, site travel/end switches and hot-duty/ASA creep remain physical checks. The old T6 supplier cart CM08B333/$99.44 is not a T7 quote; fresh supplier preview/quote is needed. No online cart change, purchase, remote push or new custom machined stock component.


## Site caliper measurements — 2026-10-23

Further readings: **5.34 mm** upper-jaw insertion gap and **126 mm** direct pulley OD. Nominal upper-jaw clearance is 2.165 mm, exceeding the 1 mm target by 1.165 mm. New radius would put the roller center at Y = −88.05 mm for unchanged 25.4 mm tire radius/0.35 mm compression, 1.3662 mm toward the pulley axis. User subsequently clarified the top-of-lower-leg height as **26.85 mm** below tube center and the **90 mm** distance as the start of clear rear tube, continuing about **12 inches** farther. Current rear clamp center is 46.69 mm inside that clear zone. Existing cap/swivel dimensions remain estimated; the approximate extension is not a precise cap datum. No native/export/cart changes.

Additional measurements: C-yoke strip width **16.51 mm** supersedes the earlier 30 mm estimate; bare rear tube **27 mm**; local outside envelope at the attached yoke **34.7 mm**; pulley edge to yoke center **25 mm**. Three further photo references/hashes added. Assuming the edge is the tube-side pulley face, the last converts to **36.81 mm behind the pulley midplane**, versus T6's 31 mm station; this interpretation remains conditional. The enlarged 34.7 mm hardware region is distinct from the 27 mm rear clamp patch. The prior U-bolt minimum inside-width screen leaves 0.9 mm nominal clearance over 27 mm; real seating and patch length remain unchecked. No geometry/export/cart change.

Measurement-only milestone: user reports 4.48 mm front lower-yoke thickness, 23.62 mm pulley overall width and 9.93 mm clear groove opening, supported by three photo references and hashes. These supersede earlier context assumptions. `research/site-measurements-2026-10-23/` records the values and reproducible nominal fit calculation. Yoke remains inside the prior 3–5 mm acceptance range; M4×20 nominal projection beyond the nut is 3.47 mm with the finishing washer included. Keeper separation must increase 0.48 mm. Nominal 25.4 mm tire overhang falls to 0.89 mm each side; wobble/alignment and actual contact remain physical checks. The groove measurement is separate from the subsequently supplied 5.34 mm jaw insertion gap.

No CAD regeneration, new export release or supplier cart change. T6 native SHA256 remains `1cd1d52622c8355c2dbab71cb1e31216213ce92d7c79b0e687744c80af9fe8aa`; its old nominal dimensions are explicitly flagged in the READMEs. Usable flat contact length, orthogonal tube diameter, pulley runout and swept site clearances remain unverified; revised geometry and suspension still need a fresh CAD check. Physical validation and heat commissioning status are unchanged.

## Rapid all cutaway history video — 2026-10-16

Added `output/design_history/cutaway/transom_evolution_cutaway.mp4`: 18 seconds, 16 stages, 881,925 bytes, silent 1080p H.264. One second per stage, three seconds on current T6. All covers hidden, fixed camera and scale unchanged from the preceding edit. Archived Q/R section meshes expose the machined bodies; camera-facing Rev M walls are hidden for visibility. Visualization changes only. Full decode, all source hashes, cover omission checks, 16 static frame comparisons and 44 unchanged native CAD hashes passed. New file uploaded privately to the same cloud Page and linked first; prior edits preserved. SHA256: `c39f5d4725c7fe2fc687214fd36aa1dda039e8da23d5b49a50c72abc67ebc909`. Physical validation status unchanged.

## Short fixed camera history video — 2026-10-16

Added `output/design_history/static/transom_design_evolution_static.mp4`: 44.396 seconds, 1,436,741 bytes, 17 stages, 1080p H.264/AAC. Camera target, angle and scale stay fixed across revisions; each chapter loops one static CAD rendering. Concise narration and hard cuts replace the long orbiting edit. Original videos preserved. New file uploaded to the same private cloud Page and linked first. SHA256: `73e834971463986de2123846abbaed82ee672400ad71a103d86e879443386eb8`. Full decode, all source hashes, 17 stationary frame comparisons and 44 unchanged native CAD hashes passed; all chapters reviewed on a contact sheet. No mechanical or control changes; physical validation status is unchanged.

## Phone delivery for design history video — 2026-10-16

Added a 1280×720 mobile MP4 (142.125 seconds, 8,303,004 bytes) with H.264 video, AAC narration, fast-start metadata and all 19 chapters. Full decode passed. SHA256: `f1eb0f626d2dcc66006ddf8f12f90350f3699318f76d4dc2537ebf61c97622da`.
Uploaded only this video to a new private Page in the user's account, with file access confirmed and the saved attachment link read back. Cloud Page: https://chatgpt.com/space/page_c823b72dfae08191bbdc5046b5efbf69 . Actual phone playback remains unobserved. This follow-up does not upload the repository or modify CAD, engineering validation, or the full-resolution master. Reproduction script and matching mobile MP4 are versioned locally.

## Narrated design-history video —2026-10-16

Branch:`codex/design-history-video`;milestone tag:`design-history-video-2026-10-16`.
A media-only milestone;no CAD regeneration or mechanical/control changes.
The rootREADME now points to current T6 and links the design-history artifact.

Created`output/design_history/transom_design_evolution.mp4`:142.105seconds,
1920×1080,H.264 at24fps,AAC narration,19 embedded chapters and19 English
WebVTT caption cues. Includes the original Rev A Git-tagged mesh,early B/C
packaging/site constraints,the D pivot correction,E offset belt,F direct
mount,G–I catalog/load-path work,J custom plates,K–L hybrid clamps,M/N
covered/integrated studies,O–P fabrication,Q machined housing,R2 stock hinge
and axle,S metal/ASA hybrid,and current T6 exterior/cutaway. Chapters group
some intermediate revisions;this is not a frame-by-frame history of every
small edit. Quote captions explicitly limit$99.44 to four custom metal parts,
before tax,with stock hardware,printing andelectronics additional.

Images are depth-tested renders of the actual saved CAD triangles with slow
camera orbits;no generated/morphed geometry or fabricated installation footage.
Models are fitted independently and identified on screen. Narration is local
synthetic speech using the installed macOS Samantha voice. Source storyboard,
renderer,build/verification scripts,transcript,contact sheet,poster,HTML player
and provenance manifest are versioned with the MP4. Native CAD remains
unchanged:all44FCStd hashes checked. First mesh comes directly from the
`rev-a-prototype` tag;all19 chapter source hashes verified.

Validated all chapters visually on a contact sheet and an actual encoded
cutaway frame;camera framing is checked across the orbit. Full video/audio
decode passed. Mean audio−17.9dBFS,peak−2.7dBFS;duration,codecs,resolution,
chapter starts and caption count checked. Local player HTTP and byte-range
seeking passed at`http://127.0.0.1:8786/`. File15,351,072bytes.
Video SHA256:`e091ed16c408e56d4ecef2c6a65069a82bd2f33fef05d5f279cdf35cbd1a4e58`.

The engineering validation/remaining physical measurements of T6 are unchanged;
this video documents design evolution,not physical qualification or construction.
Intermediates and temporary pilot renders remain local;no remote push or upload.

## Rev T6 — adjustable hinge mounts —2026-10-16

Branch:`codex/hinge-adjustment-t6`;milestone tag:`rev-t6-hinge-slots`.
Native SHA256:`1cd1d52622c8355c2dbab71cb1e31216213ce92d7c79b0e687744c80af9fe8aa`.
T5 native remains unchanged atSHA`7c990f112942358cae9b75479f58d43897bef9cff9df006cb5379ef2b9580e08`;all older milestones preserved. Git status was clean and this SHA was verified before creating the new revision;no native GUI edits were overwritten.

The user superseded hinge tapping with a request for assembly slop. Replaced four4.8mm round holes in the base and rear hanger with4.8x6.8mm rounded slots,parallel to the hinge pin. The stock hinge remains unmodified;M4x20 countersunk screws and M4 nuts remain,with four purchased9ODx4.3IDx0.8mm WF4SS washers bridging the slots. No hinge taps;two M4x0.7 cover taps remain. Materials,base reliefs/countersinks,nominal hardpoints,drive and printed geometry unchanged. Mechanical shopping is28 lines/57 pieces,$151.35 before shipping/tax;the four added washers cost$0.28 in the existing BelMetric basket.

Independent slot checks verify full-diameter screw clearance over±1mm hinge travel,minimum35.92mm² nominal washer backing and7.2502mm minimum nominal projection beyond hinge nuts. Complete-hinge translation±1mm along the pin passes nominal/release/site motion. An exploratory−1mm whole-chassis shift produced spring/coupler interference;its failing report is retained inresearch/whole_chassis_offset_failure.json. This is **not** an approved chassis adjustment:keep wheel/spring at the intended station and slide both hinge leaves together for mounting-pattern fit. Slots are tightened after setup,not left loose.

Native/STEP/four closed DXFs/closed print STLs,nominal and spring-slot-extreme motion,bend/print clearances,drive alignment,screw seats/engagement,load/heat screens,cover retention,sleeve fit and single-model browser checks passed with the same current native SHA. Matching sources,exports,packages and documentation are committed together. The current loopback viewer remains atport8784.

SendCutSend live configuration:five90-degree base bends,no relief waiver,four underside0.315/0.164/90-degree countersinks,two M4 cover taps,deburring;rear hanger93-degree bend. Exactly four quantity-one cart entries. New saved cart **CM08B333 — Transom opener T6 - adjustable hinge slots**;subtotal**$99.44**,FREE shipping displayed,before tax/final address validation. Prior saved cartC9756329 retained. No order/payment made. An initial automatic-review block concerned the hovered,disabled dimple-forming service;read-only screenshot/DOM inspection distinguished it from the supported selected bend before normal continuation.

Validation status:checked digital prototype and online supplier configuration,not physically proven. Remaining physical checks include actual yoke strip thickness/gap/contact,stock hinge pattern/head seating and clamp grip,received shaft/bearing and mounting-height fit,actual ASA print and heat/creep/duty behavior,and final conduit selection/hole fit. Manual M1 controls remain unchanged and attended hold-to-run. Supplier online configuration does not establish final manufacturing acceptance or an installed load/temperature rating.

## Rev T5 — supplier fit corrections —2026-10-16

Branch:`codex/sendcutsend-fit-t5`;milestone tag:`rev-t5-supplier-fit`.
Native SHA256:`7c990f112942358cae9b75479f58d43897bef9cff9df006cb5379ef2b9580e08`.
Preserves T3 nativeSHA`732438a3610ab24b79250b49ea6c21f2f6fc63083b58b1dde10045dcacfe3bbd` and all earlier milestones.
T4 common-aluminum experiment remains on hold and is not a released design.

Fixes the two supplier relief warnings at the rear ends of the floor/side bends.
The old check incorrectly credited along-bend setback;new rounded reliefs cross
5.5mm into the floor and6mm past the rear tangent,with1.5mm root radii.
Actual flat normal relief depth12.0914mm exceeds11.6078mm. Four floor seats use
SendCutSend0.315/0.164/90degree countersinks;nominal8.001mm major,4.1656mm minor,
1.9177mm depth. Other two4.8mm hinge holes stay plain;two cover holes remain
M4 taps. Same stock screws,53 pieces/27 lines,materials,other three sheet part
profiles,ASA geometry and mount hardpoints. The stock sleeve native label now
identifies McMaster92871A063 instead of the former RAF reference.

Verified:old geometry fails the targeted relief/preset regression;T5 passes.
Matching native/STEP/DXF and closed STL checks;nominal and release/site sweeps
at both spring slot extremes;shaft seats/axes,head seats,cover removal/tool
access,screw stacks,print/bend clearances,load/thermal screens,BOM/package/link
consistency and single-model browser controls. Net rear bend width44.3004mm
is used in the gross load screen (120.36MPa comparison demand,not a certified
hot allowable). Minimum bearing engagement3.4427mm gives4.20 full M4 pitch
turns after0.5mm entry allowance;this explicitly replaces the former arbitrary
3.5mm engagement screen,not a manufacturer pullout rating.

Live SendCutSend configuration verified:five90degree bends with no relief
warnings or waiver;four floor underside countersinks,two M4x0.7 taps,deburring.
Inside-mouth preview was compared with the opposite face,then the final
underside direction restored and checked. Saved cartC9756329,"Transom opener
T5 - corrected base":base$69.60 andfour-part subtotal$99.36,free shipping shown,
before tax/final address validation. Three small parts remain original cart
items. Uploaded corrected STEP matches packaged STEP exactly. No purchase,
supplier-support message,or remote push. Current single-model viewer remains
atport8784;prior models are preserved in Git rather than displayed alongside.

Not a physical mechanism qualification or final supplier manufacturing review.
Actual site/yoke/tube/pulley fit,purchased mounting patterns/thread capacity,
traction,ASA fit/creep andmotor/tire/bearing hot-duty qualification remain
receipt/commissioning checks. Manual M1 remains attended hold-to-run without
automatic jam/thermal cutoff. Material changes were not bundled into this fix.

## Single current-model viewer —2026-10-16

Branch:`codex/single-model-view`. User requests only one model on screen.
Current review URL retains its path but now shows one full-width T3 model,
with covers,structure,camera and motion controls. Generator/checker updated
so regeneration retains the single view. Previous native models,tags and
archived review files remain in Git;no CAD,parts or fabrication changes.
Browser validates one current-model frame,no prior-model frame,controls and
rendering. Existing native/export/fit reports remain valid for unchanged CAD.

## T3.1 sleeve procurement and materials review —2026-10-16

Branch:`codex/materials-review-t3`. Purchasing-only update;no geometry changes.
Frozen T3 nativeSHA256 remains`732438a3610ab24b79250b49ea6c21f2f6fc63083b58b1dde10045dcacfe3bbd`.
H11 is McMaster92871A063,20×8×5.3mm18-8 stainless,$3.84each,instead of
MouserRAF M0609-5-SS,$2.42. Exact nominal geometry is unchanged;the native
reference retains the original RAF identification and the H11 purchasing
override is explicit. Published length/OD±0.13mm,bore+0.3/-0mm checked against
native geometry,M5 bolt and spring through20–70°C dimensional sensitivities.
No actual part measured or hot-life rating inferred. Current BOM/CSV/HTML,
shopping pointer and packages updated;stock subtotal$151.07 before shipping/
tax/fabrication,53pieces/27lines. No separate Mouser mechanical order. Part
premium$1.42;delivered savings depend on checkout. No purchase or upload.

Materials review identifies the3.175mm304 rear hanger as the best candidate
for4.7498mm5052-H32 sharing the base stock. Same-planform estimate90→46g
and flat-strip EI approximately1.17× using representative properties;requires
new bend/fit/load checks and quote before adoption. Blanket base reduction
fails the inherited plate/countersink screens.2.4mm broad ASA panels could
reduce local panel material20percent,but halve their bending stiffness;
retain3mm seam/fastener regions and validate ribs/hot fit before adopting.
These material proposals are documented,not applied to released fabrication
files. Supplier preflight,site/printed/purchased fit and hot traction/duty
qualifications remain as recorded for T3.

## Rev T3 two top enclosure screws — 2026-10-16

Branch:`codex/top-cover-rev-t3`;milestone tag:`rev-t3-top-cover`.
User requests two top screws through the printed enclosure into the metal body,
with a solid bottom and no underside cover fasteners. Complete matched revision
under`revisions/rev-t3-top-cover/`;T2 and earlier milestones remain unchanged.

Two M4×12 DIN7991 screws and WFNSH4SS washers pass through stock5mm sleeves
into two M4×0.7 tapped5052 return ledges. No enclosure captive nuts,lower
retaining arms or underside fixings. Both printed parts become lateral
clamshell halves;local top half-laps cross both fixing points and a14mm-wide
bottom half-lap preserves a solid3mm bottom with an overlapping seam. The split
passes through the spring,wheel,hinge and conduit openings so the halves can
separate sideways without disturbing the drivetrain or suspension. The first
uncommitted lower-ear candidate failed removal and was replaced before release.

Top screws X=-19,Z=-142/-73.5;rear return Z=-147..-117,front -79..-36. Both
ledge undersidesY=-64. Screw/washer/5mm sleeve close in metal;4.5mm nominal
thread engagement and1.3mm printed-tab float. SCS lists M4×0.7 sheet tapping
with3.41mm prep holes;checkout tapping/bend sequence remains supplier preflight.
Rear hanger obstructs a long straight driver;an18mm-short-leg/50mm-arm2.5mm
hex L-key approach with2mm envelope radius is checked. Four floor drive
countersinks and common motor/bearing floor datum remain unchanged.

53 required stock pieces versus T2's61;27 purchase lines versus26. Listed
stock$149.65 versus$149.39,excluding shipping/tax/custom fabrication. New5mm
spacer pack joins existing goBILDA basket;existing12mm screw size is reused.
Five base bends instead of four,plus two taps and four retained countersinks,
are unquoted. Four custom sheet pieces total449.43g;two ASA parts207.36g
nominal solid-model mass. Footprint86.5×204.5mm unchanged;solid floor adds
1.75mm depth. No overall fabrication-cost saving is claimed.

Final nativeSHA256:`732438a3610ab24b79250b49ea6c21f2f6fc63083b58b1dde10045dcacfe3bbd`.
101 valid native features/471 matching assembly solids;four individual
quote/finished/flatSTEP and closed DXF reconstructions,two closed print pairs
and print orientation/build bounds pass root export verification.2,846 nominal
pair checks,13 release/36 site poses and both spring-slot ends pass without
unclassified collisions. Both printed halves pass sampled0–100mm lateral
removal with top screws/washers/sleeves removed;84 bottom material witnesses,
lap capture,metal seats,short L-key access and conservative printed float
budget pass. Five catalog washer seat checks,four recessed floor heads,
purchased mount/thread witnesses and nominal shaft axes pass.5,760 static
load cases and dimensional heat/fastener screens pass. Browser covers/site/
motion controls rendered and inspected;BOM arithmetic/quantities,49 local
links and matching package bytes checked. Sources,exports,BOM,review,checks
and print/fabrication instructions saved together. No purchase,upload or push.

Still physical:existing tube/yoke/pulley/structure dimensions and motion,
conduit system sourcing,actual purchased grip/thread/height/washer fit,
calibrated print lap/shrinkage/service clearance,real mass/CG/traction and
motor/tire/bearing hot duty. Supplier bend/tap/countersink acceptance and price
are not established by CAD.150°F remains a design target,not a tested device
rating. Low-load tapped cover threads require gentle seating/inspection.
Manual M1 remains attended hold-to-run with normal endpoint limits;automatic
jam/thermal protection and smart controls remain deferred.

## Rev T2 countersunk assembly hardware — 2026-10-16

Branch:`codex/countersunk-rev-t2`. User requests countersunk screws. Preserves
T1,T,S2 and earlier native milestones/tags. New complete candidate under
`revisions/rev-t2-countersunk/`:native/source,assembly STEP,four sheet STEP/DXF
parts,two ASA parts,matching ZIPs,exact priced BOM and T1/T2 interactive review.

All15 added metric screws now DIN7991 socket flat heads:12 M4×20,2 M4×12
bearing and1 M5×70 spring adjuster. Four factory-compatible wheel screws and
purchased clamp/set screws retain their specified head styles. Four underside
base countersinks replace motor/bearing socket heads and flat washers. Their
8.2mm major diameters initially failed half-die clearance at the right side;
right flange moved1.5mm outward. Guard width86→86.5mm retains3mm wall and1mm
nominal right metal/guard gap. Both motor/bearing axes and stock floor mounting
remain unchanged. No front bearing flange or precision bore reintroduced.

Six stock WFNSH4SS solid finish washers seat jaw/shell/lid heads;one WFNSH5SS
seats the slotted spring-adjuster head. No tapered seat cut in ASA or slot.
Finishing rims are raised,not flush everywhere. Lid captive nuts/pockets move
2.5mm upward to preserve20mm screw engagement. Shell metal limiter stack and
0.7mm nominal plastic float remain. All exact screws are verified full thread.
Part count stays61 required pieces/26 purchase lines;stock subtotal$149.39,
$1.65 aboveT1,before shipping/tax/custom fabrication. New hardware joins existing
BelMetric basket. Four countersink operations are unquoted additional work.
Custom metal429.62g. No order,upload,push or remote repository created.

SendCutSend's current instructions require minor holes only in uploaded files.
S01 quote STEP/DXF retain4.8mm minor holes;configure four90°countersinks from
below,8.2mm major/1.7mm nominal depth. Finished-reference STEP/native retain
actual countersinks. Export verifier independently reconstructs the material
removed for countersinks and distinguishes quote from finished geometry.
Actual default hole resizing and job direction/dimensions need supplier preview
acceptance;do not silently accept a different bore/head/depth.

Current native SHA256
`4fcc478033dd77dcf59e984f56eca8e378a3719ed549822dad39fcd2682cb3d4`:
109 valid native features/479 assembly solids;four independent DXF reconstructions,
quote/finished STEP/native consistency and two closed print pairs pass.3,472
nominal changed-part pair checks,13 release/36 site poses plus both slot ends
(each4 release/12 site poses) pass with no checked interference. Four stock
mount foot seats/nominal shaft axes and thread-core witnesses pass. All seven
catalog finishing-washer backs/head planes checked separately for placement
and interference;four drive heads sit0.1mm recessed. Supplier washer CAD cup
angles differ from its textual90°seat description;nominal rim seating only is
verified,not contact area/preload. Actual selected head seating remains receipt
verification,not an invented supplier tolerance rating.5,760 correlated static
cases,gross load/heat screens and screw stacks (including±0.381mm countersink
depth budget) pass. Final countersink major/tool margins,print bounds and metal/
guard clearance screened. Browser controls/render inspected;BOM quantities,
local links and package bytes checked against final sources. T1 native SHA
`396afd18238a0f63dcff1891b5c5c7d90be2ad7cd5b32a99b5a519e5155d8dc7`
and older T/S2 hashes remain unchanged.

Physical/supplier checks remain explicit:existing site/yoke/tube/pulley motion,
conduit system sourcing,bend/countersink sequence and quote acceptance,actual
heads/threads/clamp grip,mount height/flatness,washer contact,hinge combined hot
life,printed fit/creep,traction and motor/tire hot duty. CAD is not a physically
proven installation or hot-service qualification. Manual M1 remains attended
hold-to-run with normal endpoint limits;automatic jam/thermal protection and
smart-home control remain deferred.

## Rev T1 stock bearing on flat base — 2026-10-16

Branch:`codex/floor-bearing-rev-t1`. User directs removal of T's front bearing
bend and restoration of stock base mounting. Preserves T native SHA256
`dae725f36e6ebe69c0c5f1e7c20b15b1f1c8bd0f4a864fe33ef62ba869082274`
and S2 native/tags unchanged. New self-contained candidate at
`revisions/rev-t1-floor-bearing/`,including native/source,assembly STEP,four
sheet STEP/DXFs,two ASA parts,matching ZIPs,BOM and T/T1 interactive review.

Purchased1400-0032-0032 clamp,two3mm spacers and two M4×14 floor screws replace
the face-mounted cartridge attachment. Bearing24+3mm and motor17+10mm height
stacks both reference the same flat floor. No front bend sets the bearing axis;
T's bend-fitting procedure is superseded for T1. Front wall/shaft hole and both
countersinks are removed. S01 has four bends;floor/low rails end atZ=-18 behind
the tire. Smaller30mm stock hinge,common nuts/two washer sizes,two-screw lid
and metal shell limiters remain. Motor/coupling return2mm forward,rear axle
spacer6→4mm;coupling grips12.5mm motor/11mm axle with1.5mm end gap.60mm axle
and0.15mm nominal rear inner-race clearance remain. No custom-machined parts.

Hardware:8 M4×20 socket,2 M4×14 socket,4 M4×20 countersunk hinge,1 M5×70 spring,
4 OEM6-32 wheel screws. The shorter bearing screws prevent blind-hole bottoming
without adding under-head spacer towers.26 stock purchase rows/61 required
pieces versus T23/56 and S232/65,excluding consumable/pack/factory internals.
Stock subtotal$147.74 versus T$137.28;additional parts join existing vendor
baskets. Custom metal425.99g versus T400.28g and S2495.42g. No delivered or
fabrication-cost saving is asserted;sheet/print work remains unquoted.

Current native SHA256
`396afd18238a0f63dcff1891b5c5c7d90be2ad7cd5b32a99b5a519e5155d8dc7`:
109 valid native features;matching assembly solids and four independently
reconstructed DXFs/STEP profiles,two closed print pairs.3,463 nominal changed
part pairs,13 release and36 site poses pass;both slot ends each add4 release
and12 site poses,also passing. Stock shaft bores and both mount thread-core
witnesses pass. Actual stock foot faces meet spacer tops within0.000007mm CAD
roundoff;shaft axes parallel with0.000011mm offset. These are nominal CAD
checks,not manufactured tolerance guarantees.5,760 correlated static cases,
gross base/spring-seat screens,screw insertion budgets and heat-expansion
screens pass within stated assumptions. UI controls/rendering,package byte
matching,BOM quantities and local links checked. Root export verifier recognizes
T1. Current-model SHA links all numerical reports to this native file.

Unresolved physical/supplier checks remain:existing yoke/tube/pulley/site motion,
obtainable conduit/fitting stack,bend sequence/tool access and quote acceptance,
purchased mounting-height/flatness/thread/grip,stock clamp rocking/cartridge grip,
hinge combined wrench/hot life,print fit/creep,traction and motor/tire hot duty.
Mounts may need ordinary assembly adjustment/shims;no precision sheet bore or
tighter bend-angle tolerance is requested. No physical hot/load test,supplier
acceptance,order,upload,push or remote repository is claimed. Manual M1 controls
remain attended hold-to-run with endpoint limits;automatic jam/thermal cutoffs
and smart-home control are deferred.

## Rev T manual fitting accepted — 2026-10-16

User accepts a small manual bend correction if needed. Retain the integral
front bearing flange and standardized BOM; no geometry/native/export changes.
Supersedes the preceding alignment-only fabrication hold with an explicit
assembly fitting requirement. Audit now explains supported, unloaded correction,
separate position/height adjustment, shaft grip/endplay checks and uncoupled/
powered baseline checks. Published bend limits and calculated errors are
unchanged; production alignment and physical validation remain unproven.
Supplier preflight and existing site/thermal/traction checks still apply.
Updated guide/ZIP/purchasing pointer and reproducible audit status together.

## Rev T bend-alignment status correction — 2026-10-16

Documentation/audit only; native/source geometry and manufacturing profiles
unchanged at SHA256 `dae725f36e6ebe69c0c5f1e7c20b15b1f1c8bd0f4a864fe33ef62ba869082274`.
New front face-mount depends on formed-flange angle relative to floor-mounted
motor. Published ±1° bends create up to0.353mm angle-only shaft-line offset at
the coupling rear;coupling numerical misalignment limits are unpublished.
Countersunk bearing screws and round motor floor holes provide no controlled
height/pitch adjustment. Previous nominal/load/export checks did not establish
this production alignment. T base is held before fabrication;upload guide,
packaged guide and purchasing pointer now state that hold. Recommended next
geometry correction uses a stock floor bearing clamp on the motor's floor
datum. That correction is not yet implemented. Added reproducible calculation,
linked audit and numeric report;no new physical measurement or supplier approval.

## Rev T standardized hardware and direct bearing flange — 2026-10-16

Branch: `codex/standard-hardware-rev-t`. Preserves S2 native/source/exports,
previous milestone tags and manual M1 controls. New complete candidate under
`revisions/rev-t-standardized/` includes native FreeCAD, source, assembly STEP,
four cut/formed STEP and DXF parts, both ASA STEP/STLs, quote/print ZIPs,
priced mechanical BOM, assembly/printing instructions and synchronized S2/T
interactive comparison. Root export verifier extended to recognize T.

Replaces the separate bearing-cartridge clamp and two3mm floor spacers with
an integral front flange. Adds a fifth90°base bend and two ordinary countersinks
for factory M4 face threads. Floor ends behind the wheel. Cartridge,stock60mm
axle and motor remain;motor/coupler shift2mm rear,stock rear spacer changes
4→6mm,axle coupling grip11→9mm and shaft-end gap1.5→3.5mm. Stock30mm GN237
hinge replaces50mm;its3mm pin remains factory-made. Matching rear sheets change
with the hinge axis4mm lower and0.2mm rearward. Two diagonal lid screws replace
four. Spring bottom washer,adjusting nut and stop are fixed to the draw-bolt
in the release-motion metadata rather than incorrectly moving with the body.

Purchased assembly hardware:8 M4×20 socket screws,6 M4×20 countersunk screws
(hinge/bearing),one M5×70 draw-bolt and four retained OEM6-32 wheel screws.
Twelve identical M4 plain nuts include two shell metal limiters;two identical
M5 all-metal locknuts replace separate adjuster/jam variants. Two washer sizes
remain. This is two main metric sizes plus head/OEM exceptions,not literally
two total screw SKUs. Stock mechanical purchase variety32→23;required pieces
65→56 excluding threadlocker,pack spares and factory internals. Stock outlay
$154.98→$137.28 before delivery/tax. Custom sheet mass495.42→400.28g (~19%).
Cover envelope remains204.5×86mm. Extra bend/countersink pricing is unquoted;
no delivered/project-cost saving is certified. Hinge marketplace fulfillment
still ships separately. No order,upload,push or remote repository created.

Verified against final native SHA256
`dae725f36e6ebe69c0c5f1e7c20b15b1f1c8bd0f4a864fe33ef62ba869082274`:
104 valid native features,473 assembly solids,four independent DXF/profile
reconstructions and both closed print meshes agree with STEP/native geometry.
3,078 nominal changed-part pair checks,13 release samples and36 site/release
poses pass. Both spring-slot extremes add four release and12 site poses each,
also passing. Coupling bore-wall checks exclude identified supplier screw-tip
solids as intentional clamping contacts.5,760 correlated static equilibrium
cases,screw-stack/thermal-dimension screens and bend-tool clearance checks
(including countersink majors) pass within stated assumptions. Browser covers,
camera and site/motion controls checked;rendered comparison visually inspected.
Current BOM quantities match native metadata,packages match their source files,
and48 local document/review links resolve. S2 native hash unchanged.

Unresolved physical/supplier items remain explicit:existing yoke/tube/pulley
measurements and actual site motion,obtainable rear conduit/fitting stack,
five-bend sequencing/countersink configuration and quote acceptance,purchased
thread/head dimensions and9mm coupling torque grip,hinge combined wrench/hot
life,print shrinkage/two-screw lid behavior,traction/grip,motor/tire duty and
hot operation. Static gross-section screens are not FEA or fatigue approval.
M1 remains attended hold-to-run with normal endpoints;no automatic jam/thermal
cutoff. This is a checked digital design candidate,not a physically proven
installation or supplier-approved fabrication release.

## S2 pre-order measurement worksheet — 2026-10-16

Branch: `codex/manual-first`. Documentation only; no CAD/source/export changes.
Adds `revisions/rev-s2-rear-entry/PREORDER_MEASUREMENTS.md` and a link from the
upload guide. Separates six existing-opener/site checks from purchased-part
bench checks and supplier bend acceptance. Carries forward confirmed 30 mm
yoke width, 22.225 mm pulley width and 86 mm tube circumference; distinguishes
the assumed strip/gap/stations and inferred pulley OD. Uses the current stock
U-bolt, shaft and hinge rather than superseded precision pivots or clamp studs.
Flags the unresolved obtainable rear conduit fitting stack before ordering its
hole, and the larger manual M1 limit switches before endpoint-bracket selection.
No new physical measurements, hot tests or fabrication approval are claimed.
Local links, numeric values against current parameters/BOM and preserved native
hash checked; manufacturing files remain at S2, unchanged.

## Manual M1 hold-to-run electrical release — 2026-10-16

Branch: `codex/manual-first`. Electrical documentation milestone, no geometry
regeneration. User chose hold Open/Close with release to stop and deferred smart
home control. Files: `controls/manual-m1/`; current purchasing pointer updated.

Replaces phase-one H-bridge/logic purchases with a spring-return DPDT motor-power
switch, two prewired power-rated NC end switches and two directionally oriented
bypass diodes. Includes bidirectional motor TVS, X7R capacitor, inline wiring
fuse, matching 2.1 mm jack and cool-located 12 V wall supply. Delivers exact
14-line vendor-consolidated BOM, CSV/JSON, 25-connection netlist, terminal-level
SVG and interactive review, build/commissioning guide and source distinctions.
Public electrical starter allowance $105.18 before shipping/tax, or $83.23
without purchased wall box; 94131. Motor/mechanics remain separate. Old smart
controller files and purchasing reconciliation remain intact; no purchase,
supplier upload, remote repository or push.

Validation: all 12 selector/end-switch states satisfy required direction,
endpoint inhibition and reverse retreat, with no modeled direct supply short.
Lug-net mapping agrees with manufacturer DP4 function; diode fault cases show
why the circuit is not single-fault tolerant. BOM arithmetic and local links,
CSV/JSON/review consistency and schematic XML checked. Local browser review
passes all 12 UI states with no page errors or desktop/mobile page overflow;
rendered schematic visually inspected. No physical build is claimed. Native S2 hash remains
`11aea12f1476f9e9d15048a8c76205a3fe77f42547c0aeb5decc28df86f13f41`;
native model/source/exports and existing milestone tags are unchanged.

Scope limits: attended operation; no automatic jam/current/time/thermal cutoff
or power-return interlock. The 2 A fuse does not trip a 1.6 A stalled motor.
Switch DC ratings are resistive, not a qualified DC motor-load lifetime.
Field endpoint brackets/flags, actual route/cable protection/strain relief and
wall fixing quantities require installation measurements. Larger selected power
limits are not newly modeled. Prior motor/tire hot-duty qualification remains
open; component temperature ranges and cool supply placement do not certify a
150°F installed mechanism. M1 is a complete circuit/build document for the
manual stage, not physical installation or unattended-operation approval.

## Rev S2 procurement reconciliation — 2026-10-16

Branch: `codex/final-procurement-s2`. Documentation/purchasing milestone;
no new geometry release. Files: `procurement/2026-10-16/`.

Reconciles all82 released S2 BOM IDs into an85-row priced ledger, adding the
previously omitted IEC-C13 AC cord, one shared white ASA spool and an explicitly
unpriced controller-completion row. Includes vendor-grouped Markdown/HTML buying
lists, CSV/JSON, public exact-variant/configurator price evidence, sourcing notes,
reproducible generators and a targeted verifier. Delivery ZIP94131. Selected
stock mechanical purchases total$154.98 before delivery/tax; all currently priced
lines total$603.06, including deferred controls, cable-length budgets, unavailable
items and a whole ASA spool. The latter is NOT a complete project quotation.

Consolidates exact goBILDA drivetrain/spacer SKUs into one cart; AndyMark wheel/Nub
into one; McMaster spring/screws/threadlocker into one; metric hardware into one
small-quantity BelMetric basket. Records exact standard-fastener purchasing
alternatives and receipt checks. Corrects misleading spacer title interpretation,
configured hinge price, resistor manufacturer, pack quantities and wire cut-length
versus reel accounting. No stock/price checkout guarantees or globally cheapest
delivered-total claim. No purchases, supplier messages/uploads or remote push.

Verified: all82 original IDs present exactly once;85 ledger rows agree across
CSV/JSON/Markdown/HTML;32 stock mechanical rows priced; decimal line/pack arithmetic,
key SKUs/quantity breaks, explicit unavailable/unquoted items and local file links
pass. Native S2 SHA256 remains
`11aea12f1476f9e9d15048a8c76205a3fe77f42547c0aeb5decc28df86f13f41`.
Native/source/exports and existing milestone tags remain unchanged. This is a
document check, not a rerun or extension of CAD/thermal/structural qualification.

Unresolved purchasing/engineering scope is now explicit: S2 sheet-metal quotes
and supplier bend/preflight approval; print labor/capability and physical hot-life;
actual endpoint bracket/flag positions and cable lengths; discontinued conduit
cut-length listing and unverified small-quantity US tube/nut/seal sources; nonstocked
glands, heat-shrink and watchdog availability; completed control schematic,
support passives/adapters/PCB/terminations/layout and embedded commissioning;
actual shipping, tax and tariffs. Existing physical tube/yoke/grip/runout/traction,
load, service-loop and hot-operation acceptance checks still apply. A reconciled
priced BOM is not a fabrication-approved or physically proven complete mechanism.

## Rev S2 rear conduit entry correction — 2026-10-15

Branch: `codex/rear-entry-rev-s2`; milestone: `rev-s2-rear-entry`.
Files: `revisions/rev-s2-rear-entry/`. Native SHA256
`11aea12f1476f9e9d15048a8c76205a3fe77f42547c0aeb5decc28df86f13f41`.
S1 native remains `ce977b6e3023adc5a27a7de9fa0727e3467c3ae0a5fd59e579bea64ced73ea71`;
S and all earlier milestones are preserved.

Corrects the single conduit fitting from the wheel end to the rear hinge
end. The existing stock HG13-S-M16 fitting seats against the 4.7498mm metal
rear flange at X=-16,Y=-94,Z=-165.5,through a 16.5mm laser-cut hole.
The ASA shell has a 27mm clearance opening around the 24mm fitting body;
the former front opening is closed. A 1.5mm stock seal and defined 3.5mm
locknut leave 1.2502mm nominal thread projection. No new purchased parts,
custom brackets or CNC features. The 6mm spring slot and its lock remain.

Wire routing is checked as a 7mm bundle with two opposite 30-degree R21mm
arcs around the motor rear corner. Ten maximum-OD Alpha3051 wires fit a
3/4/3 hex packing within 6.5024mm. Manufacturer specifies 10× wire diameter
minimum bend radius (16.256mm at maximum OD); the conservative innermost
wire's inside radius in this guide is at least 16.6872mm. This is the short
internal wire route,not the external conduit bend. Fit the shell and entry
and route wires before installing the motor. Shell removal requires
supporting/withdrawing the rear fitting with service slack;do not force
the closed shell opening past a fitted connector.

Delivered: updated native/assembly STEP, four sheet-metal STEP/DXF pairs,
base flat STEP, two printable STEP/four STL meshes, updated SendCutSend and
ASA ZIPs,82-row BOM, revised assembly/printing instructions, source and
verification reports,and synchronized S1/S2 interactive comparison with
rear view and covered/exposed screenshots.

Verified:113 valid native components and483 matching assembly STEP solids.
Four DXFs independently reconstructed;the modified base flat reference
matches. Both print STEP pairs and four closed STL meshes pass. At each
spring slot position -59,-56,-53mm,3,664 nominal part pairs,13 release
poses and36 site/linkage poses have no checked unintended overlap. Rear
entry regression verifies rear-facing position,clear metal/print openings,
closed former front port,thread projection and the conservative wire-route
clearance through13 release poses. Bend-tool clearances pass including
new rear hole. Existing5,760 static cases remain;the rear port net-section
K2 comparison is122.5MPa against the stated150MPa comparison. This is a
net ligament screen,not FEA/local hole fatigue or supplier hot allowables.
Package,local-link and JavaScript checks pass against this exact native.
Actual browser CAD views inspected covered and at maximum release.

Physical status remains an uncommissioned digital prototype. No supplier
acceptance,new quote,wire routing/maintenance demonstration,clamp grip,
printed hot-life,thermal cycling or actual operating proof. Site geometry
and stock receipt dimensions remain as recorded in Rev S/S1. External
conduit flex/restoring force and real termination access require physical
commissioning. No purchases,uploads or remote push.

## Rev S1 slotted spring mount — 2026-10-15

Branch: `codex/slotted-spring-rev-s1`; milestone: `rev-s1-slotted-spring`.
Preserves Rev S native SHA256
`dd35c6aa6b8cbef645ecbe080eeae3504dbdda28391f2aeeff5755238a666044`
and all previous milestone files/tags. New files are under
`revisions/rev-s1-slotted-spring/`; native SHA256
`ce977b6e3023adc5a27a7de9fa0727e3467c3ae0a5fd59e579bea64ced73ea71`.

Replaces the front jaw's round draw-bolt hole with a 5.5 × 11.5mm capsule
slot: 6mm bolt-center adjustment along the tube, Z=-59 to -53mm, X=-18mm.
Matching clearance slots are 8.5 × 14.5mm in the metal spring shelf and
9.5 × 15.5mm in the printed lid. Two purchased M5 5.3×10×1mm washers and
one M5 thin jam nut lock the selected position to the jaw. The existing
lower nut still independently sets spring preload. The stock M5×70 bolt
moves upward 1mm for the top washer, retaining about 4.1mm projection below
the lower nut. Washers stay within the front plate at both endpoints, with
1mm nominal rear-edge margin. Adjust only while supported/unloaded.

Delivered: native FreeCAD, assembly and individual sheet/print STEP,
matching DXF and STL exports, updated SendCutSend/ASA ZIPs, 82-row linked
BOM, assembly notes, reproducible source/checkers and interactive S/S1
comparison plus actual-mesh close-up of the original and slotted jaw.

Verified: 113 valid native components, 483 matching assembly STEP solids,
four sheet STEP pairs/four independently reconstructed DXFs, matching base
flat reference, two printed STEP pairs/four closed STL meshes. At each of
Z=-59,-56,-53: 3,664 nominal changed-part pair checks, 13 release poses and
36 site/linkage poses pass without checked unintended overlap. 773 stock
bore witnesses and 60 mounting core witnesses pass per setting. Bend-tool,
print-volume and 5,760 correlated static cases pass their stated screens;
the front plate gross K2 comparison uses a reduced 19mm net effective width
and yields 170.3MPa against the stated 200MPa comparison. Temperature
sensitivity remains 20/50/65.56/70°C; no new material temperature rating is
claimed. 64 local links, six JavaScript blocks and both ZIPs pass delivery
verification. Browser close-up and uncovered maximum-release assembly were
visually inspected.

Physical status: digital prototype, not a proven mechanism. Existing
photo-derived site dimensions, clamp condition/grip, actual stock tolerances,
washer/nut receipt dimensions, supplier bend sequence, print fit/hot creep,
traction and operating/hot commissioning remain unmeasured or unperformed
as recorded in Rev S. Slot locking friction, wear and fatigue have not been
physically tested. No supplier upload, order, remote push or price claim.

## Rev S metal base and printed ASA enclosure — 2026-10-15

Branch: `codex/asa-shell-rev-s`; milestone: `rev-s-hybrid-asa`. Preserves R2
and all earlier native models and tags. Replaces the CNC enclosure body and
lid with a 0.187-inch 5052-H32 formed base, a printed ASA shell and a printed
ASA lid. The motor and stock bearing mount remain on the metal floor using
purchased spacers. An integral metal return carries the compression spring;
the stock rear hinge bolts to the metal rear flange. Covers can be removed
without dismantling the drivetrain or releasing its spring seat. No custom
CNC parts remain. Four sheet-metal pieces remain, including the rear hanger
and two load-carrying front jaw plates; purchased clamps and hardware remain
metal. One conduit entry moves to the printed front wall below the tire.

Delivered under `revisions/rev-s-hybrid/`: native FreeCAD, matching assembly
STEP, four individual formed/flat sheet STEP and DXF files, two printable
STEP/STL parts with print orientations, separate SendCutSend and ASA ZIPs,
80-row linked BOM, assembly/printing instructions, generators, calculations,
verification reports and interactive R2/S comparison with covered/exposed
previews. The base uses SCS's 0.187-inch 5052 bend radius/K factor; the rear
hanger now uses the published 0.125-inch 304 radius/K factor instead of R2's
provisional development. New front jaw/spring coordinates must be used
together. Supplier bend sequence and quote have not been accepted/obtained.
The user-reported $760 R2 machining quote is recorded; no new price is claimed.

Verified: 110 valid native components / 480 matching STEP solids; four
sheet-metal STEP pairs and four closed DXF contours; independent base flat
STEP reconstruction; two matching printed STEP pairs and four closed STL
meshes (assembly and print orientations). 3,394 nominal changed-part pair
checks, 13 release poses and 36 site/linkage poses have no checked unintended
collision. Stock shaft interfaces use 773 bore witnesses; 60 additional
mounting-hole core witnesses include 0.5 mm screw-tip reserve. Bend-tool hole
clearance, minimum flanges and corner relief screens pass. Shell is about
86 × 204.5 × 67.4 mm in print orientation; lid about 20 × 204.5 × 86 mm.
Both nominal meshes fit a 220 × 220 × 250 mm build volume; at most 7 mm brim
along the long ends fits a nominal 220 mm bed. Actual usable bed must agree.

The 1,920 correlated static cases and 20/50/65.56/70°C dimensional screens
pass their stated comparisons. Base rear-bend K2 gross comparison is 99.0 MPa,
base low-U section 22.6 MPa, and spring shelf 81.6 MPa; idealized differential
twist over the 56.15 mm mount spacing is at most 0.163°. These are demand/
gross-section screens, not FEA, fatigue or supplier hot allowables. Custom
metal is 499.1 g and ASA solid-volume estimate 160.1 g, totaling about 659.2 g
versus R2's 779.2 g custom metal; this is not complete assembly weight.
Thermal shell slots and metal compression limiters keep expansion and screw
preload out of the plastic load path. The four small lid nuts are captive
stock hardware. Source syntax, four browser scripts, 39 local links, BOM
counts and ZIP contents match; interactive cover toggle and full-travel
structure view were visually inspected.

Unresolved physical items: friend's printer/ASA formulation and actual print
dimensions/quality, supplier bend preflight, received stock-part/thread and
old-site fit, clamp grip, tire runout/traction, true travel/endpoints, conduit
restoring force, and representative hot operation. 150°F/65.56°C is a design
target, not a proven continuous-service rating for the print, motor, bearing
grease or complete mechanism. The printed shell changes heat dissipation;
motor-case sensing/cutoff and commissioning remain necessary. Controls retain
the separate shaded wall design and are not a newly fabricated PCB. No
supplier uploads, orders or remote pushes were made.

Native SHA256: `dd35c6aa6b8cbef645ecbe080eeae3504dbdda28391f2aeeff5755238a666044`.
R2 native remains `4bb246228ad80578da1b9223ad7ed58a4131618e509fac5298c7af8d46df62f3`.

## Rev R2 — finished stock axle — 2026-10-15

Branch `codex/r2-stock-shaft`;tag `rev-r2-stock-shaft`. The user selected an
ordinary stock axle and explicitly said a certified high-strength part was
unnecessary for this build. New files live in `revisions/rev-r2-stock-shaft/`.
R1 remains unchanged in its folder and at `rev-r1-external-hanger`;no native
GUI edits were overwritten. No purchase, supplier upload or push.

Replaces custom R06 with purchased goBILDA2101-0006-0060,6mm stainless
D-shaft,60mm long,listed$3.39 before shipping/tax on2026-10-15. Uses the
unchanged official supplier STEP,archived with hashes. Its full-length flat
fits the existing D-bore Nub;the manufacturer explicitly supports this shaft
family in the retained1614-0016-0006 cartridge. No cutting,turning,grinding,
custom flat,heat treatment or bearing adhesive. Removes641 and its activator
from the BOM. Front Nub/2mm spacer and rear coupling/4mm spacer capture the
assembly with0.15mm nominal cold axial freedom. Coupling engagement11mm,
Nub engagement10mm and motor-shaft gap1.5mm are retained.

Only the body and cover now require CNC machining. Five custom pieces remain:
two machined parts,two flat jaws and one bent hanger. R06 is absent from the
five-part fabrication manifest and ZIP;the stock shaft is a linked purchased
BOM item. Native assembly,source/parameters,STEP,three DXFs,77-row BOM/CSV,
manufacturing package,stock-shaft note and interactive review are synchronized.
The housing and suspension geometry are unchanged from R1.

Native SHA256 `4bb246228ad80578da1b9223ad7ed58a4131618e509fac5298c7af8d46df62f3`.
Required export verification checks92 native components,462 assembly solids,
five custom STEP pairs and three independently reconstructed DXFs. Nominal
stock bore witnesses include both bearing centre planes,Nub,coupling and
spacers. These avoid OCC's empty-intersection failure for nominal coaxial
contacts;intentional set-screw contact is separate.1,836 other nominal solid
pairs,13 release poses and36 site/linkage poses have no checked unintended
interference. Delivery checks cover six matching report fingerprints,BOM,
archive,source/viewer syntax and local references. Prior R1 native is preserved.

**Status: stock-parts digital prototype.** Factory compatibility and nominal
CAD fit are established;manufactured fit,grip,free hot/cold rotation and system
commissioning remain ordinary assembly checks. Catalog alloy,yield,fatigue and
numerical shaft tolerance are unpublished. The prior17-4/900MPa capacity and
custom5.985±.002mm journal claims are withdrawn for R2. Demand calculations are
retained as reference,not assigned as a stock-shaft rating. Certified material
data are not a procurement requirement for this user-selected stock option.
Other R1 site,bend-development and physical commissioning limits remain.

## Rev R1 — external stock hanger and one spring draw-bolt — 2026-10-15

Branch `codex/r1-external-hanger`; tag `rev-r1-external-hanger`. New files live
separately in `revisions/rev-r-hanger/`. Q17 and the Q18 assessment are preserved;
no saved GUI edits were replaced. Recovery files remain local. No purchase,
supplier upload, external message, remote repository or push.

One purchased GN237-AL-50-50-A-EL hinge outside the rear wall replaces both
internal pivot/drop assemblies. A stock N222-422 U-bolt and one bent304 sheet
attach its fixed leaf to the tube. Its moving leaf bolts directly to the body.
Two flat jaws capture the existing vertical C-yoke's lower leg. An M5x70
draw-bolt, McMaster2006N318 compression spring and stock20mm stop sleeve load
the cover beside two local rim screws. No internal pivot ears, drops, custom
pins, shims, arc stops or contoured spring seats remain. The stock hinge
provides lateral capture. Support the enclosure and unload the spring before
removing the now-structural cover. One conduit and the shaded wall controller
remain as in Q17.

Six custom pieces remain;CNC/precision pieces fall from five to three:body,
cover and unchanged certified17-4shaft. The other three are two flat jaws and
one bent rear sheet. Ordinary hardware count increases. Body length changes
192.5→194.5mm;width remains71mm. Custom aluminum721.020→701.909g;all custom
metal733.918→792.140g including the steel hanger. No complete weight or
quoted-price saving is claimed.

Saved native FreeCAD, generator/parameters, matching assembly STEP, six
individual quotation/reference STEP pairs, three closed DXFs, bend spec,
79-row linked BOM/CSV, manufacturing review ZIP, assembly notes, primary
source evidence and synchronized Q17/R1 interactive review. Exact candidates
and selector links are distinguished;two inherited pack quantities require
seller checks. Imperial U-bolt dimensions govern because the vendor's metric
conversions disagree. The stock hinge is drawing-based with simplified cast
details.

Native SHA256 `7cd7c8db30c7bf850f20fe165874dc21691d87133b94cf2dba39f300f84a49c1`.
Required export verification passes92 native components,462 assembly solids,
six STEP pairs and three DXF reconstructions.1,805 changed nominal pairs,
13 transverse-release poses and36 combined site/linkage poses have no checked
unintended interference. The existing structure and dynamic screw/crank are
included. Upper-washer contact with the tilting cover is separately
approximated. Five report fingerprints,35 local HTML references, four viewer
scripts, BOM/CSV and archive contents match. Assembled, rear-hanger, released
cutaway and surrounding-structure views were visually inspected;images saved.

1,920 correlated static cases balance all six force/moment equations. Nominal
wheel pressure65.01–87.88N includes a15percent spring-rate reduction;the
subjective5lbf load needs up to0.342 traction coefficient. A13-section combined
bending/torsion screen rejected the initial56mm rear sheet;66mm gives194.49MPa
against the stipulated200MPa K2 gross comparison. This is not a certified
safety factor, FEA, local stress or fatigue qualification. Cover deflection
screen0.037mm at209.1N. The20/50/70C dimensional sensitivity keeps stop-limited
spring force below196N versus209.07N catalog maximum and more than3.3mm above
the catalog compressed length. This is not a70C whole-system rating.

**Status: checked digital prototype, not fabrication or hot-operation approval.**
The87-degree included rear bend needs supplier development/DFM;its reference
flat uses provisionalK=.42 and formed STEP governs. Existing site stations,
C-yoke thickness/condition, tube wall and installed U-bolt grip, real tire
compression/runout/alignment, spring force, conduit restoring force, purchased
fit, wear and hot commissioning require physical acceptance. Separate-direction
hinge force guides do not establish an installed combined-moment rating. The
precision axle needs its specified supplier and inspection. Controls are
carried forward, not newly fabricated or commissioned here. CAD validity
does not prove an installed mechanism.

## Q18 suspension assessment — rear hook and one front spring — 2026-10-15

Branch `codex/q18-hook-assessment`. This is an architecture/load assessment,
not a released replacement model. Q17 native,matching exports,BOM and review
remain unchanged;native SHA256
`489b6992067eeeb82872c6e004d7a3962fc7863dad5090d45edee0a495b0513d`.
No GUI edits were overwritten and no supplier action or remote push occurred.

`research/q18/HOOK_SUSPENSION.md` evaluates the user's rear-hook/single-front-
spring proposal.1,728 static cases balance all six equilibrium equations for
a broad,bidirectionally retained rear seat. A freely swivelling point hook
cannot transmit the calculated moments. The illustrative90N contact case
requires116.51N spring force and10.20N net downward rear reaction;the rear
keeper must carry working load. The previous pair of21N springs and Z-axis
release animation cannot be reused as validation of this different layout.

The study establishes loads and constraints,not hanger strength or fit.
Stock stronger spring candidates are linked but not substituted in the BOM.
Detailed rear-clamp engagement,front spring hardware,transverse rocking
clearances,tire compression/axial location,manufacturing geometry and hot
acceptance remain to be designed/verified before a dimensional Q18 release.
The old machining package is not relabeled as implementing the proposal.

## Rev Q17 — closed sidewalls and unified wall controls — 2026-10-15

Branch `codex/q17-unified-controls`; milestone `rev-q17-unified-system`. Q16 was clean before regeneration and is retained byte-for-byte at `rev-q16-stock-bearings-v2` and in reference/q16 native,mesh,BOM and review ZIP snapshots. Its native SHA256 is `c83157de8fbde97cfe90ddedd483d99f65f93e4b0825fcb681f817719bf71656`. No saved GUI edits were replaced. No remote push,order,supplier upload or external message.

Q17 removes the visible through-cut side slots. Required bracket motion uses internal blind pockets clipped to a2mm inset silhouette;R12 outer plan corners preserve material around the rear pocket. Both outer walls remain closed. The one stockHG13-S-M16 fitting,defined seal and locknut use a16.5mm clearance hole with a30mm internal counterbore leaving a3mm land;both oldM12x1.5 housing threads are gone. Drivetrain,pivots,springs and supports retain their checked interfaces. Envelope remains71x192.5mm. Finished custom aluminum changes from679.526 to721.020g;the added41.494g restores wall/corner material rather than shrinking the external envelope.

The controller remains aXIAOESP32-C3 plus motor-driver/current/protection circuit,in a shadedHammond1554V2GY wall station withOPEN/STOP/CLOSE controls and guarded localARM. One conduit reaches the moving motor;an accessible fixed junction branches to actual physical endpoint switches. A separate room-air sensor sits away from motor/PCB heat. RevC supplies a system diagram,10-conductor connection schedule,77-row whole-project design BOM,20 host policy/template tests (including672 temperature/position/direction combinations),and Home Assistant integration templates. Existing motor-core tests pass27 scenarios and48 hardware-gate truth cases. No routedPCB,complete electrical assembly BOM,embeddedI/O/network adapter,flashed firmware,live HA setup or physical hardware test is represented.

Heat/packing screens:13OD/9.8IDPA12 conduit,27.52percent wire-area fill,R75mm design loop;3m maximum design route. At50Cambient,the selected wall box's pessimistic modeled internal air is69.64C;the small120x90x60 sealed sensitivity box fails the85C logic-air comparison. This is assumed convection/power arithmetic,not a measured whole-board rating or hot-soak qualification. Motor ambient/duty and replacement bearing grease/load data remain unpublished. Actual maximum site heat,motor/driver hot-spot offsets,protective thresholds,duty and conduit restoring force remain physical acceptance tasks.

Final native SHA256 `489b6992067eeeb82872c6e004d7a3962fc7863dad5090d45edee0a495b0513d`. Current delivery verifies22 matching report fingerprints,86 native components,all six customSTEP pairs,STEP/DXF integrity,36 site poses,11 full release/spring poses,45 additional local bracket poses,1,001 axis samples and1,488 correlated load cases. Positive sidewall witnesses and conduit nut/tool/engagement checks pass.77 linked BOM rows,44 local review links and6 viewer scripts are checked. PriorQ15/Q16 natives are preserved. Current code/generator and matching exports are committed together.

Remaining manufacturing/physical limits:separate certified17-4shaft and journal inspection;contoured spring-seat machining;thin pocket skin/tall wall and cover process acceptance;incoming clamp/fastener/bearing dimensions;photo-based site gaps/stations;actual endpoint mounting,travel,traction/preload,corrosion,wear/fatigue and whole-system hot commissioning. R75/400mm conduit loop is an installation design,not a simulated full-route collision/force proof. No final SendCutSend manufacturing acceptance is claimed.

## Rev Q16 — purchased bearing cartridge and ordinary-clearance pivots — 2026-10-15

Branch `codex/q16-stock-bearings-clearance-pivots`; milestone tag `rev-q16-stock-bearings-v2` (the first Q16 tag is retained). Q15 was clean before work and is preserved byte-for-byte at `rev-q15-cover-load-dfm` and in reference/q15.FCStd, mesh, BOM and machining ZIP snapshots. Its native SHA256 remains `e47a1902fc0290f00b2aa60d14f2f6601bf66dc371664acbc0ba28fbb81bd93e`. No saved GUI edits were replaced. Recovery files remain local. No push, supplier upload, order or external message. Vendor STEP files are explicitly stored without line-ending conversion; the v2 tag includes the byte-preserving index refresh, with unchanged model geometry and checks.

Replaces the integral bearing saddle and two loose F626 bearings with a stock goBILDA 1614-0016-0006 dual-bearing cartridge held in a 1400-0032-0032 stock clamp. Two M4x12 screws attach it to low floor pads. Supplier CAD is retained with source hashes. The two bearings now share a purchased housing; no separately aligned bearing posts or precision enclosure bore. The products total $18.98 before mounting hardware, shipping and tax, checked 2026-10-15. No complete project-price saving is claimed.

Deletes both pressed igus pivot bushes, the 8H7 and matched-register fits and the 0.020mm paired-axis requirement. Stock 8x10mm alloy shoulder screws, M6 threads, ordinary9.2mm holes and selected standard shims provide clearance pivots. A conservative budget includes ±0.127mm size/location, four transverse position contributions, bore/thread axis errors, the ten-degree release sweep and thermal sensitivity. Minimum radial clearance0.5415mm exceeds the combined0.4374mm mismatch bound by0.1041mm. Selected0.5–0.8mm cold axial freedom leaves0.34895mm in the stated extreme hot/cold span screen. This arithmetic is not a wear, preload or fatigue qualification. The alloy screw's limited corrosion resistance and the plain aluminum hinge wear tradeoff are explicit.

The stock cartridge has11mm bearing spacing and24.2mm wheel overhang. Rear spacer changes2to4mm;rear inner journal remains unbonded with0.15mm nominal cold axial gap. Only the front journal may use641. The certified17-4PH Q04 axle and its precision journal specification remain; no anonymous stock shaft is substituted. Maximum150N static bearing reaction is480N. The previous SMB capacity is not assigned to this different bearing. Supplier load/grease/hot-service ratings remain unestablished.

Enclosure remains71x192.5mm. Finished custom aluminum falls711.371to679.526g,31.845g less, without claiming a total-device mass or quoted machining-cost reduction. Six custom pieces remain. Native component count85;63BOMrows. The local rear withdrawal notch grows4mm for21mm pin withdrawal;the central49mm stays closed. Ordinary±0.127machining also passes revised cover,motor,front-jaw and rear-foot fastener budgets with stated incoming thread-depth inspection.

Native SHA256 `c83157de8fbde97cfe90ddedd483d99f65f93e4b0825fcb681f817719bf71656`. Native FreeCAD,assemblySTEP,six quotation/finished STEP pairs,keeperDXF,linkedBOM/CSV,manufacturingZIP,interfaces,calculation sources/reports and Q15/Q16 interactive comparison are synchronized. Required export verification passes85nativecomponents and822assemblysolids. Fresh checks pass1,861changed nominalpairs,11releaseposes,36siteposes,1,001linkageclosure samples,mounting contacts,stock-cartridge/shim interfaces,21mm pin withdrawal,bench cover lift,clamp/gland tool envelopes and60spring/heat acceptance combinations. The1,488correlated load cases remain below the stipulated200MPa gross comparison:rear45.65MPa,front49.37MPa,body171.49MPa. Independent150N root-direction sensitivity remains186.28/100.59MPa. No FEA,certifiedhotallowable,fatigue or installedcapacity is claimed. Browser perspective and side comparisons inspected;review screenshot saved.

**Validation status: checked digital prototype, not a fabrication or hot-operation release.** Remaining manufacturing/process issues are the separate precision axle,contoured spring seats/access and their tighter tolerances,M12x1.5gland pitch absent from the published SendCutSend menu,and tall-wall/thin-lid process review. The stepped cover has20mm overall height,so its3mm local thickness alone does not violate the service's overall size minimum. Physical site dimensions and condition,purchased thread depths/grip,realpreload/traction/travel,bearing temperature/grease limits,motor/tire temperature evidence,corrosion,wear and fatigue still require acceptance. Supplier questions are drafted,not sent. Current reports distinguish these unknowns from completed CAD checks.

## Rev Q15 — closed cover channel, circular roots and complete load-path review — 2026-10-15

Branch `codex/q15-cover-and-load-audit`; milestone tag `rev-q15-cover-load-dfm`. Clean Git/native Q14 provenance inspected before regeneration. Q14 remains at `rev-q14-reinforced-roots` and in native, mesh, BOM, specification, machining ZIP and image snapshots under `revisions/rev-q-machined/reference/`. No saved GUI edits were overwritten; recovery files remain local. No remote push, supplier upload, support message or order.

Closes the obsolete 11 mm wide continuous cover channel. Operating clearance alone allowed more fill, but the disassembly check found rear shoulder-screw withdrawal interference. Final Q02 retains short local front-pivot and rear withdrawal notches, covering the 53 mm middle between Z=-118 and -65. Springs and wheel retain their openings. The cover carries no credited mechanism stiffness. Cover adds 4.785 g. Replaces elliptical support-root transitions with circular R6 rear/R3 front fillets, preserving reinforced web thicknesses, contact datums and hardware seats. The circular transitions remove 1.155 g compared with Q14. Finished custom aluminum changes 707.740→711.371 g, net +3.630 g; envelope, six custom pieces, 83 component groups and 60 BOM rows remain. No quoted machining-cost reduction is claimed.

New whole-path audit solves 1,488 correlated rigid-body cases, balancing all six force/moment equations. Includes wheel drive reversal, 1.35 Nm motor-torque sensitivity, 150 N resultant radial wheel load, ±10 N axial sensitivity, three modeled housing angles, assumed mass 1.2–1.6 kg and CG bounds, spring reference forces, unilateral stop pickup and axial location at either pivot. Wheel forces enter the actual housing at its two bearing stations and stator torque at the motor station. Front pivot reaches 242.0 N, rear 132.4 N, individual stop 122.1 N, bearing 454.9 N. Five-pound drive cases require 59.8–103.8 N tire normal force and up to 0.372 traction coefficient under the stated bounds, not an installed grip guarantee.

CAD net-section screens include 26 stations on each fixed drop and ten housing sections, with correlated pivot/stop forces applied together. Maximum K2 gross comparisons: rear 45.65 MPa, front 49.37 MPa, body 150.09 MPa. The separate arbitrary-direction 150 N root sensitivity is more severe: rear increases from Q14 120.73 to 186.28 MPa after shortening the transition; front is 100.59 MPa. These remain below the preselected 200 MPa comparison threshold. Q15 is not claimed stronger than Q14. Rectangular torsion and beam assumptions, omitted local 3D stress and physical limits are explicit in LOAD_PATH_AUDIT.md. No FEA, fatigue, certified hot-material allowable, joint capacity or installed rating is represented.

Every connection is mapped through tire/hub/axle/bearings, coupling/motor clamp/feet, housing, moving bushes/pins/stops, springs, fixed roots, jaws and stock clamp to the old tube/swivel/frame and window linkage. Calculated joint-preload/grip demands are not tightening instructions or certified capacities. The audit retains both pivots, both jaw bolts, coupling, precision fits and rear bearing float; no further structural deletion is justified. Contoured spring interfaces are the next manufacturing simplification candidate, not an implemented unverified replacement.

SendCutSend primary guidelines and service page checked 2026-10-15. SENDCUTSEND_FEASIBILITY.md compares current actual features with service limits. Basic 6061 enclosure size/form fits, but ±0.127 mm size/location service without custom tolerances cannot deliver required bearing/register/paired-axis fits. Contoured internal spring seats/access and their tolerances, tall-wall machining stiffness, M12×1.5 thread pitch absent from the published menu, and the separate certified 17-4 precision axle prevent an as-finished standard-service release. Prepared individual STEP files remain reviewed prototype geometry, not a completed near-net redesign. A precision-shop review versus deliberate near-net plus secondary finishing is the recommended quote comparison. Supplier questions are drafted, not sent. No supplier acceptance or price is claimed.

Native SHA256 `e47a1902fc0290f00b2aa60d14f2f6601bf66dc371664acbc0ba28fbb81bd93e`. Saved native, assembly STEP, six machining STEP/reference pairs, retained keeper DXF, BOM/specifications, manufacturing ZIP, load and machining reports, source evidence and Q14/Q15 interactive comparison. Required export verification, 1,727 nominal changed pairs, 11 release poses, 36 site poses, 1,001 linkage closure samples, 813 STEP solids, 60 spring acceptance combinations, mounting/tool/service paths, drivetrain and dimensional budgets pass against the final native fingerprint. Targeted cover-fill/root-surface checks and delivery integrity are included. Browser old/new covers and end-motion views inspected; review images saved.

**Validation status: checked digital prototype with completed analytical/DFM review, not a fabrication or hot-operation approval.** Physical acceptance remains for actual site dimensions/old-metal condition, clamp/jaw/motor/hub/coupling grip and preload, manufactured fits/alignment, spring force/retention/wear, reversing duty/fatigue and installed heat. Supplier machining/process approval is not established. Prior thermal findings remain applicable. A valid CAD model and a completed audit are not physical load or machining trials.

## Rev Q14 — reinforced clamp-foot/web junctions — 2026-10-15

Branch `codex/q14-reinforced-drop-roots`; milestone tag `rev-q14-reinforced-roots`. Inspected clean Git status and Q13 native provenance before regeneration; no saved GUI edits were overwritten. Q13 remains at `rev-q13-rounded-seats` and in native, mesh, BOM, interface, machining-package and image snapshots under `revisions/rev-q-machined/reference/`. Recovery files remain local. No supplier upload, purchase or remote push.

The user's screenshot exposed a real weak-neck concern at Q06's clamp-foot/web junction. The previous broad-plane area check reported 54.44 mm² at Y=-30.6 but included 36 mm² of the separate spring tab; the connected web there was only 18.44 mm², falling to 16.66 mm² immediately below the foot. That continuity check was not a strength qualification. The corrected audit isolates the connected pivot web and samples its net section over multiple heights.

Rear Q06 now has a 48 mm wide foot instead of 44 mm, a 21 mm root instead of 17 mm, and a 6.175 mm web instead of 3.175 mm. Integral quarter-ellipse haunches spread 6 mm beyond each reinforced face over a 16 mm reach, tangent to foot and web; minimum nominal root curvature radius 2.25 mm. Front Q03 has a 5.175 mm web and smaller 8/3 mm transitions, minimum radius 1.125 mm. Reinforcement grows behind the original web face. Ø11 mm stop-head reliefs retain original head seats and hardware stacks; pivot registers, socket recess, spring seats, motor and axle remain unchanged. These are integral machined features, with no added components. Q02's rear opening extends 4 mm backward with R3 corners to clear the thicker rear web through release motion. The enclosure envelope and cover mounting lands remain unchanged. Five finished aluminum pieces total 707.740 g versus Q13 698.430 g, net increase 9.311 g; the sixth custom piece is the unchanged 17-4 axle. Same 83 component groups and 60 BOM rows; no new quote or delivered-price claim.

The actual rear junction section becomes 186.66 mm² and front 273.94 mm². Conditional root analysis integrates CAD section area, centroid and asymmetric bending inertia at 26 stations per part. Separate 150 N force-vector envelopes act at the pivot or release stop, using the forward moving-interface bound including 0.5 mm axial freedom, not the fixed threaded seat. Direct shear and a conservative verified inscribed-rectangle torsion sensitivity are included; the rectangular coefficient is based on the MIT primary reference in the script. With an engineering K2 allowance, maximum combined screens are 120.73 MPa rear and 92.40 MPa front against a 200 MPa comparison threshold. This is an idealized static comparison, not FEA, exact fillet peak stress, certified hot yield, a safety factor, fatigue life or an installed-load rating. The old rear elastic result exceeds elasticity and is only a rejection signal, not a plausible predicted physical stress.

Native SHA256 `ff705e0a1a7b7c0e29f9f6e9959c9e15eb322ce61d3eca66e3307cdd133989df`. Saved matching FreeCAD, assembly STEP, six custom STEP/reference pairs, retained jaw DXF, BOM, manufacturing/interface specifications, machining review ZIP, local-root analysis, CAD-derived close-up data and synchronized Q13/Q14 views. Strict STEP checks retain their original limits; root haunches use analytic ellipse extrusions. Digital checks pass 1727 changed nominal pairs, 11 release poses, 36 surrounding-structure poses, 1001 linkage closure samples, 813 STEP solids, support and service paths, drivetrain and tolerance budgets, all 60 spring acceptance combinations and the required `research/verify_exports.py` round trips. Delivery checks verify nine browser scripts, 65 local links, BOM/archive agreement and prior-model preservation against the final native fingerprint. Browser nominal/end-travel cutaway and old/new root detail were visually inspected; review images saved.

**Validation status: checked digital prototype, not fabrication or hot-operation approval.** Existing yoke/tube/site dimensions and condition, purchased clamp thread depth/grip, finished pivot alignment and fastener stacks, spring throat/force/free rocking/retention/wear, actual window loads and fatigue, supplier tool access and manufactured profiles still require physical acceptance. Prior motor/tire temperature-evidence gaps and thermal commissioning requirements remain. The unchanged spring admission/travel screen at 70°C is dimensional, not hot spring-force or whole-mechanism qualification. A valid CAD file and static section screen do not prove an installed mechanism.

## Q13 machining-notes follow-up — 2026-10-15

Checks the user's concern about breaking the 2 mm spring seats during milling. Geometry is unchanged from tag `rev-q13-rounded-seats`: native SHA256 `759f44f302fdd9a48a450e36ccaf8edfb843033ac74a2d48a0fb7f22487ff3fb`. The 12 mm wide lip projects 7.7 mm beyond its 3 mm root; gross nominal projection/thickness ratio 3.85. General primary-source milling guidance supports considering 2 mm a reasonable local aluminum thickness, but does not certify this geometry.

Adds stock-support, heavy-roughing-before-finishing, light-pass, opposed-face sequencing, handling and free-state inspection requirements to `MANUFACTURING.md`, included in the regenerated machining ZIP. Explicitly distinguishes lip robustness from access to the shaped bores inside Q01: open top access does not establish a bore-axis tool path; indexed/5-axis or suitable undercut tooling and supplier setup review may be necessary. The earlier ball-end interpolation suggestion remains conditional. No cutter-force, CAM/holder-clearance, physical machining yield or supplier approval is claimed. Targeted delivery/archive/native-preservation checks apply; no CAD regeneration or geometry requalification is needed.

## Rev Q13 — thicker contoured spring bearing seats — 2026-10-15

Branch `codex/q13-rounded-spring-seats`; milestone tag `rev-q13-rounded-seats`. Inspected clean Git status and the Q12 native fingerprint before regeneration. Q12 remains unchanged at `rev-q12-hook-holes` and in native, mesh, BOM, specification, machining ZIP and image snapshots under `revisions/rev-q-machined/reference/`. Recovery files remain local. No order, upload or remote push.

All four integral spring bearing lips thicken from 1.00 to **2.00±0.05 mm**, retaining 3 mm roots. The minimum Ø4.50±0.05 bore at the mid-plane opens toward both faces with an **R3.40±0.10 axial profile** and **R0.20±0.05 terminal blends**. This follows the hook inner bend with clearance and removes flat-rim edge contact from the nominal geometric idealization. It is not a measured elastic contact area or fatigue-life claim. Both faces require supplier-approved machining access. The fixed holes move 0.35 mm toward the floor anchors to retain travel margin; moving holes and spring stations are unchanged. Enclosure envelope, motor, axle, bearings, pivots, cover and jaw-bolt datums remain unchanged. Same MISUMI AUS10-50 springs, six custom pieces and 83 component groups; no added hardware. Custom aluminum changes 697.647→698.430 g, an increase of 0.782 g. No delivered machining-price claim.

The primary MISUMI drawing depicts open approximately 270° hooks. The earlier 315° illustrative CAD hooks are corrected; undimensioned transitions/openings remain illustrative. Purchase acceptance now requires actual hook opening **≥2.30 mm**, hook ID ≥7.4 mm and wire 1.20±0.05 mm. The catalog does not guarantee a throat tolerance; incoming inspection is not claimed completed. No hook hand-forming is permitted. Nominal overall span 65.910 mm gives 21.082 N reference against 21.376 N conditional target; catalog rate/initial tension are reference values.

Native SHA256 `759f44f302fdd9a48a450e36ccaf8edfb843033ac74a2d48a0fb7f22487ff3fb`. Native/assembly STEP, six custom STEP/reference pairs, retained jaw DXF, 60-row linked BOM, parameters, interface/manufacturing specification and machining ZIP are synchronized. Digital verification passes 1727 nominal changed pairs, 11 release poses, 36 surrounding-structure poses, 1,001 linkage-closure samples, support/service paths, drivetrain, dimensional budgets and export round trips; assembly STEP has 813 solids. All 60 hook-angle/seat-shift/release combinations through 8.9° clear. Minimum rear spring/motor gap 3.489 mm. The 70°C dimensional screen retains 0.24956 mm admission clearance and 0.633 mm extension reserve after low free-length tolerance, span growth and the 0.482 mm position/profile/thickness/hook budget. Nominal rigid profile gap is under 0.008 mm over the central ±0.7 mm band. Gross 81.703 N mounting screen gives 36.43 MPa projected bearing and 19.34 MPa combined K2 net/weak bending; these are not peak contact pressures.

At exact tangency OCCT returned almost an entire hook as an intersection, including one impossible common volume greater than the source hook. A reproducible diagnostic is preserved. The CAD envelope uses a documented 0.01 mm separation per end to avoid that numerical singularity; this is not a specified loaded physical gap. Positive-interference regression remains enabled. Q12/Q13 interactive comparison and a CAD-derived virtual half-section expose the seat geometry.

**Validation status: checked digital prototype, not fabrication or hot-operation approval.** Physical acceptance remains for spring throat/force/free rocking/retention/contact wear, manufactured profile and finish, existing yoke/tube/site dimensions and condition, stock clamp depth/grip/pivot alignment, and installed load/heat/duty. Prior motor/tire temperature-evidence gaps remain. A valid CAD file and geometric conformity do not establish physical contact pressure, wear or fatigue life.

## Rev Q12 — spring hooks directly through plate holes — 2026-10-15

Branch `codex/q12-hook-through-plate`; milestone tag `rev-q12-hook-holes`. Clean Git status and native SHA were checked before regeneration. Q11 is retained unchanged at its original tag and as native/mesh/BOM/specification/archive/image snapshots in `revisions/rev-q-machined/reference/`. Recovery files remain local. No order, vendor upload or remote push.

Both front and rear fixed spring mounts, and both moving floor mounts, now use one short integral plate with a rounded Ø4.5 mm hole. Hook lips are1.00±0.05 mm thick with R0.2 edges and3 mm roots. The force acts mainly in the plate plane. Four pins,eight washers,four locknuts and all paired clevis ears are deleted;no new spring-anchor hardware. Six custom pieces remain;component groups99→83,finished custom aluminum710.430→697.647 g. The envelope,motor,axle,bearing,pivot,cover and jaw-bolt geometry remain unchanged. Mass is not a machining quote.

Replacement spring is MISUMI AUS10-50,304stainless,180° coplanar hooks,OD10/wire1.2/free overall length50±1 mm. Its initial tension5.49 N and rate0.98 N/mm are catalog reference values. A random-hook Lee candidate was rejected and its evidence retained with rejected status. Nominal overall working length66.304 mm gives21.468 N reference,versus21.358 N conditional target. Spring holes shift to fixedX=-22/Y=-39.521 and movingX=-29/Y=-107.5 to retain force while increasing extension reserve. Parameters explicitly represent hole centres,not eye centres. The US configured buy page was verified2026-10-15:$8.06each for1–9,two$16.12before tax/shipping;displayed ship dateOct20,subject to change.

Native SHA256 `71744412534e59fca07f261eca0aeff9230bf0ba989dc82a2ccb46c70d612934`. Native FreeCAD,assembly STEP,six custom STEP/reference pairs,matching retained jaw DXF,60-row linked BOM,parameters/specifications,machining ZIP and Q11/Q12 interactive comparison are synchronized. 1727 nominal changed-part pairs,11 release poses,36 site poses,1001 linkage closure samples,root/mounting seats,service paths,drivetrain and export round trips pass. STEP has813 solids. Spring interference checks use individual constituents and a positive collision regression witness. Additional60 combinations of hook tilt±10°,seat translation±0.6 mm and release through8.9° (covering stop clearance) have no modeled overlap;minimum rear spring/motor gap3.485 mm.

At70°C the maximum-lip/minimum-throat screen retains0.19984 mm admission clearance. Maximum sampled spring overall length72.854 mm includes stop play and hook seating. After minus1mm free-length tolerance,conservative span growth,and0.443 mm hole-position/diameter/wire budget,extension reserve is0.422 mm. The81.703 N gross mounting sensitivity exceeds the selected spring's30.99 N maximum;combined K2 net/weak-bending screen53.21 MPa,bearing74.79 MPa,edge shear20.00 MPa. These are bounded dimensional/static calculations,not FEA,fatigue,wear or hot material strength certification. Browser detail and comparison visually reviewed.

**Validation status:checked digital prototype,not fabrication or hot-operation approval.** Physical acceptance remains for the existing yoke gap/thickness/condition/site travel,stock clamp depth/grip/alignment,finished thin lips,purchased spring dimensions/force/free rocking/retention,contact wear,and installed heat/duty. Hook orientation is specified by the stock AUS series;no random sorting or hand-reforming is assumed. Prior motor/tire temperature-evidence gaps and controller thermal-protection requirements remain. A valid CAD file is not a physical load test.

## Rev Q11 — spring forks directly on clamp saddles — 2026-10-15

Branch `codex/q11-direct-spring-clevises`;milestone tag `rev-q11-direct-springs`. Q10 native SHA `a8995a417fc662a533298f71d2c33258fb58535ef48fd5afb892dccb4c85dfbc` is preserved at its tag and in `reference/q10.FCStd` with mesh,BOM,interface document,mount image and complete machining package. Inspected clean Git/native provenance before regeneration;no saved GUI edits were overwritten. Recovery files remain local. No supplier upload,order or remote push.

Addresses out-of-plane loading from projecting spring tabs and long offset studs. Deletes both fixed spring wings and all four old stud/spacer/nut assemblies. Each fixed spring pin is now supported on both sides by3mm ears integral with the front lower-leg saddle or rear pipe-clamp foot. Each moving pin has two short cheeks integral with the enclosure floor. Main webs retain pivot and stop loads. Four stockM4×16cross-pins,eight0.8mm washers and four all-metal self-locking nuts replace24 old anchor components with16. Six custom pieces remain;component groups107→99. Rear foot grows10mm leftward to support its fork directly. Custom finished aluminum changes710.769→710.430g;mass is essentially unchanged and is not a supplier price or stiffness rating.

Fixed eyes moveX/Y=-26/-47→-21/-45;moving eyes remain-26/-102. Rear/front eye planes becomeZ=-143.5/-26.5. Two jaw holes move5mm capward toZ=-36;Q05DXF changes accordingly. Cover gains a front spring opening;body loses the old left tabs/roots and gains floor forks. Motor/axle/bearing/pivot coordinates remain unchanged. New conditional spring force reference is22.313N each,with eye spans55.832–62.692mm over release travel. Old slotted preload adjustment is not retained:qualify force at the fixed57.2mm nominal span before releasing machining. Spring rate/initial tension and actual window demand remain commissioning data.

Saved matching native/assembly STEP,six custom STEP/reference pairs,updated millimetre DXF,62-row BOM,sources/parameters,specification/fit documents and review ZIP,Q10/Q11 interactive comparison and CAD-derived screenshots. Native SHA `b05c7274c48a7e70c65df641cc57edd517f4da91a5098b078df916d795c41d02`;99 component groups/749 STEP solids. Digital checks pass2855 nominal changed pairs,11 release poses,36 site poses including rebuilt spring envelopes,1001 linkage closure samples and six custom export pairs. Hook/coil/link constituents are checked individually because OCCT compound-common returned zero for a known hook/washer overlap;the verifier includes a positive-intersection regression witness. Spring-plane±0.6mm sensitivities exclude nominal end washers where the tolerance envelope implies a changed washer stack. Eight complete fork annuli,continuous floor roots,stock-pin stacks,shim/head/tool seating,service paths,drivetrain and inherited hot-clearance budgets pass. Updated DXF holes are checked against the delivered STEP. Browser comparison/detail visually inspected.

Conditional static screen:old fixed tab out-of-plane moment395.85Nmm,new short-pin simple-support bound53.55Nmm. These refer to different sections and are not a whole-assembly stiffness reduction factor;old spacers also brace their bolts. A one-cheek78.45N/20mm-root-arm/2degree-out-of-plane/K2 gross section screen gives18.25MPa. It omits detailed3D stress,preload,fatigue and certified hot strength. The stock clamp still carries global roll/axial reactions.

**Validation status:checked digital comparison prototype,not fabrication or hot-operation approval.** Remaining physical/manufacturing acceptance:old-yoke gap/thickness/condition and full site travel,clamp grip/depth/alignment,actual pin/washer/eye dimensions and locknut retention/wear,spring force matching at fixed span,small-tool access/quote for fork slots,and installed load/heat/duty qualification. Primary locknut page has ambiguous stock-status templates;availability and price are not confirmed. Prior motor/tire temperature-evidence gaps remain. A valid CAD assembly is not a physical load test.


## Rev Q10 — simple jaws and plain local drops — 2026-10-15

Branch `codex/q10-simple-jaws`; milestone tag `rev-q10-simple-jaws`. Inspected clean Git/native provenance before regeneration. Q9 native SHA `f34d9da1affe6613071f5caccfeedd08ca517b73f29d2d0d0c059c9fc618b510` is preserved at its tag and in `reference/q9.FCStd`,with mesh,BOM,interface document,mount image and machining ZIP. Recovery files remain local. No supplier upload,order or remote push.

Reverses the front clip load path:Q03's6mm lower jaw carries the pivot through a short37mm-wide flat stem and plain transverse web. A plain4mm Q05 upper plate closes against the same old lower leg. Deletes the upper posts,wraparound roots,central bypass notch and clip taps. Two standard M4 nuts replace the tapped wings;the two screws now share the motor's M4×20SKU,eliminating the separate M4×16SKU. Rear Q06 becomes a34×29mm rounded foot and one plain web without the old box ribs,wide pad or unused lowtail. A full9mm stop-seat pad restores support lost to the inherited motor relief. Two small wings remain for the unchanged spring and stop positions.

Mount aluminum including both jaws changes121.402→83.909g (30.9% reduction);total custom aluminum is710.769g,plus the unchanged12.898g precision axle. Six custom pieces remain;two added nuts increase modeled component groups105→107. No delivered-price reduction is claimed from mass alone. Housing,cover,axle,pins and spring-anchor geometry compare unchanged with Q9. Spring torque/force reference remains1770.52Nmm/20.12N each. Plain upper-jaw DXF geometry is unchanged but its assembled location moves above the old leg.

Final native SHA `a8995a417fc662a533298f71d2c33258fb58535ef48fd5afb892dccb4c85dfbc`;107 component groups/757 STEP solids. Matching native,assembly/custom STEP,DXF,manifest/ZIP,65-row linked BOM,sources/parameters,fit/manufacturing documents and Q9/Q10 browser comparison/detail images are saved together. Digital checks pass3293 nominal changed pairs,11 release poses,36 site poses,true spring sweeps,1001 linkage closure samples,six custom export pairs and independent DXF/STEP reconstruction. Four complete web washer-seat probes,lower-stem continuity,rear foot neck,shim/head seating,side-spanner access,drivetrain,service paths and inherited hot-clearance budgets pass. A long axial socket approach to the new nuts is blocked by the old collar;the specified7mm spanner approaches laterally. Conditional screw/jaw/old-strip/nut bands leave1.3–4.6mm tip beyond a fully engaged nut. Delivery checks cover model/hash/mesh/BOM/ZIP/links and prior preservation. Browser comparison and close-up visually inspected.

Q10 gross jaw/stem beam sensitivities are reproduced separately,including assumedK2;the150N axle sensitivity yields114.9/51.1/38.9MPa in upper jaw/lower jaw/stem. This excludes preload,3D web stress,old-yoke compliance,slip,fatigue and thermal strength and is not an assembly rating. **Validation status:checked digital prototype,not fabrication or hot-operation approval.** Remaining physical measurements/acceptance:local old-yoke gap/thickness/condition,absolute mount stations/full travel,actual purchased nut/boss/thread/fastener fits,paired-pivot alignment,preload/grip,stiffness,strength and thermal/duty commissioning. Existing motor/tire temperature-evidence gaps are retained.


## Rev Q9 — independent direct pivot drops — 2026-10-15

Branch `codex/q9-direct-pivot-drops`; milestone tag `rev-q9-direct-drops`. Q8 remains at its original tag and in `reference/q8.FCStd`, with matching mesh, BOM, interface document, comparison image and complete machining package. Git status and native SHA were checked before regeneration; no saved user CAD edits were overwritten. Recovery files remain local. No vendor upload, order, remote repository or push.

Responds to the user's proposal to let the mounts project directly into the housing pivots. Removes the continuous fixed bridge and its longitudinal ribs. Q03_front_drop combines the existing lower-gap jaw with its local pivot/spring/stop support. Q06_rear_drop is a short second support bolted directly to the stock pipe clamp. Both connect to the unchanged moving housing's small pivot screws. The clamp moves Z=-175→-155, reducing the old 23.5 mm clamp-to-pivot axial offset to 3.5 mm. Its nominal 20 mm band now occupies -165…-145, leaving 5 mm to the photo-estimated swivel exclusion zone. Absolute site positions remain provisional.

The fixed support aluminum changes from 288.9 to 108.5 g; all custom aluminum changes from 928.7 to 748.3 g. The body, cover and precision axle are unchanged by exact solid symmetric-difference checks. Six custom pieces replace five, and one nominal stock shim is added: this is a deliberate material/volume trade, not a lower part-count or quoted-price claim. The two new drop ends are eased; 72.5 mm of open space separates the drops.

Q06 includes a 12 mm bolt hole allowing ±1 mm lateral adjustment, a 24.5 mm local socket relief and a selected stock 10×16×0.5 mm A2 shim. Buy two shims; normally fit one and retain one for adjustment. Exact primary purchase page and ±0.05 mm thickness limit are recorded. Conditional ±0.5 mm initial mount-height errors across the stock shim bands require at most 0.844 mm lateral shift and 0.893° clamp clocking; the housing is the assembly alignment reference. Actual residual cold axis error is specified ≤0.020 mm, rather than assumed from independent drawing coordinates. The rear head seat moves to Y=-30.45: full shim-stack/screw/pad bands give 6.238–8.708 mm insertion and at least 3.00 mm nominal tube-tip clearance. Purchased nut depth and joint grip still require inspection.

Independent supports change the thermal stack. Tightens minimum cold pivot axial freedom from 0.150 to 0.200 mm without changing nominal geometry. A conservative 70°C body/20°C tube screen produces 0.11505 mm relative span growth; local stack growth and a further 0.030 mm allowance leave 0.05345 mm axial margin. A separate 30 K differential-drop screen fits within a stipulated 0.025 mm additional radial-shift allowance; combined cold/hot release mismatch is 0.00877 mm against 0.010 mm minimum radial clearance. These are conditional calculations, not measured installed temperatures or a service rating. Prior motor/tire heat evidence gaps remain.

Saved matching native, assembly STEP, six custom STEP/reference pairs, unchanged matching Q05 DXF, manifest/review ZIP, 66-row linked BOM, interface/manufacturing/fit documents, source parameters/generators, fitting/thermal check and synchronized Q8/Q9 comparison/detail images. Native SHA256 `f34d9da1affe6613071f5caccfeedd08ca517b73f29d2d0d0c059c9fc618b510`; 105 component groups / 755 assembly STEP solids. Digital checks pass 3,122 changed-interface pairs, 11 release poses, 36 site poses, spring sweeps, 1,001 linkage closure samples, nominal support contacts, drivetrain, broad clamp/gland envelopes and service paths. At ±1 mm rear-seat offsets, minimum head support is 45.27 mm², shim/drop contact 87.96 mm² and the checked local socket clears. Root export verification passes six custom pairs and independently matches the 1,192.375 mm² DXF profile. Five browser scripts, 33 local links, 66 BOM rows, mesh identity, machining archive and preservation checks pass. Comparison and mounting detail visually inspected.

**Validation status: checked digital comparison prototype; not fabrication or hot-operation approval.** Actual local yoke gap/thickness, support stations/travel, independent-drop alignment, nut depth, fastener seating, preload/slip, stiffness/strength, real load and thermal distribution still require physical acceptance. The shorter support span gives ideal front/rear reaction factors +1.250/−0.250; no installed load, fatigue, hot-operation or unattended-operation rating is claimed.

## Rev Q8 — vertical C-yoke and local lower-gap clip — 2026-10-15

Branch `codex/q8-lower-yoke-clip`; milestone tag `rev-q8-lower-gap-clip`. Q7 is preserved at its original tag and as `reference/q7.FCStd`, with matching mesh, BOM, interface specification and image. Git/native provenance was checked before regeneration; no user native edits were overwritten. Recovery files remain local. No supplier upload, order or remote push.

Corrects Q7's horizontal interpretation of the existing gear-tube C-yoke to the vertical upper/lower arrangement identified by the user. Uses the user-confirmed approximate 30 mm strip width. Original photos 7410–7412 are archived unchanged with hashes. The roughly 60 mm mouth, 20 mm tail-to-swivel gap and 80 mm bare cap-side tube are approximate local photo readings; they do not establish absolute mounting stations or precision fits.

Q03 now has a 4 mm upper finger entering the bottom gap. Q05 is a flat 56 × 22 × 4 mm pressure plate, with R2 corners and two Ø4.8 holes 44 mm apart, below the same lower leg. Two stock M4×16 screws replace the full-wrap keeper's M4×20 screws; two keeper spacers and the tall keeper pillars are removed. A real central bridge notch clears the yoke's downward step. Existing housing bolts stay untouched. One stock rear tube clamp remains. Provisional support stations -31/-175 mm give a 144 mm span. Custom aluminum mass changes from 953.4 to 928.7 g; no delivered-price reduction is claimed. Drivetrain, enclosure, precision axle, heat provisions and controller logic are unchanged from Q7.

Saved sources/parameters, native FreeCAD, assembly STEP, five custom STEP/reference pairs, matching Q05 DXF, machining manifest/ZIP, 64-row linked BOM, interface/fit documents, conditional clip-load calculation, interactive Q7/Q8 comparison and lower-clip detail. Native SHA256 `3f9f9b4d502e363ea09c5cf5a5ac0340938271afb3c0841667728b3475b7bb53`; 103 modeled component groups and 753 assembly STEP solids.

Digital validation passes 2,959 changed-interface pairs, 11 release poses, 36 site poses and 1,001 linkage closure samples with no checked unintended collisions. Opposing pads each contact 660 mm² of the same modeled lower leg; screw heads seat and nominal thread insertion is 8 mm. Nominal jaw-to-collar clearance is 1.5 mm and bolt-to-collar clearance is 6.41 mm. Controlled screw/plate dimensions plus an assumed 3–5 mm old-strip band give 6.6–9.4 mm insertion into 8 mm through wings; the specification requires at least 6 mm effective full engagement and tip clearance. Root export verification checks all five custom pairs and independently reconstructs the 1,192.375 mm² DXF profile against the STEP. Current native hashes agree across the CAD, support, drivetrain, tolerance, envelope, site and delivery reports. Browser comparison and detail inspected; five scripts, 33 local links, mesh identity, BOM quantities, ZIP contents and Q7 preservation checked.

**Validation status: corrected dimensioned prototype; not a fabrication or hot-operation release.** The physical lower gap, strip thickness/condition, absolute support positions and full travel remain unmeasured. Old-yoke material/strength, clamp grip/preload, thread strength, purchased-part fits and functional alignment require actual inspection. The clip beam calculation uses assumed contact resultants and K=2; it is not an installation load or fatigue rating. Q7's motor/tire thermal evidence gaps and physical heat/load/commissioning requirements remain. No physical mechanism, heat or unattended-operation test is claimed.

## Rev Q7 — full casing, front capture, tolerances and heat audit — 2026-10-15

Branch `codex/q7-qualified-interfaces`; milestone tag `rev-q7-front-capture`. Prior milestone tags, Q4 native snapshot and Q6 audit remain preserved. Git status and native provenance were inspected before regeneration; recovery files remain local. No remote push, supplier upload or order.

New reverse photograph7408.jpg revealed that the old near-wheel tube clamp occupied the cast flange/bolt region. Added explicit photo-derived wormhead, paired flange strips, existing bolt-head stations and swivel-pad envelopes. Following the user's proposal, Q03 now captures broad opposing flange-root faces at provisional Z=-65 using a removable Q05 flat keeper, two stock5mm spacers and two M4×20 screws. Existing housing bolts remain untouched. One stock WalravenCR3379028 clamp sits on the cap-side tube at provisional Z=-175. Support spacing110mm gives ideal transverse reactions+1.591F/-0.591F; the rejected pair of closely spaced rear clamps is retained in research as an alternative, not the current design. Casting dimensions and rear band position are photo estimates, not measured fits.

Replaces the discontinued clamp and adjusts mounting height35→25.4mm and its bolt5/8→1/2inch. Specifies a custom certified17-4PHH1025 axle with full-round5.985±0.002mm journals and radiused forward D-flat. Exact D-section static calculation is412.1MPa at150N/1.35Nm with explicitK=2 allowances, ratio2.18 against a stipulated900MPa allowance; no fatigue or assembly load rating. Front bearing locates and rear outer ring floats with0.10–0.20mm flange gap. Adds controlled adhesive retention, exact pivot shoulder/bush/axis budgets, M4×20 motor bolts, stainless cover screws with corrected countersinks/tap depth, and a second threaded cable gland.

Saved matching native, assembly STEP, five custom-part STEP/reference pairs, one matching keeper DXF, manifest, review ZIP,63-row linked BOM, source generators/parameters and interactive comparison/screenshot. Native SHA256 `80385afbe100753590eb04c6001d8a3da9ae9a00296deb15f3b485c5f5a5e0da`;104 modeled component groups/754 assembly STEP solids. Digital verification passes3,055 changed-interface pairs,11 release poses,36 site poses,1,001 linkage samples, explicit front contact/hard-stop/bolt seats, drivetrain, broad clamp/gland envelopes, tolerance arithmetic, service paths and STEP round trips. `research/verify_exports.py --revision revisions/rev-q-machined` independently verifies native/STEP integrity and keeper DXF area1048.375mm²; the original root export check also passes. Viewer meshes,63 BOM rows, archive contents and27 local links agree. Browser comparison visually inspected with the surrounding structure visible.

Completed reproducible heat calculations and primary-source research. Motor rated-point loss is3.776W; motor ambient/duty limits and tire temperature/UV/creep qualification remain unavailable. The former small controller box fails the sustained0.70A sensitivity at the pessimistic carrier thermal resistance. BOM now selects105°C Alpha motor/sensor cable, MeanWellGST60A12-P1J with published derating, shaded Hammond1554V2GY box and two genuine DS18B20+ sensors with DS2482 interface. These selections and the larger box heat screen are not measured whole-assembly thermal qualification. Portable control core adds fresh two-sensor readings, separate trip/reset thresholds and latched faults with cooled local rearm;27 scenarios plus48 hardware-gate cases pass with address/undefined-behavior sanitizers. Physical thresholds remain uncommissioned. Schematic, PCB and embedded adapters are next board work, not delivered fabrication files.

**Validation status: dimensioned prototype; fabrication and hot-operation release remain held.** Required field data are the actual front casting contour/throat and its co-swivel behavior, rear clear annular tube band, complete window travel, real load/preload/grip and hot operating duty. Required incoming/shop checks are the clamp boss/thread depth, purchased fastener depths, axle certificate, actual bearing/pivot/shaft fits and functional alignment. No physical fit, strength, fatigue, heat or unattended-operation test is claimed. New support geometry adds material; no new price reduction or delivered CNC quote is claimed.

## Rev B thermal requirements supplement — 2026-10-15

Records the user's sunroom ambient above100°F. Adds `controls/rev-b/THERMAL_REQUIREMENTS.md` and links it from the board architecture. Provisional design targets are50°C ambient and a70°C solar-heated mechanical sensitivity case, not measured maxima or qualified operating ratings. Requires separate motor/board temperature sensing, local latched shutdown and cooled local rearm, component derating, hot fit checks and enclosed hot-soak validation. Corrects the architecture's motor-only cable statement to reserve a separately designed temperature-sensor connection.

Documentation-only: native CAD, exports, BOM and portable control implementation unchanged. Existing source ratings and thermal sensitivity numbers checked; local document link and Git diff checked. Thermal sensor selection/wiring, trip/reset thresholds, firmware/schematic implementation, actual peak site temperature and motor/board hot-spot tests remain unresolved. Prior model tags and fabrication hold remain intact.

## Rev Q6 fit audit and controller Rev B — 2026-10-15

Branch `codex/q6-fit-and-controls`; milestone tag `rev-q6-fit-audit`. Q5 remains preserved at `rev-q5-integral-bearings` and pricing commit `a1478d5`. Working tree was clean before changes; native recovery files retained. Q5 screenshots moved under reference/q5_* rather than mislabeled as Q6. Historical Q5 pricing now rebuilds against a preserved BOM and tagged native, not the changed Q6 quantities.

Corrects the cable entry: the selected8mm-thread gland could not accept a nut through the8mm wall, and a long-thread trial had inaccessible internal socket access. The final Q6 design retains stock LAPP53111200, taps the rear wall M12x1.5 atX=-12.5,Y=-104.5, removes the motor-side nut and adds its conservative gland envelope. E22 quantity2→1; the remaining nut belongs to the separate electronics box. External24mm tool envelope clears the body and gland-to-motor gap is6.593mm. Expands contact-side stop slots2degrees: the measured pulley range otherwise produced−0.15…+0.85mm indentation at the zero stop. Nominal0.35mm reference contact is now reachable across127.732–129.732mm pulley diameters at−1.566…+1.619degrees. The indentation is not a calibrated preload.

Saves matching native FreeCAD, assembly and six part STEP files, machining manifest/review archive including FIT_AUDIT.md,57-row BOM, viewer and new comparison screenshot. Native SHA256 `6b6e63432d1646e6b53cd41eeb55667085d8a39a0ea3d3372f3c597a3eb82239`.93 modeled components. Nominal changed-interface checks,11 release poses,36 site poses,1,001 linkage samples, support/drive/service checks, part STEP round trips and repository export integrity pass. The audit separately records unknown tolerances; nominal passes are not blanket fit acceptance. Browser Q4/Q6 cutaway visually checked.

Mechanical release remains held: obsolete clamp replacement and bridge interface, purchased shaft/bearing tolerances and shaft material/strength, paired-pivot alignment/endplay, screw bottoming/runout, actual operating load/travel/preload, hot bearing behavior and wire routing. Detailed source/provenance and proposed inspection conditions are in audit/FIT_AUDIT.md. No supplier upload or fabrication order.

Starts controller Rev B: retains XIAO C3/DRV8871/INA219 and specifies independent NC hard limits, NC/NO diagnostics via input expander, one-direction-only hardware gates, watchdog plus latched permit and local rearm. The portable C++17 core passes19 scenarios plus48 gate truth cases with address/undefined-behavior sanitizers. This is host-tested logic and board architecture, not an electrical schematic release, routed PCB, embedded build or flashed controller. Hardware adapters, persistent storage implementation, board power/reset review, PCB/ERC/DRC, sensor/current/travel calibration and bench validation remain. No unattended operation is qualified.

## Rev Q5 pricing audit — 2026-10-15

Documentation-only update on `codex/integral-bearing-q5`, tied to model commit `aa1a9ff` / tag `rev-q5-integral-bearings`. Preserves all native CAD, source geometry and machining exports. Adds a dated 57-line linked price ledger, reproducible pricing generator, CSV and JSON totals. Stock hardware including the protection controller budgets $305.07–$434.37; shipping allowance $40–$80; optional room sensor $5.95. Three CNC parts remain unquoted. CNC scenarios are arithmetic examples, not supplier estimates. Eighteen rows use explicit allowances, four listing prices are out of stock, and two observations are retained from 2026-10-14. Whole packs are counted. Shop finishing replaces buying a hand reamer in this budget; its cost remains within the unknown machining quote.

Validation: all BOM IDs, quantities, SKUs and priced purchase-pack counts checked; native SHA256 unchanged; delivery integrity checks pass. Physical status is unchanged: shaft strength, replacement clamp fit/grip, actual operating loads, travel, spring calibration and protected controls remain unqualified. No manufacturing release, vendor upload, purchase or remote push.

## Rev Q5 integral bearing support / short pivots — 2026-10-14

Branch: `codex/integral-bearing-q5`; milestone tag: `rev-q5-integral-bearings`. Q4 remains at `rev-q4-compact-drivetrain`, with byte-identical native, mesh and BOM snapshots in `revisions/rev-q-machined/reference/`. Git status was inspected and clean before regeneration. FreeCAD recovery files were retained.

Two sealed SMB F626-2RS bearings replace the separate bearing-post assemblies. Both seat in one 19H7 through-bore in an integral enclosure saddle, behind the wheel. Their centres are 12 mm apart; wheel-centre overhang is 24.7 mm. The outer bearing post, four bearing screws and their mounting pedestals disappear. A stock 60 mm D-shaft replaces 80 mm; wheel hub and coupling provide opposed light axial stops through two stock 2 mm inner-ring spacers, with 0.15 mm nominal free axial float. The final shaft collar is removed. A stock Heyco plug covers a straight nose tooling port. No bare aluminum running surface is used.

Pivot shoulders shorten 20→10 mm and thread into stepped fixed-bridge bosses. Moving bushings remain; fixed bushings, spacers, shims, washers and nyloc nuts are removed. Nominal thread engagement is 6 mm, moving-bushing endplay 0.30 mm. The rear cover access slot accommodates 17 mm forward screw withdrawal. The motor moves 12.35 mm rearward versus Q4 to accommodate the bearing pair, while the nose shortens. Nominal housing length 215.5→192.5 mm, width 71 mm unchanged. Custom finished aluminum 868.14→823.41 g (44.73 g / 5.15% less); modeled component groups 105→92; custom machined pieces remain three. These are CAD measures, not quoted CNC savings.

Saved native FreeCAD, assembly STEP, six individual machining/reference STEP files, manifest/review ZIP, 57-row linked BOM/CSV, supplier evidence notes, source parameters/generators, synchronized Q4/Q5 viewer and final screenshots. Native Q5 SHA256: `048c37899f1200da0ccc1fdfe512fe9a888b26efe8086d0440609b22597b065c`.

Validation: 92 native component shapes /742 assembly STEP solids; 2,086 changed-interface pair checks; nine release/spring samples, 27 site poses and 1,001 straight-linkage samples pass. Motor pedestal contacts, clamp faces, integral bearing backing, pivot thread backing and sidewall material continuity pass. Drivetrain tests check bearing flange seats, inner-ring spacer contacts, coupling insertion/end gap, axial float, tool-bore clearance and plug-to-wheel-fastener clearance. Six part STEP round trips, pilot stock, bench cover lift and 0–17 mm pivot withdrawal pass. Repository export checks, BOM/archive/native/mesh agreement, 27 local links and both shipped spring transforms at nine poses pass. Browser assembled, cutaway, housing-only and released site views visually inspected.

Important tradeoff: the overhung 6 mm D shaft is not strength-qualified. A conservative 5 mm circular-core screen at assumed 150 N radial load gives 302 MPa bending, 0.192 mm tip deflection and 317 MPa equivalent stress with 1.35 Nm torque; at 50 N, bending is 101 MPa and deflection 0.064 mm. Bearing reactions are checked against the selected supplier static rating, not treated as a system safety factor. Actual preload/contact load and shaft alloy/yield/fatigue are unknown. Qualify the shaft at measured load or revise material/diameter before fabrication. Also unresolved: obsolete stock clamp replacement/dimensions/grip, site travel and estimated 5 lbf effort, bearing flange/fit and hot endplay, hub/coupling axial grip, pivot retention/root fatigue, spring curve, machining supplier tooling/tolerance acceptance, gland/wire/service access, environmental performance and protected controls. Digital clearance is not physical proof. No manufacturing release, supplier upload, purchase or remote push.

## Rev Q4 compact drivetrain / lighter enclosure — 2026-10-14

Branch: `codex/compact-drivetrain-q4`; milestone tag: `rev-q4-compact-drivetrain`. Q3 remains at `rev-q3-compact-rear-spring`, with a byte-identical native and mesh snapshot in `revisions/rev-q-machined/reference/`. Git was clean before regeneration; native GUI/recovery files were not deleted.

The motor, coupling and motor mounting pedestals move14.5mm toward the wheel. A purchased80mm shaft replaces100mm. The retained25mm flexible coupling's wheel-side hub provides rear axial location through the existing2mm spacer; the rear clamping collar and its included screw are removed. Rotating the front bearing block180° about vertical exposes its inner ring directly to the remaining front collar, permitting the spacer relocation. Both radial wheel bearings retain48mm spacing. The modeled shaft insertions stay12.5/11mm, shaft-end gap1.5mm, and front collar has2.5mm shaft-tip reserve. This geometry does not establish axial grip or torque capacity.

The rear pivot/spring station moves forward14.5mm; the two housing clamps stay in place to avoid the original swivel bosses. Bridge socket relief and an R2 moving-ear relief clear the rear clamp bolt. Nominal body length230→215.5mm and width77→71mm; floor and side walls8→5mm, with8mm nominal end walls. Mounting supports, bushing lands and local load paths remain. Cover apertures, screw locations, withdrawal openings and all matching exports follow the new geometry. Motor screws change from M4×20 to M4×18; bearing screws retain4mm nominal engagement. Custom finished aluminum1.267→0.868kg:398.7g /31.5% less. Smaller stock envelope and finished volume are not a supplier quote. Verified shaft/collar subset saving is$4.99 before tax/freight; screw-pack difference and CNC cost remain excluded.

Saved native FreeCAD, matching assembly STEP, six single-part STEP files, machining manifest/review ZIP,62-row linked BOM/CSV, selection evidence, source parameters/generators and synchronized Q3/Q4 comparison. Native Q4 SHA256: `73dc5547af520a4f023b3f56154b7c57c2b5973f4e1a00ceeb6e9591b88242fb`.

Validation:105 native components /762 assembly STEP solids,2,881 changed-interface checks, nine release/spring poses,27 combined site poses and1,001 linkage samples pass. Six drivetrain mounting seats, two schematic clamp faces, four pivot lands and sidewall continuity probes pass. New checks confirm three bearing-inner-ring contact interfaces, coupling insertions/end gap and floor thickness. A conditional150N floor-strip screen gives27.45MPa /0.049mm under its stated assumptions; it is not FEA or a mechanism load rating. The shaft-strength screen is also conditional and does not qualify its unknown alloy, fatigue or combined load. Six part STEP round trips, pilot stock, bench cover lift, pin withdrawal, repository export integrity, BOM/archive/mesh consistency pass. Both shipped viewer spring transforms are tested at nine release angles; this caught and fixed a legacy station-ID mismatch. Browser assembled, cutaway, housing-only and motion views inspected.

Remaining physical/release gates: stock clamp selection/dimensions/grip, site geometry/travel and estimated5lbf effort; coupling torque/slip and new axial-stop grip/endplay; pivot retention, bushing fits, spring calibration, thin-wall/ear strength and fatigue, CNC supplier tooling/tolerance/workholding approval, cable-gland/nut/wire/tool access, heat/dust/humidity and protected controls. No manufacturing release, supplier upload, purchase or remote push.

## Rev Q3 shorter housing / forward rear spring — 2026-10-14

Branch: `codex/compact-rear-spring-q3`; milestone tag: `rev-q3-compact-rear-spring`. Q2 remains at `rev-q2-sidewall-pivots`; its byte-identical native file and mesh are also retained in `revisions/rev-q-machined/reference/`. The working tree was clean before regeneration.

Moves the rear spring eye plane 25.175 mm toward the wheel, using the same stock anchor layout as the front station. Both fixed pins are now M4×30 with 11 mm spacers; both moving pins are M4×20 with 5 mm spacers. Removes the former M4×25 and 6 mm spacer from the BOM. A shallow bridge relief clears the relocated upper washers. The rear body and cover move forward 12 mm: nominal housing length 242→230 mm, with width/height, pivot stations and drivetrain mounts unchanged. The rear wall keeps its nominal 8 mm thickness, gland opening and pin-withdrawal access. Custom aluminum mass falls 62.6 g to approximately 1.267 kg. This does not establish a machining-price saving or structural rating.

Regenerated native FreeCAD, assembly STEP, all six part STEP files, manufacturing manifest/review ZIP, 62-row linked BOM, documents, mesh and synchronized Q2/Q3 comparison. Native Q3 SHA256: `f686c68624b42d858dbb75fcf719abcbc80c67e46c8560e7a8b5333c673d4718`.

Validation: 106 valid native components / 764 matching assembly STEP solids; 1,918 changed-interface checks; nine release/spring poses, 27 combined site poses and 1,001 linkage samples pass. The rear spring envelope has at least 4.54 mm nominal motor clearance across the sampled release poses. Six drivetrain seats, two schematic clamp faces, four pivot lands and sidewall material-continuity checks pass. Six part STEP round trips, pilot-stock volume, sampled bench cover lifting/pivot withdrawal, root export integrity, linked BOM/archive and embedded mesh checks pass. Comparison, cutaway, housing-only and motion controls inspected in the browser. These are digital checks, not measured tolerances or a physical load test.

Physical/release inputs remain unresolved: stock clamp replacement/dimensions/grip, site dimensions/travel, estimated 5 lbf operating effort, short pivot retention, bushing fits, spring curve/preload, local ear/sidewall strength and fatigue, supplier machining acceptance, actual cable-gland/nut/wire/tool access, environmental behavior and protected controls. No supplier upload, purchase, manufacturing release or remote push.

## Rev Q2 integral side-wall pivots — 2026-10-14

Branch: `codex/sidewall-pivots-q2`; milestone tag: `rev-q2-sidewall-pivots`. Preserves Q1 at `rev-q1-softened-edges`; the working tree was clean before regeneration. A byte-identical Q1 native file and physical mesh snapshot are also retained in `revisions/rev-q-machined/reference/` for direct comparison.

Both broad internal moving uprights are removed. Short pivot/stop ears attach to the right side wall through radiused roots; separate low left-side tabs retain the spring-anchor adjustment slots, now with closed upper ends. The wall provides the load path to the floor. Pivot axis, fixed bridge, spring endpoint positions, bushings, motor and bearing mounts and purchased-part quantities remain unchanged. Q1's exterior edge radii are retained. Body mass drops54.5g (1086.0→1031.5g); total custom aluminum is1.329kg. No stiffness, fatigue, CNC-cost reduction or load rating is inferred from the mass reduction.

Regenerated native FreeCAD, assembly STEP and six part STEP files, manufacturing manifest/review ZIP, BOM/documents, meshes and synchronized Q1/Q2 viewer. The viewer adds a Housing only control and starts in virtual section. Both versions' virtual cuts remove the near-wall skin while keeping their real spring tabs visible. This display operation does not modify either native model. Native Q2 SHA256: `801d5f53a84b8a3ea1005f0142dae6000614ddbdca39abe4e92f430637175e64`.

Validation:105 valid components,763 assembly STEP solids,1,129 changed-interface checks, nine release/spring poses,27 combined site poses and1,001 straight-linkage samples pass. Six motor/bearing seats, two schematic clamp faces and four pivot lands remain supported. Added material-continuity probes verify each pivot-to-wall, wall-to-floor and spring-tab-to-floor path, plus removal of the central web. All six part exports return valid single solids; export matching, pilot-stock volume, bench cover lift, pivot withdrawal, root export integrity, linked BOM/archive and embedded mesh checks pass. Browser cutaway, housing-only and motion controls inspected. Digital continuity is not a structural calculation or physical test.

Unresolved physical inputs and release gates remain: stock clamp replacement/dimensions/grip, old housing/site measurements and travel, estimated5lbf operating effort, pivot retention, bushing fits, spring curve/preload, local side-wall and ear bending/fatigue, supplier cutter reach/workholding/finishing acceptance, cable/tool access, environmental performance and protected controls. No purchase, supplier upload, manufacturing release or remote push.

## Rev Q1 softened exterior edges — 2026-10-14

Branch: `codex/softened-edges-q1`; milestone tag: `rev-q1-softened-edges`. Prior Q is preserved at `rev-q-machined-study`; the working tree was clean before regeneration. Adds R2 mm to the moving body's outside bottom perimeter, R0.5 mm to the cover's exposed upper perimeter, and R1 mm to the fixed bridge slab's upper/lower perimeter. Internal wall-to-floor junctions, cover underside and mounting seats remain flat. Purchased parts and quantities are unchanged. Custom-part mass is now1.384kg.

Native FreeCAD, assembly STEP, all six individual STEP variants, meshes, machining manifest/review ZIP, documents, comparison viewer and screenshots are regenerated together. Verification passes for105 native components,763 assembly STEP solids,1,129 interface checks, nine release poses,27 combined site poses,1,001 linkage samples, six drivetrain seats, two clamp seats and four continuous pivot lands. Individual STEP round trips, bench service paths, root export integrity and delivery consistency pass. Browser comparison and cutaway inspected. Native SHA256: `a23ee38a0fb1a76d14e03ea9593a9b92d4979034faa6e2232dff64cf958a7c22`.

Validation remains digital only. Q's unresolved clamp dimensions/availability/grip, pivot retention, CNC supplier preflight, actual fit/load/travel, spring calibration, cable/tool access, environmental performance and protected controls remain open. No manufacturing release, supplier upload, purchase or remote push.

## Rev Q machined housing comparison — 2026-10-14

Branch: `codex/machined-housing-q`; milestone tag: `rev-q-machined-study`. Preserves the corrected Rev P3 native model and every earlier milestone. The user's deferred machining comparison is implemented as a separate study under `revisions/rev-q-machined/`.

One 6061 moving tub integrates the floor, walls, motor/bearing pedestals and pivot webs. A separate machined fixed bridge retains two stock pipe-clamp interfaces; a stepped four-screw service cover completes the enclosure. Stock motor clamp, bearing blocks, shaft, coupling and wheel remain. Eleven installed flat custom pieces become three machined parts; net assembly reduction is14 screws,18 nuts,eight washers and six loose spacers. Calculated custom-part mass rises from0.514 to1.386kg. The custom-part envelope changes67.6×92×248 to77×89.4×242mm: wider, slightly shallower/shorter. No delivered-cost saving is claimed; no CNC quote was obtained.

Saved:105-component native FreeCAD model and matching763-solid assembly STEP; three individual single-solid machining STEP files with7.8mm pivot pilots, three finished-bore references, machining/material/tapping manifest and review ZIP, source parameters/generators,64-row linked BOM/CSV/browser table, manufacturing/service/load notes, synchronized P3/Q viewer with virtual section, screenshots and verification reports. The native/finished references retain8mm nominal pivot bores requiring8H7 finishing for the selected bushings. The bridge provides22mm clamp-bolt recesses around a conservative17×7mm head envelope. The rear pin-access relief stops before the moving bushing land; all four lands are explicitly checked for continuous surrounding metal.

Verified:1,129 changed-interface pairs, nine release poses including spring envelopes,27 combined site/release poses and1,001 straight-screw axis samples. No checked unintended interference. Six drivetrain feet and both schematic clamp faces seat on the new supports; all four pivot lands retain support. Bench cover lifting after detachment and pivot withdrawal pass sampled paths. Native/STEP centroid error0.00001529mm, aggregate relative volume error3.16e-07, maximum individual relative volume error4.4e-06. All six part STEP files return valid single solids; manufacturing-pilot volume differences match the intended stock. Source/browser syntax, embedded meshes,64 linked BOM rows, archive contents and prior-model preservation pass delivery checks. Root export-integrity verifier also passes. Browser comparison, virtual section, surrounding structure and shared motion controls were inspected.

Unresolved: replace discontinued stock housing clamp and establish its mounting connection; inherited pivot-thread/nyloc retention; supplier CNC preflight/tool reach/workholding and tolerance acceptance; actual bushing fits, cover fastener finish and gland/cable/tool access; housing strength/grip, site measurements/travel, estimated5lbf load, true mass/CG, spring force curve, traction, thermal/humidity/dust performance and end-limit/jam/runtime control implementation. Q bearing screws now have4mm nominal engagement rather than P3's marginal bottoming reserve. Conditional spring target is21.18N each; this is a calculation using inherited assumptions, not calibrated hardware. This completes a comparison study, not a fabrication release or physical proof. No vendor upload/order, remote repository or push.

## Rev P3 supplier-interface audit — 2026-10-14

Branch: `codex/catalog-interface-audit`; milestone tag: `rev-p3-supplier-audit`. Preserves P2 and every earlier model milestone. Archives supplier-page evidence, motor/driver/enclosure drawings and a75-row evidence ledger. Successful retrieval is explicitly distinguished from dimensional proof; blocked distributor refreshes and selector-only links remain identified. This is an audit/correction milestone, **not completion of the fabrication design**.

The E-S motor manufacturer drawing was recovered through the browser. Corrected the modeled front boss from2 to6mm projection and shaft D-flat from9.5 to12mm; confirmed7mm eccentricity,26.5mm gearbox,47mm rear envelope and21.5±0.5mm output projection. Updated source, native, assembly STEP, mesh and viewers together. Existing flat DXF contours and purchased SKUs/quantities remain unchanged. Repaired F25/F35 links, corrected Hammond assembled height to61mm, recorded unavailable supply/prototype-board stock and the16AWG fuse-lead versus26–20AWG terminal mismatch. The cutting ZIP and review documents now explicitly hold full fabrication.

Verification:159 valid native shapes,817 STEP solids;8,967 nominal changed-part interference checks; nine release and45 site poses; nine DXF/STEP round trips. Separate corrected-boss test against every modeled component passes, with3mm coupling gap; shaft profile matches the drawing-based construction. Six drivetrain-foot seating checks and root export checks pass. Delivery verification checks embedded mesh, archive hashes, quantities, unchanged flat contours and preserved Rev O/I/N. Native P3 SHA256: `e42d1260f7235c0a838b2009cd3e2ab19b78f5dee59620e74336fc9a88fea416`.

Open design issues: replace discontinued CADDY clamp with a purchasable stock fitting and adapt its bracket/bolt connection; pivot6mm thread has zero protrusion beyond1mm washer plus5mm nyloc; bearing bolts have negligible reserve to the modeled full-thread span; PCB mounting height/layout and endpoint brackets remain incomplete. Manual2A driver regulation/fuse cannot provide a latched cutoff for the1.6A-stall motor; protected current/time control is not implemented. Physical grip, tire tracking/traction, spring force, measured load/travel, temperature and cable motion remain unproven. User preference is stock pipe clamps, with SendCutSend CNC6061 adapters permitted as a fallback; no custom clamp or CNC part has been selected/quoted. No supplier contact, upload, purchase or remote push occurred.

## Rev P2 housing-clamp connectivity representation — 2026-10-14

Branch: `codex/housing-clamp-connectivity`; milestone tag: `rev-p2-clamp-envelope`. Preserves the prior P1 milestone. The user identified another disconnected connection: the simplified housing-clamp band was1.312675mm away from its mounting-boss envelope at both stations. The fixed19mm root had not followed the band radius. The stock product has a factory-welded cap nut, confirmed in the nVent454005 product page; the model had omitted that attachment. P2 derives the boss root from the band radius and connects the schematic closure lugs with webs. The assembly envelope is one connected solid per clamp, but is explicitly NOT supplier CAD, a weld fabrication drawing or verified purchased-part geometry.

Native/STEP, mesh, review render, viewer labels and procurement/assembly notes are updated together. No purchased SKU/quantity or DXF contour changes. The new connectivity check covers both assembled clamp envelopes, band/liner contact and mounting-face seating on the backbone (~75.398mm² nominal contact each). It checks connections inside a named component, which prior pairwise collision checks omitted. Validation passed:159 native shapes /817 matching STEP solids,8,967 nominal interference pairs, nine release and45 site poses,22,824 spring-adjustment checks, all nine DXF round trips, root export checks and inventory/cut-file preservation. No unclassified collisions in that scope. The old motor-clamp seating correction remains intact.

This is a representation correction, not completion of the housing-mount design. Unresolved physical/manufacturer dimensions include the assumed35mm seating offset, nut/boss shape, usable thread depth, hinge/closure geometry and grip/load capacity. Confirm a dimensioned actual stock clamp before committing the dependent plate geometry. Other physical load, traction, spring calibration, endpoint mounting and controls commissioning requirements remain. Manufacturing release and physical validation remain false. No custom welding, supplier upload/order or remote push is requested or performed.

## Rev P1 motor-clamp seating correction — 2026-10-14

Branch: `codex/motor-mount-contact`; milestone tag: `rev-p1-motor-mount-contact`. Previous Rev P remains at `rev-p-value-prototype`. Corrects an inherited 180° inversion of the stock37mm motor clamp. Its mounting feet now point down and seat on both10mm spacers. Uses exact supplier STEP bore datums; motor and output shaft remain in place. No new purchased parts, quantity changes or cutting contours. Updated native FreeCAD, assembly STEP, tessellation, viewers, CAD render and assembly/BOM orientation notes together.

The old collision-only checks did not establish support continuity. A new saved-CAD check measures six drivetrain support contacts, full annular seating area (~15.708mm² each), motor bore and M4 mounting-hole alignment, and nominal screw engagement (4.825mm motor /5.825mm bearings). It explicitly rejects the former inverted clamp, whose nearest spacer-to-clamp gaps were about5.795mm. Geometric contact is not a bolt-preload, torque capacity or stiffness rating.

Validation passed:159 native shapes /823 matching STEP solids and nine DXF round trips;8,967 expanded interference pairs; nine release and45 combined site poses;22,824 spring-adjustment pair checks; repository export checks and delivery consistency checks. No unclassified interference in that checked scope. Browser cutaway visually inspected. Prior milestone and historical Rev I/O geometry are retained. Physical load, clamp fit/grip, spring calibration, tolerance, endpoint mounts and controls commissioning remain unresolved; manufacturing release and physical validation remain false. No supplier order, upload or remote push.

## Rev P implemented value engineering — 2026-10-14

Branch: `codex/value-engineering-p`; milestone tag: `rev-p-value-prototype`. Preserves Rev O unchanged. Replaces torsion springs/mandrel sleeves with two catalog extension springs beside the drivetrain, changes fixed ears and moving ribs, shortens the pivot shoulders40→20mm and simplifies their spacer stacks. Retains the bushings, two support stations, actual drive and flat enclosure. The hardware-store hinge and unquoted bent tray from study P were deliberately rejected after integration review. Smaller PCB mounting kits replace the bulk assortment; their installation remains a dry-fit step in the separate controller box.

Saved: native FreeCAD, matching assembly STEP, nine DXF/flat STEP profiles, fabrication ZIP/material manifest/drawings,75-row linked BOM, assembly/calibration instructions, source generators, comparison render and synchronized O/P viewers. Only P02/P04 cutting contours differ from O. Seven fewer modeled components:159 versus166; outer shell retained. Priced purchase substitutions subtotal$39.90 lower, before unquoted shoulder-screw/fastener-pack/cutting/freight/tax differences; no net delivered saving claimed.

Verified:159 valid native components /823 matching STEP solids;8,939 changed-part checks; nine release samples;45 combined site/release poses;1,001 axis-closure samples; nine DXF closed-contour/STEP round trips. Separate adjustment screen:12 poses,24 conservative spring envelopes and22,824 pair checks, no interference. Spring lengths48–66.683mm within catalog48–80mm; nominal stop contact8.8203°. BOM inventory,75 linked rows, five browser scripts,30 local links, embedded-viewer/model agreement, archive hashes and unchanged O native SHA checked. Root CAD export validation passes. Browser nominal cutaway and48° window /8° release with surroundings inspected without console errors.

Digital revision complete; **physical validation/manufacturing release remain false**. Calibrate the unpublished spring force curve to roughly19.47N each; instructions include an approximate2L-water method. Inherited unresolved items: clamp boss35mm assumption/thread depth, discontinued-clamp supply/grip, housing condition, measured load/traction/endpoints, actual limit brackets/flags, cable/tool sweep, tolerance/fatigue/environmental performance and controls commissioning. Four bushing seats still require8H7 reaming. No automatic-control firmware is supplied. No supplier upload/order or remote push.

## Value-engineering study P — 2026-10-14

Branch: `codex/value-engineering-p`. [Cost and force review](research/value-engineering-p/README.md) evaluates stock hinges with enclosed extension springs, folded tray consolidation and smaller electronics hardware purchases. No new model or cutting files released; Rev O is unchanged. Reproducible planar spring travel/lever calculation and priced gross purchase differences saved. Catalog price/arithmetic checks do not establish hinge strength, full CAD clearance, spring force, fit or net delivered savings. Actual load/travel, clamp grip and endpoint mounting remain unresolved. Native Rev O SHA retained and checked; no CAD regeneration performed.

## Rev O fabrication and purchasing prototype — 2026-10-14

Git tag: `rev-o-fabrication-prototype`; branch: `codex/fabrication-rev-o`.

Details Rev N with two catalog Lee torsion springs and full untrimmed legs, retained shoulder-screw pivots with igus bushings and stock spacer stacks, adjustable spring anchors, mechanical release stops, captive nuts and bolted flat enclosure panels. Earlier models remain unchanged. Full added-hardware bounds are approximately 75.2 ×144.7 ×250.4mm, including fastener heads. This is larger than N's concept envelope because real spring legs, anchors and retained joints now have space.

Saved: native FreeCAD and matching assembly STEP; nine closed DXF/flat STEP profiles (11 installed pieces plus an optional fit coupon); printable drawings; SendCutSend ZIP with material/quantity manifest; 72-row linked BOM in HTML/Markdown/CSV; assembly and procurement notes; parameters/generators; load and stop checks; CAD renders and synchronized N/O interactive comparison. No assembly STEP is included in the cutting ZIP. All cutting files are flat; four 7.8mm pilot holes require post-cut reaming to 8 H7.

Verified: 166 valid native component shapes and 542 matching STEP solids; 9,519 changed-part nominal pair checks; spring-leg envelopes at three release poses; nine release samples and 45 combined site/release poses; 1,001 axis-closure samples. No collisions within the checked scope. Nine DXFs independently rebuild into closed faces matching their flat STEP geometry. Nominal stop contact occurs at 8.82° release, within the spring's catalog angular travel at the specified preload. Root export checks pass. Delivery checks cover Python and five browser scripts, 30 local HTML links, all 72 linked BOM rows, selected catalog inventory quantities, ZIP/master equality and preservation of revisions I through N. Comparison render, cut layout and browser nominal/cutaway/combined-motion views inspected.

Unresolved physical inputs: actual clamp boss radius/thread depth, clamp availability and torsional grip, housing condition, actual load/traction, travel/endpoints and endpoint bracket geometry, spring preload/tolerances, strength/fatigue, tool access and cable sweep, thermal/UV/humidity/dust performance and control commissioning. The nominal clamp boss radius is assumed to be 35mm. Buy/check clamps and the coupon before the complete plate set. The enclosure is not dust-tight; the controller is separate. Some BOM links are dimension selectors or field-fit procurement references, not confirmed in-stock exact products. Prices and pack counts require checkout confirmation; no delivered-cost quote or lowest-cost claim. Smart firmware remains unimplemented. **Prototype quote/fit package only; physical validation and manufacturing release are false.** No purchases, supplier uploads or remote push.

## Rev N integrated mounting prototype — 2026-10-14

Git tag: `rev-n-integrated-study`; branch: `codex/integrated-rev-n`.

Reconsiders the mounting load path: two stock pipe-clamp envelopes bolt directly to a structural roof/backbone. Two short internal pivots and paired torsion-spring envelopes replace Rev M's three long support eyes, third clamp, long hinge shaft and external extension spring. A narrow moving cradle sits inside tapered metal skins. Rev M and earlier models are preserved. Nominal added-hardware bounds are approximately 68 ×145 ×221 mm versus Rev M's 125 ×149 ×228 mm: 46% narrower, approximately 49% smaller bounding-box volume, not a material-volume comparison.

Saved: native FreeCAD and matching assembly STEP, five flat DXF/STEP profiles, concept wrap STEP, source parameters/generators, parts-change register, load screen, synchronized interactive comparison, CAD comparison render and cut-file layout. The roof-off view is a cutaway, not a demonstrated service sequence.

Verified: 108 valid native component shapes and 436 matching exported STEP solids; 3,336 changed-part nominal pair checks, nine release samples and 45 combined site/release poses pass the checked interference scope. Five DXFs rebuild as closed faces matching flat STEP geometry. Axis closure retains 1,001 samples. Existing repository export checks pass. Delivery checks cover source syntax, four embedded browser scripts, 24 local links, architecture counts and preservation of revisions I through M. Browser nominal, cutaway and 48° window / 8° release poses with surroundings were inspected, then restored to nominal.

Load screen uses estimated 5 lbf pull, assumed friction and mass; it predicts up to about 163 N front-pivot reaction and 1.4 N·m clamp-pair torsion. These are design loads, not verified capacities. Unresolved: measured running/breakaway force, real travel and site clearances, clamp grip/condition, exact stock pins/bushings and axial retention, stock torsion springs with legs/free angles/preload/end restraint, joint strength, formed-wrap bend development and skin attachments, complete tool/service access, thermal/UV/humidity/dust performance, wiring and protection commissioning. Coil envelopes are not dynamically validated springs. This is an architecture prototype, not manufacturing release or an order-ready parts list. No purchases, supplier uploads or remote push.

## Rev A prototype — 2026-09-12

Git tag: `rev-a-prototype`

Initial photo-based friction-drive design: spring-loaded aluminum arm, silicone-tired roller, reversible 12 V motor, direction-specific limit-switch circuit, linked bill of materials and Home Assistant automation template.

Saved deliverables include the native FreeCAD model with colors and component groups, STEP assembly and individual solids, roller STL, plate DXF/SVG drawings, source dimensions/generators, wiring and build guide.

Verified: 48 valid native component shapes; STEP files reopen as valid solids; roller STL is a closed solid; BOM arithmetic and YAML parsing pass. The assembly was inspected in FreeCAD and the offline viewer.

Not yet verified: physical fit, mounting structure, rope-pull force, spring preload, actual limit positions, thermal/obstruction behavior and hardware control operation. Motor-controller firmware is not implemented. This milestone preserves a working CAD prototype, not a fabrication-approved or installed mechanism.

To recover a separate copy without overwriting current work:

```sh
git archive --format=zip --output=/tmp/transom-rev-a-snapshot.zip rev-a-prototype
```

## Rev B enclosure exploration — 2026-09-12

Commit: `3a8f369`, on the history leading to `codex/site-constrained-rev-c`.

Preserves the compact 608-bearing module and rounded enclosure study before the user chose exposed metal and emphasized the surrounding structure. Valid isolated geometry and nominal/service module clearances; no building fit validation. Superseded as an installation proposal, retained under `revisions/rev-b/`.

## Rev C site-constrained mounting study — 2026-09-12

Git tag: `rev-c-site-study`; branch: `codex/site-constrained-rev-c`.

Adds photo-derived carrier web/flanges, roof-attachment bridge and neighboring frame, tube supports, pulley guide, cross-shaft, screw/crank and an assumed movement reservation. Reorients the exposed compact drive toward the capped tube and adds two carrier clamp shoes, legs and a lower saddle angle. The old mounting spine was shortened after it collided with the new crank reservation. R4 screenshot is a construction reference, not a source of manufacturer dimensions.

Verified: 78 valid native component shapes; saved native file reopened; seven STEP exports reopen as valid solids. No unclassified overlap with the estimated site or linkage reservation at 0° and 8° roller-release positions. Moving-to-new-mount checks pass; ten modeled load-path interfaces touch without volume overlap. Review images rendered from CAD meshes with depth testing; review script syntax and local links checked.

Unresolved: all site dimensions, carrier motion relative to roof, actual linkage travel, mounting condition/capacity, clamp force and anti-slip capacity, final bolted joint detail, local guards, limit placement and physical torque/thermal commissioning. The native assembly is a packaging model, not a solved mechanism or fabrication release. FreeCAD GUI inspection for this revision was unavailable while the Mac was locked; a presentation macro is included. Geometry and checks are in `revisions/rev-c-site/`.

## Rev D housing-pivot correction — 2026-09-12

Git tag: `rev-d-pivot-correction`; branch: `codex/pivot-kinematics-rev-d`.

User-identified pivots resolve the joint topology: short capped-tube-side pin A supports the swiveling housing/pulley; long output shaft C carries the crank; screw-to-crank pin B connects a straight sliding screw. Corrects Rev C's angled screw meeting a fixed housing and supersedes its fixed-carrier motor mount. Drive and a proposed pair of housing clamps now follow the housing swivel. Exact coordinates, offsets and endpoint angles remain unmeasured.

Saved: 70 native component shapes, nominal STEP and adapter/clamp STEP exports, analytic pose solver, browser motion review, FreeCAD motion-control macro, CAD overview and three-pose pivot diagram. Rejected Rev C geometry appears only as an optional comparison in the browser and is excluded from the new native/STEP assembly.

Verified: 1,001 axis-closure samples, 30 sampled CAD poses without modeled site/drive-to-linkage collisions, retained roller alignment; native file reopens and matches physical STEP volume. FreeCAD slider callback tested in memory at four poses against actual tube/screw cylinder axes. Browser side views, angle slider, animate/pause and labels inspected. FreeCAD GUI encountered a macOS accessibility cleanup crash; the saved file survived and was independently verified. A stable GUI dialog session remains unverified.

Unresolved: actual dimensions and travel, internal screw/gear geometry, continuous/intermediate clearance, spring release combined with swivel, tube-clamp suitability/grip, detailed bolted joints, added pivot load, guards and physical commissioning. Earlier BOM totals do not price the changed mounting arrangement.

## Rev E offset transmission and braced supports — 2026-09-12

Git tag: `rev-e-offset-study`; branch: `codex/offset-belt-rev-e`.

Responds to concerns about the two long bent supports and the suggestion to move the motor closer to the housing with a sideways transfer. Introduces a 1:1 HTD belt layout at 45 mm shaft spacing, supported 8 mm input shaft with two additional 608 bearings, common spring cradle for both shafts, paired triangular mount webs, a square tube rail and braced front flange. Retains Rev D's user-identified A/C pivot topology and coaxial screw. Motor center moves from 85.8 to 51.5 mm from the housing axis; rearward motor extent increases 29 mm. Lowest assembly point remains unchanged.

Saved: native FreeCAD, assembly and separate profile STEP exports, generators and parameters, native motion macro with release control, browser review, before/after and site illustrations, stiffness screen, parts-change list and verification report. Previous revision files are unchanged.

Verified: 98 valid native component shapes; assembly STEP volume agrees with native geometry; 1,001 analytic axis samples, 30 crank poses, five spring-release positions against the housing/mount, and 60 combined crank/release poses against fixed site elements; no checked interference. New transmission solids checked for unintended internal overlaps. Native pose callback validates parallel pulley axes and 45 mm centers at combined poses, including reattachment at nonzero release. CAD comparison image inspected. Browser review loaded and its accessible controls read; subsequent interactive UI checking was unavailable when the Mac locked. Native API checks and generated CAD renders completed independently.

Unresolved: real dimensions/travel/torque, belt width and torque rating, pulley supplier dimensions, tension-adjustable cartridge, shaft/bearing retention, fabricated joints/fastener stacks, old housing/clamp capacity, pivot loads, guards and end-limit installation. The old-strap 0.81 mm calculation is an illustrative isolated cantilever screen, not whole-assembly deflection or a rating for the new mount. Only selected stock items have current prices; no complete new delivered-cost total is asserted.

## Rev F direct motor on a housing spring hinge — 2026-09-12

Git tag: `rev-f-direct-spring`; branch: `codex/direct-spring-rev-f`.

Follows the user's simplification: tension-mount the whole direct motor/roller assembly to the worm-gear housing. One wide split collar carries paired braced hinge webs; a 6 mm pin defines spring hinge S parallel to the pulley shaft. The entire direct-drive carriage swings around S, while the housing and new mount still swivel around A. S is placed at roller center height to avoid a nominal tangential-force moment about the spring pivot. Retains the direct coupling and two roller bearings; removes Rev E's belt, extra input shaft/bearings, lower rail and compression-spring floor. Trims unused old pivot tabs from the roller cheeks.

The drive's modeled lowest extent rises 36.24 mm in housing coordinates. Spring eye spacing is 47.89–55.98 mm over 0–8° release; an illustrative 25 N tension gives 31.56 N normal force before gravity. These are assumed layout values, not a selected spring or load rating.

Saved: 61 native component shapes, assembly and five separate metal profile STEP exports, source/parameters, native two-motion macro, browser review with A/B/C/S labels, CAD comparison/site views, parts-change list and validation report. Prior model files are unchanged.

Verified: native/STEP validity and matching volume; 1,001 axis-closure samples; 30 crank poses; nine release positions against housing/clamp; 90 combined crank/release checks against site, trunnion stubs and moving crank/screw; no checked unintended overlap. Selected interfaces touch, with the intentional 0.4 mm clamp split. Native actual shaft axes and expected roller-axis location checked at six combined poses, including callback reattachment after nonzero release. Browser overview, side/released pose, endpoint sliders and animate/pause inspected; restored to nominal 18° crank and 0° release. Root export integrity check also retained.

Unresolved: measured site dimensions/travel/torque, old tube condition and clamp grip, custom collar/carriage fabrication, spring selection and adjuster, travel stop/service catch, pin and fastener retention, guards, physical end-limit placement and motor-protection commissioning. The spring is only a reference shape and is hidden during release; deformation is not modeled. No whole-assembly stiffness rating or complete delivered-price total is claimed.

## Rev G catalog hardware and measured pulley — 2026-09-12

Geometry milestone: `rev-g-catalog-fit`; byte-preserved vendor archive: `rev-g-catalog-fit-exact`; branch: `codex/catalog-hardware-rev-g`. The archive follow-up disables line-ending normalization for original supplier CAD so its stored SHA-256 hashes survive checkout.

Applies the user's confirmed 86 mm housing circumference, corrected 7/8-inch (22.225 mm) pulley width, 1/4–3/8-inch groove opening, and 395 mm circumference measured about 1–2 mm inside the lip. Assuming that offset is radial, the outer diameter is 127.73–129.73 mm; midpoint modeled. The 1-inch Stealth tire spans the outer rims instead of entering the groove.

Replaces custom metalwork with original catalog channels, two steel hinges, two small aluminum grid plates, clamp mounts, bearing posts, spacers/shims, uncut 6 mm D-shaft, collars and a matched AndyMark Nub/wheel. Corrects the 7 mm eccentric motor shaft and the difference between a 16 mm bolt circle and 16 mm square pattern. Two stock worm bands wrap the tube and fixed channel, so the entire motor mount follows housing swivel A. Low-side moving channel clears the tire. Rear plate screws use existing outer holes to clear motor clamps and risers.

Saved: 113-shape native assembly, STEP, source/vendor CAD and measurement provenance, interactive review, CAD rendering, exact linked mechanical parts and pack arithmetic, separate stock plastic limit-switch station/native/STEP, and verification reports. Module purchase packs total $165.59; two endpoint mounting stations $9.57; basic electrical parts/allowances $66.74; controller/current/temperature add-on $23.80. Freight, taxes, possible tariffs and installation extras excluded. No purchase was made.

Verified: all 113 native component shapes valid; 457 exported solids match native solids by centroid, with maximum centroid difference below 0.000006 mm. Aggregate STEP/native volume differs by less than one part per million; maximum individual matched-solid volume difference is below 0.00035 mm3. All 22 mounting-hole probes clear. All 22 exposed M4 heads clear at nominal position; complete M4 fasteners clear opposite hinge-side parts at nine release samples. Nine carriage-release samples and 90 combined crank/release poses clear checked estimated site, crank and screw geometry. 1,001 analytic screw-axis closure samples pass. Only intended 0.35 mm tire compression overlaps the pulley. Stock limit mount fits a dimensioned SS-01GL2 switch envelope, including 9.5 mm switch-hole and 32 mm mounting-slot pitches. BOM arithmetic and review-source syntax checked; CAD-derived rendering inspected. The Mac was locked, so interactive GUI inspection of this revision was unavailable.

Unresolved: actual rim profile/runout/traction, peak rope pull and motor reserve, spring preload, noncircular band-clamp grip/edge bending and old-tube/pivot condition, actual endpoint positions/structure fasteners/strike surfaces, service catch/overextension stop/guard, motor-protection firmware and physical commissioning. The limit station is delivered separately and is not shown installed at invented endpoints. No final installation load rating or lowest delivered-cost claim is made.

Rev G also corrects Rev F's force explanation: the whole carriage receives external traction at tire contact; motor torque is internal. Roller-center hinge height alone does not eliminate direction-dependent traction moments. Earlier CAD files and milestone tags remain unchanged.

## Rev G motor selection from estimated pull — 2026-09-12

Records the user's subjective 5 lbf rope-pull estimate; the peak remains unmeasured. Changes the selected motor from 37SG-3530-168.75K-EN 12V (30 rpm no-load) to 37SG-3530-270K-EN 12V (18.5 rpm no-load). The supplier lists the same external case/shaft dimensions, $15.58 price and 1.6 A stall current, with rated torque increased from 0.847 to 1.353 N·m. Assumed 90% transmission efficiency and tape-path rope radius give approximately 0.61 N·m at 5 lbf and 1.23 N·m at a chosen 2× allowance. Twelve pulley turns at rated speed take about 130 seconds.

BOM, source/native/mesh catalog metadata, selection provenance and sizing report updated. This is a catalog-metadata change; geometric shapes and STEP remain unchanged. Native per-component shape hashes are compared before/after saving, and pack arithmetic is rechecked. Existing geometric validation remains applicable. Total listed costs remain $165.59 drive / $241.90 basic / $265.70 with controller hardware. Actual traction, spring force, clamp/old-mechanism strength, endpoint installation, thermal behavior and implemented jam protection remain unproven.


## Rev H smaller clamp-mounted pivot study — 2026-09-13

Git tag: `rev-h-clamp-study`; branch: `codex/clamp-pivot-rev-h`. Rev G remains the priced catalog baseline.

Removes the 96 × 48 × 48 mm fixed U-channel, wrapping bands, two leaf hinges and their spacer stacks. Two split pipe rings with threaded eyes support one common 3/8-inch pivot shaft; two original-CAD stock clamping mounts and retaining collars connect it to the retained moving tray. A third ring carries the spring. Housing swivel A and the straight screw linkage are preserved. The 192 mm tray, motor, tire and roller-bearing arrangement retain their stock dimensions. No cutting, drilling or fabricated metal parts are proposed.

Saved: 102-feature native FreeCAD assembly, 249-solid STEP, generator/parameters, original new vendor CAD with hashes, catalog candidate links, CAD overview, same-scale before/after rendering and browser motion review. Amber distinguishes the unverified pipe clamp and rod-end envelopes from vendor CAD; it does not specify an amber finish.

Verified: all native shapes and STEP valid; 249 solids matched with maximum centroid difference below 0.000009 mm and aggregate volume relative difference 2.68e-7. All 17 hole probes and 18 M4 heads clear. Full M4 fasteners clear opposite pivot-side parts at nine release samples. Nine spring-release positions and 90 combined housing/release poses have no checked unintended collision against the estimated structure, crank and straight screw. 1,001 analytic axis samples pass. Trial spring span is 64.37–75.49 mm. Root export-integrity check also passes. CAD renders visually inspected; browser source syntax and local links checked. The Mac was locked, so live GUI inspection was unavailable.

Unresolved: pipe-clamp body and mounting-boss dimensions (35 mm assumed nut-face radius), usable female thread and jam nuts, rod-end outlines/tolerances and shaft running fit, spring-anchor capture/preload, clamp torsional grip and old-tube/pivot strength, real rim geometry/traction, actual endpoint geometry, release stop/service catch/guards, jam-protection implementation and commissioning. The 5 lbf pull remains a subjective estimate. This is a packaging study, not a completed stock-parts fit release or physical validation. New hardware is only partly priced; no Rev H total or lowest delivered-cost claim is made.

## Rev I stock load-path revision — 2026-09-13

Git tag: `rev-i-load-path-study`; branch: `codex/stock-load-paths-rev-i`. Rev H geometry and tags remain preserved; the working tree was clean before this revision and no existing native file was overwritten.

Responds to the request to analyze twisting/rocking and remove unnecessary bulk using only purchased hardware. Doubles hinge-support spacing from 32 to 64 mm, replaces two 40×40×2.5 mm plates with original-CAD 1222-0001-0001 stock 6 mm blocks, removes one motor clamp/two risers/two bolts and one redundant hinge collar. Uses an uncut 4-inch common shaft. Retains the third pipe clamp for spring leverage; the checked two-clamp arrangements require extra offset hardware or more spring force. Adds three explicitly specified stock jam nuts and replaces unspecified spring-anchor washers with catalog M4×12 mm OD washers. No custom metal fabrication, new drill holes or cut shafts are specified. Overall motor/tire/tray dimensions are retained.

Saved: 99-shape native FreeCAD, 244-solid STEP, generator/parameters, supplier CAD with hashes, 29-line mechanical parts audit/CSV, motion review, CAD comparison, load-path figure/report and reproducible static calculations. Priced subset $158.02; clamps, eyes, jam nuts and large washers remain additional/unpriced. No complete new total or lowest-delivered-cost claim.

Analysis: same 5 lbf subjective pull, assumed friction 0.4 and moving mass 1.2 kg give peak hinge-eye load 155.6→96.1 N (38.3% reduction). Chosen 10 lbf case gives 317.0→192.3 N. Evaluates both directions, three friction scenarios, moving masses 0.8–1.5 kg, three modeled poses and contact bias ±11 mm. Force/moment balances and equal/opposite spring reactions pass. Isolated member flex is an idealized screening calculation, not whole-assembly displacement/FEA. The doubled-pull/friction 0.4 sensitivity needs about 93 N spring preload, exceeding the trial spring's 78.45 N published maximum. That spring remains a placeholder and is explicitly not qualified.

Validation: 99 valid native shapes/244 matching STEP solids, centroid shift<0.00001 mm, aggregate volume difference<1 ppm; 15 hole probes, 16 M4 heads, 8 full mounting screws through thick blocks/channel, 9 release samples, 90 combined estimated site/linkage poses, 1,001 screw-axis closure samples. No checked unintended interference. Trial spring span 65.39–76.79 mm. Root export check passes. CAD-derived imagery, force plot, review JavaScript and links checked. Native generation/export checks are independent of interactive GUI inspection.

Unresolved: actual pipe-clamp geometry/boss/female thread and grip, rod-eye tolerances/retention/capture, spring rate/preload and final selection, clamp weld/old housing/pivot strength, open-channel torsion and joint compliance, tire/rim runout and axial walking margin, peak pull, measured site endpoints, release stop/catch/guard, motor-protection firmware and commissioning. All proposed new metal parts have stock identities; that does not establish connection suitability or a physical load rating.

## Rev I in-situ illustrations — 2026-09-13

Adds a deterministic in-situ CAD rendering with the existing modeled carrier, roof rail, true housing swivel and solved straight screw/output linkage. Uses the committed Rev I mesh; no native CAD, STEP, dimensions or BOM changed. Presentation crops the long roof-rail envelope and omits distant frame/glazing. Source mesh hash and rendering scope recorded. Image visually inspected; source syntax and asset references checked.

Also saves a built-in image-generation appearance mockup composited into the user's actual sunroom photo, with both prompts. The generative image changes some rod-end brackets and does not faithfully reproduce the separate hinge shaft, so it is explicitly labeled an appearance concept, not mechanical geometry or fit validation. The in-situ CAD image remains the layout reference. Previous milestone tags remain unchanged.

## Rev I purchase-link audit — 2026-09-13

Replaces five generic/manufacturer links with exact product, variant or McMaster part links; all 29 mechanical rows include SKUs and quantities, with buy-pack counts now displayed in Markdown. Adds Supplies Depot clamp purchase page and Voomi alternate. Listed mechanical subtotal becomes $171.22 including a provisional $13.20 for three clamps from an indexed $4.40-each quote. The seller page could not be refreshed; quantity-three availability and delivered cost are unconfirmed. Four McMaster lines remain unpriced. Exact screw listing and archived Nub variant mapping checked; McMaster direct-page retrieval remains unavailable.

Validation: generator/CSV/Markdown agreement, all 29 URLs and SKUs present, pack arithmetic and local links checked by the delivery verifier. Sources and matching outputs saved together. Native CAD, STEP and geometry unchanged. This is a purchasing-document update, not a fit release. Spring selection, actual clamp interfaces/grip, endpoint attachment hardware, guard/catch, itemized electrical consumables/enclosure and physical commissioning remain unresolved.

## Rev J custom-cut carriage comparison — 2026-10-13

Branch: `codex/sendcutsend-rev-j`; source baseline `b52a0c1`; milestone tag `rev-j-custom-cut-study`. The user now permits custom SendCutSend shapes, superseding the prior stock-metal-only requirement for this revision. Rev I and all earlier native models, source, exports and milestone tags remain unchanged.

Replaces the perforated 192 mm channel and two stock mounting blocks with a shaped 189 mm base, two identical laminated hinge cheeks and a low spring-side rail. Three unique flat-cut profiles / four plates, all 3.175 mm 6061-T6 aluminum; no bends, welds or tapped holes. Wide tabs and four captured M4-nut joints locate/clamp the panels. Retains the 64 mm hinge spacing, motor/tire/bearings, housing clamps, spring anchor coordinates and real housing-following kinematics. This is a cleaner support; its local base width increases for the joints, and no overall-envelope, cost or stiffness improvement is asserted. Nominal custom plate mass is about 173 g, excluding hardware and retained components.

Saved: native FreeCAD with flat profile sketches, 245-solid assembly STEP, individual flat STEP and millimeter DXF profiles, cut manifest/instructions/ZIP, generators, revised mechanical BOM, static comparison and cut-layout images, synchronized old/new browser viewers and verification reports. No supplier upload, quote or purchase performed.

Verified: 100 valid native component shapes; STEP centroid error below 0.00001 mm and aggregate volume error below one ppm. Three DXFs rebuild as closed, nonduplicate profiles matching individual STEP volumes. 1,766 changed-part pair checks, nine release samples and 45 combined site/linkage samples show no checked unintended interference. Existing axis solver passes 1,001 samples. Root export-integrity checks, source/JavaScript syntax, local references and BOM arithmetic pass. Interactive perspective/end views and shared crank/release controls visually checked. Native Rev I hash remains unchanged.

Unresolved: actual sheet thickness and tab/slot/washer seating, supplier preflight, captured-nut and laminate stiffness/strength, real moving mass/CG and torsion, old housing clamp fit/grip and load condition, final spring selection, endpoint positions, guard/catch and motor-protection commissioning. This is a comparison prototype with quote files, not an approved production or installation release.

## Rev K compact integrated-saddle study — 2026-10-14

Branch: `codex/compact-custom-rev-k`; milestone tag: `rev-k-compact-study`.

Preserves Rev I and Rev J unchanged. New native model, source generator/parameters, assembly STEP, five individual flat DXF/STEP profiles, mechanical BOM, load comparison and synchronized J/K viewer live under `revisions/rev-k-compact/`.

Two laminated custom split saddles replace three stock pipe clamps and the long threaded eyes. The saddle integrates the pivot support; the rear one also carries the spring. Face-mount stock hubs connect custom carriage cheeks to a common shaft; nylon bushings support it. Motor, tire, roller bearings and housing swivel topology are retained. The nominal added-hardware envelope changes from121.8×149.7×200mm to89.6×154.6×196.5mm in housing coordinates:26% narrower,5mm taller, little change in length. Hinge radius drops101.3→71.7mm. These are nominal bounding boxes, not a physical swept-volume guarantee.

Verified:128 valid native component shapes and266 valid STEP solids with matching mass properties; five independent closed DXF reconstructions match their flat STEP volumes.5,376 changed-pair nominal checks, nine release samples and45 combined site/release poses have no unclassified interference. The final motion check includes repositioned stock drive components and the cross-shaft, not only new plates.1,001 linkage closure samples preserve a straight screw axis. Root export verifier passes. Python/browser syntax, local review links and BOM row integrity are checked; synchronized browser controls and surrounding-structure view were inspected.

Conditional load analysis at the same assumed5lbf pull,0.4 friction and1.2kg moving mass gives37.3N spring force versus49.2N for J, and88.1N peak hinge reaction versus96.1N. This is static equilibrium with assumed mass/CG/friction/travel, not FEA or a strength rating. The candidate spring's68.6–77.6mm modeled span fits its published length range; force-at-length is unqualified.

Unresolved: custom clamp fit, grip, paint/out-of-roundness and permissible tube pressure; wrench access to side-loaded hex heads; laser tolerance versus bushing press fit and retention; exact stock thrust-shim SKU/endfloat; tab/joint preload and slip; manufacturing preflight/pricing; true site dimensions, window travel and force; control/limit/current/thermal commissioning. New cut parts total12 pieces and approximately369g, replacing both prior custom plates and several stock mounts; no complete mass or cost improvement is claimed. No vendor upload, purchase, remote repository or push. This remains a design study, not a fabrication-approved or physically proven mechanism.


## Rev L hybrid stock-clamp study — 2026-10-14

Branch: `codex/hybrid-clamp-rev-l`; milestone tag: `rev-l-hybrid-study`.

Preserves I, J and K unchanged. Replaces K’s eight custom clamp laminations, their closure/alignment fasteners, nylon bushings and unresolved shim stack with three stock nVent CADDY 454005 split rings, three McMaster2434K556 short threaded eyes, jam nuts and two stock shaft collars. Two clamps support the pivot64mm apart; the third anchors the spring independently. Custom cutting is limited to four carriage pieces from three profiles, all3.175mm6061-T6. Retains the motor/tire/roller bearings and housing-following motion. The rear clamp moves forward to clear the existing trunnion; moving cheek locations clear pivot-eye bolt heads and the front retention collars.

Nominal added hardware:109.3×145.8×196.5mm versus K89.6×154.6×196.5mm. The hybrid is19.7mm wider,8.8mm shallower and unchanged in length; no universal size reduction claimed. Cut-piece mass115g versus K369g is not total assembly weight. Hinge radius75.5mm remains much shorter than J101.3mm. Conditional5lbf/mu0.4/1.2kg static screening gives36.7N spring and80.5N peak hinge reaction; spring spans59.5–69.6mm. No strength or grip rating inferred.

Verified:106 valid native shapes and254 valid STEP solids; volume relative error1.35e-9 and centroid error5.72e-6mm. Three closed, duplicate-free DXF profiles reconstruct to matching flat STEP geometry.3,264 nominal changed-part checks, nine release samples and45 combined site/release poses have no unclassified collisions. Straight-axis linkage closure checked at1,001 poses. Repository root export verifier passes. Python/JavaScript syntax,24 local review links,30 mechanical BOM rows and key modeled hardware quantities pass. Interactive nominal and48-degree crank/8-degree release views with surroundings were visually checked. Old I/J/K files compare unchanged againstb456900. Native model, source, cut files, assembly STEP, BOM, deterministic comparison renders, viewer and verification reports are committed together.

Unresolved: nVent’s manufacturer page says selected clamp unavailable while distributors list it; quantity/price need confirmation. Catalog OD range and axial band width checked, but boss shape/radius/depth and closure envelope remain assumptions. Actual pipe grip/rotation/sliding, paint and tube pressure limits, pivot running fit/wear, eye bending, shaft and plate stiffness, tab joints/tool access, true5lbf estimate/mass/CG/friction, spring force curve, pulley profile/runout and site travel require physical checks. Limit/current/runtime/thermal controls remain the separate prior design and need commissioning. Prototype quote files are not production approved. No purchases, uploads or remote push.

## Rev M structural enclosure study — 2026-10-14

Git tag: `rev-m-enclosure-study`; branch: `codex/enclosure-rev-m`.

Redesigns the open carriage around an enclosure: five flat 3.175 mm 6061 structural panels plus a 1.6002 mm 5052 stepped roof with two opposite 45° bends. The right side wall replaces separate upright cheeks and carries two stock 3/8-inch clamping mounts. The left wall replaces the spring rail. Stock clamps, pivot eyes, axle, bearing posts, motor and tire remain. End baffles, ventilation slots and roof reliefs address the user's heat/sun/humidity/dust exposure without claiming a sealed enclosure. Previous Rev L and earlier native models are unchanged.

Saved: native FreeCAD and matching assembly STEP, six DXF/flat STEP profiles, formed roof STEP and bend specification, source generator and parameters, mechanical BOM with links, load/envelope screen, CAD comparison image and synchronized interactive old/new review with roof toggle. New sheet mass is approximately 448 g versus Rev L's 115 g; complete added-hardware bounds are approximately 125 ×149 ×228 mm versus 109 ×146 ×197 mm. The extra coverage adds mass and size; this revision is not claimed smaller overall.

Verified: 134 valid native component shapes and 280 matching STEP solids; 5,906 changed-part nominal pair checks, nine release samples and 45 combined site/release poses without checked interference. Six DXFs independently rebuild to closed valid faces and match flat STEP volumes. Straight-screw kinematics retain 1,001 closure samples. Repository export verification passes. Browser nominal comparison, roof visibility toggle and 48° crank/8° release with surroundings were visually inspected, then restored to nominal. Source syntax, local links, selected BOM quantities and preservation of I/J/K/L pass.

Unresolved: supplier approval of the roof's 45° bend development (radius/K use published 90° chart assumptions), tab-joint/plate strength, actual clamp boss/grip and discontinued-part supply, eye running fits, spring force curve, subjective 5 lbf pull, actual travel/site dimensions, motor ambient limits, bearing corrosion, sun/heat/dust performance, complete roof extraction/tool-access path, cable trim/strain relief, endpoint/current/runtime/thermal control commissioning and final delivered pricing. Roof visibility is not a demonstrated assembly sequence. CAD validity and sampled clearance are not a physically proven mechanism. No purchases, supplier uploads or remote push.
# Enclosure cost/material review — 2026-10-15

Branch: `codex/enclosure-material-review`. Documentation only; no new model
release. R2 and older native files, sources, matching exports and tags remain
unchanged. Records the user-reported $760 SendCutSend body quote and the
150°F/65.56°C printed-enclosure question in
`research/enclosure-options-2026-10-15.md`, with primary material sources and
the exact current upload-file guide. Recommends investigating an ASA shell
over a metal base carrying the drivetrain and spring loads; the user has
not accepted a motor suspended from the lid. Ordinary PLA is unsuitable and
the cited PETG formulation has inadequate thermal margin. ASA thermal test
figures are not continuous-load or whole-device certification. Friend's
printer/formulation, revised geometry, new quote and physical hot tests
remain to be established. Native R2 SHA256 remains
`4bb246228ad80578da1b9223ad7ed58a4131618e509fac5298c7af8d46df62f3`.

## Stellar gate concept A — 2026-11-04

Branch: `codex/stellar-gate-concept`. Separate front-gate visual study under
`concepts/stellar-gate/`; no window-opener native model or geometry changed.
Saved real nearby-system directions, reproducible orientation search,
parameters, interactive review, matching 61-system and 100-system SVG/PNG
material previews and targeted validation. One representative per system
from the RECONS January 2012 list (including brown-dwarf systems), with
J2000 coordinates; this is not a current nearest-100 individual-star census.

The densest searched actual hemisphere contains 61/100 directions after
39,600 candidate orientations. An alternate full-circle-to-semicircle view
shows all 100 by halving projected angles. Retained steel rays join a solid
handle-centered semicircle and frame; circular nodes are retained steel.
Assumed gate 900×1800 mm, handle 80 mm from the left edge at midheight,
40 mm frame, 8 mm rays and 220 mm solid-shield radius.

Validation: coordinate/projection arithmetic, complete 100-system sample,
matching SVG ray/node counts and PNG dimensions, JavaScript syntax and
projection/web/shield/overlay/state interactions pass through the targeted
`research/verify_exports.py --gate-concept` route. Both static views were
visually inspected. Live browser review unavailable because browser use is
disabled. The SVGs are masked illustrations, not closed laser toolpaths;
no native CAD, STEP or DXF release is asserted.

Unresolved: actual gate/site and lock dimensions, handle clearance and
reach-around/reach-through access, thickness and stiffness, weight/hinges,
minimum webs/slots and corner radii, kerf/supplier preflight, mounting holes,
support/welding and finish, updated star catalog and landmark preferences.
The proposed shield is not physically security-tested. This is a review
milestone only; no fabrication approval, upload, purchase or remote push.

## Stellar gate concept B — wedding-night hemisphere — 2026-11-04

Branch: `codex/stellar-gate-concept`. Adds a third idea to the same review:
the portion of the existing nearby-system sample above San Francisco's
geometric horizon on the user's wedding date, April 27, 2024. City and date
are user-supplied; **9 p.m. PDT and city-center coordinates are assumptions**.
The review includes eight half-hour time choices from 8–11:30 p.m. PDT.
At 9 p.m., 46/100 systems are above the horizon. Catalog proper motion and
IAU 1976 precession are applied before the USNO mean sidereal-time and
altitude/azimuth calculation. The north–zenith meridian-plane projection
maps zenith inward, north upward and south downward on the half fan.

Saved source calculation, normalized motion inputs and time snapshots,
updated interactive review and matching wedding SVG/PNG material preview.
The original 61-system and compressed 100-system SVG/PNG previews remain
unchanged. All source, parameters and review outputs are versioned together;
no native FreeCAD geometry was regenerated.

Validation: independent Cartesian horizon/projection arithmetic over all
800 system/time combinations, time-zone/UTC rollover, epoch/precession and
sidereal-time sanity checks; matching 61/100/46-ray SVG/PNG outputs; three
projection choices, wedding-time selection and existing local controls.
Wedding static view visually inspected. This is still an illustrative,
masked SVG review rather than a laser toolpath or fabrication release.

Unresolved: actual commemorative time and venue, whether to replace the
mostly telescopic nearby-system sample with naked-eye bright stars, local
skyline/weather/visibility, and all prior dimensions/material/strength and
reach-through checks. Refraction, nutation, aberration, parallax and
perspective acceleration are omitted. No security performance is proven,
and no upload, purchase or remote push was made.

## Stellar gate concept C — reported 6 p.m. wedding time — 2026-11-04

Branch: `codex/stellar-gate-concept`. User clarified the April 27, 2024
San Francisco wedding was around 6 p.m. Replaces the assumed 9 p.m. default
with **18:00 PDT**, corresponding to April 28 at 01:00 UTC. The same
100-system sample yields **49 above-horizon rays** at that time. Expands
time choices to fourteen half-hour snapshots, 5–11:30 p.m., so the reported
approximate time can be compared with adjacent times. Labels now describe
a wedding moment. This was before sunset: the concept depicts the overhead
geometric hemisphere, including stars obscured by daylight, rather than
claiming naked-eye visibility.

Updated calculation source, time data, labels, interactive review and
matching wedding SVG/PNG material preview together. The original two
projection SVG/PNG views remain unchanged; earlier wedding timing is
preserved in the prior commit. Targeted root export checks pass for all
1,400 system/time horizon combinations, the 6 p.m. PDT/UTC conversion,
61/100/49-ray outputs and local controls. Updated wedding preview visually
inspected. No native CAD regeneration or manufacturing release.

Unresolved: precise commemorative time within the reported approximate
6 p.m., venue coordinates, brightness/catalog preference and all prior
physical dimensions, fabrication and reach-through validation. No security
performance is proven. No upload, purchase or remote push.

## Stellar gate concept D — systems versus bright-star patterns — 2026-11-04

Branch: `codex/stellar-gate-concept`. User requested nearby star systems and
visually familiar stars, with recognizable constellations but no connected
constellation outlines. Adds a paired review at the reported April 27,
2024, approximately 6 p.m. PDT San Francisco wedding moment. All prior
concept material views and interactive sources remain unchanged.

Both new subjects use projected sky positions for markers; distance no
longer controls marker radius from the handle. The initial stereographic
sky window frames Orion and the Big Dipper at larger scale: 23 of the
original nearby-system sample versus 100 bright catalog stars. The full
hemisphere alternative contains 49 nearby systems versus 101 bright stars
(100 brightest plus Megrez to complete the Dipper). Full-hemisphere mapping
uses a conformal disk-to-half-disk transform; the enlarged window uses a
uniform-scale stereographic crop. All structural rays originate at the
handle and continue through their markers to the frame. No star-to-star
connections are generated. Seven-star Orion and Big Dipper memberships
provide independent gold review highlights; rays can be hidden to inspect
the points. The handle Sun is symbolic in this sky-position study.

Saved HYG v4.1 normalized selections and source digest, attribution/license,
both projection generators and parameters, paired review, four matching
SVG/PNG material views and targeted validation. Uses provisional 4 mm webs
on the prior assumed 900×1800 mm gate. Small star details remain a design
tradeoff: Orion belt centers are about 7.18 mm apart in the full hemisphere
and 18.55 mm apart in the enlarged window. Some unhighlighted nodes merge
into the solid shield; all highlighted Orion/Dipper stars clear it.

Validation: propagated bright-star positions and geometric-horizon
selection, inverse full-hemisphere projection and independent window
projection reconstruction, 23/100 and 49/101 marker/ray counts, every support
ray starting at the handle and passing through its own marker, complete
seven-star Orion/Dipper sets, SVG uniqueness, PNG dimensions, framing and
unconnected-highlight/ray/state interactions. Root export checks pass for
the earlier studies and new views. Material previews visually inspected;
live browser use unavailable. SVGs remain material illustrations, not
manufacturing toolpaths. No native CAD was regenerated.

Unresolved: true site dimensions, exact commemorative time/venue, choice
of full hemisphere versus crop, which patterns are readable on the physical
gate, web/marker/slot dimensions and steel thickness/stiffness, frame/hinges,
supplier preflight, corrosion finish and reach-through checks. Catalog
brightness selects potentially unaided stars in darkness; the ceremony was
in daylight, and actual visibility is not claimed. No security performance
is proven. No upload, purchase or remote push.

## Stellar gate concept E — punched bright stars in solid steel — 2026-11-04

Branch: `codex/stellar-gate-concept`. User explicitly removed the ray idea
for the bright-star version and asked for stars punched out at their sky
positions. Adds a solid-panel gate preview with round star apertures,
brightness-dependent hole sizes, no spokes or constellation connections,
and ordinary handle hardware. The default enlarged window keeps the 100
previous star centers unchanged. The full-hemisphere option keeps the
same 101-star selection but uses a conventional circular stereographic
chart, north up/east left, now that the handle-origin constraint is gone.
All earlier nearby-system and bright-star ray concepts remain preserved.

Saved generator, derived aperture metadata, interactive review, two matching
SVG/PNG material previews, attribution and targeted checks. Four overlapping
aperture pairs in the enlarged window and two in the full sky are recorded;
close stars can share an opening. No claim of 100/101 disjoint apertures.
The date/location remain April 27, 2024, San Francisco around 6 p.m. PDT,
with geometric sky selection rather than a daylight-visibility claim.

Validation: 100 unchanged window centers, inverse full-sky projection for
101 centers, solid white retained-panel mask and black circular voids,
absence of all support rays/retained star discs, aperture boundaries,
overlap records, SVG/PNG integrity, unhighlighted default and local
framing/highlight/state controls. Root targeted export checks pass for all
prior studies and this version. Both new material previews visually
inspected. No native FreeCAD model regenerated; the SVGs remain masked
illustrations rather than manufacturing toolpaths.

Unresolved: actual dimensions, steel thickness, panel mass/stiffness and
hinges/support, aperture diameters/merging/minimum ligaments and kerf,
hardware mounting/clearance, finish, exact time/venue and physical
reach-through checks. No strength or security performance is proven.
No upload, purchase or remote push.

## Stellar gate concept F — finite rays, 500–2,000 stars — 2026-11-04

Branch: `codex/stellar-gate-concept`. User corrected the line interpretation:
retained steel runs from the handle **to the star and stops**, with nothing
beyond it. Previous studies wrongly extended rays to the frame. Adds an
explicit finite-ray review with 500, 1,000 (default) and 2,000 real catalog
stars, plus a gold example line that visibly terminates at its own star.
Earlier line and punched-star concepts remain preserved.

The source-projected wedding-sky window is expanded to x=105–850 mm and
y=50–1750 mm on the assumed 900×1800 mm gate. Same reported April 27, 2024,
around 6 p.m. PDT, San Francisco. Deepest selected catalog magnitudes are
V 5.45, 6.05 and 6.68. These are catalog star samples rather than a claim of
literal daytime or unaided visibility. No invented filler stars or
per-star repositioning. Endpoint grid occupancy is 134/144 cells at 500
and 144/144 at 1,000 and 2,000. Each retained 4 mm centerline has exactly
one segment from the handle to its terminal star center; no frame extension.

Saved parameters, normalized source and runtime data, shared renderer,
interactive review, three matching SVG/PNG material previews, attribution
and targeted export verification. Checks reconstruct all 2,000 source
positions and above-horizon membership, and test all 3,500 exported ray
endpoints across the three densities, terminal-node centers, butt caps,
absence of continuation, SVG/PNG integrity and count/example/state controls.
Root targeted checks pass. The 1,000- and 2,000-star renders were visually
inspected. No native CAD regenerated or production toolpaths released.

Unresolved: actual site dimensions/time/venue, steel thickness, free-tip
stiffness and snag/bending behavior, merged strips and narrow slits, frame
and hub joints, finish, hinges/mass and reach-through checks. Finite beams
are not structurally proven by valid preview geometry. No uploads,
purchases or remote push.

## Stellar gate concept F embedded-display repair — 2026-11-04

Branch: `codex/stellar-gate-concept`. User reported a generic embedded
visualization error. Local source/data/render tests had passed, but the
exact host exception could not be retrieved. Replaces the runtime-only
initial drawing (no literal SVG, approximately 496 KB embedded catalog,
global renderer and dynamic HTML insertion) with a pre-rendered 1,000-ray
SVG, small options payload and controls that toggle three density layers
and example overlays. The fragment decreases from 501,632 to 195,375 bytes.
Optional host-state API failures cannot block the local view. No underlying
star geometry, endpoint rule or earlier material export was changed.

Saves updated builder/controller/template and canonical review, newly named
`finite-wedding-rays-fixed.html` reference, default highlighted SVG/PNG
fallback and regression evidence. Checks parse the final literal fragment,
verify 1,000 visible initial rays without JavaScript, compare every
pre-rendered line endpoint and star center with source coordinates, check
the actual inline script with dynamic HTML disabled and optional host
APIs throwing, and verify count/highlight/state controls. Root targeted
export checks pass; the highlighted static fallback was visually inspected.

Limit: the actual embedded host was not accessible for direct browser
verification, and no exact exception cause is asserted. The source now
provides an initial drawing without runtime geometry generation and a
separate PNG fallback. Existing physical/fabrication/security limitations
remain. No native CAD regeneration, upload, purchase or remote push.

## Stellar gate source-template preview correction — 2026-11-04

Branch: `codex/stellar-gate-concept`. User screenshot shows the finished
gate rendering in chat, but the side panel is previewing the build source
`finite-rays-template.html`. That template intentionally contains unresolved
`__PRERENDERED_SCENE__`, `__OPTIONS__` and `__CONTROLLER__` tokens. Executing
the latter as JavaScript reproduces `ReferenceError: __CONTROLLER__ is not
defined`. This identifies the source-file/finished-preview mixup shown in
the screenshot, rather than a demonstrated failure of the generated view.

Renames the build input to `finite-rays-template.html.in`, updates the
generator and adds a check that the misleading `.html` source filename is
absent. The generated preview remains `finite-wedding-rays-fixed.html`.
Requested the Codex right panel open that finished file; the UI tool
reported the request queued. Root targeted checks pass. No star positions,
material geometry, native CAD or physical validation status changed.

## Stellar gate concept G — unified playground and zoom-to-frame clipping — 2026-11-04

Branch: `codex/stellar-gate-concept`. User requested one page containing all
options, both punched stars and retained rays, with distance/zoom control
so rays can meet the frame instead of all ending as free tips. Adds an
offline standalone playground and replaces the currently open
`finite-wedding-rays-fixed.html` with an identical alias. The canonical
entry is `gate-playground.html`. The legacy finite-ray fragment remains
preserved under `finite-wedding-rays.html`; its generator no longer owns
the current-page alias. No native CAD was regenerated.

Includes eight map options across wedding-sky and historical nearby-system
subjects, both steel patterns, variable count, 0.5–3× zoom about the handle,
independent 2–12 mm ray width and marker/hole scale, per-style solid handle
radius, review highlights, reset/persistence and current-preview SVG export.
Dense wedding window and whole-sky samples each contain up to 2,000 HYG
catalog entries. Earlier bright-star and nearby-system maps retain their
original sample sizes and geometry before zoom. Source, normalized data,
shared model/controller, standalone page, matching SVG/PNG reviews and
browser review evidence are versioned together.

Rays terminate at in-panel stars. When a transformed star lies beyond the
gate, the segment clips at the outer panel rectangle and overlaps the
40 mm perimeter frame. Punched-star voids clip to the interior to preserve
the frame. The model reports individual centerline/frame intersections,
not a structural rating. At the initial 1,000-star/1.45× view, 449 reach the
frame and 551 end inside; at 1×, zero reach the frame; at 3×, 881 do.

Validation: eight maps × five zooms × two styles; exact star or boundary
termination, collinearity and no overextension, monotonic frame contact,
boundary-touch cases, fixed sizes versus zoom, catalog-switch range-clamp
regression, positive/negative masks, guards, persistence and reset. Actual
browser tests cover all 16 map/style combinations, zoom, SVG download,
zero console errors and no overflow at 390 px/320 px. Default ray, punched
and unzoomed material renders plus desktop/mobile/punched screenshots
saved for review. The actual downloaded SVG is included and checked.
Root targeted export checks pass. Browser verification used a loopback-only
server; delivered pages have no external asset or data dependency.

Unresolved: true dimensions, exact venue/time, final material thickness,
free-tip and frame-joint stiffness, merged strips and minimum slots,
hardware, mass/hinges, finish and reach-through/security performance. More
frame contacts do not prove all remaining tips are adequately supported.
No supplier upload, purchase, remote repository or Git push.

## Stellar gate concept H — punched-ray option — 2026-11-04

Branch: `codex/stellar-gate-concept`. Adds “Rays punched out of solid steel”
to the unified playground. Ray slots and terminal star holes share the
existing star positions, finite endpoints, zoom, width and star-size controls.
Negative openings clip to the interior, preserving the 40 mm perimeter
frame and per-style handle guard (initial radius 220 mm). Style restoration,
SVG preview export, review highlights and reset include the new option.
Matching sources, normalized defaults, generated pages, SVG/PNG material
review and a browser screenshot are saved together. No native CAD changed.

Validation: eight maps × five zooms × three styles pass model checks;
mask polarity, clipped cutouts, independent width and per-style guard
persistence pass targeted control/export checks. Browser review covers all
eight maps in the new style, preserving the prior 16 style/map checks.
For the user's 484-star selection, zoom 3× gives 427 cutouts meeting the
frame boundary; the original 1× zoom and sizing were restored for handoff.
Root targeted export checks pass. Boundary counts for this style describe
cutouts reaching the solid frame, not structural steel connections.

Unresolved: actual gate/hardware measurements, steel thickness, minimum
remaining webs, isolated pieces created by intersecting cuts, stiffness,
kerf, joints and reach-through protection. This remains a visual concept,
not a validated laser toolpath or physically proven gate. No remote push.

## Stellar gate concept I — fan rotation and vertical start — 2026-11-05

Branch: `codex/stellar-gate-concept`. Adds a fan-rotation slider (0.1°
increments) and “Start vertically” action to the unified playground.
The action uses the first angular direction among the selected stars and
rotates the entire map about the handle. Relative star positions, radial
distances and physical ray/hole widths are preserved. All three steel
patterns, finite-star/frame clipping, highlights, persistence, reset and
SVG preview export use the rotated geometry. Existing saved settings
without an angle retain 0°. Native CAD was not regenerated.

The user's 484-star wedding-window selection starts 3.76618° clockwise
from up. A −3.76618° rotation aligns its first ray vertically. Browser
review confirms alignment and persistence after refresh while retaining
the selected count, 1.10× zoom, 2 mm slots and 2.50× star-hole size.
An aligned SVG/PNG review for the default 1,000-star selection and a
browser screenshot are saved with sources and matching generated pages.

Validation: a new regression first failed on missing rotation, then passed.
Checks cover rigid star/handle and star/star distances, a known 90° turn,
vertical alignment for all eight maps at single/full counts, finite clipping
after rotation, slider state, alignment persistence and reset. The root
targeted export checks pass. Physical dimensions, minimum webs, islands,
thickness, joints, stiffness and reach-through protection remain unverified.
No supplier upload, remote repository or Git push.

## Stellar gate concept J — spread both boundary rays to vertical — 2026-11-05

Branch: `codex/stellar-gate-concept`. Corrects concept I's interpretation:
the requested adjustment is angular spread, making both first and last
rays vertical. Adds “Fan spread” (90–210°, 0.1° steps), “Fit both ends
vertically” and “Original spacing”. The fit linearly maps the selected
angular interval to 0–180° about the handle. It preserves radial distances
and physical widths, while changing angular spacing and constellation
shapes. It automatically recomputes for a changed star count or map and
applies to retained rays, punched rays and punched stars. Optional rotation
moves under details; the fit action sets rotation to zero. Old saved states
without a spread field clear the prior mistaken one-edge rotation.

The user's 484-star fan expands from 174.38524° to 180°, with both end rays
vertical. Browser review confirms the 180° fit persists after refresh,
retaining 1.10× zoom, 2 mm ray slots and 2.50× star-hole scale; 43 cutouts
meet the inner frame boundary. A new default-selection spread SVG/PNG,
browser screenshot, generators, normalized defaults and page outputs are
versioned together. The earlier rotation-only review remains as history.

Validation: regression failed before spread was implemented, then passed.
Known symmetric fixture, preserved handle/star distances, both boundary
directions across eight maps × three styles at two/full counts, single-ray
degeneracy, clipping, count changes, persistence, original spacing and reset
pass. Root targeted export checks pass. Native CAD was not regenerated.
Actual dimensions, material thickness, islands/minimum webs, stiffness,
joints and reach-through protection remain unverified. No remote push.

## Stellar gate concept K — sheet supports and connected cut outlines — 2026-11-05

Branch: `codex/stellar-gate-concept`. User requires thin and free-floating
steel pieces to be supported and explicitly authorizes reasonable initial
dimensional guesses. Adds default-on sheet reinforcement with editable
10 mm bridges, 120 mm radial rib spacing and 3 mm minimum web. Assumed
sheet thickness is 3 mm; it is not a structural calculation input.

The shared polygon pass adds curved ribs, opens fragile slivers, widens
undersized retained rays, joins inward-offset core islands with local tabs
and checks the final outline. It counts every actual steel component,
including nested islands, and audits minimum-width core connectivity.
Circle sagitta is at most 0.12 mm, coordinates are quantized to 0.01 mm,
and the core audit alone simplifies numerical specks below 0.0144 mm².
Actual steel-piece counts do not ignore small components.

The current user view is preserved: 818 stars, 1.15× zoom, 184.8° spread,
2 mm ray cuts, 1.5× star-hole scale and 220 mm handle guard. Its 430
original pieces become one steel piece and one 3 mm web core, with 46
local tabs and eight ribs. The earlier 484-star view is also saved as a
supported comparison. The before/after toggle and amber support highlight
make material edits reviewable. Unreinforced named studies remain.

The offline page embeds the polygon library, licenses and background
worker. Stale calculations are cancelled; cached results cannot overwrite
a different view. Cut-outline export is disabled until the current check
passes. Millimetre-scale closed SVG boundaries, material SVG/PNG reviews,
source parameters and browser evidence are saved together. Native FreeCAD
models were not regenerated. No remote push or supplier upload.

Validation: nested islands and a thin-neck fixture; 31 support cases across
eight maps and all three patterns, including 1/484/818/1000/2000-star cases;
one steel component and one minimum-width core in exported outlines;
worker cancellation, cached restoration, export gating, support persistence
and bridge/web clamping. Root targeted export checks pass. Live browser
review confirms the current outline and support highlights render.

Unresolved: measured gate/lock/hinge dimensions, final thickness, minimum
cut slots and kerf, hardware holes, steel mass/hinge capacity, unsupported
span stiffness, deflection/impact, finish and reach-through protection.
The support pass alters fine chart details. One connected 2D outline is
not a physically proven or fabrication-approved gate; fabricator preflight
is required before cutting.

## Stellar gate concept L — live preview while dragging — 2026-11-05

Branch: `codex/stellar-gate-concept`. User requested immediate visual
updates while dragging and sheet filtering only after mouse release.
The original geometry had been updated behind the previous filtered
mask, while an input debounce scheduled repeated support calculations.

Range input now immediately displays the raw star/ray mask at full
opacity, hides the previous supported outline and cancels active support
work. No timer or worker is scheduled while dragging, including pauses.
Pointer release commits once; keyboard/accessibility change events also
commit. Pointer cancellation or window blur finishes the adjustment.
The raw pattern stays visible during the ensuing background calculation,
and current cut-outline export remains gated until the result is ready.

Validation: regression failed against the previous hidden-raw-preview
behavior, then passed. Tests check immediate raw path changes, no work
scheduled while held, change-before-pointerup ordering, exactly one job
after release, no duplicate after native change, accessibility commits,
stale-worker cancellation, cache restoration and export gating. The live
page was refreshed with the user's saved controls retained. Root targeted
export checks pass, including the existing 31 sheet-geometry cases.

No star coordinates, support geometry, cut contours, assumed dimensions
or native CAD changed. Physical validation and unresolved measurements
remain as documented for concept K. Source/controller and matching offline
pages are saved together; no remote push.

## Stellar gate concept M — apparent-brightness star holes — 2026-11-05

Branch: `codex/stellar-gate-concept`. User requested holes sized by observed
sky brightness for punched stars in the Wedding sky constellation view.
All four wedding-sky maps in the punched-star style now use HYG apparent
visual magnitude. The previous capped marker formula made many faint
stars the same size. The new continuous mapping is radius in mm =
sqrt(1.5² + 8² × 10^(-0.2 × magnitude)), before overall size scaling.
Area above the radius floor follows the square root of apparent flux,
compressing the physical brightness range to keep faint apertures visible.
It is a visual encoding of catalog magnitudes, not exact photometry at
the wedding's time, location or atmospheric conditions.

The Star-hole size slider still scales all apertures. Zoom, projected
positions, fan spread and release-only sheet support processing retain
their behavior. Missing magnitudes retain source radii; ray styles and
nearby-system sizing remain unchanged. The page now explains the sizing
and reports current on-panel diameters before support cleanup. The user's
open 2,000-star constellation window, 1.10× zoom, 180° spread and 1× hole
scale were preserved; observed on-panel diameters are about 4.6–22.5 mm.

Validation: regression first failed against legacy radius behavior, then
passed. Equal apparent magnitudes produce equal holes; faint magnitudes
remain distinct; the compressed area ratio, missing-data fallback,
independent overall scaling, fixed sizes under zoom, UI mode help and
release-only processing pass. Root export checks include 31 supported
geometry cases and the new supported brightness-hole SVG/PNG/cut outline.
The current browser view renders the revised apertures and still passes
its sheet connectivity check. Sources and matching outputs are saved
together. No native CAD regeneration or remote push.

Actual dimensions, final thickness, minimum cut apertures/slots, kerf,
hardware holes, stiffness, hinges and reach-through protection still
require fabricator review. The nominal floor also scales with the size
slider; it is not a guaranteed minimum manufacturable hole diameter.

## Stellar gate concept N — Milky Way background perforations — 2026-11-05

Branch: `codex/stellar-gate-concept`. All four Wedding sky punched-star
maps now offer a Milky Way background toggle and 0–100% density control.
The default 60% targets 1,200 additional nominal 3 mm apertures; maximum
is 2,000, subject to clipping and clearances. Foreground stars retain
their own count and apparent-brightness sizing. Both layers share map
projection, spread, rotation and zoom. Background hole sizes stay fixed.

The source is 6,557 unique HYG records, apparent magnitude 7–10.5,
within 12° of the Galactic plane and above the geometric horizon at
6 p.m. PDT in San Francisco on 27 April 2024. Three projection layers
have 4,000 candidates each. Existing proper-motion/precession routines
propagate coordinates to the event. Weighted selection emphasizes the
midplane but does not invent star positions. This is stylized density,
not measured diffuse emission, dust structure or daylight visibility.

Background apertures avoid the solid frame, handle guard and neighboring
holes, then enter the same polygon support pass and cut export. Live
preview updates during density adjustments; filtering waits for release.
The supported review at 2,000 foreground stars, 1.1× zoom, 180° spread
and 60% background has one steel component and one minimum-web core.
Source data, generator, offline pages and matching SVG/PNG/cut outlines
are retained together. No native CAD regeneration or remote push.

Validation includes independent Galactic latitude/horizon/projection
checks, source digest and embedded-data agreement, density and toggle
behavior, fixed background diameter under zoom, foreground independence,
release-only processing, and 32 sheet-geometry cases. Browser review
preserves the user's 0.7× foreground size and 7 mm/60 mm support settings.
The nominal 3 mm background holes and all earlier thickness, kerf,
dimensions, mounting, strength and reach-through assumptions remain
unresolved pending fabrication review. Connected 2D geometry is not a
physically proven gate.

## Stellar gate concept O — wedding clock dial — 2026-11-05

Branch: `codex/stellar-gate-concept`. Added a draggable 24-hour clock,
minute-resolution range, ±15-minute buttons and an exact return to wedding
time. The interval is 6 a.m. PDT on April 27 through 6 a.m. on April 28,
2024, centered on the user's approximately 6 p.m. wedding time. Local
date/time rolls over midnight correctly and persists with other settings.
Time offsets appear in export filenames and cut-outline source metadata.

All four Wedding sky projections use a fixed local viewing direction
with mean sidereal rotation and geometric horizon filtering. Stars rise
and set; the fainter Galactic-plane layer moves in the same projection.
An expanded HYG catalog retains 53,449 foreground candidates through V 8.5
and 20,683 background candidates, including records below the original
horizon. Foreground close companions are removed at one arcminute. The
brightest available records refill each map up to its original count
limit. Original coordinates and selections are restored exactly at zero
offset. Nearby-system comparisons retain their historical fixed maps.

Wedding-date proper motion and precession are held fixed over the single
day; local mean sidereal time follows the existing USNO calculation.
No refraction, nutation, aberration, skyline, weather or daylight-visibility
simulation is added. The clock changes sky position, not material widths.
Dial and range drags update raw geometry live, cancel stale workers and
wait for release before support filtering. The support cache includes time.

Validation: the new regression first failed because four hours produced
the same sky, then passed. Analytic zenith/westward/rising/setting fixtures,
all three projection round trips against saved Python charts, both ends
of the time interval across all Wedding maps, exact return, midnight dial
crossing, persistence, one release job and export gating are checked.
Root targeted checks include 35 sheet cases and the supported midnight
export. Browser dial dragging reaches midnight April 28 and survives a
refresh with the user's 2,000-star, 1.1×, 180°, 0.7× aperture settings.

Matching before-wedding and midnight SVG/PNG reviews, midnight cut outline,
source catalog, generator, offline pages and validation artifacts are kept
together. The midnight review has one steel piece and one 3 mm web core
with 7 mm bridges and 60 mm rib spacing. No native CAD regeneration or
remote push. All previously unresolved measurements, thickness, minimum
apertures, kerf, mounting, stiffness and security review remain unresolved;
the connected 2D study is not a physically proven gate.

## Stellar gate concept P — confirmed marriage time — 2026-11-05

Branch: `codex/stellar-gate-concept`. The user checked their notes and
confirmed the official marriage at **5:38 p.m. PDT on 27 April 2024**
in San Francisco (2024-04-28 00:38 UTC). This supersedes the approximate
6 p.m. event time for the current playground. Default sky, clock zero,
gold marker, return button, header, accessible labels and ±12-hour bounds
now use 5:38 p.m. Export filenames report minutes relative to that moment.

The existing catalog vectors and fixed projection basis retain their
6 p.m. astrometry reference. Source `timeOffset=-22` computes the actual
5:38 p.m. sky through the existing sidereal/horizon calculation. Explicit
`weddingTimeUtc` and `timeReferenceUtc` distinguish the official event
from that coordinate reference in exported states. Existing saved
selections retain their absolute time; a saved 5:38 p.m. view now reads
zero minutes from wedding time. Earlier 6 p.m. comparison geometries
remain explicit reference studies rather than being silently reinterpreted.

Validation checks the official UTC instant, changes to the actual sky,
return button, gold marker angle, relative slider values, 15-minute
steps, midnight rollover, both ends of the new interval, and release-only
filtering. Root gate checks cover 35 supported cases and matching exports.
The browser shows 5:38 PM PDT at zero wedding offset with the user's
2,000 stars, 1.1× zoom, 180° spread, 1× holes, 65% background and supports
off preserved. Sources, offline pages and matching review artifacts are
saved together. No native CAD regeneration or remote push. All unresolved
physical dimensions and fabricator validation from prior concepts remain.

## Stellar gate concept Q — dotted constellation guides — 2026-11-05

Branch: `codex/stellar-gate-concept`. User requested dotted constellation
lines. Added an enabled-by-default guide overlay with an all/single
constellation selector, while preserving current wedding time and design
controls. The lines connect actual selected stars after time, map zoom,
spread and rotation, leave a gap around star apertures and clip inside
the perimeter frame. Missing/cropped endpoints are omitted. The current
2,000-star wedding-time view has 15 figures with drawable connections,
versus 20 catalog constellations represented by individual stars.

Source: Stellarium team Modern sky culture, pinned commit
`daace2add6a1bf886e8ee1934f51e9c69f818d18`, text/data CC BY-SA 4.0.
The normalized source retains 88 named figures and 695 HIP segments,
with repeated edges removed and no illustrations or region boundaries.
Generator, source digest, attribution, offline pages, all/Orion SVG/PNG
reviews and browser evidence are retained in Git.

Guides are review annotations, excluded from downloaded preview and cut
SVGs. They never enter material masks, the polygon pass or support-cache
keys. Star holes, retained rays and steel topology remain unchanged.
Validation first failed for missing guide paths, then passed: real selected
endpoints, interior clipping, time/zoom movement, individual selection,
nearby-map suppression, unchanged star/ray/background paths and identical
steel base polygons with guides on/off. Controller tests cover persistence
and switching guides without scheduling a support calculation. Root gate
checks include the existing 35 supported cases and matching export checks.
Browser review confirms all 15 figures, Orion alone and saved selection
after refresh, with the user's 5:38 p.m., 2,000-star, 1.1×, 180°, 1× hole,
65% background and supports-off settings retained. No native CAD rebuild
or remote push. All prior unresolved physical fabrication requirements remain.

## Stellar gate concept R — physical constellation connection cutouts — 2026-11-06

Branch: `codex/stellar-gate-concept`. User clarified that constellation
connections should be holes or dashes rather than colored lines. Removed
the gold annotation and converted the figure connections into physical
negative apertures in the same material mask as the stars. Each opening
is a rounded slot, or a round hole when dash length is zero. Editable
starting dimensions: 4 mm width, 8 mm total length, 12 mm steel gap.
Effective length is at least the width. These millimetre dimensions stay
fixed under zoom; positions follow sky time, projection, spread and rotation.

Connection apertures leave clearance from their endpoint stars, clip at
the inner frame and respect the solid handle guard. They subtract from
all steel patterns, enter support processing and survive preview/cut SVG
exports. Toggle, figure selection and all three dimensions now participate
in support-cache keys. Range dragging remains immediate; filtering starts
only on release. Support repair can change small connection details.

Validation first failed because no physical connection shapes existed,
then passed after polygon subtraction. Checks cover reduced steel area,
round-hole mode, fixed slot dimensions under zoom, source-star alignment,
cache invalidation, one calculation after release, monochrome mask geometry
and export retention. Root geometry checks include 36 supported cases,
including round connection holes, with the supported all-constellation
SVG/PNG and matching cut outline checked for one steel piece and one web
core. Browser review confirms monochrome cutouts, 360 dashes, switching to
457 round holes and restoring 8 mm dashes, with the user's sky settings
retained. Sources, data, offline pages and matching outputs are saved together.
No native CAD rebuild or remote push. Final gate dimensions, sheet thickness,
kerf, minimum apertures, stiffness, hardware and reach-through protection
remain unverified physical requirements for the fabricator.

## T15 — slim stock metal mounts and housing-edge pickup — 2026-11-29

Branch `codex/t15-print-cleanup`. Preserves T14 native/STEP/all STLs by hash.
Replaces bulky printed front/rear mounts with3.175mm stock steel flat bar and
L-angle. Ordinary drilled holes,front adjustment slot and rear hinge-clearance
trim are dimensioned in a1:1 SVG template. Steel eyes/pin and bought hinge
remain. Sensor06 and its fasteners are removed;Hall sensor bonds directly onto
the housing roof edge. Bare magnets bond to the pulley;no capsules. Three lead
envelopes route to the capacitor inside the housing. Four-STL minimal ZIP plus
README replaces the previous seven-STL handoff. Native,STEP,print masters,BOM,
review renders and source generators are saved together.

43 native/export/fit checks pass;212 nominal exact pairs have no unintended
interference;90 linkage/release poses pass. Minimum sampled Hall-case to bare
magnet gap3.277mm. Net-section beam/contact screens pass for209N spring and
313.6N brief load under stated assumptions. All four prints have bed contact
and screened support-removal corridors;small horizontal holes<=5mm use bridges
with support off. This is a geometric screen,not a printer-specific slice.
Actual hot ASA creep,print quality,magnet bonds/runout/pulse pickup,stock-part
receipt fit and inherited roof/endpoint measurements remain physical checks.

Viewer has separate Show lid and Show full walls controls;8 visibility cases
and8190 affine pose checks pass. In-app browser directly confirmed the full
lid with cutaway walls. Geometry is physically unproven;no order or remote push.

## T15.1 —3mm lid and two shared top screws — 2026-11-29

On `codex/t15-print-cleanup`,after the preserved `bd23cb4` checkpoint. User
requested removing the structural lid function and most lid screws. A stock
1018 steel crossbar (3.175x38.1x88.9mm) now carries the unchanged spring seat.
Two M4x25 screws and stock4IDx6ODx10mm metal sleeves bypass the3mm ASA lid;
two captive nut/washer posts replace six roof posts. Rear sliding tongues
retain the lid without extra screws. Washer pockets have accessible clearance
below their loaded ceilings. No spring force spans the thin cover panel.

The flat cover sits lower;bare-magnet radius changes48->50.7mm to align the
housing-edge Hall pickup,with axial gap retained. Three lead envelopes remain
inside clear paths. Current unique prints remain four;chassis/lid both change.
Lid volume165.07->39.42cm³;all four prints total394.82cm³ nominal solid material.
New stock crossbar STEP,buy links and full-size drilling template are included.
The user's straight-plus-T strut clamp proposal remains a considered alternative,
not substituted for the verified front mount:listed4-gauge upper strap is
nominally thicker than the measured5.34mm gap. A centered T reduces sideways
roll but still requires fore/aft bending and actual-size fit checks.

46 native/export/fit checks,198 nominal exact-solid pairs and90 combined motion
poses pass without unintended collision. Minimum sampled sensor gap3.291mm;
steel eye/lid clearance0.870mm. Steel bridge actual eccentric stress81.47MPa,
central-bound108.73MPa at209.07N,with stated150MPa nominal stress screen.
Brief313.6N screen and hot-ASA post bearing/punch assumptions pass. These are
beam/contact screens,not FEA,stress concentration,fatigue or creep-life proof.
Support-access screen passes all four prints,with small horizontal holes
bridged and supports disabled there. Actual printer-specific slicing remains
unvalidated. Native/STEP/STL/ZIP and actual-browser lid/wall toggles checked;
final browser screenshot saved. Inherited site/endpoint,stock receipt fit,
magnet bond/runout/pulse and hot-operation commissioning checks still apply.
No purchase or remote Git push.

## T15.3 — screwless side-sliding lid — 2026-11-29

Supersedes T15.1's shared lid/bridge screws and rear tongues. The3mm ASA panel
slides90mm toward+X in front/rear wall grooves;there are no cover fasteners,
rear nubs or clips. The spring slot opens to the trailing left edge,so the
spring drawbolt stays installed during removal. The Hall sensor and wiring
stay on the fixed front track. Two internal M4x20 ISO7380-1 button-head screws
retain the stock steel spring bridge,with1.159mm nominal head clearance below
the panel. Delete both10mm cover sleeves. Lower captive nuts leave6.825mm
loaded ASA ceilings and3mm thread tails. Spring seat/preload and stock
front/rear attachment geometry remain unchanged.

The lid is lowered2.5mm to clear the steel eye tips during sliding. A shallow
continuous rear underside relief clears the existing hinge washers without
localized hardware-capturing pockets. The left insertion stop ends below the
upper groove lips to avoid edge-only nonmanifold junctions. Valid native and
STEP solids and closed manifold STLs are checked;the generator now rejects
invalid replacement solids or nonmanifold chassis/lid tessellation.

Cold fit:147.5mm panel in149.1mm between stops (1.6mm total clearance),3mm
thickness in3.5mm grooves. Using an explicit120µm/m/K expansion assumption,
50K differential lid/frame heating and0.4mm combined print dimensional error
leaves0.315mm length and0.082mm height clearance. Across-X expansion is free
at the open side. These are fit-budget assumptions,not a filament certificate
or hot-warp/creep-life qualification. At least90mm physical side access is
required;actual ASA shrinkage/warping and hot sliding still need trial fitting.

63 native/export/fit checks and194 nominal exact-solid pairs pass. Lid removal
passes91 positions at each of3 rocking states (273 poses,3799 exact-solid
pairs) with spring,wiring,hardware and modeled site context retained. Expanded
panel installation has no collision. The90 combined travel/release poses,
net-section load screen and all four print support-access screens pass.
Minimum sampled Hall gap stays3.291mm. Stock clamp receipt fit,real roof and
endpoint geometry,magnet bond/runout/pulse pickup,machine-specific slicing
and warm loaded commissioning remain unverified physically.

Updated FreeCAD/STEP/STLs,hardware and assembly CSVs,review images,interactive
preview and minimal four-STL-plus-README printer ZIP together. Actual browser
render with lid/full-wall controls was observed and saved. Original T14 files
and prior Git milestones are retained;no purchase or remote push.

## T16 — stock straight/T-strap clamp and plain recessed lid — 2026-11-29

Branch `codex/t16-strap-clamp`, following `3b94c8a`. T15 and all earlier native
files are preserved. New revision folder `revisions/rev-t16-strap-clamp` contains
sources/parameters, native FreeCAD, STEP/STL, hardware/assembly inventories,
shop templates, print package and the single-model interactive review.

Front clamp uses Maker PLATE-STRIP-2 above the measured C-yoke lower leg and
PLATE-T-5 below it, both4mm6105-T5. TwoM4x20 button screws clamp the16.51×4.48mm
leg on its28mm flat land. The upper18mm-depth strip fits the5.34mm gap;the
clamp row avoids the photo-derived step. These stock pieces need basic
filing/drilling and a T-stem trim,not CNC. Their published item prices total
$8.15 before shipping/tax. T-stem/crossbar widths and factory bores remain
nominal supplier-envelope dimensions for receipt inspection.

The centered spring moves forward toZ=-16.31. A stock Lee LCM125DA01M short
compression spring sits above the T and pushes its M3x45 tie bolt upward,
pulling a narrow1018steel anchor into the ASA chassis posts. A stock7mm
AMPG sleeve guides the coil while sliding axially on the bolt. Both WDS eyes,
the shoulder cross-pin,their spacers and retaining hardware are removed.
The stock anchor is1/4×1/2inch bar cut88.9mm,with four ordinary clearance holes.
Spring111.822N nominal preserves the prior18,326.55Nmm hinge moment,using
about28%less force and zero lateral spring offset. Motor/tire/shaft/bearing,
rear purchased hinge and limit-collar geometry remain unchanged.

Full rotating-magnet clearance required thinner Eclipse N8014×2mm discs
instead of N8024×3mm. Eight pulses/revolution and the existingDRV5033AJ sensor
remain. Minimum sampled sensor case gap4.290mm;spring-bolt clearance to the
entire magnet annulus with0.1mm radial/0.2mm rearward allowance is0.584mm.
The60°C free-air axial field screen gives14.73mT against theAJ12mT maximum
operate threshold,with1mm assumed die recess and0.2mm additional gap. This
is not a steel-backed assembly sensitivity guarantee;installed pulse test
and actual runout/bond preparation remain required.

The lid is now a solid84×142×3mm panel resting in a plain open-top depression.
No retaining lips,overhanging channels,nubs,screws or spring opening. Lift5mm,
then withdraw90mm sideways. Both wall/lid controls work independently in the
actual browser preview. An explicit120µm/m/K expansion assumption,50K
lid/frame differential and0.4mm combined print error leave0.348mm total
length and0.696mm width clearance. Actual ASA shrink/warp is not proven.

All60 native/export/fit checks and202 nominal exact-solid pairs pass without
unclassified interference. The303-pose lid removal path passes3166 exact
pairs,including modeled hardware and site context. All90 sampled combined
linkage/release poses and all four print support/bed screens pass. Loaded
spring length spans8.697–7.267mm over−0.2…+0.3°,above6.875mm solid height;
rate/free length are nominal and actual preload must be commissioned.

Net CAD section/bending/torsion/fastener/washer screens pass. At the catalog's
approximate140.36N load-at-solid bound:combined T screen95.2MPa,upper strip
50.8MPa,steel anchor46.4MPa. Explicit aluminum125MPa,steel150MPa and hot ASA
post allowables are design screens,not supplier assembly ratings or fatigue/
creep-life predictions. A brief1.5× static case is included. Guide-length
+0.13mm allowance clears the shortest sampled spring length. Avoid coil bind.

Current printer ZIP contains four STLs and one short README,222,228bytes.
Native/STEP/STL identities,ZIP integrity and viewer mesh/motion/camera checks
pass. Final full-wall/lid and cutaway browser views were observed and saved.
Unresolved physical checks:receipt-fit of stock clamp pieces and fasteners,
real roof/endpoint geometry,spring/washer seating and clamp slip,actual hot
ASA creep,magnet bond/runout/pulses and machine-specific slicing. No purchase,
external upload,remote repository or push was made.

## T16.1 — factory-hole clamp and anchor — 2026-11-29

Branch `codex/t16-factory-holes`, following `21790b5`; original T16 remains
recoverable in Git. Revises the current T16 folder/native filename rather than
presenting another comparison model. Matching native/STEP/STL,source/parameters,
BOM,templates,assembly/print instructions,review images and printer ZIP updated.

Uses TWO stock Maker PLATE-STRIP-3 straight straps and one PLATE-T-5. Clamp
screws move to the outer factory holes atX=±20mm. T row moves forward0.5mm so
its existing stem bore is exactly on the spring axis. A second three-hole
straight strap replaces the drilled steel anchor:its outer holes mount to
new printed posts and its center hole takes the spring. No new or elongated
clamp/anchor holes. Only T-tip and lower-strap front-edge cuts remain. Hall
leads route around the strip end,separated in3D;the fourth cable hole is gone.
All three plates are4mm6105-T5;$10.81 item subtotal before shipping/tax.

Lower anchor shrinks from88.9×12.7×6.35mm steel to60×12.5×4mm aluminum.
End screws shorten toM4×16 with8ODwashers;printed posts are relieved from the
bearing and tire. The existing yoke needs no drilling. Spring,preload,M3tie,
guide,motor/bearing/tire,rear hinge and pickup remain. Lid and both collar
STLs are byte-identical toT16;only the chassis print changes.

All64 export/interface checks and234 nominal exact-solid pairs pass without
unclassified collision. Actual cylindrical bore patterns match three upper,
four remaining T and three anchor factory holes;both spring holes align.
All90 sampled linkage/release poses,full magnet-annulus clearance,303-pose
lid removal (3168 exact pairs) and four print support/bed screens pass.
Net-section load/washer/post screens and encoder/GPU checks pass. At140.36N
approximate catalog solid-load bound:T combined121.0MPa,upper point-contact
bending133.5MPa and lower aluminum strap73.1MPa. T/lower strap retain125MPa
screens. The upper point-contact bound now explicitly uses240MPa minimum
6105-T5 yield reference,assumed10%derating at60°C,and1.5factor=144MPa;
brief case stays below216MPa. This replaces T16's generic125MPa upper screen,
not a supplier certificate or measured hot performance. Relieved-post contact
area/perimeter subtract both unsupported washer caps conservatively.

Printer ZIP:four STLs and one short README,227,958bytes. Fresh actual browser
cutaway observed and saved;phone-friendly mount image shows factory holes
occupied by their fasteners. Physical stock receipt fit,print warp/creep,
spring/washer seating,clamp slip,real pulse/runout and roof/endpoint geometry
remain commissioning checks. No purchase,external upload or remote push.

## T16.1 — in-chat phone renderer — 2026-11-29

Display-only milestone on `codex/t16-factory-holes`, following `0305563`.
Adds a self-contained interactive phone view of the current factory-hole
assembly, with touch orbit/pinch/pan, fixed orbit scale, framing presets and
independent cutaway/lid controls. No localhost access or external hosting is
needed. Canonical fragment and display generator are retained with the model.

The 797,175-byte fragment contains 111,018 display triangles. Printed-part
and factory-hole plate topology is retained; other hardware uses display LOD.
Coordinate quantization error is at most 0.005 mm per component. Manufacturing
geometry is unaffected: native, STEP, print STLs and model-data hashes match.
Native SHA-256 remains
`884704d9b84e6eb477c2745fc57533b7cbee32d91fb1f55e39d2f980e873660f`.

Fresh display checks pass: mesh indices, 800 motion poses, 120 camera bases,
simulated touch gestures, scale preservation and independent display controls.
Initial WebGL render was observed at 390 × 844 CSS pixels, with canvas ready.
Actual phone gestures and all mobile browser/GPU combinations are not proven.
The physical commissioning checks recorded for T16.1 remain unresolved.

## T16.1 — private phone browser link — 2026-11-29

The phone app displayed the inline visualization directive as literal text.
With explicit user authorization, published a standalone viewer to owner-only
OpenAI Sites: https://transom-cad-phone.cheerydrift32.chatgpt.site .
No additional users, groups or external viewers have access. Only the viewer
was uploaded; manufacturing geometry remains unchanged. Site source is in a
separate local/remote Git repository, commit
`b384b1093d75e06a1e5939008706ccffb223bbe1`.

Removed the chat-only host shim from the standalone wrapper. At 390 × 844 CSS
pixels the model rendered, the front framing button worked and console errors
were absent. Sites returned successful deployment; unauthenticated browser
access showed the expected sign-in gate. Actual phone input is not yet tested.
Existing physical fit and commissioning limitations are unchanged.

## T16.1 — restore full-detail phone meshes — 2026-11-29

The user's phone screenshot exposed severe faceting in the compressed viewer.
The earlier `.decimate(.12,.97)` hardware export reduced the coupling from
109,612 to 3,288 faces and the floor bearing clamp from 39,786 to 1,192 faces.
The chat byte-limit optimization was inappropriate for the hosted page.

Replaces that reduction with every original displayed CAD face: 583,956
triangles packed as Float32 positions. Oversized meshes are split into 16-bit
index chunks without deleting or altering faces. The new face-by-face
regression check failed against the old export and passes against the repair.
All displayed triangles are checked against original source vertices/winding
within 0.0001 mm. Native CAD, STEP, manufacturing STLs and model-data hashes
remain unchanged. The model fragment is now 5,377,339 bytes; it is intended
for the private browser page, not the unsupported in-chat embed directive.

The phone page has independent styles and a visible Full CAD detail label.
At 390 × 844 CSS pixels, actual browser orbit, zoom, reset, lid and cutaway
controls were exercised. Full-detail and close-up review images are retained;
console errors were absent. The harness checks 805 poses, 120 camera bases,
simulated touch gestures and whole-device orbit framing. Actual phone touch
input and physical mechanism commissioning remain unverified.

Automatic approval review blocked uploading the expanded mesh payload to the
existing private Site pending additional user authorization. The corrected
page is complete locally; the published Site is unchanged until approval.

The user subsequently explicitly approved that upload (“You may”). The same
owner-private Site was updated successfully, with one authorized owner and no
other users, groups or external visitors. Sites source commit:
`99704f4d908427c62f20adaa19d50d66f283f8e3`; deployment
`appgdep_6b0d1f37f4108191b4810871949d898f` returned `succeeded`.
Fresh full-surface and interaction checks pass. Native/manufacturing files
remain unchanged; access and physical validation limitations are unchanged.

## T16.1 — read-only front ASA structure audit — 2026-11-29

User raised the printed front structure near the bearing. Exact-solid section
audit in `research/front-asa-audit-2026-11-29` confirms a 10 mm bearing floor,
8.9 mm hole-edge ligament and two 53.82 mm spring-anchor posts with 3 mm nut
pocket ceilings. Nominal total spring tension is 111.82 N. Equal-share axial
stress at the smallest sampled post section is 1.22 MPa; transverse root
sensitivity is about 0.35–0.37 MPa/N per post. This is not a measured transverse
load or a hot-life rating. Recommend braced posts/rounded roots and review of
the nut ceilings before service. No geometry, print or hosted-page change was
made; manufacturing hashes remain unchanged. A reinforced revision is not yet
designed or released by this audit.

Stock alternatives researched after the user's bearing-mounted anchor idea:
the existing 1614 cartridge has face mounting holes; the compatible $8.99
1401-0043-0032 clamp offers additional side threads for an opposite-side metal
anchor. Supplier STEP and qualified notes are saved under the same audit.
The alternate clamp needs a different floor spacer height and an anchor
bracket layout; no drop-in fit or strength approval is claimed. CAD, BOM and
print files remain unchanged pending a designed and checked revision.

## Bearing-mounted spring-anchor illustration — 2026-11-30

Added assembled/exploded concept views in
`research/bearing-spring-concept-2026-11-30`. Uses actual supplier 1401 clamp
geometry reoriented with two upper attachment holes, the retained bearing,
wheel and spring geometry, and an explicitly proposed gold adapter plate.
Mounting-core/seat alignment is checked; this is not an approved stock plate,
load-rated assembly or print release. Clearances and final fasteners/preload
remain unresolved. Current native, exports, four-STL ZIP and hosted model
remain unchanged; guarded file hashes match the released model.
