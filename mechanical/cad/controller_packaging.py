"""T20: purchased controller modules; no fabricated PCB or SMT assembly."""
import json,math,hashlib
from pathlib import Path
import FreeCAD as A,Part
V=A.Vector

def integrate(root,params,items,add,change,tray,lid):
 project=root.parent
 cfg=json.loads((project/'electronics/packaging.json').read_text())
 matrix=A.Matrix();matrix.A11,matrix.A12,matrix.A13=0,0,1
 matrix.A21,matrix.A22,matrix.A23=0,1,0
 matrix.A31,matrix.A32,matrix.A33=-1,0,0
 rotation=A.Rotation(matrix)
 def box(u,v,w,du,dv,dw):return Part.makeBox(du,dv,dw,V(u,v,w))
 def cylinder(u,v,w,r,h):return Part.makeCylinder(r,h,V(u,v,w),V(0,0,1))
 def hexagon(u,v,w,af,h):
  pts=[V(u+af/math.sqrt(3)*math.cos(i*math.pi/3),v+af/math.sqrt(3)*math.sin(i*math.pi/3),w)for i in range(6)]
  return Part.Face(Part.makePolygon(pts+[pts[0]])).extrude(V(0,0,h))
 def transform(shape,module):
  s=shape.copy();s.Placement=A.Placement(V(*module['origin_xyz_mm']),rotation).multiply(s.Placement);return s
 def put(name,shape,module,sku,note,color):
  add('Controller_'+name,transform(shape,module),sku,note=note,color=color)
 modules={q['id']:q for q in cfg['stock_modules']}
 for key,module in modules.items():
  width,height,thickness=module['pcb_mm'];holes=module['holes_uv_mm']
  pcb=box(0,0,0,width,height,thickness)
  for u,v in holes:pcb=pcb.cut(cylinder(u,v,-.1,module['hole_diameter_mm']/2,thickness+.2))
  if key=='FeatherWing':
   # Published Eagle board: +/-31.75,+/-25.4;holes +/-29.21,+/-10.16.
   for u,v in module.get('support_only_uv_mm',[]):pcb=pcb.cut(cylinder(u,v,-.1,1.5,thickness+.2))
   blocks=[box(3,3.4,1.6,57.5,8.3,10.4),box(3,39.1,1.6,57.5,8.3,10.4)]
   # Standard socket headers support the Feather 8.5mm above carrier top.
   sockets=[box(6.35,16.51,1.6,40.64,2.54,8.5),box(16.51,31.75,1.6,30.48,2.54,8.5)]
   put(key,Part.makeCompound([pcb,*blocks,*sockets]),module,module['sku'],
    'Purchased assembled terminal carrier.63.5x50.8mm native board;64x51mm catalog outline allowance. No custom fabrication. Only two diagonal M3 screws;two opposite support pads remain free to slide.',[.08,.28,.23])
   feather=box(6.35,13.97,10.1,50.8,22.86,1.6)
   for u,v in [(8.89,16.51),(8.89,34.29)]:feather=feather.cut(cylinder(u,v,10,1.25,1.9))
   body=box(34,16,11.7,16,18,3.5)
   usb=box(4.85,22.3,11.7,7,6.6,3.3)
   battery=box(13.5,29.8,11.7,8,5.5,4.5)
   put('Feather',Part.makeCompound([feather,body,usb,battery,cylinder(53.5,17.8,11.7,.7,1.5)]),module,'Adafruit5885',
    'ESP32-S3 Feather8MB/w.FL;standard header sockets,not a bare chip on a100mm custom PCB. Conservative16.2mm total stack with terminal carrier;18mm global reserve. USB faces the open wheel end.',[.12,.23,.25])
  elif key=='SMC':
   # Native manufacturer's STEP,not inferred component positions.
   vendor=Part.read(str(root/'reference/stock/Pololu-SMC-G2-1364.step'))
   terminal=box(45,1,1.5748,9.2,20,10)
   header=box(4.5,3.8,1.5748,4.4,20,8.5)
   for u,v in [(2.54,2.54),(2.54,25.4),(50.8,25.4)]:
    header=header.cut(cylinder(u,v,1.5,2.4,9))
   put(key,Part.makeCompound([vendor,terminal,header]),module,module['sku'],
    'Stock SMC G2 24v12 with soldered terminals/headers. Native Pololu STEP plus catalog connector allowances;54.2x29.3mm assembled plan and12.5mm height reserve. Hardware current limit,NC directional limits,CRC serial and250ms command timeout. USB faces upward for service with lid removed.',[.13,.27,.36])
  else:
   # Conservative component boxes follow the published top-view layout.
   # The small IC is inboard of the upper-left mounting hole,not at u=4.
   body=Part.makeCompound([cylinder(4,7.2,1.02,3.3,4.5),cylinder(12,7.2,1.02,3.3,4.5),box(11.4,11.6,1.02,6.1,5.7,4.98),box(5.3,11.5,1.02,3,4,1.5)])
   put(key,Part.makeCompound([pcb,body]),module,module['sku'],
    'Purchased D24V22F5 fixed5V regulator;17.8x17.8x8mm. Two M2 screws at catalog13.21mm diagonal spacing.36V input rating retains margin above the existing18V-standoff TVS.',[.12,.28,.22])
  # Two screws per module,with a floating second mount for ASA/FR4 expansion.
  positions=holes+module.get('support_only_uv_mm',[])
  for i,(u,v)in enumerate(positions,1):
   c=V(*module['origin_xyz_mm'])+rotation.multVec(V(u,v,0))
   radius=4.5 if key=='FeatherWing'else 3.4
   # A45degree lower ramp supports the small wall projection while printing.
   pts=[V(-52,c.y-radius-5,c.z-radius),V(-49.5,c.y-radius-2.5,c.z-radius),V(-49.5,c.y+radius,c.z-radius),V(-52,c.y+radius,c.z-radius)]
   ramp=Part.Face(Part.makePolygon(pts+[pts[0]])).extrude(V(0,0,2*radius))
   boss=ramp.fuse(Part.makeCylinder(radius,2.5,V(-49.5,c.y,c.z),V(1,0,0)))
   tray=tray.fuse(boss)
   if i>2:continue
   diameter=3 if key=='FeatherWing'else 2
   travel=.9 if i==2 else 0
   du,dv=holes[1][0]-holes[0][0],holes[1][1]-holes[0][1];norm=math.hypot(du,dv);du,dv=du/norm,dv/norm
   def slot(rad,w,h):
    shape=cylinder(u-travel*du,v-travel*dv,w,rad,h).fuse(cylinder(u+travel*du,v+travel*dv,w,rad,h))
    if travel:
     bar=box(0,-rad,w,2*travel,2*rad,h);bar.rotate(V(),V(0,0,1),math.degrees(math.atan2(dv,du)));bar.translate(V(u-travel*du,v-travel*dv,0));shape=shape.fuse(bar)
    return transform(shape,module)
   tray=tray.cut(slot((diameter+.6)/2,-13,14))
   af,pocket_end=(5.9,-7)if diameter==3 else(4.4,-6.1)
   pocket=hexagon(u,v,-13,af,13+pocket_end)
   if travel:
    pocket=pocket.fuse(hexagon(u-travel*du,v-travel*dv,-13,af,13+pocket_end)).fuse(hexagon(u+travel*du,v+travel*dv,-13,af,13+pocket_end))
   tray=tray.cut(transform(pocket,module))
   free=.15 if i==2 else 0
   spacer=2 if diameter==3 else 0
   washer_thickness=.5 if diameter==3 else 0
   w=thickness+spacer+washer_thickness+free
   length=16 if diameter==3 else 12
   name=key+'_'+str(i)
   screw=cylinder(u,v,w-length,diameter/2,length).fuse(cylinder(u,v,w,2.75 if diameter==3 else 1.9,3 if diameter==3 else 2))
   put('screw_'+name,screw,module,module['screw'],'Stock fastener;recessed tip. Second screw retains0.15mm axial freedom and1.8mm in-plane travel;do not clamp it rigidly.',[.7,.72,.74])
   if spacer:
    s=cylinder(u,v,thickness+free,2.5,2).cut(cylinder(u,v,thickness+free-.1,1.65,2.2))
    put('standoff_insulator_'+name,s,module,'Pololu1980 nylon spacer5ODx3.3IDx2L','Insulates metal head from carrier copper.',[.85,.84,.75])
   if washer_thickness:
    washer=cylinder(u,v,thickness+spacer+free,3,washer_thickness).cut(cylinder(u,v,thickness+spacer+free-.1,diameter/2+.1,washer_thickness+.2))
    put('washer_'+name,washer,module,'M3 DIN433 washer6ODx0.5','Carrier head bears on the retained nylon insulator.',[.7,.72,.74])
   nutw,nuth,nutaf=(-11,4,5.5)if diameter==3 else(-8.6,2.5,4)
   n=hexagon(u,v,nutw,nutaf,nuth).cut(cylinder(u,v,nutw-.1,diameter/2,nuth+.2))
   put('nut_'+name,n,module,'M3 DIN985 A2'if diameter==3 else'M2 nyloc nut','Captured in an outside-open recess;no enclosed support cavity.',[.7,.72,.74])
 def rod(a,b,r):
  a,b=V(*a),V(*b);return Part.makeCylinder(r,(b-a).Length,a,b-a)
 def harness(name,pts,r,note):add('Controller_'+name,Part.makeCompound([rod(a,b,r)for a,b in zip(pts,pts[1:])]),'Insulated local wire',note=note,color=[.18,.19,.2])
 add('Controller_main_fuse_holder',Part.makeBox(51,21.5,20.5,V(-25.5,-114,-163.75)),'FHAC0001ZXJ +0287005.U5A',note='Existing5A fuse and closed-holder catalog envelope. Tie to the floor;lead slack isolates the PCB terminals from cable pull.',color=[.18,.19,.2])
 add('Controller_TVS',Part.makeCylinder(2.7,9.5,V(-34,-69.72,-162),V(1,0,0)),'1.5KE18CA',note='Retained bidirectional TVS with insulated short leads at the SMC power terminals. Its29.2V maximum-clamp specification is below36V regulator and40V SMC limits for the specified test pulse;not a guarantee against arbitrary regenerative energy.',color=[.17,.17,.18])
 add('Controller_USB_isolation_diode',Part.makeCylinder(1.4,5.2,V(-36,-105,-155),V(0,0,1)),'Vishay1N5819-E3/54',note='Heat-shrunk series diode:regulator5V anode,FeatherUSB cathode. Blocks computer USB power feeding back into the external regulator.',color=[.17,.17,.18])
 for x,z in [(-27,-154),(27,-154)]:tray=tray.cut(Part.makeBox(2,12,4,V(x-1,params['floor_inside_y_mm']-11,z-2)))
 add('Controller_FPC_antenna',Part.makeBox(.16,31,30.5,V(-52,-113.5,-145)),cfg['antenna'],note='31x30.5mm w.FL/MHF3 FPC on fixed ASA wall. Not the old incompatible MHF1 antenna.100+/-3mm coax;hot installed radio test required.',color=[.2,.2,.2])
 harness('antenna_coax',[[-34.5,-95.2,-90],[-31,-92,-103],[-42,-95,-110],[-51.3,-98,-120]],.615,'100mm stock coax route;no tension on the w.FL socket. Route behind the Feather and below the SMC;retain the remaining stock length as a gentle service loop.')
 harness('motor_wire_-1',[[-38,-81,-161.2],[-33,-81,-166],[-29,-82,-145],[-16,-90,-140],[-5,-88,-137]],1.2,'Stock-controller OUTA to motor.16AWG;strain-relieve before terminals;minimum bend allowance checked separately.')
 harness('motor_wire_1',[[-38,-76,-161.2],[-33,-76,-163],[-26,-78,-145],[-12,-85,-141],[5,-88,-137]],1.2,'Stock-controller OUTB to motor;kept apart from the OUTA route.')
 harness('Hall_extension',[[30,-98,-49],[29,-76,-78],[29,-56,-101],[-27,-56,-101],[-34,-66,-97]],1.1,'Local3-wire Hall loom:3.3V,GND,DOUT to the stock terminal carrier. No level shifter or15ft sensor cable.')
 params.update(controller_location=cfg['controller_location'],controller_packaging=cfg,
  shell_outer_width_mm=cfg['housing_outer_x_mm'][1]-cfg['housing_outer_x_mm'][0],shell_outer_length_mm=abs(cfg['housing_front_edge_z_mm']+180.5),lid_plan_bounds_xz_mm=cfg['lid_bounds_xz_mm'],lid_pocket_bounds_xz_mm=cfg['lid_pocket_bounds_xz_mm'],
  controller_housing_revision='T20',controller_architecture='stock-modules',commissioning_max_motor_case_and_internal_air_C=None,temperature_qualification='Stock SMC manufacturer protection retained;no invented temperature trip or whole-assembly rating.',controller_stock_sources_sha256=hashlib.sha256((project/'electronics/stock/modules.json').read_bytes()).hexdigest(),controller_custom_PCB_required=False)
 return tray.removeSplitter(),lid
