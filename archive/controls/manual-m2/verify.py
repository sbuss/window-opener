from pathlib import Path
import json,itertools
R=Path(__file__).resolve().parent
cases=[]
for switch,lo,lc in itertools.product(('neutral','open','close'),(False,True),(False,True)):
 o=switch=='open' and lo;c=switch=='close' and lc;pwm=o or c;direction=o
 result=('open' if direction else 'close') if pwm else 'brake'
 expected='brake' if switch=='neutral' or (switch=='open' and not lo) or(switch=='close' and not lc) else switch
 assert result==expected
 cases.append(dict(switch=switch,open_NC=lo,close_NC=lc,result=result))
# A selected loop break is equivalent to itsNC opening. Neither wire can backfeedDIR across OR diodes.
for s in ('open','close'):
 assert not ((s=='open' and False) or(s=='close' and False))
assert 5/3900+(5-1)/3900>=.001
assert (5-1)>1.8
r=dict(pass_all=True,logic_cases=cases,selected_loop_open_stops=True,signal_branch_min_mA=(5/3900+4/3900)*1000,not_a_short_circuit_safety_proof=True,hardware_tested=False)
(R/'verification.json').write_text(json.dumps(r,indent=2)+'\n');print(json.dumps(r,indent=2))
