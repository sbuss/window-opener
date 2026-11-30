from pathlib import Path
p=Path(__file__).resolve().parents[2]/'cad/build_machined.py';t=p.read_text()
t=t.replace("P['bearing_model']='ServoCity1602-0032-0006'", "P['bearing_model']='goBILDA1614-0016-0006'" )
t=t.replace("P['stock_bearing_post_centres_z_mm']=[-36.2,-25.2]", "P['stock_bearing_post_centres_z_mm']=[-29.7]")
t=t.replace("P['stock_bearing_centres_z_mm']=[-37.2,-24.2]", "P['stock_bearing_centres_z_mm']=[-35.2,-24.2]")
t=t.replace("for name,z in [('Rear_inner_race_spacer',-41.85),('Front_inner_race_spacer',-21.7)]:\n add(name,cyl(4,2,(0,CY,z)).cut(cyl(3.05,2,(0,CY,z)))", "for name,z,length in [('Rear_inner_race_spacer',-41.85,4),('Front_inner_race_spacer',-21.7,2)]:\n add(name,cyl(4,length,(0,CY,z)).cut(cyl(3.05,length,(0,CY,z)))")
t=t.replace("sku='1521-0008-0020',note='Stock 2 mm spacer touches inner ring only; Rear bearing/spacer shift0.15mm back:rear outer ring floats axially with0.15mm flange gap;locating front ring retained. See Q16_INTERFACE_CONTROL.md.'", "sku='1521-0008-0040' if length==4 else '1521-0008-0020',note='Stock inner-ring spacer;rear4mm/front2mm. Rear spacer ends0.15mm before rear inner ring;front touches Nub and front inner ring. Rear journal remains unbonded to float axially. See Q16_INTERFACE_CONTROL.md.'")
a=t.index('# Reuse the original supplier-derived stock assemblies');b=t.index('# Reverse insertion:',a)
t=t[:a]+'''# One purchased body carries both bearings coaxially;stock clamp bolts to floor.
vendor=R/'research/q16/vendor'
sh=Part.read(str(vendor/'1614-0016-0006.step'))
# Manufacturer CAD has shaft axisY;centre and end-face datums are measured in source.
sh.translate(V(50.2893139644,-16.8940129996,-15.0586302366))
sh.rotate(V(),V(1,0,0),90);sh.translate(V(0,CY,-29.7))
add('Stock_bearing_cartridge',sh,color=(.66,.69,.70),sku='1614-0016-0006',note='Stock dual-bearing6mm block,nominal32ODx16wide. Two supplier-installed bearings;11mm centre spacing. No machined enclosure bearing fits. Source CAD nominal only;no manufacturer hot/load capacity published.')
sh=Part.read(str(vendor/'1400-0032-0032.step'))
sh.translate(V(9.2051697511,-9.5557683588,.9516585366));sh.translate(V(0,CY,-29.7))
add('Stock_bearing_floor_clamp',sh,color=(.72,.75,.76),sku='1400-0032-0032',note='Stock32mm clamp;24mm axis height,32mm M4 foot pattern. Feet seat on3mm floor pads. Clamp adjustment holds the supplier32mm dual-bearing cartridge;no custom bearing-seat bore.')
''' +t[b:]
t=t.replace("for z,h,L in [(-85.85,10,20),(-36.2,3,12),(-25.2,3,12)]:", "for z,h,L in [(-85.85,10,20),(-29.7,3,12)]:")
p.write_text(t)
