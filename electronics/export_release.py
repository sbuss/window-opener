"""Export the checked native PCB, factory BOM/CPL and schematic using KiCad 10."""
import pathlib,subprocess,os,json,csv,zipfile,hashlib
P=pathlib.Path(__file__).resolve().parent;H=P/'hardware';M=P/'manufacturing';G=M/'gerbers';D=P/'drawings'
for p in [M,G,D]:p.mkdir(exist_ok=True)
cli=os.environ.get('KICAD_CLI','/Volumes/KiCad/KiCad/KiCad.app/Contents/MacOS/kicad-cli')
env=os.environ.copy();env['KICAD_CONFIG_HOME']='/tmp/transom-kicad-config'
def run(*args):subprocess.run([cli,*map(str,args)],env=env,check=True)
run('sch','erc','--format','json','--exit-code-violations','--output',H/'erc.json',H/'M5.kicad_sch')
run('pcb','drc','--format','json','--schematic-parity','--exit-code-violations','--output',H/'drc.json',H/'M5.kicad_pcb')
run('pcb','export','gerbers','--output',str(G)+'/', '--layers','F.Cu,B.Cu,F.Mask,B.Mask,F.SilkS,B.SilkS,Edge.Cuts','--subtract-soldermask',H/'M5.kicad_pcb')
run('pcb','export','drill','--output',str(G)+'/',H/'M5.kicad_pcb')
run('sch','export','netlist','--format','kicadxml','--output',M/'M5.net',H/'M5.kicad_sch')
run('sch','export','pdf','--output',D/'schematic.pdf',H/'M5.kicad_sch')
run('pcb','export','svg','--output',D/'pcb-top.svg','--layers','F.Cu,F.SilkS,Edge.Cuts','--page-size-mode','2',H/'M5.kicad_pcb')
run('pcb','export','svg','--output',D/'assembly-top.svg','--layers','F.Fab,Edge.Cuts','--page-size-mode','2',H/'M5.kicad_pcb')
circuit=json.loads((P/'circuit.json').read_text());groups={}
for c in circuit['components']:
 if c['assembly']=='factory':
  assert c['lcsc'],c['ref']
  key=(c['mpn'],c['lcsc'],c['footprint']);groups.setdefault(key,[]).append(c)
with (M/'BOM-JLCPCB.csv').open('w',newline='') as f:
 w=csv.writer(f);w.writerow(['Comment','Designator','Footprint','LCSC Part #'])
 for (mpn,lcsc,fp),cc in sorted(groups.items()):w.writerow([mpn,','.join(c['ref'] for c in cc),fp,lcsc])
with (M/'CPL-JLCPCB.csv').open('w',newline='') as f:
 w=csv.writer(f);w.writerow(['Designator','Mid X','Mid Y','Layer','Rotation'])
 for c in circuit['components']:
  if c['assembly']=='factory':w.writerow([c['ref'],f'{c["x"]}mm',f'{-c["y"]}mm','top',c['rotation']])
with zipfile.ZipFile(M/'M5-gerbers.zip','w',zipfile.ZIP_DEFLATED) as z:
 for f in sorted(G.iterdir()):z.write(f,f.name)
manifest={str(f.relative_to(P)):hashlib.sha256(f.read_bytes()).hexdigest() for folder in [H,M,D] for f in sorted(folder.rglob('*')) if f.is_file() and f.suffix not in ['.dsn','.ses'] and f.name!='manifest.json'}
(M/'manifest.json').write_text(json.dumps(manifest,indent=2)+'\n')
print('Fabrication exports and factory BOM/CPL complete')
