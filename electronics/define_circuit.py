"""Authoritative M5 component pin/net/placement data. Units are millimetres."""
import json,pathlib
P=pathlib.Path(__file__).resolve().parent
components=[]
def comp(ref,mpn,fp,pins,x,y,rot=0,assembly='factory',lcsc=None,value=None,note=''):
 d={'ref':ref,'mpn':mpn,'value':value or mpn,'footprint':fp,'pins':{},'x':x,'y':y,'rotation':rot,'assembly':assembly,'lcsc':lcsc,'note':note}
 for num,v in pins.items():
  if isinstance(v,str):v=(v,'passive',str(num))
  d['pins'][str(num)]={'net':v[0],'type':v[1],'name':v[2]}
 components.append(d);return d
RFP='Resistor_SMD:R_0805_2012Metric'
CFP='Capacitor_SMD:C_0805_2012Metric'
def r(ref,val,a,b,x,y,rot=0,mpn=None,lcsc=None):return comp(ref,mpn or ('0805 '+val+' 1%'),RFP,{1:a,2:b},x,y,rot,lcsc=lcsc,value=val)
def cap(ref,val,a,b,x,y,rot=0,fp=CFP,mpn=None,lcsc=None):return comp(ref,mpn or ('0805 '+val+' X7R 25V'),fp,{1:a,2:b},x,y,rot,lcsc=lcsc,value=val)
def pin(n,t='input',name=None):return(n,t,name or n)
# Actual Seeed 14-pin numbering, component side, USB towards +X.
comp('MCU1','113991254','M5:XIAO_C6_THT',{
1:pin('CS_ADC','input','D0 / GPIO0'),2:pin('NTC_ADC','input','D1 / GPIO1'),3:pin('RUN','output','D2 / GPIO2'),
4:pin('CLOSE_OK','input','D3 / GPIO21'),5:pin('SDA','bidirectional','D4 / GPIO22'),6:pin('SCL','output','D5 / GPIO23'),
7:pin('PH','output','D6 / GPIO16'),8:pin('FAULT_N','input','D7 / GPIO17'),9:pin('ENC_B','input','D8 / GPIO19'),
10:pin('OPEN_OK','input','D9 / GPIO20'),11:pin('ENC_A','input','D10 / GPIO18'),12:pin('3V3','power_out','3V3_OUT'),
13:pin('GND','power_in','GND'),14:pin('MCU5','power_in','5V / VBUS')},17,35,assembly='hand',note='External U.FL antenna selected in firmware; USB programming with 12V unplugged.')
# Pololu board power pads use direct external pigtails, never signal-header motor current.
comp('DRV1','4035','M5:Pololu4035',{
1:pin(None,'power_out','VM unused'),2:pin('GND','power_in','GND logic'),3:pin('EN_HW','input','EN'),4:pin('PH','input','PH'),
5:pin('GND','input','PMODE'),6:pin('5V','input','SLEEP'),7:pin('VREF','input','VREF'),
8:pin(None,'passive','VIN direct pigtail'),9:pin(None,'passive','GND power direct pigtail'),
10:pin(None,'passive','OUT1 direct motor wire'),11:pin(None,'passive','OUT2 direct motor wire'),
12:pin('GND','input','IMODE'),13:pin('FAULT_N','open_collector','FAULT'),14:pin('CS','output','CS')},45,10,assembly='hand',note='Only signal and low-current supply-tap pins installed. Main power/motor wires solder directly to carrier.')
comp('U1','R-78E5.0-0.5','M5:RECOM_R78E',{1:pin('12V_FUSED','power_in','VIN'),2:pin('GND','power_in','GND'),3:pin('5V','power_out','5V')},14,12,assembly='hand')
comp('U2','74LVC1G157GV,125','Package_TO_SOT_SMD:SOT-23-6',{1:pin('CLOSE_RET'),2:pin('GND','power_in'),3:pin('OPEN_RET'),4:pin('LIMIT_SELECTED','output'),5:pin('3V3','power_in'),6:pin('PH')},48,28,lcsc='C503437')
comp('U3','SN74LVC1G11DBVR','Package_TO_SOT_SMD:SOT-23-6',{1:pin('RUN'),2:pin('GND','power_in'),3:pin('STOP_OK'),4:pin('EN_HW','output'),5:pin('3V3','power_in'),6:pin('LIMIT_SELECTED')},57,28,lcsc='C22046')
comp('U4','MCP6002T-I/SN','Package_SO:SOIC-8_3.9x4.9mm_P1.27mm',{1:pin('CS_BUF','output','OUTA'),2:pin('CS_BUF','input','INA-'),3:pin('CS_FILTER','input','INA+'),4:pin('GND','power_in','VSS'),5:pin('NTC_FILTER','input','INB+'),6:pin('NTC_BUF','input','INB-'),7:pin('NTC_BUF','output','OUTB'),8:pin('3V3','power_in','VDD')},40,37,lcsc='C7377')
comp('U5','PCA9534PW,118','Package_SO:TSSOP-16_4.4x5mm_P0.65mm',{1:pin('GND','input','A0'),2:pin('GND','input','A1'),3:pin('GND','input','A2'),4:pin('CMD_OPEN','input','P0'),5:pin('CMD_CLOSE','input','P1'),6:pin('STOP_OK','input','P2'),7:pin('EN_HW','input','P3'),8:pin('GND','power_in','VSS'),9:pin('GND','input','P4'),10:pin('GND','input','P5'),11:pin('GND','input','P6'),12:pin('GND','input','P7'),13:pin(None,'open_collector','INT unused'),14:pin('SCL','input'),15:pin('SDA','bidirectional'),16:pin('3V3','power_in','VDD')},67,37,lcsc='C161197')
# Dual Schmitt buffers accept 5 V and have Ioff; input/wet-loop isolation from unpowered 3V3.
comp('U6','SN74LVC2G17DCKR','Package_TO_SOT_SMD:SOT-363_SC-70-6',{1:pin('OPEN_RET'),2:pin('GND','power_in'),3:pin('CLOSE_RET'),4:pin('CLOSE_OK','output'),5:pin('3V3','power_in'),6:pin('OPEN_OK','output')},47,20,lcsc='C50714')
comp('U7','SN74LVC2G17DCKR','Package_TO_SOT_SMD:SOT-363_SC-70-6',{1:pin('ENC_A_FILTER'),2:pin('GND','power_in'),3:pin('ENC_B_FILTER'),4:pin('ENC_B','output'),5:pin('3V3','power_in'),6:pin('ENC_A','output')},75,17,lcsc='C50714')
# Precision driver VREF is independent of the switching module's typical-only accuracy specification.
comp('U8','TL431BIDBZR','Package_TO_SOT_SMD:SOT-23',{1:pin('VREF','passive','CATHODE'),2:pin('VREF_FB','input','REF'),3:pin('GND','power_in','ANODE')},33,21,lcsc='C41283')
r('R1','3.9k','RUN','GND',39,27,lcsc='C17614')
r('R2','3.9k','PH','GND',40,23,lcsc='C17614')
r('R3','3.9k','EN_HW','GND',60,24,lcsc='C17614')
r('R4','1M','CS','CS_FILTER',35,31,lcsc='C17514')
r('R5','1M','CS_FILTER','GND',35,34,lcsc='C17514')
r('R6','220','CS_BUF','CS_ADC',34,39,lcsc='C17557')
r('R7','10k','3V3','NTC_FILTER',43,44,lcsc='C17414')
r('R8','220','NTC_BUF','NTC_ADC',34,43,lcsc='C17557')
r('R9','10k','3V3','FAULT_N',42,20,lcsc='C17414')
r('R10','3.9k','OPEN_RET','GND',52,20,lcsc='C17614')
r('R11','3.9k','CLOSE_RET','GND',57,20,lcsc='C17614')
r('R12','220','STOP_OK','GND',59,37,lcsc='C17557')
r('R13','3.9k','CMD_OPEN','GND',60,42,lcsc='C17614')
r('R14','3.9k','CMD_CLOSE','GND',60,45,lcsc='C17614')
r('R15','4.7k','3V3','SDA',70,43,lcsc='C17673')
r('R16','4.7k','3V3','SCL',75,43,lcsc='C17673')
r('R17','2.2k','5V','ENC_A_RAW',67,15,lcsc='C17520')
r('R18','2.2k','5V','ENC_B_RAW',67,18,lcsc='C17520')
r('R19','1k','ENC_A_RAW','ENC_A_FILTER',70,21,lcsc='C17513')
r('R20','1k','ENC_B_RAW','ENC_B_FILTER',75,21,lcsc='C17513')
r('R21','1k','12V_FUSED','VREF',28,18,lcsc='C17513')
r('R22','390','VREF','VREF_FB',28,22,mpn='RT0805BRD07390RL',lcsc='C865445')
r('R23','1k','VREF_FB','GND',28,26,mpn='RT0805BRD071KL',lcsc='C110774')
r('R24','10k','CS','GND',57,41,lcsc='C17414')
# Bulk and TVS remain direct-wired to the driver outside this low-current PCB power tap.
cap('C1','10uF','12V_FUSED','GND',8,16,fp='Capacitor_SMD:C_1210_3225Metric',mpn='CL32B106KBJNNNE',lcsc='C138687')
cap('C2','22uF','5V','GND',21,14,fp='Capacitor_SMD:C_1206_3216Metric',mpn='CL31A226KAHNNNE',lcsc='C12891')
cap('C3','10uF','MCU5','GND',24,28,fp='Capacitor_SMD:C_0805_2012Metric',mpn='CL21A106KAYNNNE',lcsc='C15850')
for ref,x,y in [('C4',48,24),('C5',57,32),('C6',44,33),('C9',67,31),('C10',45,16),('C11',77,13)]:cap(ref,'100nF','3V3','GND',x,y,mpn='CC0805KRX7R9BB104',lcsc='C49678')
cap('C7','100nF','CS_FILTER','GND',31,34,mpn='CC0805KRX7R9BB104',lcsc='C49678')
cap('C8','100nF','NTC_FILTER','GND',47,44,mpn='CC0805KRX7R9BB104',lcsc='C49678')
cap('C12','1nF','ENC_A_FILTER','GND',70,25,mpn='CL21B102KBCNNNC',lcsc='C46653')
cap('C14','100nF','5V','GND',24,12,mpn='CC0805KRX7R9BB104',lcsc='C49678')
cap('C13','1nF','ENC_B_FILTER','GND',75,25,mpn='CL21B102KBCNNNC',lcsc='C46653')
comp('D1','SS14','Diode_SMD:D_SMA',{1:pin('MCU5','passive','K'),2:pin('5V','passive','A')},23,21,lcsc='C2480')
comp('D3','SS14','Diode_SMD:D_SMA',{1:pin('STOP_OK','passive','K'),2:pin('FAULT_N','passive','A')},76,41,lcsc='C2480',note='STOP falling edge also pulls existing FAULT GPIO low for latched interrupt.')
# All field signals are screw terminals. Exact housing/MPNs finalized with the sourcing pass.
for ref,nets,x,y,rot in [
 ('J1',['12V_IN','GND'],5,7,0),('J2',['5V','OPEN_RET','5V','CLOSE_RET'],59,5,0),
 ('J3',['3V3','CMD_OPEN','CMD_CLOSE'],54,48,180),('J4',['3V3','STOP_OK'],72,48,180),
 ('J5',['NTC_FILTER','GND'],44,48,180),('J6',['5V','GND','ENC_A_RAW','ENC_B_RAW'],83,5,90)]:
 comp(ref,('TB0011-350-03GR' if len(nets)==3 else 'TB0011-350-02GR'+(' x2 interlocked' if len(nets)==4 else '')),'M5:Terminal_'+str(len(nets)),{i+1:pin(net,'passive',net) for i,net in enumerate(nets)},x,y,rot,assembly='hand')
comp('F1','0467.500NR','Fuse:Fuse_0603_1608Metric',{1:'12V_IN',2:'12V_FUSED'},6,12,lcsc='C206990',value='500mA / 32V')
comp('D2','SMBJ15A-13-F','Diode_SMD:D_SMB',{1:pin('12V_FUSED','passive','K'),2:pin('GND','passive','A')},8,21,lcsc='C135046')
for ref,x,y in [('H1',33,5),('H2',80,35)]:comp(ref,'M3 mounting hole','MountingHole:MountingHole_3.2mm_M3',{},x,y,assembly='mechanical')

# Reviewed placement: keep complete stock-module envelopes free of SMT parts.
placement={
'MCU1':(17,36,0),'DRV1':(45,11,0),'U1':(17,8,0),
'U2':(60,28,0),'U3':(70,28,0),'U4':(48,36,0),'U5':(84,36,0),'U6':(59,19,0),'U7':(84,17,0),'U8':(32,18,0),
'R1':(40,26,0),'R2':(45,26,0),'R3':(76,28,0),'R4':(40,30,0),'R5':(40,34,0),'R6':(36,39,0),'R7':(45,42,0),'R8':(36,42,0),'R9':(51,24,0),
'R10':(65,18,0),'R11':(70,18,0),'R12':(76,36,0),'R13':(68,40,0),'R14':(68,43,0),'R15':(91,35,0),'R16':(91,39,0),
'R17':(76,16,0),'R18':(76,19,0),'R19':(80,22,0),'R20':(87,22,0),'R21':(28,13,0),'R22':(28,18,0),'R23':(28,22,0),'R24':(57,41,0),
'C1':(6,17,0),'C2':(26,7,0),'C3':(32,29,0),'C4':(60,24,0),'C5':(70,24,0),'C6':(53,32,0),'C7':(36,34,0),'C8':(50,42,0),'C9':(84,31,0),'C10':(59,15,0),'C11':(84,13,0),'C12':(80,26,0),'C13':(87,26,0),'C14':(26,10,0),
'D1':(21,22,0),'D2':(7,23,0),'D3':(76,41,0),'F1':(5,12,0),
'J1':(5,6,0),'J2':(62,5,0),'J3':(62,49,180),'J4':(80,49,180),'J5':(41,49,180),'J6':(95,18,270),
'H1':(32,5,0),'H2':(95,46,0)}
for c in components:
 c['x'],c['y'],c['rotation']=placement[c['ref']]
 if c['ref'].startswith('R') and c['ref'] not in ('R22','R23'):
  c['mpn']={'3.9k':'0805W8F3901T5E','1M':'0805W8F1004T5E','220':'0805W8F2200T5E','10k':'0805W8F1002T5E','4.7k':'0805W8F4701T5E','2.2k':'0805W8F2201T5E','1k':'0805W8F1001T5E'}[c['value']]
# Off-carrier pigtails are documented separately; no fictional PCB pads.
for c in components:
 if c['ref']=='DRV1':
  c['offboard_pins']={n:c['pins'].pop(n) for n in ['1','8','9','10','11']}
# Explicit electrical sources, including power through passive fuse/diode.
for c in components:
 if c['ref']=='J1':
  for p in c['pins'].values():p['type']='power_out'
 if c['ref']=='F1':c['pins']['2']['type']='power_out'
 if c['ref']=='D1':c['pins']['1']['type']='power_out'

gpio={'CS_ADC':0,'NTC_ADC':1,'RUN':2,'PH':16,'FAULT_N':17,'ENC_A':18,'ENC_B':19,'OPEN_OK':20,'CLOSE_OK':21,'SDA':22,'SCL':23}
data={'revision':'M5.0','board_mm':[100,55], 'gpio':gpio,'components':components,
 'limit_return_to_gpio':'SN74LVC2G17DCKR','digital_interfaces_5v_tolerant_ioff':True,
 'power':{'regulator_5v_a':0.5,'v5_max':5.25,'v12_min':11.15,'logic_5v_budget_a':0.40,'buck_efficiency_floor':0.75,'input_quiescent_a':0.010,'motor_chop_nominal_a':3.46805/(.000450/(1/2490+1/10000+1/2000000)),'chop_bound_fraction':0.12},
 'encoder':{'optional':True,'supply_v':5,'supply_max_ma':25,'output':'two quadrature channels, 0-5V push-pull or NPN open collector','max_ab_cycles_hz':5000,'default_enabled':False},
 'pca9534':{'address':32,'input_mask':255,'bits':{'CMD_OPEN':0,'CMD_CLOSE':1,'STOP_OK':2,'EN_HW':3}},
 'hardware_enable':'RUN AND STOP_OK AND (PH ? CLOSE_RET : OPEN_RET)',
 'motor_power_route':'Direct 16 AWG soldered driver pigtails; PCB J1 is a fused low-current supply tap only.'}
(P/'circuit.json').write_text(json.dumps(data,indent=2)+'\n')
print(len(components),'components')
