"""QT Py RP2040 pin adapter. All non-MCU nodes are level-converted in hardware."""
import math
CS_VOLTS_PER_AMP=1.1/(1+2490/2000000)/2

def ntc_c(raw):
    ratio=raw/65535
    if not .01<ratio<.99:raise ValueError('NTC open/short or outside measurable range')
    resistance=10000*ratio/(1-ratio)
    return 1/(1/298.15+math.log(resistance/10000)/3977)-273.15

class BoardIO:
    def __init__(self):
        import board, digitalio, analogio, keypad
        self.run_pin=digitalio.DigitalInOut(board.TX);self.run_pin.switch_to_output(value=False)
        self.ph_pin=digitalio.DigitalInOut(board.RX);self.ph_pin.switch_to_output(value=False)
        self.fault_pin=digitalio.DigitalInOut(board.SCK);self.fault_pin.switch_to_input()
        self.cs=analogio.AnalogIn(board.A0);self.temp=analogio.AnalogIn(board.A3)
        # Background scans capture maintained contact transitions between main-loop ticks.
        self.keys=keypad.Keys((board.A1,board.A2,board.SDA,board.SCL),value_when_pressed=True,pull=False,interval=.001,max_events=64,debounce_threshold=1)
        self.levels=[False]*4
        self.keys.reset()
    def sample(self):
        edges=[False,False]
        while True:
            e=self.keys.events.get()
            if e is None:break
            self.levels[e.key_number]=e.pressed
            if e.key_number>=2 and e.released:edges[e.key_number-2]=True
        raw=sum(self.cs.value for _ in range(8))//8
        valid=not self.keys.events.overflowed and raw<64000
        try:temp=ntc_c(self.temp.value)
        except (ValueError,OverflowError):temp=0.;valid=False
        amps=raw*self.cs.reference_voltage/65535/CS_VOLTS_PER_AMP
        return dict(open_cmd=self.levels[0],close_cmd=self.levels[1],open_nc=self.levels[2],close_nc=self.levels[3],open_edge=edges[0],close_edge=edges[1],amps=amps,board_c=temp,sensor_ok=valid,driver_ok=self.fault_pin.value)
    def apply(self,output):
        # Remove enable before every direction change; direction is set only while disabled.
        if not output['run']:
            self.run_pin.value=False
            self.ph_pin.value=output['direction']=='open'
        else:
            desired=output['direction']=='open'
            if self.ph_pin.value!=desired:self.run_pin.value=False;self.ph_pin.value=desired
            self.run_pin.value=True
    def stop(self):self.run_pin.value=False;self.ph_pin.value=False
