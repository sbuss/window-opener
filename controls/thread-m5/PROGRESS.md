# M5 execution ledger — plan: docs/superpowers/plans/2026-10-25-m5-thread-pcb.md

Baseline5836464; clean Git before codex/m5-thread-pcb. User approved customPCB/Thread, tapOPEN/CLOSE plus separateSTOP, and continuous completion. GoogleTVStreamer owned. No purchases, external messages or remote pushes. Preflight interfaces:circuit.json feeds nativePCB and firmware; both feed release/ledger. T9 mechanical native/manufacturing hashes frozen and unchanged.

## Completed desktop milestone

- Circuit/nativeKiCad:60components,49factorySMTplacements/23SKUs,100×55mm two layers. StockXIAOC6,Pololu4035 andRECOM installed after factory SMT.
- Routed nativePCB and Gerber/drill/netlist/BOM/CPL exported together. ZeroERC/DRC/unconnected/parity issues. Independent module-pad/drill and T9 baseline checks pass.
- RealEspressif3.3.12C6/Thread firmware compiled:2699256bytes85%flash,139212bytes42%staticRAM. Source and binary hashes recorded. USB CDC mandatory; no OTA in3MBapplication layout.
- Eight circuit tests,26controller/queue/encoder scenarios,59hardware/export/mechanical checks and48additional release checks passed. Hardware execution not represented by those counts.
- Assembly, installation, commissioning, price estimate, vendor notices, encoder boundary and single-controller browser review completed. User chose estimate rather than JLC sign-in; no order.

## Independent review and one fix pass

Fresh reviewer m5_final_review reported three Important findings. All addressed with RED→GREEN regression evidence:
1. VREF4.765V exceeded TI3.6V recommended maximum. ChangedR22to390Ω0.1%,added10kR24CSshunt:VREF3.468V,nominalchop3.870A,ADC0.44811V/A. Reference pinout, shunt and budget tests pass. Complete reroute/export/native checks passed.
2. Brief STOP between20mspolls could resume. D3Schottky couples STOP into existingFAULTGPIO17,220ΩSTOPpulldown,latchedfalling-edgeISR. Driver-edge regression and normalSTOP-without-driverfault regression both failed before fixes and now pass. DirectSTOPstillgatesENwhileopen; post-release latching requires functioning firmware.
3.80mAnocurrentthreshold below error budget. Startup-zero offset plus250mAthreshold; an allowed102mAzero-reading injection now faults a disconnected motor. Known-current/zero acceptance added. Firmware rebuilt successfully after fixes.

Also replaced unsynchronized remoteStop flag with atomic exchange; reviewer did not establish a separate unsafe lost-stop sequence. Existing endpoint edges stay interrupt-latched. A25µmroutevertex adjustment and explicitground connections fixed the new route's9µmclearance loss/starved thermals; no waivedDRCissues.

## Recorded rulings / limits

- Quote: user explicitly chose an estimate instead of signing in. Lot planning$53–93pre-freight;country-levelJLC$31.49display is not94131checkout. Stock$388.42. No fabricated exact delivered total. Cost if estimate wrong: factory/checkout total changes before purchase.
- Current regulation:3.870Anominal lies below TI4Aaccuracy table, but tolerance may cross4A.12%is engineering sensitivity, not a guaranteed ceiling. Benchacceptchop≤4.3A,total≤4.8A;R22=330Ω0.1%documentedfallback. Cost if allowance wrong:lowercurrentsetting/reteststartingtorque before use.
- Rail ramp: Ioff proves fully unpowered behavior, not every intermediate rail voltage. Slow-ramp/brownoutEN measurement remains in physical commissioning. Cost if wrong: unintended enable transient; no physical operation release until checked.
- ADC0–3.3Vcalibratedrange depends on modernC6manufacturing dates; received module/calibration must be verified. Normal signalstaysbelow2.5V. Cost if assumption wrong: module selection/calibration adjustment before use.
- Encoder: user said they could add pulley sensing. Electrical port/counter included, mechanically unverified stockencoder not put into buy or advertised as measuredpercentage. Cost if later required:stockencoder,bracket and4extrawires.
- Network: user reports distant Streamer and goodWiFi. RecommendedMatteroverWiFi; explicit preferencepending. SameC6already supports either;400mA5Vbudget screens WiFi as well. Releasedbinary remainsThread, no silent transport change. Cost if Threadrange inadequate:WiFi firmware/provisioning or intentionalThreadmesh extension.

No deferred material code findings. Physical current/STOP/endpoint/traction/heat/RF/Googlepairing checks require assembled hardware. This is a prototype design milestone, not a physically proven mechanism.
