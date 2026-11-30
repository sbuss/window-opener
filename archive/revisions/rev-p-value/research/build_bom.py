"""Generate human and machine-readable procurement lists from one maintained source."""
from pathlib import Path
import csv,json,math,html
R=Path(__file__).resolve().parents[1]
rows=[]
def add(id,group,item,qty,sku,url,notes='',pack=1,price=None,source='Exact product'):
 rows.append(dict(id=id,group=group,item=item,quantity=qty,sku=sku,pack_size=pack,packs=math.ceil(qty/pack) if isinstance(qty,int) else '',pack_price_usd='' if price is None else price,url=url,link_type=source,notes=notes))
S='https://www.servocity.com/';A='https://www.adafruit.com/product/';M='https://www.mcmaster.com/'
add('D01','Drive','12V GM37 18.5 rpm gearmotor',1,'37SG-3530-270K-EN12V','https://www.robotshop.com/products/e-s-motor-gm37-geared-motor-w-encoder-12v-185rpm','6mm D output; 1.35Nm rated, 1.6A stall. Encoder unused by manual controls.',price=15.58)
add('D02','Drive','2 inch Stealth wheel, BLACK 60A',1,'am-3156_blk','https://andymark.com/products/stealth-and-sushi-wheels?variant=44493373898924','Select black 60A / 2 inch. 25.4mm wide tire bridges the 22.225mm pulley rims; it does not enter the narrow groove.')
add('D03','Drive','6mm D-bore HD Nub, single boss',1,'am-4308','https://andymark.com/products/hd-nubs?variant=44493442973868','Match single-boss 6mm D variant; do not substitute hex bore.')
for id,item,qty,sku,path,note,price in [
 ('D04','37mm motor clamp',1,'1400-0032-0037','1400-series-1-side-2-post-clamping-mount-37mm-bore/','32mm mounting pattern.',None),
 ('D05','6mm bearing post',2,'1602-0032-0006','1602-series-1-side-2-post-pillow-block-6mm-bore/','24mm shaft height plus 3mm stock spacers. Bearings are carbon steel; inspect for humidity corrosion.',7.99),
 ('D06','6mm D-shaft, 100mm',1,'2101-0006-0100','2101-series-stainless-steel-d-shaft-6mm-diameter-100mm-length/','No cutting or machining.',None),
 ('D07','6mm to 6mm flexible clamp coupling',1,'4002-0006-0006','6mm-to-6mm-flexible-clamping-shaft-coupler/','Shaft engagement retained from manufacturer-based drivetrain.',6.99),
 ('D08','6mm clamping shaft collar',2,'2910-0919-0006','2910-series-aluminum-clamping-collar-6mm-id-x-19mm-od-9mm-length/','19mm OD, 9mm long.',4.49)]:add(id,'Drive',item,qty,sku,S+path,note,price=price)
for id,item,qty,sku,path,note,price in [
 ('D09','4mm ID / 6mm OD / 10mm spacer',2,'1502-0006-0100','1502-series-4mm-id-spacer-6mm-od-10mm-length-4-pack/','Under motor clamp; mounting feet DOWN, seated on spacer tops (P1 orientation correction).',None),
 ('D10','4mm ID / 6mm OD / 3mm spacer',4,'1502-0006-0030','1502-series-4mm-id-spacer-6mm-od-3mm-length-4-pack/','Under bearing posts; these axle standoffs are stock.',None),
 ('P01','6mm ID / 8mm OD / 8mm spacer',6,'1521-0008-0080','1521-series-6mm-id-spacer-8mm-od-8mm-length-4-pack/','Current replacement for discontinued 1512 series.',3.49),
 ('P02','6mm ID / 8mm OD / 2mm spacer',5,'1521-0008-0020','1521-series-6mm-id-spacer-8mm-od-2mm-length-4-pack/','Four pivot spacers plus one wheel/bearing spacer.',None),
 ('P03','8mm ID / 10mm OD / 6mm spacer',6,'1522-0010-0060','1522-series-8mm-id-spacer-10mm-od-6mm-length-4-pack/','Three per hinge; stock spring mandrel sleeves. Current replacement for 1514 series.',3.49),
 ('P04','4mm ID / 6mm OD / 18mm spacer',4,'1502-0006-0180','1502-series-4mm-id-spacer-6mm-od-18mm-length-4-pack/','Spring reaction sleeves; full stock length.',2.84),
 ('P05','4mm ID / 6mm OD / 8mm spacer',2,'1502-0006-0080','1502-series-4mm-id-spacer-6mm-od-8mm-length-4-pack/','Release-stop sleeves.',None)]:add(id,'Spacers',item,qty,sku,S+path,note,4,price)
add('P06','Pivot','6mm ID / 9mm OD / 0.5mm stainless shim',2,'2807-0609-0500',S+'2807-series-stainless-steel-shim-6mm-id-x-9mm-od-0-50mm-thickness-12-pack/','Fit stack for free rotation; do not clamp the moving rib.',12,2.49)
add('P07','Pivot','6mm x40mm low-head shoulder screw, M5 thread',2,'90323A469',M+'90323A469/','Head 10mm OD x3mm, M5x0.8 thread 6mm. Catalog table verified; price not exposed.')
add('P08','Pivot','Dry-running flanged bushing',4,'QFM-0608-03','https://www.igus.com/iglide-ibh/flange-bearings/product-details/iglide-q-m','6mm bore, 8mm housing, 12mm flange; 3mm TOTAL length incl 1mm flange. Select exact size. Finish-ream four laser pilots to 8 H7.',source='Manufacturer size selector')
add('P09','Springs','Stainless right-hand torsion spring',2,'LTR078N01S','https://www.leespring.com/product/torsion-spring-ltr078n01s-stainless-steel','Both RH, installed same way. Full 50.8mm legs; nominal 70deg winding from measured free position. 90deg catalog maximum. No cutting legs.',price=13.80)
add('C01','Housing','EPDM-lined 26–28mm split pipe clamp',2,'nVent CADDY 454005','https://www.grainger.com/product/NVENT-CADDY-Pipe-Clamp-Swivel-Loop-1RVC2','BUY/FIT FIRST. Tube OD27.375mm is within range. Manufacturer discontinued; distributor stock not confirmed. 3/8in boss height and thread depth not published. CAD assumes 35mm radius. P2 shows the factory-welded nut connection schematically; it is not vendor CAD or an instruction to fabricate/weld a clamp. Verify before full plate order.')
add('C02','Housing','3/8-16 x5/8 inch hex bolt',2,'ASME B18.2.1; 18-8 stainless',M+'hex-head-screws/thread-size~3-8-16/','Select 5/8in under-head length. Assumed 12.7mm boss engagement; check bottoming. This length is conditional on actual clamp.',source='Size selector')
add('F01','Fasteners','6-32 x1-1/4 inch socket screw',4,'632128',S+'6-32-x-1-25-1-1-4-zinc-plated-socket-head-machine-screw/','Wheel to HD Nub. Hub clamps include their own supplied screws.',pack=25,price=4.79)
for length,qty,note in [(12,4,'Bearing posts.'),(16,6,'Four side skin and two nose roof joints.'),(18,2,'Motor clamp.'),(20,8,'Four fixed ear joints and four end-panel joints.'),(25,4,'Moving rib joints.')]:
 add('F'+str(length),'Fasteners',f'M4x0.7 x{length} socket-head screw',qty,f'2800-0004-{length:04}',S+f'm4-x-0-7mm-zinc-plated-socket-head-screw-{length}mm-length/' if length in (12,16,25) else S+f'm4-x-0-7mm-zinc-plated-socket-head-screw-{length}mm-length-25-pack/',note+' ISO4762 envelope; stock zinc hardware, service indoors.',25)
for length,qty,note in [(25,4,'Spring anchors.'),(16,2,'Release stops.')]:add('B'+str(length),'Fasteners',f'M4x{length} button-head screw',qty,f'ISO7380-1 M4x{length}',M+'button-head-screws/thread-size~m4/','Select length '+str(length)+'mm; 7.6mm OD x2.2mm head maximum. '+note,source='Size selector')
add('F30','Fasteners','M4 plain hex nut, 7mm AF x3.2mm',24,'90592A090',M+'90592A090/','8 structural +10 cover +4 spring anchors +2 release stops. Pockets require plain nuts, not nyloc.')
add('F31','Fasteners','M4 washer, 12mm OD x1mm',4,'91116A130',M+'91116A130/','Under moving-rib joint screws.')
add('F32','Fasteners','M4 washer, 9mm OD x0.8mm',4,'DIN125A M4',M+'washers/for-screw-size~m4/','Select 0.8mm nominal thickness. CAD uses conservative 1mm envelope; shorter real stack increases screw projection by0.2mm.',source='Size selector')
add('F33','Fasteners','M5 washer, 10mm OD x1mm',2,'DIN125A M5',M+'washers/for-screw-size~m5/','Exact dimensional specification; shoulder-screw end washers.',source='Size selector')
add('F34','Fasteners','M5x0.8 nyloc nut, standard 5mm height',2,'DIN985 M5',M+'locknuts/thread-size~m5/','Check nylon engagement on 6mm thread with1mm washer. Do not substitute tall nut.',source='Size selector')
add('F35','Consumables','Removable low-strength threadlocker',1,'Loctite 222','https://www.henkel-adhesives.com/us/en/product/threadlockers/loctite_222.html','For metal anchor/stop nuts and applicable screws only; keep off polymer bushings/tire. Buy small bottle; consult stock part torque limits.',source='Manufacturer / distributor locator')
add('E01','Controls','DRV8871 motor-driver breakout',1,'Adafruit 3190',A+'3190','Manual circuit from controls/CONTROL_SPEC.md; 12V motor supply.')
add('E02','Controls','MPM3610 5V buck',1,'Adafruit 4739',A+'4739','12V input,5V logic. Never connect12V to MCU.')
add('E03','Controls','Gold-contact roller-lever limit switch',2,'SS-01GL2','https://www.digikey.com/en/products/detail/aratas-formerly-omron-components/SS-01GL2/369849','Use COM/NC in direction command lines. Field mounting/flags remain to be located at real window endpoints; do not buy silver SS-5GL2.')
add('E04','Controls','16mm momentary NO panel button',2,'Adafruit 1505',A+'1505','Hold-to-run OPEN/CLOSE. Drill stock controller box after dry layout.')
add('E05','Controls','12V5A DC supply',1,'Adafruit 352',A+'352','Reuse a suitable listed12V>=2A supply if owned; no exposed mains in this design.')
add('E06','Controls','ATO/ATC inline fuse holder',1,'FHAC0001ZXJ','https://www.digikey.com/en/products/detail/littelfuse-commercial-vehicle-products/FHAC0001ZXJ/2004062','16AWG leads; use2A ATO fuse, not MINI blade.')
add('E07','Controls','2A32V ATO/ATC fuse',2,'0287002.U','https://www.digikey.com/en/products/detail/littelfuse-inc/0287002-U/3996893','One installed, one spare. Fuse protects wiring; does not replace jam detection.',price=.47)
add('E08','Controls','Master disconnect toggle,5A28VDC',1,'C&K7101SYZQE','https://www.digikey.com/en/products/detail/c-k/7101SYZQE/25966','SPDT ON-ON used as ON/OFF: COM and one throw only; insulate unused throw. Cuts fused12V to motor driver and buck.')
add('E09','Controls','2.1mm female DC jack to terminal block',1,'Adafruit368',A+'368','Confirm center-positive polarity before power.')
add('E10','Controls','1k ohm1/4W input pull-down',2,'CF14JT1K00','https://www.digikey.com/en/products?keywords=CF14JT1K00','Yageo axial;2 needed. Exact manufacturer SKU lookup; avoid buying25 if using DigiKey.',source='Exact SKU search')
add('E11','Controls','100nF ceramic capacitor',1,'Adafruit753',A+'753','Across motor terminals; solder short leads.',10)
add('E12','Controls','470uF25V105C electrolytic capacitor',1,'Panasonic EEU-FR1E471','https://www.digikey.com/en/products/detail/panasonic-industry/EEU-FR1E471/2433553','Across driver VM/GND; observe polarity.')
add('E13','Controls','Separate controller box, gray',1,'Hammond1591XXEGY','https://www.hammfg.com/part/1591XXEGY','193x113x58mm stock box; mount in shade at reachable height. Drill buttons/glands after PCB layout. Not modeled in moving enclosure.',source='Manufacturer / distributor locator')
add('E14','Controls','Half-size solder prototyping board',1,'Adafruit1609',A+'1609','Permanent soldered wiring and isolated mounting; no solderless breadboard.')
add('E15','Controls','M12x1.5 long-thread cable gland',2,'LAPP53010000','https://www.digikey.com/en/products?keywords=53010000','3.5–7mm cable range;15mm male thread for3.175mm panel and5mm nut. Rear12.5mm clearance hole. Second gland at controller. Detailed body/cable sweep not in CAD.',source='Exact SKU search')
add('E22','Controls','M12x1.5 gland locknut,black',2,'LAPP53119100','https://www.digikey.com/en/products?keywords=53119100','17mm AF /18.7mm overall /5mm thick; buy separately from gland.',source='Exact SKU search')
add('E16','Wiring','Two-conductor stranded motor cable,22AWG,80C',1,'Alpha1172C','https://www.alphawire.com/products/cable/alpha-essentials/communication-and-control-cable/1172c/','Buy installation length+swivel service loop. Nominal4.17mm /max4.42mm OD fits3.5–7mm gland. Minimum bend radius10x diameter. Cable sweep not collision-certified.',source='Manufacturer / distributor locator')
add('E17','Wiring','22AWG stranded black wire,25ft spool',1,'Adafruit2976',A+'2976','80C wire. Label signal conductors at both ends; use spare motor cable for short control runs if suitable. Field lengths still required.')
add('E18','Wiring','Heat-shrink assortment',1,'Adafruit1649',A+'1649','Insulate all solder joints, unused encoder wires and unused terminals.')
add('E19','Wiring','4-position screw terminal block,2.54mm pitch',3,'Adafruit2137',A+'2137','Matches prototype board0.1in grid. Check wire capacity and installed insulation clearance; motor driver already has power/output terminals.')
add('E21','Controls','Nylon PCB standoffs and mounting screws',1,'Adafruit3299',A+'3299','Use matching M2.5 spacers/screws from kit for insulating board mounting; reuse owned hardware to avoid whole-kit cost. Lay out stock control box before drilling.')
add('E20','Field mounting','Limit brackets/flags and fasteners',2,'FIELD-FIT','https://www.mcmaster.com/slotted-angle-brackets/','HOLD: actual switch/flag positions not measured. No universal bracket fit is claimed; mounting holes and screw lengths must be finalized with real endpoint motion. This row is not an exact selected part.',source='Unresolved field-fit selection')
add('S01','Optional smart','XIAO ESP32-C3',1,'113991054','https://www.seeedstudio.com/Seeed-XIAO-ESP32C3-p-5431.html','Firmware must implement limits, jam/timeout latch, safe boot. Not delivered or commissioned in this fabrication package.')
add('S02','Optional smart','INA219 current monitor',1,'Adafruit904',A+'904','Required for specified software overload monitor; motor supply only through shunt.')
add('S03','Optional smart','SHT41 room temperature sensor',1,'Adafruit5776',A+'5776','Omit if using existing HA room sensor; mount away from sun and motor heat.')
add('S04','Optional smart','Schottky diode1A40V',1,'1N5819','https://www.digikey.com/en/products?keywords=1N5819','Buck5V to XIAO5V; band toward XIAO. Exact generic type; through-hole DO-41.',source='Type selector')
add('S05','Optional smart','10k ohm1/4W pull-down',2,'CF14JT10K0','https://www.digikey.com/en/products?keywords=CF14JT10K0','Two command-output pull-downs in addition to1k driver pull-downs.',source='Exact SKU search')
add('T01','Tools','8mm H7 hand reamer',1,'8mm H7 straight hand reamer','https://www.mcmaster.com/hand-reamers/','Finish four7.8mm laser pilots in P02/P04. Also drill press/alignment fixture, deburring tool, caliper, hex keys and soldering tools. Buy only if not owned; local shop reaming is an alternative.',source='Tool size selector')
# Revision P: authoritative substitutions; unchanged rows retain prior provenance.
rows=[q for q in rows if q['id'] not in ('P03','P04')]
byid={q['id']:q for q in rows}
byid['P01'].update(quantity=2,packs=1,notes='One forward8mm spacer per short pivot; no rear mandrel stack.')
byid['P02'].update(quantity=1,packs=1,pack_price_usd=2.29,notes='Only the wheel/bearing inner-race spacer remains.')
byid['P07'].update(item='6mm x20mm low-head shoulder screw, M5 thread',sku='90323A338',url=M+'90323A338/',notes='20mm shoulder replaces40mm. Same10mm OD x3mm head, M5x0.8 x6mm thread.0.325mm nominal axial clearance; verify purchased tolerances.')
byid['P09'].update(item='Extension spring,8mm OD,48–80mm eye centers',sku='2915-0001-0002',url=S+'extension-spring-8mm-od-8kg-max-load-48-80mm-length/',pack_price_usd=5.49,notes='Two identical spring-steel springs;8kg maximum catalog load.1.2mm wire and4.2mm eye bore from vendor STEP. Force/extension curve unpublished: calibrate to1.7136Nm combined torque with adjustable anchors; inspect humidity corrosion.')
byid['B25'].update(quantity=1,packs=1,notes='Rear moving eye pin. Keep eye free; inner nut locks screw to plate, outer nut uses removable threadlocker.')
byid['F30'].update(quantity=28,notes='8 structural+10 enclosure+8 extension-anchor nuts+2 release-stop nuts. Plain DIN934 M4, not nyloc; outer eye retainers use removable threadlocker.')
byid['F32'].update(quantity=12,notes='4 fixed-ear joint washers plus8 eye-retainer washers.9mm OD,0.8mm nominal; CAD uses1mm envelope. Set eye gap after assembly.')
byid['E21'].update(item='M2.5 nylon PCB mounting kit,4sets',quantity=2,sku='Adafruit5248',url=A+'5248',pack_size=1,packs=2,pack_price_usd=1.50,notes='Eight mounting sets total; use the mounting holes provided on each board and keep spare sets.4mm screws; spacer height is not specified in the listing. Dry-lay boards in the stock controller box; verify stud reach, hole fit and solder-lead clearance. No380-piece assortment needed.')
byid['E01']['pack_price_usd']=7.50
byid['E04']['pack_price_usd']=.95
byid['E05']['pack_price_usd']=24.95
byid['E05']['notes']+=' Listed out of stock at last check; reuse suitable owned supply or wait for stock.'
for id,length,qty,price,note in [('V01',6,1,1.99,'Rear moving spring eye offset.'),('V02',11,1,2.34,'Front fixed spring eye offset.'),('V03',5,1,1.94,'Front moving spring eye offset.')]:
 add(id,'Spacers',f'4mm ID /6mm OD /{length}mm spacer',qty,f'1502-0006-{length*10:04}',S+f'1502-series-4mm-id-spacer-6mm-od-{length}mm-length-4-pack/',note,4,price)
for id,length,qty,note in [('B20',20,2,'Rear fixed and front moving eye pins.'),('B30',30,1,'Front fixed eye pin.')]:
 add(id,'Fasteners',f'M4x{length} button-head screw',qty,f'ISO7380-1 M4x{length}',M+'button-head-screws/thread-size~m4/',note+'Select steel property class10.9 or12.9; head7.6mm OD x2.2mm maximum. Indoor protected service, light corrosion protection.',source='Size and property-class selector')
byid['B25']['notes']+=' Select steel class10.9 or12.9, head7.6mm OD x2.2mm maximum.'
# P3 supplier audit: links and explicit unresolved interfaces, not a fabrication release.
byid['F25']['url']=S+'2800-series-zinc-plated-steel-socket-head-screw-m4-x-0-7mm-25mm-length-25-pack/'
byid['F25']['pack_price_usd']=4.19
byid['F35']['url']='https://next.henkel-adhesives.com/us/en/products/industrial-adhesives/central-pdp.html/loctite-222/BP000340/variation/555339.html'
byid['D01']['notes']+=' Manufacturer drawing archived: 7mm eccentricity, 26.5mm gearbox, 47mm rear body/encoder, 12mm-dia x6mm boss, 21.5+/-0.5mm output and 12mm D-flat. P3 corrects boss/flat. Rear connector and cable routing still need space.'
byid['C01']['notes']='HOLD / replace discontinued selection. Keep a stock split pipe clamp; no custom precision clamp is required. 26-28mm size covers the inferred 27.375mm housing. Existing CAD boss offset35mm and depth are assumptions. Match the adapter to a purchasable clamp with known mounting connection; verify grip on painted housing during assembly. Fischer79443 is a documented dimensional candidate, not a selected US purchase substitute.'
byid['C02']['notes']='HOLD with C01. Existing 3/8-16 x5/8 bolt is conditional on selected clamp thread and usable depth; do not carry it into an M8/M10 substitute.'
byid['F12']['notes']+=' AUDIT: 5.825mm nominal insertion versus about5.9mm cylindrical thread span in supplier STEP leaves negligible full-thread reserve. Verify blind-hole bottom/runout or select shorter bolts before release; CAD contact alone does not qualify bottoming.'
byid['F34']['notes']='HOLD: 6mm pivot thread minus1mm washer minus5mm nut leaves zero nominal protrusion. Locking engagement/tolerances not established; revise retention stack before fabrication release.'
byid['E01']['notes']+=' HOLD for complete motor protection: stock approximately2A driver current limit exceeds1.6A motor stall. Driver thermal/overcurrent protection and2A fuse do not provide a latched motor-jam cutoff. Manual circuit has no timeout.'
byid['E13']['notes']+=' Manufacturer drawing: assembled enclosure193.41 x113.41 x61mm;58.25mm is body alone. Max PCB185 x89mm. Board/component layout not yet modeled.'
byid['E14']['notes']+=' Listed out of stock in2026-10-14 audit; source same board elsewhere or document a replacement before ordering.'
byid['E19']['notes']='26-20AWG wire range; 2.54mm board pitch. DO NOT insert16AWG fuse-holder leads. Use a correctly sized insulated solder/crimp transition to22AWG; junction selection/layout still required.'
byid['E21']['notes']+=' Not a verified mounting stack until spacer height and board hole/stud fit are established.'
for q in json.loads((R/'cut-files/manifest.json').read_text())['parts']:
 add(q['id'],'SendCutSend',q['id'],q['quantity'],q['id'],'https://app.sendcutsend.com/',f"{q['material']}; {q['thickness_mm']}mm. DXF: cut-files/{q['dxf']}. Flat only. Coupon separate first-order option.",source='Upload matching supplied DXF')
for q in rows:
 if ('mcmaster.com' in q['url'] and q['id']!='P07') or q['id']=='E20':q['pack_size']='';q['packs']='Check seller'
with (R/'PARTS_LIST.csv').open('w',newline='') as f:
 w=csv.DictWriter(f,fieldnames=list(rows[0]));w.writeheader();w.writerows(rows)
(R/'research/bom.json').write_text(json.dumps(rows,indent=2)+'\n')
text=['# Rev P — procurement list','', 'Exact product links, manufacturer size selectors and unresolved field-fit selections are explicitly identified. Quantities are installed quantities except the spare fuse. Pack counts round up; reuse hardware you already own. Price cells are only observed prices, not a complete cost estimate. Prices checked 2026-10-14; shipping/tax and cut-part quote excluded. No purchases made.','', '**P3 audit: full fabrication order remains on hold.** C01 is discontinued and needs a stock replacement; pivot retention and bearing bolt depth also need resolution. See README for the audit. E20 endpoint mounting and motor-jam protection are incomplete. These links are a procurement working list, not an approved shopping cart.','', 'Cost choices: all-flat cutting (no bends), shorter pivots and extension springs, stock shaft/spacers, shared M4 hardware, bare aluminum, reuse suitable power supply. Consolidate ServoCity and electronics orders to reduce shipping. A lowest delivered price cannot be claimed without supplier quotes.','']
for group in dict.fromkeys(q['group'] for q in rows):
 text += ['## '+group,'','| ID / item | Qty / packs | Purchase link | Fit / selection notes |','|---|---:|---|---|']
 for q in rows:
  if q['group']!=group:continue
  cost=f" ${q['pack_price_usd']:.2f}/pack observed." if q['pack_price_usd']!='' else ''
  purchase=f"{q['packs']} × {q['pack_size']}" if q['pack_size']!='' else 'pack quantity unverified'
  text.append(f"| {q['id']} — {q['item']} | {q['quantity']} / {purchase} | [{q['sku']}]({q['url']}) — {q['link_type']} | {q['notes']}{cost} |")
 text+=['']
(R/'PARTS_LIST.md').write_text('\n'.join(text))
print('BOM rows',len(rows))
