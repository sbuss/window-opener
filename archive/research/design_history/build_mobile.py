"""Make a phone-sized copy without altering the full-resolution master."""
from pathlib import Path
import shutil
import subprocess

root = Path(__file__).resolve().parents[2]
out = root / "output/design_history"
ffmpeg = shutil.which("ffmpeg") or "/opt/homebrew/bin/ffmpeg"
subprocess.run([
    ffmpeg, "-hide_banner", "-loglevel", "error", "-y",
    "-i", str(out / "transom_design_evolution.mp4"),
    "-map", "0:v:0", "-map", "0:a:0", "-map_metadata", "0", "-map_chapters", "0",
    "-vf", "scale=1280:720", "-c:v", "libx264", "-preset", "medium",
    "-b:v", "400k", "-maxrate", "600k", "-bufsize", "1200k",
    "-pix_fmt", "yuv420p", "-c:a", "aac", "-b:a", "96k",
    "-movflags", "+faststart", str(out / "transom_design_evolution_mobile.mp4")
], check=True)
assert (out / "transom_design_evolution_mobile.mp4").stat().st_size < 10 * 1024**2
