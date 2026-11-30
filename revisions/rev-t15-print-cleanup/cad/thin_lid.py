"""Separate steel spring bridge and a two-fastener,nonstructural3mm ASA cover."""
def apply(A,Part,P,items,add,change,box,cyl,washer,nut,xzface,rounded):
 V=A.Vector;F=P['floor_inside_y_mm'];BACK=-180.5;FRONT=-16.;TOP=-52.2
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
 roof=xzface(rounded(-45,BACK+11.3,90,147.2,3),TOP).extrude(V(0,3,0))
 NUT_Y=-71.05879747870136;WY=NUT_Y+5;HEAD_Y=SEAT+3.175+10+1
 for x in(-36.,36.):
  tray=tray.fuse(cyl(8,TOP-F,(x,F,SZ)))
  tray=tray.cut(cyl(2.3,25,(x,NUT_Y-3,SZ)))
  # Extra clearance below the washer leaves a removable-support/tool path.
  # The upper loaded ceiling remains at WY+1 and retains its2.825mm thickness.
  pocket=nut(x,NUT_Y-.4,SZ,7.4,5.4,hole=0).fuse(cyl(6.3,2.4,(x,WY-1.4,SZ)))
  entry=box(x-9 if x>0 else x,NUT_Y-.4,SZ-6.3,9,6.6,12.6)
  tray=tray.cut(pocket.fuse(entry))
  bar=bar.cut(cyl(2.3,6,(x,SEAT-1,SZ)))
  roof=roof.cut(cyl(3.3,6,(x,TOP-1,SZ)))
  add('Bridge_cap_screw_'+str(x),cyl(2,25,(x,HEAD_Y,SZ),(0,-1,0)).fuse(cyl(3.5,4,(x,HEAD_Y,SZ))),'follower','M4x25 DIN912 A2',note='Two shared top fasteners;2mm tail beyond captive nut.',moving=True)
  add('Bridge_head_washer_'+str(x),washer(6,2.2,1,(x,HEAD_Y-1,SZ)),'follower','M4 washer12ODx1',moving=True)
  add('Bridge_cover_sleeve_'+str(x),washer(3,2,10,(x,SEAT+3.175,SZ)),'follower','goBILDA1502-0006-0100',note='Stock4IDx6ODx10mm metal sleeve,bypasses3mm lid;0.141mm nominal capture clearance.',moving=True)
  add('Bridge_captive_nut_'+str(x),nut(x,NUT_Y,SZ,7,5,hole=2),'follower','M4 locknut DIN985 A2',moving=True)
  add('Bridge_post_washer_'+str(x),washer(6,2.2,1,(x,WY,SZ)),'follower','M4 washer12ODx1',moving=True)
 tray=tray.cut(box(-44.6,SEAT,SZ-19.25,89.2,TOP-SEAT+1,38.5))
 roof=roof.cut(cyl(5.75,6,(SX,TOP-1,SZ-3))).cut(cyl(5.75,6,(SX,TOP-1,SZ+3))).cut(box(SX-5.75,TOP-1,SZ-3,11.5,6,6))
 # Rear tongues locate the thin panel without four more lid screws.
 for x in(-28,28):
  roof=roof.fuse(box(x-6,TOP-4,-175,12,2.4,7)).fuse(box(x-6,TOP-4,-169.2,12,4.5,2))
  tray=tray.cut(box(x-6.25,TOP-4.2,-175.2,12.5,2.8,6))
 # Small nonstructural dimples under unchanged steel eye tips.
 for x in(-14.,14.):roof=roof.cut(cyl(4,1.5,(x,TOP+1.5,-45.31)))
 for x in(-9,9):roof=roof.cut(cyl(6.5,20,(x,H.y-9,BACK+10),(0,0,1)))
 change('ASA_Main_tray',tray.removeSplitter(),note='ASA box with two spring-bridge posts and rear lid sockets;old six roof posts removed.')
 change('ASA_Roof_bridge',roof.removeSplitter(),note='3mm nonstructural ASA lid,two shared screws,rear locating tongues;separate steel spring bridge.')
 add('Stock_spring_crossbar',bar,'follower','OnlineMetals4807 cut88.9mm and drill',note='Stock1018 steel3.175x38.1mm bar x88.9mm;two M4 holes and11.5mm spring adjustment slot. Separate metal load bridge.',moving=True)
 P.update(asa_roof_posts=[[-36.,SZ],[36.,SZ]],cover_fasteners_xz_mm=[[-36.,SZ],[36.,SZ]],box_roof_thickness_mm=3,cover_architecture='3mm nonstructural lid;two shared fasteners,metal sleeves,rear locating tongues',body_roof_seat_y_mm=TOP,spring_crossbar_stock_mm=[88.9,38.1,3.175],bridge_sleeve_length_mm=10,bridge_cover_capture_gap_mm=SEAT+3.175+10-(TOP+3),bridge_captive_nut_y_mm=NUT_Y,spring_architecture='Separate steel crossbar;two metal sleeve/screw stacks transfer uplift to two ASA wall posts')
