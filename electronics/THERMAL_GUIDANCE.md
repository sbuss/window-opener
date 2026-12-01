# Temperature and power

The electronics remain in the hot sunroom. M6 adds no guessed ambient,external-thermistor or case-temperature trip threshold. The purchased motor controller retains its own temperature protection;the Feather reads its digital board-temperature telemetry. No separateNTC circuit is required.

| Component | Documented guidance and limits |
|---|---|
|PololuSMC G2 24v12|12A typical continuous result at room temperature and90% duty;this is not a60°C ambient rating. It has configurable onboard thermal protection. The manufacturer's SDK defaults are70°C normal-operation and80°C complete-shutoff thresholds;the setup tool retains and records the actual board's existing fields. Do not replace them with invented thermistor limits.|
|PololuD24V22F5|5V,4% accuracy,36V maximum input;typical1.4–2.6A capability varies with input voltage and thermal dissipation. It has integrated overtemperature/short-circuit protection. No whole-board hot-room current guarantee is published.|
|AdafruitESP32-S3 Feather8MB|The manufacturer publishes its design but no whole-board60°C operating guarantee. Its ESP32 module and AP2112/RT9080-family linear regulator have separate component limits. Inspect the received regulator variant. Test its dissipation during sustained radio and OTA traffic,not just idle.|
|KYOCERA9000352F0 antenna|Use the exactMHF3/w.FL version. Installed matching/reception and adhesive retention require a hot-site test;connector compatibility alone is not RF qualification.|
|Vishay1N5819-E3/54|40V reverse rating,1A average-current specification subject to its datasheet derating;the isolation diode powers only the logic branch.|
|KyconKPJX-CM-4S|Manufacturer drawing:−40..85°C,7.5A per contact;two contacts are paralleled for each supply polarity.|
|LittelfuseFHAC|Manufacturer drawing:105°C maximum;retain the5A fuse.|
|MeanWellGST160A12-R7B|Apply the published horizontal-installation derating curve and keep ventilated. A conservative50% nameplate screen gives5.75A available.|
|EatonP006-025 cord|Manufacturer operating range−20..60°C. Its limit remains relevant to the installation;do not infer a higher assembled-cord rating from insulation alone.|

Sources:[SMC guide](https://www.pololu.com/docs/0J77),[SMC SDK defaults](https://github.com/pololu/pololu-usb-sdk/blob/master/SimpleMotorControllerG2/SmcG2/Settings.cs),[regulator](https://www.pololu.com/product/2858),[Feather hardware](https://github.com/adafruit/Adafruit-Feather-ESP32-S3-PCB),[Espressif module](https://www.espressif.com/sites/default/files/documentation/esp32-s3-mini-1_mini-1u_datasheet_en.pdf),[antenna](https://datasheets.kyocera-avx.com/9000352F0.pdf),[diode](https://www.vishay.com/docs/88525/1n5817.pdf),[Kycon](https://www.kycon.com/Pub_Eng_Draw/KPJX-CM-xS.pdf),[holder drawing](research/vendor/fhac.pdf),[adapter](https://www.meanwell.com/Upload/PDF/GST160A/GST160A-SPEC.PDF),[cord](https://www.eaton.com/us/en-us/skuPage.P006-025.html).

The engineering budget is4A motor current plus0.4A12V auxiliary allowance,below the conservative5.75A adapter screen. The5V branch allows0.6A peak output(3W),well below the regulator's room-temperature typical capability;its hot capability remains a measurement. At85% assumed conversion efficiency,that budget corresponds to0.53W converter loss. This is a power budget,not a junction-temperature prediction or guaranteed efficiency floor.

The SMC carries its own local input capacitors;the previous separate470uF capacitor is removed. Its externalTVS remains at the power terminals. Short,twisted motor leads and the manufacturer noise-suppression guidance still apply. Test supply ringing,radio operation,pulse counts and faults on the finished assembly.

Measure internal air,SMC,Feather regulator/module,5V regulator,motor,cord and adapter under intended solar exposure and duty. Compare each only with its applicable published conditions. No component-range table establishes a certified60°C housing rating or ASA creep life. A hardware thermal fault latches the application;cooling alone never restarts motion.

The small Adafruit2880 service pigtail is a JST-SM type locking pair. The [linked JST family catalog](https://cdn-shop.adafruit.com/datasheets/JSTSM.pdf) gives3A and−25..85°C conditions for specified contacts/wires;that is not independent qualification of every supplied cable assembly. Inspect the received pigtail insulation and include the mated connector in the hot test. The CAD reserves32×12×10mm for its body.
