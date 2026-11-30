"""Write the reproducible load report and comparison figure from calculated results."""
from pathlib import Path
import json, math
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.patches import Circle
import numpy as np

ROOT=Path(__file__).resolve().parent
D=json.loads((ROOT/'output/load_path_analysis.json').read_text())
def case(rev,pull,mu=.4):return next(c for c in D['cases'] if c['revision']==rev and c['pull_lbf']==pull and c['mu']==mu)
def peak(c):return max(d['max_eye_reaction_N'] for d in c['directions'])
lines=['# Rev I — load paths and the decision to retain three pipe clamps','',
'**Rev I reduces the leverage that rocks the motor tray and removes redundant moving hardware. It remains a conditional stock-parts study: clamp grip, joint tolerances and spring preload are not qualified.**','',
'## What changed','',
'- Hinge-support spacing doubles from **32 to 64 mm**, by moving the rear support toward the motor. The spring clamp sits between them. The tire remains beyond the front support; the overhang is not eliminated.',
'- Two thin 40 × 40 × 2.5 mm grid plates become **stock 40 × 40 × 6 mm mounting blocks**, using their existing holes. Their outer outline is unchanged.',
'- One of the two closely spaced motor clamps, its two spacers and two screws are removed. One redundant rear hinge-shaft collar is removed. The two roller bearings and both hinge supports stay.',
'- A stock **4-inch shaft** replaces the 3-inch shaft. No shaft cutting. The front eye is retained axially by the front mount and one collar; the rear eye floats. Three stock jam nuts are now included to lock the threaded eyes.',
'- The motor, tire and 192 mm tray remain their catalog sizes. This reduces clutter and support loads; it does not shrink the entire assembly envelope.','',
'## Force path','',
'The pulley pushes on the tire with normal force **N** and tangential force **T**. Those loads pass through the wheel/Nub, 6 mm shaft, two bearing posts, motor tray, thick mounting blocks, two shaft clamps, common hinge shaft, rod-end eyes, pipe clamps and old operator housing. The housing and motor assembly continue to swivel together about the existing housing pivot. No new mount bridges that pivot or the output linkage.','',
'The spring has a separate return path: moving tray → spring → fixed eye → third pipe clamp → housing. Its offset from the hinge produces the closing moment. Motor reaction torque closes through its clamp, tray, bearings and roller; it is **internal** to the complete carriage free body and must not be added again to tire traction.','',
'On the whole old housing/pulley/motor assembly, the contact forces at tire and pulley are equal and opposite. Large individual hinge/clamp forces are local loads, not an additional equal-sized force at the old trunnion. Added weight and drive torque still need to be carried by the old mechanism.','',
'## Static comparison','',
'The comparison uses the user’s **estimated 5 lbf pull**, plus a chosen **10 lbf sensitivity case**. Neither is a measured peak. Other assumptions: tire friction coefficient 0.4, moving mass 1.2 kg, an approximate shared center of mass, modeled nominal crank angle 18°, centered contact across the two lips. The 395 mm tape circumference defines the assumed rope radius; actual rope engagement is deeper. Each row selects enough constant spring force for the less favorable drive direction, then checks both directions.','',
'| Pull assumption | Revision | Required spring | Largest hinge-eye force | Isolated plate flex screen | Isolated rod flex screen |',
'|---|---|---:|---:|---:|---:|']
for pull in (5,10):
 for rev in ('H','I'):
  c=case(rev,pull);ds=c['directions']
  lines.append(f"| {pull} lbf | {rev} | {c['required_spring_N']:.1f} N | {peak(c):.1f} N | {max(x for d in ds for x in d['isolated_plate_tip_deflection_mm']):.3f} mm | {max(q['isolated_tip_deflection_mm'] for d in ds for q in d['rod_screens']):.3f} mm |")
lines+=['',f"At 5 lbf, peak hinge force falls **{100*(1-peak(case('I',5))/peak(case('H',5))):.1f}%**. At 10 lbf it falls **{100*(1-peak(case('I',10))/peak(case('H',10))):.1f}%**. These are static reaction-force reductions, not measured stiffness or strength improvements.",'',
'The isolated flex estimates explain the design direction. They are **not predictions of tire displacement** and must not be added together as assembly deflection. The plate screen assumes a 32 mm cantilever, 40 mm width, 50% effective section and aluminum E = 69 GPa. The threaded-eye screen assumes steel E = 200 GPa, an equivalent 7.7 mm root diameter and a perfectly fixed boss. Holes, bolted-joint slip, actual rod geometry, welds and clamp/liner compliance are not resolved. No yield or fatigue safety factor is established.','',
'## How it can twist or rock','',
'**Fore-and-aft rocking:** tire force beyond the front hinge support creates a couple. With only 32 mm between supports, large opposing hinge reactions were required. Doubling the spacing reduces those reactions. Deleting either hinge support would leave a much more demanding cantilever.','',
'**Sideways flex and tray twist:** the former thin upright plates and long threaded eyes bend out of plane. The 6 mm blocks address the first weak feature. The open, perforated tray can still twist; this rigid-body calculation does not claim to resolve that compliance. Rod threads, eye clearance and the pipe-clamp bosses are now important remaining uncertainties.','',
'**Roll around the housing:** all three pipe clamps rely on friction against the old tube. Three clamps do not create a positive anti-rotation key. In the nominal 5 lbf case, one Rev I clamp sees about **5.0 N·m**, even though the net mounting torque is only about **1.4 N·m**. In the nominal 10 lbf case that individual clamp demand reaches **10.3 N·m**. Opposing local torques explain the difference. The pipe-hanger’s static suspension rating cannot establish this capacity.','',
'**Reversal changes tire pressure:** in Rev I the normal-force lever arm is 54.1 mm and the traction lever arm is 21.2 mm in magnitude. At the nominal 5 lbf assumption, fixed spring tension produces about **54–71 N** of contact force across the two directions. At 10 lbf, it is about **109–143 N**. Moving the hinge to roller-center height does not eliminate this effect.','',
'**Axial walking:** the broad tire overhangs the pulley only **1.59 mm per side nominally**. The front hinge eye has 0.6 mm modeled clearance on each side; that permits roughly 1.2 mm total endplay before considering wear, collar setting, rim rounding or shaft/coupler alignment. This uses a meaningful part of the tread margin. Fit and axial location must be checked on actual parts; the tire should stay centered through reversal and full window travel.','',
'## Sensitivity and the spring problem','',
'Rev I was also checked at 0.8–1.5 kg assumed moving mass, three modeled housing poses, and contact shifted ±11 mm toward either pulley lip. A single calculated preload is retained throughout each row; it is not retuned between directions/poses. Friction coefficients below are scenarios, not measured rubber properties.','',
'| Pull | Assumed friction | Required fixed preload | Largest hinge-eye force | Largest individual clamp torque | Below spring’s published 78.5 N maximum? |',
'|---|---:|---:|---:|---:|---|']
for c in D['fixed_preload_sensitivity']:
 lines.append(f"| {c['pull_lbf']} lbf | {c['mu']} | {c['fixed_preload_N']:.1f} N | {c['max_eye_reaction_N']:.1f} N | {c['max_individual_clamp_torque_Nm']:.1f} N·m | {'Yes, force-at-length still unknown' if c['spring_within_published_max'] else '**No**'} |")
lines+=['',
'The [2915-0001-0002 spring](https://www.servocity.com/extension-spring-8mm-od-8kg-max-load-48-80mm-length/) is only a trial placeholder. Its modeled span is 65.39–76.79 mm over the release range. The catalog maximum of 8 kgf (78.45 N) is not its force at those lengths or a spring rate. At the doubled pull and friction 0.4, about **93 N** is required across the sampled sensitivities: this spring does not meet that case. Do not stretch it past its rating to compensate. A replacement requires a published rate/initial tension or a measured force curve at the installed and released lengths; an arbitrary stronger spring can overload the old housing or bearing supports.','',
'For context, 12.5 N·m at one clamp would require about **3.0 kN total contact-normal force** if clamp friction were 0.3 and the effective radius were 13.69 mm: P ≥ M/(μr). This is a friction screen, not a required bolt preload or permission to tighten to that load. Painted-tube condition, EPDM creep, cap-nut weld strength and actual clamp geometry remain unverified.','',
'## Why retain the third clamp?','',
'It provides spring leverage, while the other two support the hinge. Attaching the spring on the hinge axis produces zero closing moment. Reusing the nearby rod shank with a collar brings the anchor toward the axis, increasing required spring force; reaching a useful position needs an offset bracket and more fasteners. The checked stock alternatives have not reduced both bulk and load. The pipe clamp’s quick-closing screw also lacks a documented spare mounting interface. Removing it or using it as a new anchor would compromise the stock assembly assumption.','',
'A single motor clamp is a more defensible deletion: the roller is supported by two separate bearings and a flexible coupling, so the gearbox clamp primarily carries motor torque and weight. At the 1.353 N·m rated motor torque, a 32 mm foot spacing implies a torque couple of about **42 N** at each foot, before weight and eccentricity. Motor-to-clamp friction and screw seating remain physical checks. No wheel preload is intentionally carried by the motor’s output bearing.','',
'## Stock-parts status and validation','',
'All specified metal profiles, shafts, mounts, eyes, spacers, washers and screws are catalog items; no new holes, cut rods or fabricated brackets are specified. The 6 mm mounting blocks use [original supplier STEP geometry](https://www.servocity.com/1222-series-flat-pattern-mount-1-1/). The pipe clamps and rod ends remain catalog-dimensioned envelopes, and spring-anchor capture is not yet physically proven. See the [parts audit](PARTS_LIST.md). This is not an installation-ready shopping release.','',
'The force and moment sums are asserted in the [analysis source](research/analyze_load_paths.py), including the individual clamp torques and the spring’s equal/opposite reactions. Full inputs and outputs are saved in [JSON](output/load_path_analysis.json). The [CAD verification report](output/verification.json) covers native/STEP integrity, stock hole probes and sampled motion clearances. Those checks do not establish load capacity.','']
(ROOT/'LOAD_PATH_REVIEW.md').write_text('\n'.join(lines))

plt.rcParams.update({'font.family':'DejaVu Sans','font.size':11,'axes.spines.top':False,'axes.spines.right':False})
fig,(ax,bx)=plt.subplots(1,2,figsize=(13,6.4),gridspec_kw={'width_ratios':[1.15,1]})
fig.patch.set_facecolor('#f5f4ee')
for a in (ax,bx):a.set_facecolor('#f5f4ee')
fig.suptitle('Rev I • A wider hinge reduces the forces that rock the tray',fontsize=19,x=.05,ha='left',y=.96)
# Front projection of actual engaged geometry. Reaction arrows are projected and schematic.
p=json.loads((ROOT/'cad/parameters.json').read_text());s=np.array([p['hinge_x'],p['hinge_y']]);a=math.radians(p['engagement_angle_deg']);rot=np.array([[math.cos(a),-math.sin(a)],[math.sin(a),math.cos(a)]])
swing=lambda q:s+rot@(np.array(q)-s)
c=swing([0,p['roller_base_center_y_mm']]);ma=swing([-29,p['roller_base_center_y_mm']-21.5]);fa=np.array([-46,-56])
ax.add_patch(Circle((0,0),p['pulley_od']/2,fill=False,lw=2,color='#899498'))
ax.add_patch(Circle((0,0),p['tube_od']/2,fill=False,lw=2,color='#899498'))
ax.add_patch(Circle(c,25.4,fill=False,lw=3,color='#354e58'))
ax.plot([s[0],c[0],ma[0]],[s[1],c[1],ma[1]],color='#7d8b90',lw=4,zorder=0)
ax.plot([fa[0],ma[0]],[fa[1],ma[1]],color='#ae792b',lw=3)
ax.scatter(*s,color='#354e58',s=55);ax.scatter(*fa,color='#ae792b',s=40)
cp=c/np.linalg.norm(c)*p['pulley_od']/2
def arrow(start,end,color,label,offset=(0,0)):
 ax.annotate('',xy=end,xytext=start,arrowprops={'arrowstyle':'-|>','lw':2,'color':color})
 ax.text(end[0]+offset[0],end[1]+offset[1],label,color=color,fontsize=10)
arrow(cp,cp+[0,-36],'#b65137','N',(-10,-5));arrow(cp,cp+[-32,0],'#b65137','T reverses',(-28,7))
arrow(ma,ma+(fa-ma)*.65,'#ae792b','Spring',(-37,-7))
ax.text(58,-86,'Hinge axis S\n(two eyes in depth)',fontsize=10,va='center')
ax.text(-37,15,'Existing pulley',fontsize=10)
ax.text(-78,-137,'End projection; arrows show directions, not force scale.',fontsize=9,color='#586e74')
ax.set_aspect('equal');ax.set_xlim(-95,126);ax.set_ylim(-148,75);ax.axis('off')
vals=[[peak(case(rev,pull)) for pull in (5,10)] for rev in ('H','I')]
xs=np.arange(2)
for dx,vs,col,label in [(-.18,vals[0],'#b3b8b6','Rev H · 32 mm spacing'),(.18,vals[1],'#367a78','Rev I · 64 mm spacing')]:
 bars=bx.bar(xs+dx,vs,width=.32,color=col,label=label)
 bx.bar_label(bars,labels=[f'{v:.0f} N' for v in vs],padding=5,fontsize=12)
bx.set_xticks(xs,['5 lb estimated pull','10 lb sensitivity']);bx.set_ylabel('Largest hinge-eye force (N)');bx.set_ylim(0,390);bx.legend(frameon=False,loc='upper left');bx.grid(axis='y',alpha=.15);bx.set_axisbelow(True)
fig.text(.055,.075,'Calculated with assumed friction 0.4 and moving mass 1.2 kg; checks both drive directions at the modeled nominal pose.',fontsize=10,color='#586e74')
fig.text(.055,.04,'No physical load rating. Clamp grip and spring force remain unverified. All proposed metal parts are stock.',fontsize=10,color='#586e74')
fig.subplots_adjust(top=.85,bottom=.19,left=.05,right=.97,wspace=.13)
fig.savefig(ROOT/'output/load_paths.png',dpi=180,facecolor=fig.get_facecolor())
fig.savefig(ROOT/'output/load_paths.svg',facecolor=fig.get_facecolor())
svg=ROOT/'output/load_paths.svg'
svg.write_text('\n'.join(line.rstrip() for line in svg.read_text().splitlines())+'\n')
print('Wrote load-path report and figure.')
