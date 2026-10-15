"""Build current Q17 documents,BOM and archive."""
from pathlib import Path
import runpy,sys
p=Path(__file__).resolve().parent/'research/q17/build_delivery.py'
sys.path.insert(0,str(p.parent))
runpy.run_path(str(p),run_name='__main__')
