"""Read-only native/export checks. Run using FreeCAD's Python, not by regenerating."""
from pathlib import Path
import sys,json,hashlib
sys.path.insert(0,'/Applications/FreeCAD.app/Contents/Resources/lib')
import FreeCAD as A,Part,Mesh
R=Path(__file__).resolve().parent;ROOT=R.parents[2]
manifest=json.loads((R/'manifest.json').read_text());checks={}
for name,sha in manifest.items():checks['hash_'+name]=hashlib.sha256((R/name).read_bytes()).hexdigest()==sha
p=json.loads((R/'cad/parameters.json').read_text());checks['T9_preserved']=hashlib.sha256((ROOT/'revisions/rev-t9-value-drive/cad/transom_hybrid_rev_t9.FCStd').read_bytes()).hexdigest()==p['baseline_sha256']
d=A.openDocument(str(R/'cad/pulley_pickup.FCStd'));obs=[o for o in d.Objects if hasattr(o,'Shape')]
carrier=d.getObject('Hall_carrier_ASA').Shape;capsule=d.getObject('Magnet_capsule_ASA').Shape;sensor=d.getObject('DRV5033_body_envelope').Shape
capsules=[o for o in obs if o.Name=='Magnet_capsule_ASA' or o.Name.startswith('Magnet_capsule_instance_')]
magnets=[o for o in obs if o.Name.startswith('N802_magnet')]
checks['eight_native_capsules_and_magnets']=len(capsules)==8 and len(magnets)==8
checks['even_45_degree_spacing']=all(abs(o.Shape.Solids[0].CenterOfMass.x**2+o.Shape.Solids[0].CenterOfMass.y**2-48**2)<.01 for o in capsules) and all(abs(capsules[i].Shape.Solids[0].CenterOfMass.dot(capsules[(i+1)%8].Shape.Solids[0].CenterOfMass)-48**2*2**.5/2-capsules[i].Shape.Solids[0].CenterOfMass.z**2)<.1 for i in range(8))
checks['carrier_gap_actual']=abs(carrier.distToShape(capsule)[0]-2.5)<.001
checks['hall_recess_actual']=abs(sensor.distToShape(capsule)[0]-3.3)<.001
checks['all_native_solids_valid']=all(o.Shape.isValid() and len(o.Shape.Solids)==1 for o in obs)
s=Part.read(str(R/'cad/pulley_pickup.step'));checks['step_volume_matches_native']=abs(s.Volume-sum(o.Shape.Volume for o in obs))<.1
for o in obs:
 if o.PartKind!='print':continue
 sh=Part.read(str(R/'print'/(o.Name+'.step')));m=Mesh.Mesh(str(R/'print'/(o.Name+'.stl')))
 checks[o.Name+'_step']=sh.isValid() and abs(sh.Volume-o.Shape.Volume)<.001
 checks[o.Name+'_stl']=m.isSolid() and abs(m.Volume-o.Shape.Volume)/o.Shape.Volume<.01
report=json.loads((R/'verification.json').read_text());checks['exact_sweep_and_slot_checks']=report['passed'] and not report['collisions'] and not report['sweep_collisions']
result=dict(passed=all(checks.values()),checks=checks,physical_validation=False)
(R/'export-verification.json').write_text(json.dumps(result,indent=2)+'\n');print(len(checks),'pickup native/export checks',result['passed']);assert result['passed']
