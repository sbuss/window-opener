# Independent review —2026-10-25

Read-only fresh reviewer:m5_final_review,baseline5836464,customPCB/Threadsource. ThreeImportant,noCriticalfindings. All corrected in one fix pass with RED→GREEN tests; see PROGRESS.md and final verification.json.

| Finding | Evidence | Disposition |
|---|---|---|
| VREF4.765V exceeded TIrecommended3.6V | DRV8874§6.3 and draftR22/R23 |390Ω/1kreference3.468Vplus10kCSshunt; circuit/budget regression, full native/export recheck |
| STOPpulse shorter than20mspoll could release into motion | STOPonlypolled, endpointedgeslatched |STOP-to-FAULTSchottky and latchedGPIO17interrupt; transientedge test and ordinarySTOPbehavior test |
|80mAnocurrent threshold unsupported byADC+mirrorerror |44.76mV versus±40mVADCand±30mAmirror |startupzero,250mAthreshold;102mAzeroreading regression nowdetectsbrokenmotor |

Minor promised lower-current resistor not actually documented: incorporatedR22=330Ω0.1%fallback in the VREF correction's calculation/commissioning instructions.

Reviewer cautions addressed explicitly: Ioffdoesnotproveintermediaterailramps; actualrampsmustbemeasured. C6ADC3.3Vrangeconditionalonmanufacturingdates; actualreceivedunit/calibrationmustbechecked. 12%currentlimitingboundisengineering,notaguaranteeabove4A; measurechopandsupplycurrent. Physical heat/RF/Googlepairing/stopping/tractionandencoderfitareunverified. No fabricated percentages advertised.

Reviewer didnotestablishaseparate unsafe lostSTOP fromvolatileflaginterleaving; neverthelesschangedtoatomicexchangeforwell-definedcross-taskaccess. Neither the host suite nor compilation alone provesISR/hardwaretiming. BriefSTOPsoftwarelatchingrequiresfunctioningMCU;directSTOPelectricallyremovesENwhileopenwithRUNstuckhigh. No claim ofcertifiedemergency-stopbehavior.

Reviewer's possibleWiFipeakscreenexceeded5AwitholddraftVREF. Newreference/chopand400mAlogicbudgetscreen4.590Aandcovereitherradioelectrically;transportchoice/firmwarestillThreaduntiluserdecides. No rereview represented; authorresolved material findings and ran full targetedsuite afterward.
