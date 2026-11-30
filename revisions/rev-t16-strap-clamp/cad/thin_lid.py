"""Open-top recessed lid;no retaining lips,grooves,clips or spring opening."""
def apply(A,Part,P,items,add,change,box,cyl,washer,nut,xzface,rounded):
 V=A.Vector;F=P['floor_inside_y_mm'];BACK=-180.5;FRONT=-16.;TOP=-52.2;SEAT=P['spring_ledge_under_y_mm'];SX,SZ=P['drawbolt_xz_mm'];BZ=P['spring_crossbar_center_z_mm'];H=V(*P['rear_hinge_axis_mm'])
 tray=xzface(rounded(-45,BACK,90,FRONT-BACK,3),F-10).extrude(V(0,TOP-F+10,0))
 tray=tray.cut(box(-38,F,BACK+11,76,100,FRONT-BACK-10))
 for x in(-16,16):
  for z in(P['motor_mount_z_mm'],P['stock_bearing_post_centres_z_mm'][0]):tray=tray.cut(cyl(2.3,12,(x,F-11,z))).cut(cyl(6.25,1.1,(x,F-1,z)))
 gx,gy=P['gland_center_xy_mm'];tray=tray.cut(cyl(8.25,16,(gx,gy,BACK-1),(0,0,1))).cut(cyl(15,10,(gx,gy,BACK+P['conduit_local_wall_mm']),(0,0,1)))
 tray=tray.cut(box(-17,H.y-4,BACK-1,34,12,12))
 for x in(-9,9):tray=tray.cut(cyl(2.4,14,(x,H.y-9,BACK-1),(0,0,1)))
 for n in list(items):
  if n.startswith('ASA_roof_'):items.pop(n)
 LID_BACK=-170.;LID_FRONT=-28.;BT=6.35
 roof=xzface(rounded(-42,LID_BACK,84,LID_FRONT-LID_BACK,3),TOP).extrude(V(0,3,0))
 # Raise only walls outside the panel footprint. Cut the pocket fully open
 # upward;there is no plastic above any part of the installed lid.
 rim=xzface(rounded(-45,BACK,90,FRONT-BACK,3),TOP-.2).extrude(V(0,3.2,0))
 rim=rim.cut(box(-38,TOP-.3,BACK+11,76,5,FRONT-BACK-10))
 rim=rim.cut(box(-42.8,TOP-.01,-170.8,85.6,5,143.6))
 rim=rim.cut(box(-17,H.y-4,BACK-1,34,12,12))
 tray=tray.fuse(rim)
 # Front wall carries the Hall pickup;it is outside the lid pocket.
 beam=box(-45,TOP-4,-29.2,90,7,9.07)
 beam=beam.cut(box(-42.8,TOP,-29.3,85.6,4,2.1))
 # Small solid upright bond pad follows the sensor's retained magnet radius.
 beam=beam.fuse(box(2,TOP,-22,8,3.6,1.87))
 tray=tray.fuse(beam)
 bar=box(-44.45,SEAT,BZ-6.35,88.9,BT,12.7)
 bar=bar.cut(cyl(2.25,BT+2,(SX,SEAT-1,SZ))).cut(cyl(1.75,BT+2,(6,SEAT-1,-19.1)))
 HEAD=SEAT+BT+1;NUT=HEAD-25+3;WY=NUT+5
 for x in(-36.,36.):
  tray=tray.fuse(cyl(8,TOP-F,(x,F,BZ)))
  tray=tray.cut(cyl(2.3,36,(x,NUT-6,BZ)))
  pocket=nut(x,NUT-.4,BZ,7.4,5.4,hole=0).fuse(cyl(6.3,2.4,(x,WY-1.4,BZ)))
  entry=box(x-9 if x>0 else x,NUT-.4,BZ-14,9,6.6,20.3)
  tray=tray.cut(pocket.fuse(entry));bar=bar.cut(cyl(2.3,BT+2,(x,SEAT-1,BZ)))
  # Accessible open-front clearances for the separate bridge fasteners.
  tray=tray.cut(cyl(6.3,12,(x,SEAT+BT-.01,BZ)))
  add('Bridge_cap_screw_'+str(x),cyl(2,25,(x,HEAD,BZ),(0,-1,0)).fuse(cyl(3.8,2.2,(x,HEAD,BZ))),'follower','M4x25 ISO7380-1 A2',note='Forward steel bridge only;3mm tail;outside lid footprint.',moving=True)
  add('Bridge_head_washer_'+str(x),washer(6,2.2,1,(x,HEAD-1,BZ)),'follower','M4 washer12ODx1',moving=True)
  add('Bridge_captive_nut_'+str(x),nut(x,NUT,BZ,7,5,hole=2),'follower','M4 locknut DIN985 A2',moving=True)
  add('Bridge_post_washer_'+str(x),washer(6,2.2,1,(x,WY,BZ)),'follower','M4 washer12ODx1',moving=True)
 # Full beam pocket is open at the front for stock bar insertion/support removal.
 tray=tray.cut(box(-44.6,SEAT,BZ-6.55,89.2,BT+.05,13.1))
 tray=tray.cut(box(-50,F-11,-18.5,100,100,20))
 change('ASA_Main_tray',tray.removeSplitter(),note='ASA chassis with plain open-top3mm lid depression;no retaining lips or upper grooves;fixed front Hall face and forward steel spring anchor.')
 change('ASA_Roof_bridge',roof.removeSplitter(),note='Drop-in3mm ASA lid;no spring opening,screws,nubs or capture features. Lift5mm then remove sideways.')
 add('Stock_spring_crossbar',bar,'follower','OnlineMetals7462 cut88.9mm and drill',note='Stock6.35x12.7mm steel bar cut88.9mm;drill two4.6mm end holes one4.5mm forward spring anchor hole and one3.5mm Hall-wire hole.',moving=True)
 for key in('lid_channel_height_mm','lid_channel_stops_z_mm','lid_channel_overlap_mm','bridge_head_to_lid_clearance_mm','spring_bottom_y_mm'):P.pop(key,None)
 P.update(asa_roof_posts=[[-36.,BZ],[36.,BZ]],cover_fasteners_xz_mm=[],box_roof_thickness_mm=3,cover_architecture='Plain open-top depression;3mm drop-in lid;no lips or spring opening',lid_plan_bounds_xz_mm=[-42,42,LID_BACK,LID_FRONT],lid_pocket_bounds_xz_mm=[-42.8,42.8,-170.8,-27.2],lid_pocket_depth_mm=3,lid_side_ledge_overlap_mm=4,lid_extraction_lift_mm=5,lid_extraction_direction=[1,0,0],lid_extraction_travel_mm=90,lid_CTE_assumption_per_K=.00012,lid_temperature_difference_screen_K=50,lid_combined_print_error_allowance_mm=.4,body_roof_seat_y_mm=TOP,bridge_captive_nut_y_mm=NUT,bridge_post_ceiling_mm=SEAT-(WY+1))
