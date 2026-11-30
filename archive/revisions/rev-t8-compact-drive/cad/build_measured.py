"""T8 entry point;the preserved T7 generator remains in its own revision."""
from pathlib import Path
import runpy
runpy.run_path(str(Path(__file__).with_name("build_compact.py")),run_name="__main__")
