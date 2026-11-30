"""Q16 comparison metrics are generated with the synchronized delivery documents.
Service geometry is verified in check_stock_interfaces.py,not inferred from the viewer.
"""
from pathlib import Path
import runpy,sys
p=Path(__file__).resolve().parents[1]/'research/q16/build_delivery.py'
sys.path.insert(0,str(p.parent));runpy.run_path(str(p),run_name='__main__')
