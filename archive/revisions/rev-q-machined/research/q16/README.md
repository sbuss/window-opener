# Q16 evidence and rebuild notes

The current CAD source is ../../cad/build_machined.py. Supplier CAD, ZIPs and SHA256 records are in vendor/. inspect_vendor.py prints the native supplier datums; inspect_stock.py records the earlier post arrangement. apply_revision.py and use_dual_block.py are one-time migration records, not rebuild commands.

Rebuild native CAD using the installed FreeCAD Python runtime. The runtime requires execution outside the macOS sandbox on this host. Preserve native GUI edits and inspect Git first, as required by AGENTS.md.

Run current geometry checks from cad/ and audit/, then run audit/check_tolerances.py, build_documents.py, build_review.py and audit/check_delivery.py. The required repository export check is research/verify_exports.py --revision revisions/rev-q-machined from the workspace root. build_review.py requires numpy; the FreeCAD Python runtime supplies it. Geometry checks identify their native fingerprint. Documentation generation requires the stock-interface and load reports to match that fingerprint.

Current reports cover stock interfaces, mounting contacts, dimensional budgets, release/site motion, linkage closure, spring acceptance and heat sensitivity, roots, correlated loads, delivery and exports. The quoted manufacturing ZIP remains marked NOT RELEASED. Supplier questions are a local draft.

The spring-seat detailed view is exported from the current native model. Older q13/q14/q15 root-detail views and Q5 pricing output remain historical artifacts and are identified as such by the current delivery report.
