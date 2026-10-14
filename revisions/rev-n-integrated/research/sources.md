# Sources and interpretation — 2026-10-14

- [Lee Spring primary catalog](https://www.leespring.com/sites/default/files/2019-07/Lee_Spring_Catalog_US_Eng.pdf): indexed metric torsion tables include 2 mm wire, 13 mm OD, recommended 8 mm rod and torque values around 978.56 N·mm for particular entries. Those entries differ in free angle, turns, body length and permissible deflection. This supports investigation of an internal torsion arrangement, **not selection of an interchangeable spring**. The 0.825 N·m and 0.011 N·m/degree per-spring figures in N are design targets. No exact product's performance is asserted.
- [McMaster torsion spring overview](https://www.mcmaster.com/products/torsion-springs/): torsion springs react torque about a shaft. This is the architecture used here; precise leg geometry/anchoring still requires design.
- Existing motor/tire/bearing and clamp source documents remain in I–M. They are retained only where still used. Catalog nominal dimensions do not establish running fits or environmental suitability.

Mechanical reasoning in load_screen.json uses force/moment balance and stated assumptions. No finite-element or physical stiffness, thermal or fatigue validation has been performed.
