"""Source, unit, document and unchanged-interface checks for this sizing audit."""
from pathlib import Path
import hashlib, json, math, re, subprocess

R=Path(__file__).resolve().parent; ROOT=R.parents[1]
data=json.loads((R/'motors.json').read_text())
calc=json.loads((R/'calculations.json').read_text())
by={m['id']:m for m in data['motors']}
checks={}
pdf=ROOT/'research/interface-audit-2026-10-14/motor_drawing.pdf'
checks['exact_selected_drawing_hash']=hashlib.sha256(pdf.read_bytes()).hexdigest()=='73fa488352b9e4122c6eab6dd784c6fe196745f86e4d7bc14b963f16f9c5b5fc'
text=subprocess.check_output(['pdftotext','-layout',str(pdf),'-'],text=True)
row=re.search(r'37SG-3530-270K-EN\s+([\d.\s]+)',text)
checks['selected_catalog_row']=row is not None and [float(x) for x in row.group(1).split()]==[12,18.5,.07,14,.48,13.8,50,1.6]
for sku in ('638264','638266'):
    txt=subprocess.check_output(['pdftotext','-layout',str(ROOT/'research/thermal-audit-2026-10-15'/f'ServoCity{sku}.pdf'),'-'],text=True)
    checks[f'{sku}_operating_limit']=bool(re.search(r'Operating Temperature\s+-10~\+60',txt))
    checks[f'{sku}_rated_load']=bool(re.search(r'Rated Load\s+21\s+kgf-cm',txt))
mc=(R/'McMaster_6409K16.txt').read_text()
checks['mcmaster_catalog_price_and_torque']='72.64' in mc and '400' in mc and '6409K16' in mc
# Independent units: lbf x inches -> in-lbf -> Nm, rather than mm/SI route.
independent=data['pull_lbf']*(data['drive_wheel_diameter_mm']/25.4/2)*.1129848290276167
checks['independent_torque_units']=math.isclose(independent,calc['motor_torque_Nm'],rel_tol=1e-10)
checks['radius_reduction']=math.isclose(calc['motor_torque_Nm']/calc['pulley_torque_Nm'],50.8/126,rel_tol=1e-12)
checks['rated_not_stall']=math.isclose(calc['motors'][0]['rated_margin'],by['ES_selected']['rated_torque_Nm']/independent,rel_tol=1e-10)
checks['temperature_preference_recorded']=data['ambient_target_C']==60 and data['temperature_basis']['hard_requirement'] is False and data['temperature_basis']['measured'] is False
checks['heat_status_honest']=calc['hot_service_qualified'] is False and calc['physical_validation'] is False
native=ROOT/'revisions/rev-t7-measured-fit/cad/transom_hybrid_rev_t7.FCStd'
digest=hashlib.sha256(native.read_bytes()).hexdigest()
interfaces=json.loads((ROOT/'revisions/rev-t7-measured-fit/output/mount_alignment_checks.json').read_text())
checks['native_and_interface_provenance']=digest==calc['native_sha256']==interfaces['native_sha256'] and interfaces['pass_all']
checks['nominal_alignment']=interfaces['nominal_axis_offset_mm']<.001 and interfaces['nominal_shaft_height_above_floor_mm']==27
ledger=json.loads((ROOT/'procurement/2026-10-23/purchase_ledger.json').read_text())
motor=next(r for r in ledger['items'] if r['id']=='D01')
checks['buying_selection_price_and_note']=motor['sku'].startswith('37SG-3530-270K') and motor['line_total']=='15.58' and '2.40x' in motor['note'] and '140F' in motor['note'] and '150F is not mandatory' in motor['note']
checks['stock_basket_unchanged']=ledger['stock_subtotal_usd']=='326.57'
links=0
for link in re.findall(r'\]\(([^)]+)\)',(R/'AUDIT.md').read_text()):
    if link.startswith('https:'):continue
    assert (R/link).resolve().is_file(),link
    links+=1
checks['audit_local_links']=links>=10
assert all(checks.values()),checks
report=dict(status='PASS',checks=checks,native_sha256=digest,local_links_checked=links,
    geometry_changed=False,physical_validation=False,hot_service_qualified=False)
(R/'verification.json').write_text(json.dumps(report,indent=2)+'\n')
print(json.dumps(report,indent=2))
