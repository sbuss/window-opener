# Q17 rebuild and evidence

Current geometry source:../../cad/build_machined.py. Preserve native edits and inspect Git before regenerating. Q16 is retained inreference/q16* and its milestone tag.

Run the native generator with the installed FreeCAD Python. run_validation.py refreshes independent geometry checks with4workers;stock-interface and spring reports precede their dependent checks. Logs are temporary;current JSON reports carry the native fingerprint. Then run../../build_documents.py,../../build_review.py,build_system_view.py and../../audit/check_delivery.py. The repository's required research/verify_exports.py is also run by the validation wrapper.

controls/rev-c/run_tests.py needs Jinja2 and PyYAML from its requirements-test.txt. Tests use a HA-shaped fixture,not a live HA server. The C++ motor core remains controls/rev-b with its separate sanitized host tests.

check_unified.py proves positive wall material at both old slot stations,45additional local bracket poses,and the single fitting/nut/tool/engagement envelope. The blind pocket is clipped to the2mm inset outer outline,including the rounded rear corner. Full conduit routing and restoring force require installation checks.
