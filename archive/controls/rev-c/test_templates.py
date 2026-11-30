"""Render actual YAML expressions with HA-shaped fixtures;not a running HA test."""
import unittest,types,math
from pathlib import Path
import yaml,jinja2
from policy import Sample,intent

R=Path(__file__).resolve().parent
DOC=yaml.safe_load((R/'home_assistant_package.yaml').read_text())


class States:
    def __init__(self,records):self.records=records
    def __call__(self,name):return self.records.get(name,{}).get('state','unavailable')
    def __getattr__(self,domain):
        records=self.records
        class Domain:
            def __getattr__(self,name):
                return types.SimpleNamespace(last_reported=records.get(domain+'.'+name,{}).get('time',0))
        return Domain()


def number(x):
    try:return math.isfinite(float(x))
    except (ValueError,TypeError):return False


def render(text,mode='Indoor temperature',position='closed',room=80,outdoor=60,age=0,**overrides):
    records={
      'input_select.transom_mode':dict(state=mode),
      'switch.transom_automatic':dict(state='on'),
      'binary_sensor.transom_ready':dict(state='on'),
      'binary_sensor.transom_fault':dict(state='off'),
      'input_boolean.transom_automatic_pending':dict(state='off'),
      'cover.sunroom_transom':dict(state=position),
      'schedule.transom_hours':dict(state='on'),
      'sensor.sunroom_temperature':dict(state=str(room),time=600-age,unit='°F'),
      'sensor.outdoor_temperature':dict(state=str(outdoor),time=600-age,unit='°F')}
    for k,v in overrides.items():records[k]=v
    states=States(records);env=jinja2.Environment(undefined=jinja2.StrictUndefined)
    env.globals.update(states=states,is_state=lambda k,v:states(k)==v,is_number=number,
        state_attr=lambda k,n:records.get(k,{}).get('unit') if n=='unit_of_measurement' else None,
        now=lambda:600,as_timestamp=lambda x,default=0:float(x) if number(x) else default)
    return env.from_string(text).render().strip()=='True'


class TemplateTests(unittest.TestCase):
    def test_temperature_matrix_matches_reference(self):
        for mode in ('Manual','Indoor temperature','Free cooling'):
            for room in (65,70,72,75,76,80,float('nan')):
                for outside in (50,55,60,77,79,85,86,float('nan')):
                    for pos in ('open','closed'):
                        desired=intent(mode,pos,600,Sample(room,600),Sample(outside,600))
                        for template,command in zip(DOC['template'][0]['binary_sensor'],('open','close')):
                            expected=desired==command and pos!=('open' if command=='open' else 'closed')
                            self.assertEqual(render(template['state'],mode,pos,room,outside),expected,
                                             (mode,pos,room,outside,command))

    def test_unavailable_and_stale_cannot_request(self):
        for template in DOC['template'][0]['binary_sensor']:
            for age in (180,181,600,-1):
                for pos in ('open','closed'):
                    self.assertFalse(render(template['state'],position=pos,age=age))
            self.assertFalse(render(template['state'],room='unavailable'))

    def test_manual_fault_pending_ready_gates(self):
        text=DOC['template'][0]['binary_sensor'][0]['state']
        for entity,value in [('switch.transom_automatic','off'),('binary_sensor.transom_ready','off'),
                             ('binary_sensor.transom_fault','on'),('binary_sensor.transom_fault','unavailable'),
                             ('input_boolean.transom_automatic_pending','on')]:
            self.assertFalse(render(text,**{entity:dict(state=value)}))

    def test_dispatch_raw_freshness_is_rechecked(self):
        dispatch=next(a for a in DOC['automation'] if a['id']=='transom_rev_c_dispatch')
        for branch in dispatch['actions'][0]['choose']:
            expr=branch['conditions'][1]['value_template']
            for age in (180,181,-1):self.assertFalse(render(expr,age=age))
        commands=[a['target']['entity_id'] for branch in dispatch['actions'][0]['choose']
                  for a in branch['sequence'] if a['action']=='button.press']
        self.assertEqual(commands,['button.transom_auto_open','button.transom_auto_close'])
        self.assertNotIn('cover.open_cover',(R/'home_assistant_package.yaml').read_text())

    def test_schedule_unknown_is_never_closed_by_default(self):
        for template in DOC['template'][0]['binary_sensor']:
            for pos in ('closed','open'):
                self.assertFalse(render(template['state'],mode='Schedule',position=pos,
                    **{'schedule.transom_hours':dict(state='unavailable')}))


if __name__=='__main__':unittest.main()
