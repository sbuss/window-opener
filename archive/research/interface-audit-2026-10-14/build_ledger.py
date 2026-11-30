"""Make a per-row evidence ledger; a reachable URL never implies verified fit."""
from pathlib import Path
import json,csv,hashlib
R=Path(__file__).resolve().parent;PR=R.parents[1]
rows=json.loads((PR/'revisions/rev-p-value/research/bom.json').read_text())
manifest={q['id']:q for q in json.loads((R/'retrieval_manifest.json').read_text())}
# Status concerns the recorded dimensional interface, NOT structural qualification.
stock={'D04','D05','D06','D07','D08','D09','D10','P01','P02','P05','P06','F01','F12','F16','F18','F20','F25','V01','V02','V03'}
notes={
'D01':('drawing_checked','motor_drawing.pdf; revisions/rev-p-value/output/motor_drawing_checks.json','Manufacturer drawing resolves offset, lengths and boss; corrected boss/D-flat in CAD. Rear connector and cable clearance remain open.'),
'D02':('nominal_interface_checked','D02.json; historical vendor CAD','Correct am-3156_blk variant,50.8mm diameter x25.4mm width,60A. Only1.5875mm nominal overhang each side of22.225mm pulley. Traction/tracking/heat require physical checking.'),
'D03':('nominal_interface_checked','D03.json; historical HD Nub drawing/STEP','6mm D bore,8mm pilot,16mm bolt circle and6-32 mounting match selected wheel/shaft. Nominal screw engagement6.35mm; tolerance/torque not qualified.'),
'P07':('dimensions_checked_retention_open','shoulder_catalog.json; supplier catalog table','90323A338:6x20mm shoulder, M5x0.8 thread6mm long,10x3mm head. Washer/nyloc retention stack unresolved.'),
'P08':('catalog_selection_partial','P08.json; historical igus evidence','Exact QFM-0608-03 selection required. CAD assumes3mm total length including1mm flange,8H7 housing seat. Fresh exact-size tolerance row was not retrieved; verify current size table before release.'),
'P09':('length_checked_force_open','P09.json; vendor STEP','48-80mm eye span and8kg max load published. Rate/initial tension unpublished;19.47N target may not occur within48-60mm adjustment. Calibration can reject this spring.'),
'C01':('hold_replace_stock_selection','caddy_454005.json; fischer_79443.json','Original CADDY discontinued.27.375mm inferred housing fits its size range but boss dimensions are assumptions. Keep stock clamp approach; candidate Fischer79443 is NOT an adopted/available-US replacement.'),
'C02':('hold_clamp_dependent','C02.json','3/8-16 x5/8 bolt depends on selected clamp. Current modeled16mm differs from15.875mm nominal standard length; usable depth and final fastener must be resolved together.'),
'F12':('nominal_thread_reserve_issue','F12.json; cad_interface_measurements.json','5.825mm nominal insertion vs5.9mm cylindrical thread span in supplier CAD. Bottom/runout not qualified; shorten if required rather than assume it seats.'),
'F34':('hold_retention_stack','F34.json; cad_interface_measurements.json','6mm thread -1mm washer -5mm nyloc =0mm protrusion. Revise/document locking engagement with tolerance reserve.'),
'F35':('link_repaired_datasheet_checked','F35_corrected.json; loctite_datasheet.pdf','Correct6ml manufacturer page. Use low-strength222 only on appropriate metal threads, following preparation/cure data. Not an approved replacement for pivot retention yet.'),
'E01':('protection_design_incomplete','E01.json; drv8871_datasheet.pdf','12V supply compatible. Approximately2A default current regulation exceeds motor1.6A stall; no latched jam stop or timeout in manual circuit.'),
'E02':('electrical_nominal_compatible','E02.json','6-21Vin to5V compatible with12V system. Thermal/layout behavior under sunroom heat not commissioned.'),
'E03':('exact_sku_fresh_fetch_blocked','Omron B032-E1 datasheet; purchase fetch403','SS-01GL2 gold low-level contact variant required. Installed mounting flags/travel are unresolved. No exact installed bracket claimed.'),
'E04':('listing_checked_layout_open','E04.json','16mm momentary NO button. Separate stock box requires a drilled layout; button body clearance has not been modeled.'),
'E05':('stock_unavailable','E05.json','12V5A center-positive2.1mm supply; listed out of stock. Reuse a suitable listed owned supply or select available exact substitute.'),
'E06':('fresh_fetch_blocked','retrieval_manifest.json','FHAC0001ZXJ16AWG ATO holder; not suitable for direct insertion into E19 26-20AWG terminals. Junction selection required.'),
'E07':('fresh_fetch_blocked','retrieval_manifest.json','2A32V ATO fuse, one spare. Wiring protection only; does not implement motor stall shutdown.'),
'E08':('fresh_fetch_blocked','retrieval_manifest.json','7101SYZQE master disconnect retained;5A28VDC catalog rating. Mounting layout and termination clearance unresolved.'),
'E09':('nominal_connector_match','E09.json','2.1mm DC jack matches E05 nominal connector; polarity must be checked at wiring.'),
'E10':('fresh_fetch_blocked','retrieval_manifest.json','Specified1k1/4W pull-down.5V logic gives5mA and0.025W nominal.'),
'E11':('listing_checked','E11.json','100nF motor suppression capacitor; actual suppression/lead layout requires bench checking.'),
'E12':('fresh_fetch_blocked','retrieval_manifest.json','470uF25V bulk capacitor specified for12V system; PCB clearance and polarity must be laid out.'),
'E13':('manufacturer_drawing_checked_layout_open','hammond_drawing.pdf','Assembled193.41x113.41x61mm; body alone58.25mm. Max PCB185x89mm. Actual layout/wire bends still not designed.'),
'E14':('stock_unavailable','E14.json','Half Perma-Proto51x81mm; holes73.7mm apart. Listed out of stock. Fits gross PCB envelope, not proof all components/cables fit.'),
'E15':('dimensions_checked_cable_sweep_open','lapp_dimensions.json; cad_interface_measurements.json','M12x1.5,15mm thread,3.5-7mm grip. Inner thread/nut nominal envelopes clear nearby parts. External body and cable sweep not checked throughout travel.'),
'E22':('dimensions_checked_cable_sweep_open','lapp_dimensions.json; historical gland/nut sources','Separate nut17mm AF,18.7mm overall,5mm thick;15mm thread spans3.175mm panel plus nut.'),
'E16':('nominal_gland_match','E16.json','Cable OD4.17mm nominal/4.42mm max fits3.5-7mm gland. Bend radius10xOD;80C rating. Not continuous-flex qualification.'),
'E17':('listing_checked','E17.json','22AWG80C wire. Installed lengths/labels and thermal environment remain to be established.'),
'E18':('listing_checked','E18.json','Heat-shrink assortment; select size for each completed joint.'),
'E19':('wire_incompatibility_identified','E19.json','26-20AWG accepted.16AWG fuse-holder leads require a properly sized junction to22AWG; do not force them in.'),
'E20':('not_selected','E20.json','Generic bracket page only. Requires actual endpoint motion and mounting surface; not a ready-to-buy exact part.'),
'E21':('dimensions_missing','E21.json','4mm M2.5 screws listed; standoff height not published. Cannot qualify board mounting without an exact dimensioned stack.'),
'S01':('listing_checked_firmware_not_delivered','S01.json','XIAO ESP32-C3; existing control spec only. No complete compiled firmware or physical tests.'),
'S02':('listing_checked_firmware_not_delivered','S02.json','INA219 shunt monitor; motor current cutoff remains unimplemented.'),
'S03':('listing_checked_optional','S03.json','SHT41; room placement away from sun/motor, or reuse existing HA sensor.'),
'S04':('fresh_fetch_blocked','retrieval_manifest.json','1N5819 diode specified. Not a completed power-path/layout validation.'),
'S05':('fresh_fetch_blocked','retrieval_manifest.json','10k1/4W pull-down specified; firmware hardware implementation outstanding.'),
'T01':('tool_selector_only','T01.json','8H7 finished bore required by current design, not ordinary laser/CNC tolerance. Exact tool/fixture and actual fit remain open; no blanket caliper purchase requirement.')}
output=[]
for q in rows:
 i=q['id'];fetch=manifest.get(i,{}).get('status','not_applicable')
 if i in notes:status,evidence,note=notes[i]
 elif q['group']=='SendCutSend':status,evidence,note='geometry_checked_not_released','revisions/rev-p-value/output/verification.json; scs_6061.json; scs_5052.json','Closed contours and flat STEP agreement checked. No supplier preflight/quote. Dependent design holds apply; 8mm H7 fit requires secondary finishing.'
 elif i in stock:status,evidence,note='supplier_nominal_geometry_checked',i+'.json; revisions/rev-g-catalog/cad/vendor','Selected nominal interface represented by supplier CAD/catalog. Supplier CAD is not a tolerance, strength or availability certificate.'
 else:status,evidence,note='standard_size_selection_partial',i+'.json; current BOM','Nominal standard/size selection only. McMaster dynamic pages may be shells; HTTP200 is not dimensional or stock verification. Exact pack/property class/size must match BOM.'
 if i=='F25':evidence='F25_corrected.json; historical vendor CAD';note+=' Broken purchase link repaired;25-pack observed$4.19.'
 output.append(dict(id=i,sku=q['sku'],status=status,evidence=evidence,fetch_status=fetch,finding=note,url=q['url']))
assert len(output)==75 and len({q['id'] for q in output})==75
with (R/'parts_audit.csv').open('w',newline='') as f:
 w=csv.DictWriter(f,fieldnames=list(output[0]));w.writeheader();w.writerows(output)
(R/'parts_audit.json').write_text(json.dumps(output,indent=2)+'\n')
# Separate browser recovery from failed automated requests; retain both as evidence.
(R/'browser_download_record.json').write_text(json.dumps(dict(url='https://cdn.robotshop.com/rbm/a00a7635-653b-4220-aac9-b0c23c5c5e2c/0/0c61ab0d-4d78-4637-b7e9-8c2fee779b8a/927ed203_37SG-3530-EN.pdf',date='2026-10-14',file='motor_drawing.pdf',sha256=hashlib.sha256((R/'motor_drawing.pdf').read_bytes()).hexdigest(),method='Browser download from visible RobotShop product datasheet link; replaces blocked automated retrieval, no order placed.'),indent=2)+'\n')
print('Audited',len(output),'BOM rows; no manufacturing release.')
