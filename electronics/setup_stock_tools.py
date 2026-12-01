"""Persistent Python tools for USB configuration,provisioning and signed OTA."""
from pathlib import Path
import subprocess,sys,venv
root=Path(__file__).resolve().parents[1];env=root/'.toolchains/controller-python'
if not(env/'bin/python').exists():venv.create(env,with_pip=True)
subprocess.run([env/'bin/python','-m','pip','install','-r',root/'electronics/stock/requirements.txt'],check=True)
print('Tools ready:',env/'bin/python')
