"""Nominal free-air magnetic screen;the steel-backed assembly needs a pulse test."""
from pathlib import Path
import json,math
R=Path(__file__).resolve().parent;P=json.loads((R/'cad/parameters.json').read_text());J=json.loads((R/'output/build_report.json').read_text())
# Axial field of a uniformly magnetized cylinder,on its centerline.
# N35 nominal minimum1.17T at20C;temperature coefficient is a conservative
# screening assumption rather than an Eclipse grade-specific guarantee.
r=2.;t=2.;Br=1.17*(1-.0012*(60-20));case_gap=P['pickup_bare_magnet_case_gap_mm'];die=1.;runout=.2;z=case_gap+die+runout
B=Br/2*((z+t)/math.sqrt(r*r+(z+t)**2)-z/math.sqrt(r*r+z*z))*1000
checks={'eight_pulses_retained':P['pickup_pulse_count']==8,'free_air_centerline_field_above_AJ_12mT_max':B>12,'N801_4x2mm':P['pickup_magnet_diameter_mm']==4 and P['pickup_magnet_thickness_mm']==2}
report=dict(passed=all(checks.values()),native_sha256=J['native_sha256'],checks=checks,magnet='Eclipse N8014x2mm,N35,axial',sensor='Existing DRV5033AJQLPG',screen_field_mT=B,AJ_max_operate_mT=12,case_gap_mm=case_gap,assumed_die_recess_mm=die,assumed_additional_gap_mm=runout,screen_temperature_C=60,Br_at_temperature_T=Br,method='Uniform axial cylinder free-air centerline formula. Excludes steel backing,bolt flux perturbation,off-axis placement,demagnetization and assembly tolerance. Physical pulse test required;not a guaranteed detection range.',sources=['https://www.ti.com/lit/ds/symlink/drv5033.pdf','https://www.eclipsemagnetics.com/site/assets/files/2401/magnets_catalogue.pdf'],physical_validation=False)
(R/'output/encoder_screen.json').write_text(json.dumps(report,indent=2)+'\n');print(json.dumps(report,indent=2));assert report['passed']
