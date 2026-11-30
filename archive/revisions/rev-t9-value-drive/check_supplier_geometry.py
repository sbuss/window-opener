"""Regression audit: actual relief voids and checkout-compatible drive seats."""
from pathlib import Path
import sys,json,math,hashlib
sys.path.insert(0,'/Applications/FreeCAD.app/Contents/Resources/lib')
import FreeCAD as A,Part
R=Path(sys.argv[1]).resolve() if len(sys.argv)>1 else Path(__file__).resolve().parent
M=json.loads((R/'machining/manifest.json').read_text());P=json.loads((R/'cad/parameters.json').read_text())
b=M['parts'][0];t=b['thickness_mm'];ri=b['bend']['inside_radius_mm'];BA=math.pi/2*(ri+b['bend']['K_factor']*t)
xl=-40+ri+t;xr=37.5-ri-t;zr=P['body_rear_z_mm']+ri+t;F=P['floor_inside_y_mm'];yc=F+ri
flat=Part.read(str(R/'machining'/b['flat_reference']));base=Part.read(str(R/'machining'/b['finished_reference']))
checks={};witnesses=[]
for x,edge in ((xl+4,xl),(xr-4,xr)):
 for z in (zr+.5,zr+2,zr+4):
  absent_flat=not flat.isInside(A.Vector(x,z,t/2),1e-6,False)
  absent_formed=not base.isInside(A.Vector(x,F-t/2,z),1e-6,False)
  witnesses.append(dict(x=x,z=z,flat_void=absent_flat,formed_void=absent_formed))
checks['relief_crosses_floor_tangent']=all(q['flat_void'] and q['formed_void'] for q in witnesses)
# Measure the actual relief boundary in the flat at the floor rear tangent.
depths=[]
for edge,sign in ((xl,1),(xr,-1)):
 last=0.
 for i in range(1,701):
  d=i*.01
  if flat.isInside(A.Vector(edge+sign*d,zr,t/2),1e-6,False):break
  last=d
 depths.append(BA/2+last)
required=t+ri+.508
checks['normal_relief_depth']=min(depths)>=required
checks['preset_major']=all(abs(c['outer_diameter_mm']-.315*25.4)<.002 for c in b['countersinks'])
checks['preset_minor']=all(abs(c['minor_diameter_mm']-.164*25.4)<.002 for c in b['countersinks'])
checks['four_floor_only']=len(b['countersinks'])==4 and {c['z_mm'] for c in b['countersinks']}=={-85.85,-29.7}
checks['countersink_depth_below_60pct_at_deep_tolerance']=all(c['depth_mm']+.381<.6*(t-.127) for c in b['countersinks'])
checks['M4_shank_diametral_clearance']=all(c['minor_diameter_mm']-.127-4>0 for c in b['countersinks'])
checks['nominal_screw_engagement']=all(4<q['thread_insertion_mm']<6 for q in P['drive_mount_stacks'])
checks['materials_unchanged']=[q['material'] for q in M['parts']]==['5052-H32','304 stainless','6061-T6','6061-T6']
report=dict(native_sha256=hashlib.sha256((R/M['native_file']).read_bytes()).hexdigest(),checks=checks,pass_all=all(checks.values()),relief_witnesses=witnesses,measured_normal_relief_depth_mm=depths,required_relief_depth_mm=required,method='Independent exact-solid void witnesses and0.01mm flat boundary scan;checkout M4 preset from observed supplier UI.',shank_clearance_basis='4.000mm maximum screw envelope and +/-0.127mm cut diameter budget;not a guarantee of purchased mounting pattern position.',physical_validation=False)
if R==Path(__file__).resolve().parent:(R/'output/supplier_geometry_checks.json').write_text(json.dumps(report,indent=2)+'\n')
print(json.dumps(report,indent=2));assert report['pass_all'],'Supplier geometry regression failed'
