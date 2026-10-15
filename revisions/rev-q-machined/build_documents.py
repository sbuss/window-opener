"""Build the current Q16 BOM, comparison metrics and review documents."""
from pathlib import Path
import runpy,sys
p=Path(__file__).resolve().parent/'research/q16/build_delivery.py'
sys.path.insert(0,str(p.parent))
runpy.run_path(str(p),run_name='__main__')
