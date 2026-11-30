"""Verify the active mechanical export package with FreeCAD Python."""
from pathlib import Path
import runpy
runpy.run_path(str(Path(__file__).resolve().parents[1]/'mechanical/verify.py'),run_name='__main__')
