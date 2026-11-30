"""Read saved Rev P CAD; report dimensional interfaces without changing the model."""
import sys,json,hashlib,math
from pathlib import Path
sys.path.insert(0,'/Applications/FreeCAD.app/Contents/Resources/lib')
import FreeCAD as A,Part
R=Path(__file__).resolve().parent;PR=R.parents[1];V=A.Vector
sys.path.insert(0,str(PR/'revisions/rev-f-direct/cad'))
from kinematics import solve
rev=PR/'revisions/rev-p-value';P=json.loads((rev/'cad/parameters.json').read_text());p=solve(P,P['nominal_crank_angle_deg']);a=V(*p['A']);r=A.Rotation(V(1,0,0),p['housing_angle_deg']);nom=A.Placement(a-r.multVec(a),r)
path=rev/'cad/transom_value_rev_p.FCStd';sha=hashlib.sha256(path.read_bytes()).hexdigest()
assert sha=='07985afe1da9c61e9246c335a1c77c2ea489731181ed033e2cba7d34ec3f708a', 'This forensic script requires the P2 baseline; use current check_motor_drawing.py for P3. Do not overwrite baseline evidence.'
d=A.openDocument(str(path));q={}
for o in d.Objects:
    if 'Role' not in o.PropertiesList:continue
    s=o.Shape.copy()
    if o.Role in ('housing','follower','adapter','spring'):s.Placement=nom.inverse().multiply(s.Placement)
    q[o.Label.replace(' ','_')]=s
def box(b):return [round(v,5) for v in (b.XMin,b.XMax,b.YMin,b.YMax,b.ZMin,b.ZMax)]
selected=['Motor_clamp_88','Bearing_post_m24','Bearing_post_24','Flexible_6_to_6_coupler','Stock_6mm_D_shaft','GM37_motor_envelope','GM37_output_shaft','Stealth_hub','Stealth_tire']+[n for n in q if n.startswith('HD_Nub_')]
out={'native_sha256':sha,'scope':'Nominal saved-CAD dimensions, not tolerance, strength or physical qualification. Source CAD is unmodified.','parts':{}}
for name in selected:
    s=q[name];cyl=[]
    for f in s.Faces:
        if type(f.Surface).__name__!='Cylinder':continue
        c=f.Surface
        if name in ('Motor_clamp_88','Bearing_post_m24','Bearing_post_24') and abs(c.Radius-2)>.01:continue
        cyl.append({'radius':round(c.Radius,5),'axis':[round(v,5) for v in c.Axis],'center':[round(v,5) for v in c.Center],'bounds':box(f.BoundBox)})
    out['parts'][name]={'bounds':box(s.BoundBox),'cylinders':cyl}
# Manufacturer motor drawing: boss length6, D flat12 from shaft end, eccentricity7.
cy=P['roller_center_y_mm'];motor=q['GM37_motor_envelope'];coupling=q['Flexible_6_to_6_coupler']
boss=Part.makeCylinder(6,6,V(0,cy,-78),V(0,0,1)).cut(Part.makeCylinder(3,6,V(0,cy,-78),V(0,0,1)))
out['motor_drawing_comparison']={'eccentricity_mm':7,'body_plus_encoder_length_mm':47,'gearbox_length_mm':26.5,'shaft_projection_mm':21.5,'shaft_projection_tolerance_mm':.5,'flat_length_mm':12,'boss_length_mm':6,'modeled_boss_length_mm':2,'missing_boss_volume_mm3':boss.cut(motor).Volume,'documented_boss_to_coupler_gap_mm':boss.distToShape(coupling)[0],'nominal_motor_engagement_mm':12.5,'minimum_motor_engagement_mm':12.0,'shaft_end_gap_range_mm':[1,2],'note':'Drawing resolves eccentricity and total rear length. Boss/flat representation must be corrected; current envelope is not exact.'}
out['pivot_retention']={'thread_length_mm':6,'washer_mm':1,'nyloc_height_mm':5,'nominal_thread_protrusion_mm':0,'status':'NO TOLERANCE RESERVE; do not claim verified lock engagement. Use a revised documented retention stack.'}
out['wheel_alignment']={'tire_width_mm':25.4,'pulley_width_mm':P['pulley_width'],'nominal_side_margin_mm':(25.4-P['pulley_width'])/2,'note':'Only1.5875mm nominal margin per side. Rounded rims, axial runout, tire tracking and compression remain physical checks.'}
# Potential gland interference: inner nut and male thread, documented36.7mm total gland length.
# Panel rear outside z=-192.175, inside=-189.0. Male thread protrudes11.825mm.
gland=Part.makeCylinder(6,11.825,V(-18,-108,-189),V(0,0,1))
nut=Part.makeCylinder(18.7/2,5,V(-18,-108,-189),V(0,0,1))
out['gland_inner_envelope_clearances']=[{'part':n,'gap_mm':gland.fuse(nut).distToShape(q[n])[0],'overlap_mm3':gland.fuse(nut).common(q[n]).Volume} for n in ['GM37_motor_envelope','Custom_moving_rib_-160','Extension_spring_-166']]
assert hashlib.sha256(path.read_bytes()).hexdigest()==sha
(R/'cad_interface_measurements.json').write_text(json.dumps(out,indent=2)+'\n')
print(json.dumps({k:v for k,v in out.items() if k!='parts'},indent=2))
for n in ['Motor_clamp_88','Bearing_post_m24']:print(n,json.dumps(out['parts'][n]))
