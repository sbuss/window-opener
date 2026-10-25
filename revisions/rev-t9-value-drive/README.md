# T9 — value drive with manual M3

Current candidate: Pololu 4742 30:1 12 V motor, Pololu 4035 driver and 60 W external supply. User accepted approximately 30–35 second travel for lower cost. Nominal 49-turn reference is28.6seconds;hot/low-voltage sensitivity36.5seconds. It is an attended short-stroke prototype,not a physically qualified product.

[Current buying list](../../procurement/2026-10-24/BUYING_LIST.md) · [Full ranked alternatives](../../procurement/2026-10-24/value-optimization/README.md) · [Interactive model](output/comparison.html) · [Manual wiring](../../controls/manual-m3/README.md) · [FreeCAD](cad/transom_hybrid_rev_t9.FCStd) · [Assembly STEP](cad/transom_hybrid_rev_t9.step).

The new motor has a7mm eccentric shaft. A stock37mm clamp and10mm risers maintain the27mm output height and existing floor-hole pattern. Motor screws becomeM4x20. Independent stock axle/bearings,tire,spring,hinge and measured tube/yoke interfaces remain. A single R8 round on the free rear corner of the front base shelf raises motor clearance from0.68to1.27mm;the front spring/washer/slot and cover fastening seats are unchanged. OnlyS01base fabrication geometry changes;other metal and ASA files are byte-identical toT8.1.

All18 retained geometric/export checks pass,including nine combined hinge/slot cases. Changed-interface,arithmetic/heat and12manual logic checks are separate. Source/native/export hashes are recorded inoutput. These checks establish nominal digital fit and arithmetic,not physical friction,stopping distance,temperature,tolerance or life.

Current manufactured materials remain5052-H32base0.187in,304rearhanger0.125in,two6061-T6frontplates0.125in,lightASAguards. Zero custom CNC or custom axle. Use [supplier upload guide](sendcutsend/UPLOAD_GUIDE.md),[assembly notes](MANUFACTURING.md) and[printing guide](PRINTING.md).

Initial commissioning:case/head air<55°C,wall-box air<40°C,driver board<70°C,runningcurrent<=1.375A afterbriefbreakaway,<=40secondstroke and>=60secondrest. The motor has no published60°Cambient rating. A140°Froom is not qualified bythese desktop checks. Stopbefore knownbinding;endpoint switches senseactual linkage. SeeM3 for exactwiring and acceptanceprocedure.

T8.1 native and all previous milestone files remain preserved. Rebuild onlyafter checkingGitstatus and native user edits. Generator refuses a changed baseline hash. Do not run oldrevision generators against this release's outputs.
