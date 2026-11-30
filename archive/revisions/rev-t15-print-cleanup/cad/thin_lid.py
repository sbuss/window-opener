"""Separate steel spring bridge and a screwless,side-sliding3mm ASA cover."""
def apply(A,Part,P,items,add,change,box,cyl,washer,nut,xzface,rounded):
 V=A.Vector;F=P['floor_inside_y_mm'];BACK=-180.5;FRONT=-16.;TOP=-54.7
 SEAT=P['spring_ledge_under_y_mm'];SX,SZ=P['drawbolt_xz_mm'];H=V(*P['rear_hinge_axis_mm'])
 tray=xzface(rounded(-45,BACK,90,FRONT-BACK,3),F-10).extrude(V(0,TOP-F+10,0))
 tray=tray.cut(box(-38,F,BACK+11,76,100,FRONT-BACK-10))
 for x in(-16,16):
  for z in(P['motor_mount_z_mm'],P['stock_bearing_post_centres_z_mm'][0]):
   tray=tray.cut(cyl(2.3,12,(x,F-11,z))).cut(cyl(6.25,1.1,(x,F-1,z)))
 gx,gy=P['gland_center_xy_mm']
 tray=tray.cut(cyl(8.25,16,(gx,gy,BACK-1),(0,0,1))).cut(cyl(15,10,(gx,gy,BACK+P['conduit_local_wall_mm']),(0,0,1)))
 tray=tray.cut(box(-17,H.y-4,BACK-1,34,12,12))
 for x in(-9,9):tray=tray.cut(cyl(2.4,14,(x,H.y-9,BACK-1),(0,0,1)))
 for n in list(items):
  if n.startswith('ASA_roof_'):items.pop(n)
 bar=box(-44.45,SEAT,SZ-19.05,88.9,3.175,38.1)
 bar=bar.cut(cyl(5.75,5,(SX,SEAT-1,SZ-3))).cut(cyl(5.75,5,(SX,SEAT-1,SZ+3))).cut(box(SX-5.75,SEAT-1,SZ-3,11.5,5,6))
 # Front/rear channels run along X; withdraw the lid toward positive X.
 # Slot opens at the trailing left edge so the fixed spring drawbolt exits.
 LID_BACK=-173.5;LID_FRONT=-26.
 roof=xzface(rounded(-42,LID_BACK,84,LID_FRONT-LID_BACK,3),TOP).extrude(V(0,3,0))
 NUT_Y=-75.05879747870136;WY=NUT_Y+5;HEAD_Y=SEAT+3.175+1
 for x in(-36.,36.):
  tray=tray.fuse(cyl(8,TOP-F,(x,F,SZ)))
  tray=tray.cut(cyl(2.3,25,(x,NUT_Y-3,SZ)))
  # Extra clearance below the washer leaves a removable-support/tool path.
  # The upper loaded ceiling remains at WY+1 and retains its6.825mm thickness.
  pocket=nut(x,NUT_Y-.4,SZ,7.4,5.4,hole=0).fuse(cyl(6.3,2.4,(x,WY-1.4,SZ)))
  entry=box(x-9 if x>0 else x,NUT_Y-.4,SZ-6.3,9,6.6,12.6)
  tray=tray.cut(pocket.fuse(entry))
  bar=bar.cut(cyl(2.3,6,(x,SEAT-1,SZ)))
  add('Bridge_cap_screw_'+str(x),cyl(2,20,(x,HEAD_Y,SZ),(0,-1,0)).fuse(cyl(3.8,2.2,(x,HEAD_Y,SZ))),'follower','M4x20 ISO7380-1 A2',note='Internal steel-bridge screws;3mm tail beyond captive nut;heads clear sliding lid.',moving=True)
  add('Bridge_head_washer_'+str(x),washer(6,2.2,1,(x,HEAD_Y-1,SZ)),'follower','M4 washer12ODx1',moving=True)
  add('Bridge_captive_nut_'+str(x),nut(x,NUT_Y,SZ,7,5,hole=2),'follower','M4 locknut DIN985 A2',moving=True)
  add('Bridge_post_washer_'+str(x),washer(6,2.2,1,(x,WY,SZ)),'follower','M4 washer12ODx1',moving=True)
 tray=tray.cut(box(-44.6,SEAT,SZ-19.25,89.2,TOP-SEAT+1,38.5))
 roof=roof.cut(box(-43,TOP-1,SZ-8.75,SX+5.75+43,6,17.5))
 # Continuous rear underside relief clears hinge washers throughout sliding.
 roof=roof.cut(box(-43,TOP-.1,-171,86,1.,4))
 # Rear wall groove: 0.8mm fore/aft clearance at each end,3.5mm high
 # for a3mm panel. Upper lips overlap panel edges by3.2mm nominal.
 rear_track=box(-45,TOP-.2,-175.3,90,5.7,5)
 rear_track=rear_track.cut(box(-46,TOP-.01,-174.3,92,3.51,4.1))
 # Fixed front track doubles as the exposed Hall-sensor bond surface.
 front_track=box(-45,TOP-4,-29.2,90,9.5,9.07)
 front_track=front_track.cut(box(-46,TOP,-29.3,92,3.5,4.1))
 # A single left stop. The opposite side is open for removal and expansion.
 stop=box(-45,TOP-.2,-170.3,2,3.2,141.1)
 tray=tray.fuse(rear_track).fuse(front_track).fuse(stop)
 # Stop top stays below the channel lips,avoiding edge-only nonmanifold contact.
 change('ASA_Main_tray',tray.removeSplitter(),note='ASA chassis with front/rear slide channels,fixed Hall edge,and two internal steel-bridge posts;right side open for screwless lid withdrawal.')
 change('ASA_Roof_bridge',roof.removeSplitter(),note='Flat3mm screwless ASA lid;slides toward +X;open trailing-edge spring slot;no hooks,nubs,screw holes or attached wiring.')
 add('Stock_spring_crossbar',bar,'follower','OnlineMetals4807 cut88.9mm and drill',note='Stock1018 steel3.175x38.1mm bar x88.9mm;two M4 holes and11.5mm spring adjustment slot. Separate metal load bridge.',moving=True)
 for key in('bridge_sleeve_length_mm','bridge_cover_capture_gap_mm','lid_rebate_clearance_mm','lid_rebate_depth_mm','lid_rear_ledge_overlap_mm'):P.pop(key,None)
 P.update(asa_roof_posts=[[-36.,SZ],[36.,SZ]],cover_fasteners_xz_mm=[],box_roof_thickness_mm=3,cover_architecture='Screwless3mm lid in front/rear wall channels;side withdrawal +X;open spring slot;fixed Hall sensor',lid_plan_bounds_xz_mm=[-42,42,LID_BACK,LID_FRONT],lid_side_ledge_overlap_mm=4,lid_channel_height_mm=3.5,lid_channel_stops_z_mm=[-174.3,-25.2],lid_channel_overlap_mm=3.2,lid_extraction_direction=[1,0,0],lid_extraction_travel_mm=90,lid_CTE_assumption_per_K=.00012,lid_temperature_difference_screen_K=50,lid_combined_print_error_allowance_mm=.4,body_roof_seat_y_mm=TOP,spring_crossbar_stock_mm=[88.9,38.1,3.175],bridge_head_to_lid_clearance_mm=TOP-(HEAD_Y+2.2),bridge_captive_nut_y_mm=NUT_Y,bridge_post_ceiling_mm=SEAT-(WY+1),spring_architecture='Separate steel crossbar;internal screw/head-washer stacks transfer uplift to two ASA wall posts;lid carries no spring load')
