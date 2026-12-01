"""Audit stock-module source dimensions, mounts, envelopes and service access."""
from pathlib import Path
import sys,json,hashlib,math
sys.path.insert(0,'/Applications/FreeCAD.app/Contents/Resources/lib')
import FreeCAD as A,Part
R=Path(__file__).resolve().parent;ROOT=R.parent;V=A.Vector
P=json.loads((R/'cad/parameters.json').read_text());J=json.loads((R/'output/build_report.json').read_text());cfg=P['controller_packaging']
sys.path.insert(0,str(R/'cad'));from kinematics import solve
po=solve(P,18);a=V(*po['A']);rot=A.Rotation(V(1,0,0),po['housing_angle_deg']);nom=A.Placement(a-rot.multVec(a),rot)
d=A.openDocument(str(R/'cad/assembly.FCStd'));S={}
for o in d.Objects:
 if not hasattr(o,'Role'):continue
 s=o.Shape.copy()
 if o.Role in('housing','adapter','follower','spring'):s.Placement=nom.inverse().multiply(s.Placement)
 S[o.Label.replace(' ','_')]=s
checks={};clearances={};collisions=[];holes=[];mounts=[];module_spaces={}
def check(n,v):checks[n]=bool(v)
def overlap(x,y):return all(min(getattr(x.BoundBox,k+'Max'),getattr(y.BoundBox,k+'Max'))-max(getattr(x.BoundBox,k+'Min'),getattr(y.BoundBox,k+'Min'))>1e-6 for k in('X','Y','Z'))
check('stock_modules_no_custom_carrier','Controller_PCB'not in S and 'Controller_FeatherWing'not in S and all('Controller_'+n in S for n in('Feather','SMC','Regulator')))
check('no_carrier_mounting_stack',not any(n.startswith(('Controller_standoff_insulator_','Controller_washer_'))for n in S))
check('all_board_screws_M2',all(m['screw']=='M2x12 DIN912 A2'for m in cfg['stock_modules']))
check('USB_service_link_present','Controller_USB_power_service_connector'in S)
check('zero_custom_SMT_placements',cfg['custom_SMT_placements']==0 and cfg['pcb_fabrication_required']is False)
facts=json.loads((ROOT/'electronics/stock/modules.json').read_text());facts_by={q['part']:q for q in facts['boards']}
check('stock_evidence_matches_CAD_revision',hashlib.sha256((ROOT/'electronics/stock/modules.json').read_bytes()).hexdigest()==P['controller_stock_sources_sha256'])
check('manufacturer_SMC_STEP_preserved',hashlib.sha256((R/'reference/stock/Pololu-SMC-G2-1364.step').read_bytes()).hexdigest()==facts_by['Pololu1364']['STEP_sha256'])
check('one_rear_entry',cfg['housing_cable_entries']==1 and not any(n.startswith('Controller_DC_')for n in S))
check('lid_has_no_electronics_or_spring_load',len(S['ASA_Roof_bridge'].Solids)==1 and S['ASA_Roof_bridge'].BoundBox.YLength<3.001)
check('no_arbitrary_temperature_trip',P['commissioning_max_motor_case_and_internal_air_C']is None)
# Manufacturer drawings, independently recorded from the packaging generator.
expected_holes={'Feather':[(2.54,2.54),(2.54,20.32)],'SMC':[(2.54,2.54),(50.8,25.4)],'Regulator':[(2.286,15.494),(15.494,2.286)]}
expected_plans={'Feather':[50.8,22.86],'SMC':[53.34,27.94],'Regulator':[17.78,17.78]}
for module in cfg['stock_modules']:
 key=module['id'];x,y,z=module['origin_xyz_mm'];b=S['Controller_'+key].BoundBox
 check(key+'_source_plan',max(abs(a-b)for a,b in zip(module['pcb_mm'][:2],expected_plans[key]))<.001)
 actual_holes=[]
 for i,(u,v)in enumerate(expected_holes[key],1):
  cy,cz=y+v,z-u;radius=module.get('hole_diameters_mm',[module['hole_diameter_mm']]*2)[i-1]/2
  fs=[f for f in S['Controller_'+key].Faces if isinstance(f.Surface,Part.Cylinder)and abs(f.Surface.Radius-radius)<.003 and abs(f.Surface.Axis.x)>.99999 and math.hypot(f.Surface.Center.y-cy,f.Surface.Center.z-cz)<.002]
  check(key+'_catalog_bore_'+str(i),bool(fs));actual_holes.append([cy,cz])
  screw=S[f'Controller_screw_{key}_{i}'];nut=S[f'Controller_nut_{key}_{i}']
  check(key+'_recessed_screw_'+str(i),screw.BoundBox.XMin>-59)
  check(key+'_full_nut_engagement_'+str(i),nut.BoundBox.XMin-screw.BoundBox.XMin>.5 and nut.BoundBox.XMax<screw.BoundBox.XMax)
  mounts.append(dict(module=key,index=i,tail_beyond_nut_mm=nut.BoundBox.XMin-screw.BoundBox.XMin,screw_tip_to_outside_mm=screw.BoundBox.XMin+59))
  holes.append(dict(module=key,index=i,expected_yz_mm=[cy,cz],matched_cylindrical_faces=len(fs)))
 # Bound real assembled parts,not just their substrates.
 du,dv,_=module['pcb_mm'];du,dv=(52.3,22.86)if key=='Feather'else(54.2,29.3)if key=='SMC'else(17.8,17.8)
 front_extra=1.5 if key=='Feather'else 0
 box=Part.makeBox(module['height_from_pcb_underside_mm'],dv,du,V(x,y,z+front_extra-du))
 solder=Part.makeBox(2.5,dv,du,V(x-2.5,y,z+front_extra-du))
 module_spaces[key]=box.fuse(solder)
 for u,v in module['holes_uv_mm']+module.get('support_only_uv_mm',[]):
  solder=solder.cut(Part.makeCylinder(5,4,V(x-3,y+v,z-u),V(1,0,0)))
 for name,s in S.items():
  if name.startswith('Controller_')or name=='ASA_Main_tray_cutaway':continue
  for label,space in [('assembled',box),('solder',solder)]:
   if overlap(space,s):
    volume=space.common(s).Volume
    if volume>.025:collisions.append(dict(module=key,space=label,part=name,volume_mm3=volume))
 check(key+'_height_within_reserve',b.XMax-x<=module['height_from_pcb_underside_mm']+.001)
 # Hot ASA-to-FR4 differential plus0.4mm combined print fit error and0.2mm supplier drilling allowance.
 u0,v0=module['holes_uv_mm'][0];u1,v1=module['holes_uv_mm'][1]
 need=math.hypot(u1-u0,v1-v0)*(120e-6-17e-6)*50+.6
 check(key+'_floating_mount_heat_and_fit_allowance',cfg['floating_mount_total_slide_mm']>need)
 check(key+'_manufactured_hole_passes_stock_screw',module['hole_diameter_mm']>=2)
check('module_envelopes_clear_of_mechanics',not collisions)
for a,sa in module_spaces.items():
 for b,sb in module_spaces.items():
  if a<b:check(a+'_'+b+'_reserved_envelopes_do_not_overlap',sa.common(sb).Volume<.001)
# Both USB sockets are serviceable with the plain lid lifted off. A conservative
# small-plug envelope is used;oversized right-angle mouldings are not promised.
services={'Feather_USB':Part.makeBox(11,10,26,V(-49.25,-92.4,-41.35)),
          'SMC_USB':Part.makeBox(12,28,11,V(-48,-55.7,-141))}
service_hits=[]
for key,space in services.items():
 for n,s in S.items():
  if n in('ASA_Roof_bridge','ASA_Main_tray_cutaway')or n=='Controller_Feather'and key=='Feather_USB' or n=='Controller_SMC'and key=='SMC_USB':continue
  if overlap(space,s)and space.common(s).Volume>.025:service_hits.append(dict(service=key,part=n))
check('both_USB_plug_service_envelopes_clear',not service_hits)
# Exact routed wire interactions,including all unrelated purchased modules.
wire_hits=[]
allowed={'Controller_motor_wire_-1':{'Controller_SMC'},'Controller_motor_wire_1':{'Controller_SMC'},'Controller_Hall_extension':{'Controller_Feather','Hall_cable_-1','Hall_cable_0','Hall_cable_1'},'Controller_antenna_coax':{'Controller_Feather','Controller_FPC_antenna'}}
for wire,exceptions in allowed.items():
 for n,s in S.items():
  if n in exceptions|{wire,'ASA_Main_tray_cutaway'}:continue
  if overlap(S[wire],s)and S[wire].common(s).Volume>.025:wire_hits.append(dict(wire=wire,part=n))
check('all_shown_local_wires_clear_unrelated_parts',not wire_hits)
# Antenna has the right mating family and a generous unpulled length budget.
pts=[[-44.6,-95.2,-90],[-31,-92,-103],[-42,-95,-110],[-51.3,-98,-120]]
route=sum(math.dist(a,b)for a,b in zip(pts,pts[1:]));remaining=cfg['antenna_cable_mm'][0]-route
check('matching_MHF3_not_MHF1','MHF3' in cfg['antenna'])
check('antenna_cable_has_service_slack',remaining>20)
check('antenna_source_dimensions',max(abs(a-b)for a,b in zip([S['Controller_FPC_antenna'].BoundBox.YLength,S['Controller_FPC_antenna'].BoundBox.ZLength,S['Controller_FPC_antenna'].BoundBox.XLength],[31,30.5,.16]))<.001)
clearances['SMC_to_motor']=S['Controller_SMC'].distToShape(S['PM37_motor_envelope'])[0]
clearances['Feather_to_motor_clamp']=S['Controller_Feather'].distToShape(S['Motor_clamp_37'])[0]
check('SMC_motor_gap_over3mm',clearances['SMC_to_motor']>3)
check('no_redundant_external_bulk_capacitor','Controller_bulk_capacitor'not in S)
check('Feather_motor_gap_over1mm',clearances['Feather_to_motor_clamp']>1)
lid=json.loads((R/'output/lid_service_checks.json').read_text())
check('fresh_lid_service_report',lid['passed']and lid['native_sha256']==J['native_sha256'])
out=dict(passed=all(checks.values()),native_sha256=J['native_sha256'],architecture='stock modules;no PCB fabrication',checks=checks,clearances_mm=clearances,collisions=collisions,wire_collisions=wire_hits,USB_service_collisions=service_hits,mount_holes=holes,fastener_stacks=mounts,antenna_route_mm=route,minimum_coax_remaining_mm=remaining,physical_validation=False,hot_qualified=False,RF_qualified=False,source_dimension_status='Manufacturer drawings and native SMC STEP;conservative populated envelopes for other stock modules. Confirm received parts and print fit before powered use.')
(R/'output/controller_fit_checks.json').write_text(json.dumps(out,indent=2)+'\n');print('STOCK_CONTROLLER_FIT',out['passed'],[k for k,v in checks.items()if not v]);print('HITS',collisions,wire_hits,service_hits);assert out['passed']
