#!/usr/bin/env python3
"""Install/check the pinned compiler in a persistent,ignored project cache."""
from pathlib import Path
import argparse,hashlib,json,platform,re,subprocess,tarfile,urllib.request
P=Path(__file__).resolve().parent;ROOT=P.parents[1]
LOCK=json.loads((P/'toolchain.lock.json').read_text());CACHE=ROOT/'.toolchains/arduino';CLI=CACHE/'bin/arduino-cli';CFG=CACHE/'arduino-cli.yaml'
parser=argparse.ArgumentParser();parser.add_argument('--check',action='store_true',help='Check installed versions without downloading');args=parser.parse_args()
key=platform.system()+'-'+platform.machine();artifact=LOCK['cli']['platforms'].get(key)
if not artifact:raise SystemExit('No pinned compiler archive for '+key+';add a vendor-verified platform entry to toolchain.lock.json.')
sha=lambda p:hashlib.sha256(p.read_bytes()).hexdigest()
if args.check:
 if not CLI.exists()or not CFG.exists():raise SystemExit('Toolchain missing;run python3 controls/thread-m5/setup_toolchain.py')
else:
 (CACHE/'bin').mkdir(parents=True,exist_ok=True)
 if not CLI.exists():
  archive=CACHE/'cli.tar.gz';urllib.request.urlretrieve(artifact['url'],archive)
  if sha(archive)!=artifact['archive_sha256']:raise SystemExit('Compiler archive checksum mismatch')
  with tarfile.open(archive)as tar:
   member=next(x for x in tar.getmembers()if x.name=='arduino-cli'and x.isfile())
   CLI.write_bytes(tar.extractfile(member).read());CLI.chmod(0o755)
 CFG.write_text('board_manager:\n  additional_urls:\n    - '+LOCK['core_index_url']+'\ndirectories:\n  data: '+str(CACHE/'data')+'\n  downloads: '+str(CACHE/'downloads')+'\n  user: '+str(CACHE/'user')+'\n')
if sha(CLI)!=artifact['executable_sha256']:raise SystemExit('Installed compiler checksum mismatch')
base=[str(CLI),'--config-file',str(CFG)]
listing=subprocess.run(base+['core','list'],text=True,stdout=subprocess.PIPE,stderr=subprocess.PIPE)
pattern=r'^'+re.escape(LOCK['core_id'])+r'\s+'+re.escape(LOCK['core_version'])+r'\s'
installed=bool(re.search(pattern,listing.stdout,re.M))
if not installed:
 if args.check:raise SystemExit('Pinned ESP32 core is missing')
 subprocess.run(base+['core','update-index'],check=True)
 subprocess.run(base+['core','install',LOCK['core_id']+'@'+LOCK['core_version']],check=True)
print('Verified Arduino CLI '+LOCK['cli']['version']+', '+LOCK['core_id']+' '+LOCK['core_version'])
print('Persistent cache: '+str(CACHE))
