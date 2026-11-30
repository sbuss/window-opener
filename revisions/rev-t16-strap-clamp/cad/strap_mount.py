"""Stock straight/T plates clamped to the existing yoke; forward spring."""
def apply(A,Part,P,items,add,change,box,cyl,washer,nut,xzface,rounded,rod):
 import math
 V=A.Vector;C=-36.81;SX=0.;SZ=-16.31;FTOP=-31.33;BASE=FTOP+.5
 old_force=154.79811221244;H=P['rear_hinge_axis_mm'];force=old_force*(-61.81-H[2])/(SZ-H[2]);rate=28.852;L=12-force/rate
 P.update(drawbolt_xz_mm=[SX,SZ],spring_base_y_mm=BASE,spring_nominal_length_mm=L,spring_upper_y_mm=BASE+L,compression_spring_sku='Lee LCM125DA01M',compression_spring_free_mm=12,compression_spring_rate_N_per_mm=rate,compression_spring_od_mm=7.55,compression_spring_id_mm=5.05,compression_spring_wire_mm=1.25,compression_spring_solid_height_mm=6.875,compression_spring_load_at_solid_N=140.36,spring_reference_force_N=force,spring_reference_moment_Nmm=old_force*(-61.81-H[2]),spring_ledge_under_y_mm=-61.23,spring_crossbar_center_z_mm=-19.5,spring_crossbar_stock_mm=[88.9,12.7,6.35],spring_architecture='Compression spring above T stem;bolt pulls front steel anchor upward;no spring hole in lid',spring_slot_travel_mm=0,spring_slot_z_range_mm=[SZ,SZ],spring_screw='M3x45 DIN912 A2',drawbolt_length_mm=45,spring_washer_thickness_mm=.5,drawbolt_head_seat_y_mm=BASE+L+.5,front_plate_clamp_center_z_mm=C,front_strap_gap_mm=5.34,front_strap_thickness_mm=4,front_strap_width_mm=18,front_strap_flat_length_mm=28,spring_guide_length_mm=7,spring_guide_od_mm=4.5,spring_guide_id_mm=3.2,front_spring_trim_z_mm=-12.81,front_spring_factory_hole_z_mm=C+20)
 for n in list(items):
  if n.startswith(('ASA_metal_eye_','ASA_eye_washer_','ASA_eye_nut_'))or n in ['ASA_yoke_crosspin','ASA_crosspin_nut','Front_drawbolt','Front_slot_top_washer','Front_slot_bottom_washer','Front_slot_jamnut','Spring_bottom_washer','Spring_adjust_locknut','Spring_stop_sleeve','Spring_top_washer','Front_compression_spring']:items.pop(n)
 # Supplier nominal envelopes. T stem is shortened and drilled locally.
 upper=xzface(rounded(-20,C-9,40,18,1),-26.85).extrude(V(0,4,0))
 lower=box(-30,FTOP-4,C-9,60,4,18).fuse(box(-9,FTOP-4,C-9,18,4,-12.81-(C-9)))
 for x in(-10.,10.):
  for xx in(x,x+(.5 if x>0 else -.5)):upper=upper.cut(cyl(2.65,6,(xx,-27.85,C)))
 for x in(-20.,0.,20.):lower=lower.cut(cyl(2.65,6,(x,FTOP-5,C)))
 for x in(-10.6,10.6):lower=lower.cut(cyl(2.25,6,(x,FTOP-5,C)))
 lower=lower.cut(cyl(2.65,6,(0,FTOP-5,C+20))).cut(cyl(2.65,6,(0,FTOP-5,C+20.5)))
 add('Stock_front_straight',upper,sku='Maker PLATE-STRIP-2 modified',note='Stock40x18x4mm6105-T5 straight plate;elongate each5.3mm hole0.5mm outward with a file for yoke clearance.')
 add('Stock_front_plate',lower,sku='Maker PLATE-T-5 modified',note='Stock60x60x4mm6105-T5 T plate;trim stem to drawing and drill two4.5mm clamp holes;elongate factory stem hole0.5mm forward for spring bolt. No precision machining.')
 for x in(-10.6,10.6):
  add('Strap_bolt_'+str(x),cyl(2,20,(x,-22.85,C),(0,-1,0)).fuse(cyl(3.8,2.2,(x,-22.85,C))),sku='M4x20 ISO7380-1 A2',note='Direct metal head bearing on4mm upper plate;1.52mm nominal tail beyond locknut.')
  add('Strap_washer_'+str(x),washer(4.5,2.15,1,(x,FTOP-5,C)),sku='M4 washer9ODx1')
  add('Strap_nut_'+str(x),nut(x,FTOP-10,C,7,5,hole=2),sku='M4 locknut DIN985 A2')
 # Compact stock coil above the T stem. Cylinder is the exact clearance
 # envelope;the swept coil shows nominal material and ground end planes.
 rr=7.55/2;wr=1.25;rc=rr-wr/2;height=L;turns=5.0
 hel=Part.makeHelix(height/turns,height,rc)
 profile=Part.Wire([Part.makeCircle(wr/2,V(rc,0,0),V(0,1,0))])
 coil=Part.Wire(hel.Edges).makePipeShell([profile],True,True)
 coil=coil.common(Part.makeCylinder(rr+.1,height,V(),V(0,0,1)))
 coil.rotate(V(),V(1,0,0),-90);coil.translate(V(SX,BASE,SZ))
 add('Front_compression_spring',coil,'spring','Lee LCM125DA01M',note='Stock12mm free,7.55OD,1.25wire,28.852N/mm. Nominal preload preserves prior hinge moment. Coil detail illustrative;clearance uses full envelope.')
 add('Spring_guide_sleeve',washer(2.25,1.6,7,(SX,BASE+.05,SZ)),sku='AMPG ZSUM4.5X7-3-188',note='Stock4.5ODx3.2IDx7mm stainless guide,free sliding on M3 bolt inside short spring;keeps coil centered. No cutting or axial preload.',moving=True)
 add('Spring_base_washer',washer(3.5,1.6,.5,(SX,FTOP,SZ)),sku='M3 DIN125 washer7ODx0.5',note='Small7mm OD clears the yoke/pulley gap.')
 add('Spring_head_washer',washer(3.5,1.6,.5,(SX,BASE+L,SZ)),sku='M3 DIN125 washer7ODx0.5',note='Small upper spring seat attached to moving bolt.',moving=True)
 head=BASE+L+.5
 add('Spring_bolt',cyl(1.5,45,(SX,head,SZ),(0,-1,0)).fuse(cyl(2.75,3,(SX,head,SZ))),sku='M3x45 DIN912 A2',note='Threaded lower anchor adjusts preload;stock bolt ends above axle.',moving=True)
 add('Spring_anchor_washer',washer(3.5,1.6,.5,(SX,-61.73,SZ)),sku='M3 DIN125 washer7ODx0.5',moving=True)
 add('Spring_anchor_nut',nut(SX,-65.73,SZ,5.5,4,hole=1.5),sku='M3 locknut DIN985 A2',moving=True)
