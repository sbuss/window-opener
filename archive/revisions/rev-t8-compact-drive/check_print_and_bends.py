"""Independent print-file, bend-tool clearances and package dimensions."""
from pathlib import Path
import sys,json,math,hashlib
sys.path.insert(0,'/Applications/FreeCAD.app/Contents/Resources/lib')
import FreeCAD as A,Part,Mesh
R=Path(__file__).resolve().parent;P=json.loads((R/'cad/parameters.json').read_text());M=json.loads((R/'machining/manifest.json').read_text())
sha=hashlib.sha256((R/M['native_file']).read_bytes()).hexdigest()
dy=P['measured_geometry_changes']['drive_raise_y_mm']
base=M['parts'][0];t=base['thickness_mm'];ri=base['bend']['inside_radius_mm'];K=base['bend']['K_factor'];BA=math.pi/2*(ri+K*t)
xl=-40+ri+t;xr=37.5-ri-t;zr=P['body_rear_z_mm']+ri+t;yc=P['floor_inside_y_mm']+ri;hs=P['spring_ledge_under_y_mm']-ri-yc
die=.984*25.4;half=die/2
lines=[('left',xl-BA/2,0,zr+6,-18),('right',xr+BA/2,0,zr+6,-18),('rear',zr-BA/2,1,xl,xr),('spring_return',xl-BA-hs-BA/2,0,-79,-36),('rear_cover_return',xl-BA-hs-BA/2,0,-162,-117)]
clearances=[]
slot_ends=[(ss['center_mm'][0]+(d*ss['travel_mm']/2 if ss.get('axis')=='x' else 0),ss['center_mm'][1]+(0 if ss.get('axis')=='x' else d*ss['travel_mm']/2),ss['width_mm']/2) for ss in base.get('flat_slots',[]) for d in (-1,1)]
countersinks=[(*c['flat_center_mm'],c['outer_diameter_mm']/2) for c in base.get('countersinks',[])]
for i,(x,y,r) in enumerate(base['flat_holes_mm']+slot_ends+countersinks):
 for name,offset,axis,low,high in lines:
  along=y if axis==0 else x
  if along+r<low or along-r>high:continue
  distance=abs((x if axis==0 else y)-offset)-r
  clearances.append(dict(hole_index=i,bend=name,edge_to_bend_center_mm=distance,required_half_die_mm=half,margin_mm=distance-half))
minimum_flange=.798*25.4
flanges=dict(side=(-82+dy)-(P['floor_inside_y_mm']-t),rear=(-56.5+dy)-(P['floor_inside_y_mm']-t),spring_return=35,base_width=77.5)
corner_relief_depth=BA/2+P['base_corner_relief_inset_mm']
printed=[]
for ident in ('S05_left_half','S06_right_half'):
 step=Part.read(str(R/'print'/(ident+'.step')));m=Mesh.Mesh(str(R/'print'/(ident+'_print_oriented.stl')));bb=m.BoundBox
 dims=[bb.XLength,bb.YLength,bb.ZLength]
 printed.append(dict(id=ident,oriented_bounds_mm=dims,volume_mm3=step.Volume,estimated_ASA_mass_g=step.Volume*.00107,closed_mesh=m.isSolid(),fits_220x220x250=all(a<=b for a,b in zip(dims,[220,220,250])),nominal_shell_wall_mm=3))
checks=dict(base_hole_die_clearance=all(q['margin_mm']>=0 for q in clearances),minimum_flange=all(v>=minimum_flange for v in flanges.values()),corner_relief_depth=corner_relief_depth>=.457*25.4,closed_prints=all(q['closed_mesh'] for q in printed),example_bed_fit=all(q['fits_220x220x250'] for q in printed))
out=dict(native_sha256=sha,printed=printed,base_hole_bend_clearances=clearances,base_formed_flange_lengths_mm=flanges,minimum_formed_flange_mm=minimum_flange,corner_relief_depth_mm=corner_relief_depth,required_corner_relief_depth_mm=.457*25.4,custom_metal_mass_g=sum(q['mass_g'] for q in M['parts']),estimated_print_mass_g=sum(q['estimated_ASA_mass_g'] for q in printed),all_custom_CNC_parts=0,checks=checks,pass_all=all(checks.values()),physical_print_validated=False,supplier_bend_sequence_accepted=False,scope='Closed meshes,nominal build bounds and base clearances vs published SCS90degree table. Does not establish print shrinkage,bridging,hot creep or press-brake access;actual printer and supplier preflight remain required.')
(R/'output/print_checks.json').write_text(json.dumps(out,indent=2)+'\n');print(json.dumps(out,indent=2));assert out['pass_all']
