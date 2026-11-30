# Rev T — standardized hardware

**Assembly fitting required:** retain the integral bearing flange; the user accepts a small manual bend correction if needed. [Alignment and fitting procedure](BEND_ALIGNMENT_AUDIT.md). Supplier preflight remains required.

The simplified revision replaces S2 as the working CAD candidate and preserves
S2 unchanged. [Interactive S2/T comparison](http://127.0.0.1:8781/output/comparison.html).

- [Native FreeCAD](cad/transom_hybrid_rev_t.FCStd) · [Assembly STEP](cad/transom_hybrid_rev_t.step)
- [Mechanical buying list](PARTS_LIST.md) · [CSV](output/bom.csv)
- [Custom metal upload guide](sendcutsend/UPLOAD_GUIDE.md) · [Quote ZIP](output/sendcutsend_rev_t.zip)
- [ASA printing](PRINTING.md) · [Print ZIP](output/asa_print_rev_t.zip)
- [Assembly and receipt checks](MANUFACTURING.md) · [Manual electronics](../../controls/manual-m1/README.md)

**23 stock mechanical purchase lines instead of32;56 required pieces instead
of65**, excluding pack spares and factory-internal components. Four custom
metal parts and two ASA prints remain. This is a modest actual-piece reduction
and a28% reduction in purchase variety,not elimination of all small hardware.

Ordinary assembly uses **M4×20**. The spring adjuster remains **M5×70**.
The hinge and bearing flange use countersunk M4×20 heads;four OEM6-32 wheel
screws are a separate retained exception. Two nut sizes and two washer sizes
replace the assortment of M3/M4/M5/M6 and thin nuts. Supplied clamp/set screws
and U-bolt nuts stay with their catalog assemblies.

The existing bearing cartridge face-mounts to a new integral front flange,
removing its separate clamp and two floor spacers. The main floor is shorter.
A smaller30mm stock hinge replaces50mm,and the lid drops from four screws
to two. Motor/coupling move2mm rearward;stock axle stays. Main cover envelope
remains204.5×86mm so protection and wiring space are retained.

Stock purchase subtotal **$137.28 before delivery/tax**,versus$154.98 for S2.
The extra front bend and two countersinks need a new supplier quote;net
fabrication/delivered savings are not established. No order or upload made.

Digital checks cover actual native solids,changed-part clearances,release
and assumed site motion,slot settings,stock interfaces,load/thermal-dimension
screens and reconstructed exports. Physical measurements,torque grip,print
fit/hot life,motor/tire temperature limits and supplier bend acceptance remain
as described in MANUFACTURING.md. A valid CAD model is not a physically proven
opener. M1 is attended hold-to-run;automatic jam/thermal protection is deferred.

To serve the local comparison: `python3 revisions/rev-t-standardized/serve_review.py`
from the project root. Files are served only on127.0.0.1 with an explicit allowlist.
