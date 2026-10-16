"""Screen Rev T's formed bearing face against the floor-mounted motor.
This isolates bend-angle error; it is not a full production tolerance stack.
"""
from pathlib import Path
import hashlib, json, math
R=Path(__file__).resolve().parent
p=json.loads((R/'cad/parameters.json').read_text())
ri=p['base_inside_radius_mm']; t=p['base_thickness_mm']
cy=p['roller_center_y_mm']; yc=p['floor_inside_y_mm']+ri
zb=p['front_flange_front_z_mm']-t-ri
height=cy-yc
front=p['coupler_front_z_mm']; length=25.0
# Rigid flange rotates about the inside bend center. Bearing shaft is
# perpendicular to flange. At each fixed Z, line height relative to nominal:
# delta_Y = height*(sec(angle)-1)+(Z-zb)*tan(angle).
stations={'coupler_front':front,'coupler_rear':front-length,
          'motor_clamp_center':p['motor_mount_z_mm']}
rows=[]
for degrees in [-1,0,1]:
 a=math.radians(degrees)
 rows.append({'bend_angle_error_deg':degrees,'shaft_line_delta_y_mm':{
  name:height*(1/math.cos(a)-1)+(z-zb)*math.tan(a)
  for name,z in stations.items()}})
report={'native_sha256':hashlib.sha256((R/'cad/transom_hybrid_rev_t.FCStd').read_bytes()).hexdigest(),
 'source_date':'2026-10-16','bend_angle_tolerance_deg':1,
 'published_bend_to_edge_tolerance_mm':.015*25.4,
 'bend_center_yz_mm':[yc,zb],'shaft_height_above_bend_center_mm':height,
 'station_z_mm':stations,'angle_only_scenarios':rows,
 'angular_line_height_change_across_25mm_coupler_mm':length*math.tan(math.radians(1)),
 'coupling_numeric_misalignment_rating_found':False,
 'production_alignment_verified':False,'fabrication_hold':False,
 'assembly_fitting_required':True,'user_accepts_manual_bend_correction':True,
 'limitations':['Angle-only screen; bend location, material thickness, flatness, purchased mount height and screw/countersink tolerances not combined.',
 'Published bend-to-edge tolerance is not a supplier-specific hole-to-floor tolerance allocation.',
 'Countersunk cartridge screws self-center. Round motor floor holes do not provide height/pitch adjustment.',
 'Nominal collision/load/export passes do not establish production alignment.',
 'Unknown coupling rating prevents accepting unadjusted error; manual fitting is required.'],
 'sources':['https://sendcutsend.com/services/cnc-bending/',
 'https://www.gobilda.com/4002-series-flexible-clamping-shaft-coupler-6mm-round-bore-to-6mm-round-bore/']}
assert abs(height-20.65)<1e-6
assert report['angular_line_height_change_across_25mm_coupler_mm']>.43
(R/'output/bend_alignment_audit.json').write_text(json.dumps(report,indent=2)+'\n')
print(json.dumps(report,indent=2))
