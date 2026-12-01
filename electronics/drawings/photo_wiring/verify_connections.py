"""Independent electrical acceptance checks for the photo wiring ledger.

Deliberately independent of the renderer. Tests catch the rejected draft's
3V-to-ground short, wrong Feather pad, swapped UART, omitted ground and limits.
"""
from pathlib import Path
import copy,csv,json
P=Path(__file__).resolve().parent
EXPECTED=[
 {'JR','J1.1','J1.4','F1.IN'},
 {'JP','F1.OUT','U1.VIN','U2.VIN','D1.A'},
 {'JG','J1.2','J1.3','U1.PGND','U1.SGND','U2.GND','U3.GND','H1.GND','D1.B','JS','S1.COM','S2.COM'},
 {'U1.OUTA','M1.A'},{'U1.OUTB','M1.B'},
 {'U2.VOUT','D2.A'},{'D2.K','J2.IN'},{'J2.OUT','U3.USB'},
 {'U3.TX','U1.RX'},{'U1.TX','U3.RX'},
 {'U1.A1','S1.NC'},{'U1.A2','S2.NC'},
 {'U3.3V','H1.VCC'},{'H1.DOUT','U3.D9'},{'U3.RF','ANT.RF'}]
def check(data):
 wires=data['wires'];assert len({w[0]for w in wires})==len(wires)
 parent={}
 def root(a):
  parent.setdefault(a,a)
  if parent[a]!=a:parent[a]=root(parent[a])
  return parent[a]
 def union(a,b):parent[root(a)]=root(b)
 for _,a,b,*_ in wires:union(a,b)
 for a,b in data['internal_ground_aliases']:union(a,b)
 groups={}
 for a in parent:groups.setdefault(root(a),set()).add(a)
 actual={frozenset(v)for v in groups.values()}
 assert actual=={frozenset(v)for v in EXPECTED},'Unexpected, missing or shorted electrical net'
 assert all(not(set(data['unused'])&v)for v in groups.values())
 assert root('U3.3V')!=root('JG') and root('U3.USB')!=root('JG')
 assert root('U3.3V')!=root('U3.USB')
 return len(wires),len(actual)
if __name__=='__main__':
 data=json.loads((P/'connections.json').read_text());counts=check(data)
 mutations={
 '3V shorted to ground':('W26',2,'JG'),
 '5V applied to BAT instead of USB':('W18',2,'U3.BAT'),
 'wrong UART destination':('W19',2,'U1.TX'),
 'Hall ground omitted':('W28',2,'UNCONNECTED'),
 'wrong switch contact':('W21',2,'S1.NO'),
 'diode reversed':('W16',2,'D2.K'),
 }
 for name,(wid,index,value) in mutations.items():
  bad=copy.deepcopy(data);next(w for w in bad['wires']if w[0]==wid)[index]=value
  try:check(bad)
  except AssertionError:pass
  else:raise AssertionError('Failed to reject '+name)
 with(P/'wire_list.csv').open('w',newline='')as f:
  out=csv.writer(f);out.writerow(['Wire','From','To','AWG / lead','Assembly note']);out.writerows(data['wires'])
 print(f'PASS: {counts[0]} conductors/coax, {counts[1]} isolated nets; rejected all {len(mutations)} injected wiring errors.')
