# T8.1 — compact faster manual drive

Integrated digital prototype for the measured transom operator.437RPM stock motor;identical32mm motor/bearing floor clamps and3mm spacers;sixM4x12 andsixM4x20 added mechanism screws;oneM5x70 spring adjuster. Stock axle,tire,hinge and bearing cartridge retained. Base/rear mounts/covers extend15mm for motor terminals. No custom CNC parts.

[Current model](output/comparison.html) · [Complete buying list](../../procurement/2026-10-24/BUYING_LIST.md) · [Measurement/torque corrections](MEASUREMENT_TORQUE_AUDIT.md) · [Drive/heat audit](DRIVE_AUDIT.md) · [Manual circuit](../../controls/manual-m2/README.md) · [SendCutSend files](output/sendcutsend_rev_t8.zip) · [ASA files](output/asa_print_rev_t8.zip)

Digital checks pass for the current native and matching exports;this is not a physically proven installation. Supplier preflight,actual rim traction,motor duty/temperature,limits and stopping margin need commissioning. At140F room air,the motor has no ambient temperature reserve. Actual whole-stroke running force was not measured.49turns include a metal-contact endpoint that powered travel must avoid.

Rebuild geometry withcad/build_compact.py in the installed FreeCADPython runtime;it reads immutableT7 native. Thenbuild_delivery.py,build_review.py,run_checks.py,calculate_drive.py check_measurement_trace.py,check_fast_drive_envelope.py andverify_delivery.py regenerate/check the matching deliverables. Earlier revisions and native hashes remain preserved in Git. No remote push,purchase or supplier upload.
