# Q16 load paths

The current model passes the gross-section comparison in 1,488 correlated static cases. The calculation includes wheel, spring, gravity and stop loads with asymmetric support sharing. Force residuals are below 1e-8 N and moment residuals below 1e-7 N mm. The 200 MPa comparison threshold is an engineering screening value, not a certified hot allowable or safety factor.

Wheel loads pass through the axle, the two cartridge bearings, cartridge housing, stock mounting clamp, floor screws and pads, enclosure floor and walls, pivot/stop/spring attachments, front jaw and rear pipe clamp, then the existing tube, yoke, swivel and frame. Motor torque enters through its stock clamp and two floor screws. No stiffness credit is assigned to the cover.

Bearing centers are at Z = −35.2 and −24.2 mm. A 150 N radial wheel load produces a maximum bearing reaction of 480.0 N. The previous SMB bearing rating does not apply to these purchased bearings. Their load, grease and hot-service ratings are not published on the supplier product page.

Worst gross-section screens with the stated K = 2 allowance are 45.65 MPa at the rear root, 49.37 MPa at the front root and 171.49 MPa in the body. Floor strips exclude the new mounting holes. Peak pivot demand is 242.04 N and individual stop demand is 122.10 N.

The independent 150 N root-direction sensitivity is retained in [root section checks](output/root_section_checks.json). Plain-hole pressure and unsupported M6 screw bending are checked separately in [stock interfaces](output/stock_interface_checks.json). None of these establishes wear life, fatigue, joint preload or an installation torque.

Clamp grip, old-metal condition, actual preload and traction, hub/coupling grip, corrosion and fatigue still require physical acceptance. The stronger Q04 axle specification is retained.

[Calculated cases](output/load_path_checks.json) · [Fastener budgets](output/tolerance_checks.json).
