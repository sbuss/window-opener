"""M5 controller integration. Dimensions are in the PCB's native top-view frame."""
import json, math, hashlib
from pathlib import Path
import FreeCAD as A, Part

V = A.Vector

def integrate(root, params, items, add, change, tray, lid):
    project = root.parent
    cfg = json.loads((project/'electronics/packaging.json').read_text())
    circuit = json.loads((project/'electronics/circuit.json').read_text())
    origin = V(*cfg['pcb_origin_xyz_mm'])
    matrix = A.Matrix()
    matrix.A11, matrix.A12, matrix.A13 = 0, 0, 1
    matrix.A21, matrix.A22, matrix.A23 = 0, 1, 0
    matrix.A31, matrix.A32, matrix.A33 = -1, 0, 0
    frame = A.Placement(origin, A.Rotation(matrix))
    def world(shape):
        q = shape.copy()
        q.Placement = frame.multiply(q.Placement)
        return q
    def local_box(u, v, w, du, dv, dw):
        return Part.makeBox(du, dv, dw, V(u, v, w))
    def hole(u, v, w, radius, length):
        return Part.makeCylinder(radius, length, V(u, v, w), V(0, 0, 1))
    def placed_box(ref, bounds):
        u, v, du, dv, w, dw = bounds
        q = local_box(u, v, w, du, dv, dw)
        q.rotate(V(), V(0, 0, 1), -ref.get('rotation', 0))
        q.translate(V(ref['x'], ref['y'], 0))
        return world(q)
    def add_local(name, shape, sku, note, color):
        add('Controller_' + name, world(shape), sku, note=note, color=color)
    def rod(a, b, radius):
        delta = b-a
        return Part.makeCylinder(radius, delta.Length, a, delta)
    def harness(name, pts, radius, note):
        add('Controller_' + name, Part.makeCompound([rod(V(*a), V(*b), radius) for a,b in zip(pts,pts[1:])]), 'Insulated local wire', note=note, color=[.18,.19,.2])
    board = local_box(0, 0, 0, 100, 55, 1.6)
    for u,v in cfg['mounting_holes_uv_mm']:
        board = board.cut(hole(u,v,-.1,1.6,1.8))
    add_local('PCB', board, 'M5 routed100x55mm carrier', 'Actual native board size and two M3 hole centres. Conservative square-corner substrate envelope.', [.08,.32,.19])
    # Module underside 6mm above main PCB top. Bodies include a conservative
    # component-height allowance; direct high-current pads are not header pins.
    by_ref = {q['ref']: q for q in circuit['components']}
    modules = {
        'MCU1': (-10.5,-8.9,21,17.8,7.6,1.6),
        'DRV1': (-7.62,-8.89,15.24,17.78,7.6,1.6),
        'U1': (-5.85,-2.15,11.7,8.6,1.6,10.4),
    }
    for ref,bounds in modules.items():
        q = by_ref[ref]
        add('Controller_'+ref, placed_box(q,bounds), q['mpn'], note='Stock module envelope at native PCB placement; six mm clear underside gap for XIAO and driver.', color=[.16,.27,.25])
        if ref in ('MCU1','DRV1'):
            b = bounds
            add('Controller_'+ref+'_components', placed_box(q,((-5 if ref=='DRV1' else b[0]+1),b[1]+1,(10 if ref=='DRV1' else b[2]-2),b[3]-2,9.2,3.8)), 'Included module components', note='Conservative component envelope above module substrate.', color=[.22,.23,.25])
            for local_u in (-7.62,7.62) if ref=='MCU1' else (-6.35,6.35):
                add('Controller_'+ref+'_header_'+str(local_u), placed_box(q,(local_u-.9,-7.6,1.8,15.2,1.6,6)), 'Retained header pins', note='Solder with six mm clear gap and floating insulator, per assembly instructions.', color=[.2,.2,.2])
    # The C6 connector points in native +u (housing -Z); reserve the continuation
    # above the low SMT components for a USB plug with lid removed.
    add_local('USB_connector', local_box(23.2,32.5,9.2,6.6,8,3), 'Included XIAO USB-C connector', 'USB service with12V unplugged and lid removed.', [.7,.72,.73])
    for q in circuit['components']:
        ref = q['ref']
        if ref.startswith('J'):
            count = len(q['pins'])
            add('Controller_'+ref, placed_box(q,(-1.75,-3.5,count*3.5,8,1.6,10)), q['mpn'], note='Native terminal position/orientation; conservative10mm height. All field conductors terminate here or at the direct driver pigtails.', color=[.1,.37,.23])
        elif q['assembly']=='factory':
            fp = q['footprint']
            if 'SOIC-8' in fp: du,dv = 5,6.3
            elif 'TSSOP-16' in fp: du,dv = 5.2,6.6
            elif 'SOT-23' in fp: du,dv = 3.1,3.0
            elif 'SC-70' in fp: du,dv = 2.3,2.4
            elif 'D_SMB' in fp: du,dv = 5.6,4.6
            elif '1210' in fp: du,dv = 3.3,2.7
            elif '1206' in fp: du,dv = 3.3,1.7
            elif '0805' in fp: du,dv = 2.1,1.4
            else: du,dv = 1.7,1.0
            add('Controller_'+ref, placed_box(q,(-du/2,-dv/2,du,dv,1.6,1.2)), q['mpn'], note='SMT body envelope at actual native placement; not a replacement PCB fabrication model.', color=[.27,.27,.25])
    # Integral ASA standoffs and captured plain nuts. Existing M3x16 length and
    # Hall-board2mm nylon spacer SKU are reused; no heat-set inserts or new sizes.
    for i,(u,v) in enumerate(cfg['mounting_holes_uv_mm'],1):
        c = frame.multVec(V(u,v,0))
        boss = Part.makeCylinder(4.5,5,V(-60,c.y,c.z),V(1,0,0))
        tray = tray.fuse(boss)
        # One fixed and one floating mount. The floating screw follows the
        # unchanged PCB hole while the ASA expands along the hole-to-hole axis.
        du,dv = 63/math.hypot(63,41),41/math.hypot(63,41)
        travel = .9 if i==2 else 0
        bore = world(hole(u-travel*du,v-travel*dv,-13,1.7,14).fuse(hole(u+travel*du,v+travel*dv,-13,1.7,14)))
        if travel:
            bridge=local_box(0,-1.7,-13,2*travel,3.4,14)
            bridge.rotate(V(),V(0,0,1),math.degrees(math.atan2(dv,du)))
            bridge.translate(V(u-travel*du,v-travel*dv,0));bore=bore.fuse(world(bridge))
        r = 5.9/math.sqrt(3)
        points=sorted(set((u+sign*travel*du+r*math.cos(t*math.pi/3),v+sign*travel*dv+r*math.sin(t*math.pi/3))for sign in(-1,1)for t in range(6)))
        def cross(o,a,b):return(a[0]-o[0])*(b[1]-o[1])-(a[1]-o[1])*(b[0]-o[0])
        lower=[];upper=[]
        for pt in points:
            while len(lower)>=2 and cross(lower[-2],lower[-1],pt)<=0:lower.pop()
            lower.append(pt)
        for pt in reversed(points):
            while len(upper)>=2 and cross(upper[-2],upper[-1],pt)<=0:upper.pop()
            upper.append(pt)
        outline=[V(x,y,-12.1)for x,y in lower[:-1]+upper[:-1]]
        pocket=world(Part.Face(Part.makePolygon(outline+[outline[0]])).extrude(V(0,0,5.1)))
        tray = tray.cut(bore).cut(pocket)
        free=.15 if i==2 else 0
        add_local(f'standoff_insulator_{i}',hole(u,v,1.6+free,2.5,2).cut(hole(u,v,1.5+free,1.65,2.2)), 'Pololu1980 nylon spacer5ODx3.3IDx2L', 'Two mm nylon insulator prevents a metal head/washer touching PCB copper.', [.85,.84,.75])
        add_local(f'washer_{i}',hole(u,v,3.6+free,3,.5).cut(hole(u,v,3.5+free,1.6,.7)), 'M3 DIN433 washer6ODx0.5', 'Washer bears on nylon spacer, not copper.', [.7,.72,.74])
        add_local(f'screw_{i}',hole(u,v,-11.9+free,1.5,16).fuse(hole(u,v,4.1+free,2.75,3)), 'M3x16 DIN912 A2', 'Stock16mm screw with recessed tip. Fixed first mount; second has0.15mm axial play and1.8mm in-plane travel for ASA expansion.', [.7,.72,.74])
        nr = 5.5/math.sqrt(3)
        pts = [V(u+nr*math.cos(t*math.pi/3),v+nr*math.sin(t*math.pi/3),-11.0) for t in range(6)]
        nut = Part.Face(Part.makePolygon(pts+[pts[0]])).extrude(V(0,0,4)).cut(hole(u,v,-11.1,1.5,4.2))
        add_local(f'nut_{i}',nut,'M3 DIN985 A2','Captured nyloc; first mount snug,second retained with0.15mm axial freedom. Never tighten the floating mount into a rigid clamp.',[.7,.72,.74])
    # Rear input: manufacturer's13mm panel cutout and19mm mounting pitch.
    cx,cy = cfg['dc_input_center_xy_mm']
    # Recess this patch to3mm panel thickness for the stock connector.
    tray = tray.cut(Part.makeBox(33,22,14,V(cx-16.5,cy-11,-177.5)))
    tray = tray.cut(Part.makeCylinder(6.75,12,V(cx,cy,-183),V(0,0,1)))
    flange = Part.makeBox(25.2,14.2,.5,V(cx-12.6,cy-7.1,-181))
    body = Part.makeCylinder(6.1,9.9,V(cx,cy,-180.5),V(0,0,1))
    pins = [Part.makeCylinder(.65,4.1,V(cx+dx,cy+dy,-170.6),V(0,0,1)) for dx,dy in [(-2,-2),(-2,2),(2,-2),(2,2)]]
    for dx in(-9.5,9.5):
        tray = tray.cut(Part.makeCylinder(1.7,10,V(cx+dx,cy,-182),V(0,0,1)))
        flange = flange.cut(Part.makeCylinder(1.15,1,V(cx+dx,cy,-181.2),V(0,0,1)))
        shaft = Part.makeCylinder(1,6,V(cx+dx,cy,-181),V(0,0,1))
        head = Part.makeCylinder(1.9,1.6,V(cx+dx,cy,-182.6),V(0,0,1))
        add('Controller_DC_screw_'+str(dx),shaft.fuse(head),'M2x6 DIN912 A2',note='Two small through bolts fit the stock2.3mm flange holes; no tapping of the connector.',color=[.7,.72,.74])
        # Standard nut, after rear wall. Washer omitted: flange spreads load.
        rr = 4/math.sqrt(3)
        pts=[V(cx+dx+rr*math.cos(t*math.pi/3),cy+rr*math.sin(t*math.pi/3),-177.5)for t in range(6)]
        ns=Part.Face(Part.makePolygon(pts+[pts[0]])).extrude(V(0,0,1.6)).cut(Part.makeCylinder(1,2,V(cx+dx,cy,-177.6),V(0,0,1)))
        add('Controller_DC_nut_'+str(dx),ns,'M2 DIN934 A2',note='Stock nut inside3mm rear-panel patch.',color=[.7,.72,.74])
    add('Controller_DC_socket',Part.makeCompound([flange,body,*pins]),cfg['dc_input'],note='Stock panel receptacle mates with MeanWell R7B output; pins1/4 positive and2/3 negative. Conservative body/pin envelope.',color=[.18,.19,.2])
    add('Controller_DC_plug',Part.makeCylinder(8,44.5,V(cx,cy,-232),V(0,0,1)).fuse(Part.makeCylinder(4.8,6.5,V(cx,cy,-187.5),V(0,0,1))),cfg['supply'],note='Included R7B output plug; external power brick stays off the moving housing.Conservative51mm body/strain-relief envelope,9.6mm mating nose per KPPX drawing.',color=[.16,.17,.18])
    # Rear free volume holds the50±1mm FHAC holder,21.2±.25mm closed cap.
    add('Controller_main_fuse_holder',Part.makeBox(51,21.5,20.5,V(-25.5,-114,-163.75)), 'FHAC0001ZXJ +0287005.U5A',note='Conservative closed-holder envelope from manufacturer drawing; leads trimmed/routed, not tensioned. Five amp fuse, not an11.5A motor setting.',color=[.18,.19,.2])
    cap = Part.makeCylinder(6.25,25,V(-34,-108.8,-142),V(0,0,1))
    add('Controller_bulk_capacitor',cap,'EEU-FM1V471',note='470uF35V105C;12.5mm diameter x25mm envelope; direct VIN/GND loop under20mm.',color=[.18,.2,.23])
    add('Controller_TVS',Part.makeCylinder(2.7,9.5,V(-34,-94,-116),V(1,0,0)),'1.5KE18CA',note='Insulated bidirectional TVS directly across driver VIN/GND and bulk capacitor.',color=[.17,.17,.18])
    # Two tie pairs hold the capacitor and fuse to the floor. Slots are open
    # through-holes, not inaccessible support cavities.
    floor = params['floor_inside_y_mm']
    for x,z in [(-43,-130),(-25,-130),(-27,-154),(27,-154)]:
        tray = tray.cut(Part.makeBox(2,12,4,V(x-1,floor-11,z-2)))
    # Antenna on the inside of the plastic side wall, ahead of the PCB edge.
    add('Controller_FPC_antenna',Part.makeBox(1.8,35.4,9.5,V(-60,-102,-42)),cfg['antenna'],note='Molex34.9x9mm FPC,with35.4x9.5mm conservative outline allowance and1.8mm cable-joint height.50ohm2.4GHz MHF1 mate. Adhesive backing on ASA; outside carrier ground-plane footprint. Radio test required.',color=[.2,.2,.2])
    harness('antenna_coax',[[-42,-77,-77],[-38,-77,-58],[-50,-86,-44],[-58.2,-89,-37]],.615,'Illustrative route;100mm stock coax, leave a gentle service loop and no load on IPEX socket.')
    # Small local wiring routes use the free left-side corridor and rear gap.
    harness('motor_wire_-1',[[-45.8,-99.46,-111.35],[-25.5,-99.46,-113.8],[-25.5,-99.46,-141],[-10,-92,-141],[-5,-88,-137]],1.2,'Short16AWG OUT1 lead, routed above the capacitor and ahead of the fuse holder.')
    harness('motor_wire_1',[[-45.8,-102,-111.35],[-22.7,-102,-113.8],[-22.7,-102,-139.5],[10,-92,-139.5],[5,-88,-137]],1.2,'Short16AWG OUT2 lead, separate from OUT1 and clear of the capacitor.')
    harness('Hall_extension',[[30,-98,-49],[32,-91,-140],[32,-78,-167],[-29,-78,-167],[-37,-90,-163],[-43.4,-90,-155]],1.1,'Local3-wire Hall harness joins the pickup pigtail and J6, above the fuse holder. Strain-relieve before terminal.')
    # The actual PCB envelope is checked independently against all mechanics,
    # including solder clearance, terminal height and USB service volume.
    params.update(controller_location=cfg['controller_location'],controller_packaging=cfg,
        shell_outer_width_mm=112,lid_plan_bounds_xz_mm=cfg['lid_bounds_xz_mm'],
        lid_pocket_bounds_xz_mm=cfg['lid_pocket_bounds_xz_mm'],
        controller_housing_revision='T18',commissioning_max_motor_case_and_internal_air_C=None,temperature_qualification='Documented component limits apply; no invented whole-housing or motor temperature rating and no numeric external-NTC cutoff.',controller_pcb_sha256=hashlib.sha256((project/'electronics/hardware/M5.kicad_pcb').read_bytes()).hexdigest())
    return tray.removeSplitter(), lid
