"""Q16 stock cartridge/shaft/clearance-pivot interfaces;preserves legacy audit entry point."""
from check_stock_interfaces import report,R
import json
(R/'output/drivetrain_checks.json').write_text(json.dumps(report,indent=2)+'\n')
