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
 LID_BACK=-170.;LID_FRONT=-28.;BT=4.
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
 # Trim only the FRONT EDGE of a stock three-hole strip. All bores stay factory.
 bar=xzface(rounded(-30,BZ-9,60,18,1),SEAT).extrude(V(0,BT,0))
 bar=bar.cut(box(-31,SEAT-1,-12.81,62,BT+2,20))
 for x in(-20.,0.,20.):bar=bar.cut(cyl(2.65,BT+2,(x,SEAT-1,BZ)))
 HEAD=SEAT+BT+.5;NUT=HEAD-16+3;WY=NUT+5
 # Original upper walls end behind the pulley;new posts are low enough to
 # sit beneath that rim and are relieved from the tire/bearing envelopes.
 tray=tray.cut(box(-50,F-11,-18.5,100,100,20))
 for x in(-20.,20.):
  post=cyl(8,SEAT-F,(x,F,BZ))
  post=post.common(box(17 if x>0 else -29,F-1,BZ-9,12,SEAT-F+2,18))
  post=post.cut(box(-50,F-1,-13.7,100,SEAT-F+2,20))
  tray=tray.fuse(post)
  tray=tray.cut(cyl(2.3,28,(x,NUT-6,BZ)))
  pocket=nut(x,NUT-.4,BZ,7.4,5.4,hole=0).fuse(cyl(4.3,1.9,(x,WY-1.4,BZ)))
  entry=box(x-5 if x>0 else x,NUT-.4,BZ-14,5,6.6,18.3)
  tray=tray.cut(pocket.fuse(entry))
  add('Bridge_cap_screw_'+str(x),cyl(2,16,(x,HEAD,BZ),(0,-1,0)).fuse(cyl(3.8,2.2,(x,HEAD,BZ))),'follower','M4x16 ISO7380-1 A2',note='Factory outer hole in stock lower strip;3mm tail;does not secure lid.',moving=True)
  add('Bridge_head_washer_'+str(x),washer(4,2.2,.5,(x,HEAD-.5,BZ)),'follower','M4 DIN433 washer8ODx0.5',moving=True)
  add('Bridge_captive_nut_'+str(x),nut(x,NUT,BZ,7,5,hole=2),'follower','M4 locknut DIN985 A2',moving=True)
  add('Bridge_post_washer_'+str(x),washer(4,2.2,.5,(x,WY,BZ)),'follower','M4 DIN433 washer8ODx0.5',moving=True)
 change('ASA_Main_tray',tray.removeSplitter(),note='ASA chassis with plain lid recess and factory20mm-pitch anchor posts. Posts clear bearing and tire. No retaining lips or spring opening.')
 change('ASA_Roof_bridge',roof.removeSplitter(),note='Unchanged drop-in3mm ASA lid;no spring opening or fasteners. Lift5mm then remove sideways.')
 add('Stock_spring_crossbar',bar,'follower','Maker PLATE-STRIP-3 edge-trimmed',note='Second stock60x18x4mm strip;outer factory holes mount it,center factory hole anchors spring. Trim front edge only;no drilled/elongated holes. Route sensor leads around end.',moving=True)
 for key in('lid_channel_height_mm','lid_channel_stops_z_mm','lid_channel_overlap_mm','bridge_head_to_lid_clearance_mm','spring_bottom_y_mm'):P.pop(key,None)
 P.update(asa_roof_posts=[[-20.,BZ],[20.,BZ]],cover_fasteners_xz_mm=[],box_roof_thickness_mm=3,cover_architecture='Plain open-top depression;3mm drop-in lid;no lips or spring opening',lid_plan_bounds_xz_mm=[-42,42,LID_BACK,LID_FRONT],lid_pocket_bounds_xz_mm=[-42.8,42.8,-170.8,-27.2],lid_pocket_depth_mm=3,lid_side_ledge_overlap_mm=4,lid_extraction_lift_mm=5,lid_extraction_direction=[1,0,0],lid_extraction_travel_mm=90,lid_CTE_assumption_per_K=.00012,lid_temperature_difference_screen_K=50,lid_combined_print_error_allowance_mm=.4,body_roof_seat_y_mm=TOP,bridge_captive_nut_y_mm=NUT,bridge_post_ceiling_mm=SEAT-(WY+.5),anchor_factory_hole_centres_x_mm=[-20.,0.,20.],anchor_new_holes=0)
