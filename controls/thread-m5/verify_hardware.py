"""Independent native/export consistency checks. Run with KiCad's Python."""
import pathlib,json,hashlib,xml.etree.ElementTree as ET,re,zipfile,tempfile,pcbnew as k
P=pathlib.Path(__file__).resolve().parent;root=P.parents[1];H=P/'hardware';M=P/'manufacturing'
c=json.loads((P/'circuit.json').read_text());b=k.LoadBoard(str(H/'M5.kicad_pcb'));fps={f.GetReference():f for f in b.GetFootprints()}
checks={}
def check(name,value):
 checks[name]=bool(value)
 if not value:raise AssertionError(name)
check('all_60_references_present',set(fps)=={p['ref'] for p in c['components']})
check('board_100x55',abs(k.ToMM(b.GetBoardEdgesBoundingBox().GetWidth())-100)<.1 and abs(k.ToMM(b.GetBoardEdgesBoundingBox().GetHeight())-55)<.1)
drc=json.loads((H/'drc.json').read_text());erc=json.loads((H/'erc.json').read_text())
check('drc_zero',not drc['violations'] and not drc['unconnected_items'] and not drc['schematic_parity'])
check('erc_zero',not any(s['violations'] for s in erc['sheets']))
# Compare the independently exported schematic XML nodes against actual native PCB pads.
x=ET.parse(M/'M5.net');native={}
for f in b.GetFootprints():
 for p in f.Pads():
  if p.GetNumber():native[(f.GetReference(),p.GetNumber())]=p.GetNetname()
errors=[]
for net in x.findall('./nets/net'):
 for node in net.findall('node'):
  pair=(node.attrib['ref'],node.attrib['pin'])
  if native.get(pair)!=net.attrib['name']:errors.append((pair,native.get(pair),net.attrib['name']))
check('exported_schematic_nodes_match_native_pads',not errors)
# Pololu datasheet component-side mapping, independent golden coordinates.
for n,x,y in [(2,-6.35,5.08),(3,-6.35,2.54),(4,-6.35,0),(5,-6.35,-2.54),(6,-6.35,-5.08),(7,-6.35,-7.62),(12,6.35,-2.54),(13,6.35,-5.08),(14,6.35,-7.62)]:
 p=next(p for p in fps['DRV1'].Pads() if p.GetNumber()==str(n));q=p.GetPosition()
 check('driver_pad_'+str(n),abs(k.ToMM(q.x)-(45+x))<.001 and abs(k.ToMM(q.y)-(11+y))<.001)
check('no_high_current_carrier_pads_on_PCB',not ({p.GetNumber() for p in fps['DRV1'].Pads()} & {'1','8','9','10','11'}))
# Manufacturer XIAO source is independently unpacked and compared to the delivered pattern.
with tempfile.TemporaryDirectory() as t:
 with zipfile.ZipFile(P/'research/vendor/xiao_footprints.zip') as z:z.extractall(t)
 candidates=list(pathlib.Path(t).rglob('XIAO-ESP32-C6-DIP.kicad_mod'));assert len(candidates)==1
 vf=k.FootprintLoad(str(candidates[0].parent),candidates[0].stem)
 vp={p.GetNumber():p for p in vf.Pads() if p.GetAttribute()==k.PAD_ATTRIB_PTH}
 for pad in fps['MCU1'].Pads():
  pos=pad.GetPosition();v=vp[pad.GetNumber()].GetPosition()
  check('vendor_xiao_pin_'+pad.GetNumber(),abs(k.ToMM(pos.x)-17-k.ToMM(v.x))<.001 and abs(k.ToMM(pos.y)-36-k.ToMM(v.y))<.001)
# Excellon metric tool table and holes: all native drilled pads/vias must exist in export.
text=(M/'gerbers/M5.drl').read_text();tools={m[0]:float(m[1]) for m in re.findall(r'^T(\d+)C([\d.]+)',text,re.M)}
active=None;holes=[]
for line in text.splitlines():
 if re.fullmatch(r'T\d+',line):active=line[1:]
 q=re.fullmatch(r'X(-?[\d.]+)Y(-?[\d.]+)',line)
 if q and active:holes.append((float(q[1]),float(q[2]),tools[active]))
expected=[]
for fp in b.GetFootprints():
 for p in fp.Pads():
  if p.GetDrillSize().x:expected.append((k.ToMM(p.GetPosition().x),-k.ToMM(p.GetPosition().y),k.ToMM(p.GetDrillSize().x)))
for item in b.GetTracks():
 if isinstance(item,k.PCB_VIA):expected.append((k.ToMM(item.GetPosition().x),-k.ToMM(item.GetPosition().y),k.ToMM(item.GetDrillValue())))
check('export_drill_centres_and_diameters_match_native',len(holes)==len(expected) and all(any(max(abs(a-d),abs(bb-e),abs(cc-f))<.003 for d,e,f in holes) for a,bb,cc in expected))
# Compare the frozen mechanical release hashes: controls must not modify it.
base=json.loads((P.parent/'manual-m4/research/mechanical_baseline.json').read_text())
for name,sha in base.items():check('mechanical_unchanged_'+name,hashlib.sha256((root/'revisions/rev-t9-value-drive'/name).read_bytes()).hexdigest()==sha)
result={'revision':'M5.0','checks':checks,'passed':all(checks.values()),'native_drilled_features':len(expected),'native_routes_vias':len(b.GetTracks()),'physical_validation':'not performed; see COMMISSIONING.md'}
(P/'hardware-verification.json').write_text(json.dumps(result,indent=2)+'\n');print(len(checks),'hardware/export/baseline checks passed')
