"""First-order materials screens;no geometry/material substitutions applied."""
from pathlib import Path
import json,math,hashlib
R=Path(__file__).resolve().parent
M=json.loads((R/'machining/manifest.json').read_text());L=json.loads((R/'output/load_checks.json').read_text());hanger=next(r for r in M['parts'] if r['id']=='S02_rear_hanger')
old_t=3.175;new_t=4.7498
# Representative room-temperature properties for screening only,not lot/hot minima.
rho_ss=7.9;rho_al=2.7;E_ss=200;E_al=70
mass_ratio=rho_al*new_t/(rho_ss*old_t);EIratio=E_al/E_ss*(new_t/old_t)**3
# Same planform estimate excludes changed bend radii,reliefs and holes.
rear=dict(current_material='304 stainless',current_thickness_mm=old_t,candidate_material='5052-H32',candidate_thickness_mm=new_t,current_mass_g=hanger['mass_g'],same_planform_estimated_mass_g=hanger['mass_g']*mass_ratio,mass_ratio=mass_ratio,flat_strip_EI_ratio=EIratio,custom_sheet_selections_before=3,custom_sheet_selections_if_rear_only_after=2,status='Promising candidate,not released;redraw bend,holes,grip and rerun fit/load checks before substitution')
scale=(new_t/old_t)**2
thin=dict(current_base_mm=new_t,candidate_base_mm=old_t,representative_plate_stress_multiplier=scale,rear_bend_current_MPa=L['base_rear_bend_K2_MPa'],rear_bend_thin_screen_MPa=L['base_rear_bend_K2_MPa']*scale,shelf_thin_screen_MPa=L['metal_spring_shelf_K2_MPa']*scale,inherited_comparison_MPa=150,countersink_max_depth_budget_mm=max(c['depth_mm'] for c in M['parts'][0]['countersinks'])+.381,candidate_60percent_depth_mm=.6*old_t,status='Do not adopt blanket thickness reduction;simple screen exceeds inherited comparison and countersink depth budget')
plastic=dict(current_wall_mm=3,candidate_nonstructural_panel_mm=2.4,local_panel_material_reduction_fraction=1-2.4/3,local_flat_panel_bending_stiffness_ratio=(2.4/3)**3,retain_3mm_joint_and_mount_regions=True,status='Secondary candidate;20percent less material in thinned panel areas,but about49percent less flat-panel bending stiffness. Shallow ribs may be necessary;whole-part print saving unquoted.')
out=dict(native_sha256=hashlib.sha256((R/'cad/transom_hybrid_rev_t6.FCStd').read_bytes()).hexdigest(),geometry_changed=False,material_changes_applied=False,rear_hanger=rear,thinner_base=thin,printed_cover=plastic,assumed_properties=dict(density_steel_g_cm3=rho_ss,density_aluminum_g_cm3=rho_al,E_steel_GPa=E_ss,E_aluminum_GPa=E_al),limitations=['Flat-strip EI and mass estimates only;not formed bracket strength,fatigue,fastener bearing,grip,hot life or supplier quote.','Rear candidate must preserve tube/U-bolt clearances and published larger aluminum bend radius.','One-off sheet fabrication is often dominated by operations/minimums,not mass.'])
assert .45<mass_ratio<.55 and 1<EIratio<1.3
assert thin['rear_bend_thin_screen_MPa']>150 and thin['countersink_max_depth_budget_mm']>thin['candidate_60percent_depth_mm']
(R/'output/material_options_screen.json').write_text(json.dumps(out,indent=2)+'\n');print(json.dumps(out,indent=2))
