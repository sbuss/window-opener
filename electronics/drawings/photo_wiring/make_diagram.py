"""Photo wiring sheets. Photos are embedded unchanged; wires are vector paths.

Electrical endpoints come from connections.json, never from generated pixels.
Every wire is drawn exactly once. Pin anchors use manufacturer photo coordinates.
"""
from pathlib import Path
import csv, hashlib, json, subprocess
from reportlab.pdfgen import canvas
from reportlab.lib.colors import HexColor
from PIL import Image
from verify_connections import check
P=Path(__file__).resolve().parent;D=P.parent;OUT=D/'output/pdf'
DATA=json.loads((P/'connections.json').read_text());check(DATA)
WIRES={w[0]:w for w in DATA['wires']}
W,H=1600,1100
PINS={
 'feather':{'USB':(435,229),'3V':(240,537),'GND':(318,537),'TX':(740,537),'RX':(702,537),'D9':(628,229),'RF':(782,313)},
 'smc':{'VIN':(1144,602),'PGND':(1144,264),'OUTA':(1144,376),'OUTB':(1144,489),'TX':(28,350),'RX':(28,407),'SGND':(28,520),'A1':(256,636),'A2':(313,636)},
 'reg':{'VIN':(397,418),'GND':(397,537),'VOUT':(397,657)},
 'hall':{'DOUT':(550,319),'AOUT':(534,340),'GND':(520,362),'VCC':(505,383)}
}
PHOTOS={
 'feather':('feather.jpg',(85,207,885,562)),
 'smc':('smc-top.jpg',(0,0,1200,668)),
 'reg':('regulator-pinout.jpg',(333,119,1172,955)),
 'hall':('hall.jpg',(0,0,677,508))
}
C={'red':'#c51d25','black':'#202020','gold':'#b77900','purple':'#7b2cbf','blue':'#1764b7','green':'#18753b','orange':'#cc6500','brown':'#845411','gray':'#737373'}
AUDIT=[];ALL=[];TEXT_BOXES=[];PHOTO_INSTANCES=[];SHEET_ANCHORS=[]
class Sheet:
 def __init__(self,c,page):self.c=c;self.page=page;self.anchors={};self.paths=[]
 def text(self,x,y,t,size=18,bold=False,align='left',color='black'):
  from reportlab.pdfbase.pdfmetrics import stringWidth
  f='Helvetica-Bold'if bold else'Helvetica';self.c.setFont(f,size);self.c.setFillColor(HexColor(C.get(color,color)))
  tw=stringWidth(t,f,size);xx=x-tw/2 if align=='center'else x-tw if align=='right'else x
  assert 15<=xx and xx+tw<=W-15,(self.page,t,xx,tw)
  self.c.drawString(xx,H-y-size*.75,t);TEXT_BOXES.append([self.page,t,xx,y,tw,size])
 def line(self,pts,color='black',width=2,halo=False):
  p=self.c.beginPath();p.moveTo(pts[0][0],H-pts[0][1])
  for x,y in pts[1:]:p.lineTo(x,H-y)
  if halo:self.c.setStrokeColorRGB(1,1,1);self.c.setLineWidth(width+6);self.c.drawPath(p)
  self.c.setStrokeColor(HexColor(C.get(color,color)));self.c.setLineWidth(width);self.c.drawPath(p)
 def rect(self,x,y,w,h):self.c.setStrokeColorRGB(0,0,0);self.c.setLineWidth(1.2);self.c.rect(x,H-y-h,w,h)
 def mark(self,pt,color='black',fill=False):
  self.c.setStrokeColor(HexColor(C.get(color,color)));self.c.setFillColor(HexColor(C.get(color,color))if fill else HexColor('#ffffff'));self.c.setLineWidth(1.5);self.c.circle(pt[0],H-pt[1],4.5,stroke=1,fill=1)
 def photo(self,kind,ref,x,y,w):
  name,(l,t,r,b)=PHOTOS[kind];iw,ih=Image.open(D/'photos'/name).size;sc=w/(r-l);h=(b-t)*sc
  self.c.saveState();p=self.c.beginPath();p.rect(x,H-y-h,w,h);self.c.clipPath(p,stroke=0)
  self.c.drawImage(str(D/'photos'/name),x-l*sc,H-y-(ih-t)*sc,iw*sc,ih*sc);self.c.restoreState()
  for pin,(u,v)in PINS[kind].items():self.anchors[ref+'.'+pin]=(x+(u-l)*sc,y+(v-t)*sc)
  PHOTO_INSTANCES.append({'page':self.page,'ref':ref,'kind':kind,'crop':[l,t,r,b],'x':x,'y':y,'scale':sc})
  return h
 def anchor(self,name,x,y):self.anchors[name]=(x,y)
 def port(self,name,x,y,title):
  self.anchor(name,x,y);self.mark((x,y),fill=True);self.text(x+13,y-29,title,15,True)
 def wire(self,wid,via=(),color='black',label=None,ends=None):
  row=WIRES[wid];_,a,b,*_=row
  ap,bp=ends if ends else(self.anchors[a],self.anchors[b])
  pts=[ap,*via,bp]
  assert all(15<=x<=W-15 and 145<=y<=900 for x,y in pts),(wid,pts)
  assert all(abs(x1-x2)<.02 or abs(y1-y2)<.02 for(x1,y1),(x2,y2)in zip(pts,pts[1:])),(wid,pts)
  width=3.2 if wid in ['W01','W02','W03','W04','W05','W08','W09','W10','W14','W15']else 2.5
  self.line(pts,color,width,True);self.mark(ap,color);self.mark(bp,color)
  if label:self.text(*label,wid,14,True,color=color)
  self.paths.append((wid,pts));ALL.append(wid);AUDIT.append({'page':self.page,'wire':wid,'from':a,'to':b,'path':pts,'color':color})
 def pinlabel(self,pin,dx,dy,title,color='black'):
  x,y=self.anchors[pin]
  from reportlab.pdfbase.pdfmetrics import stringWidth
  tx,ty=x+dx,y+dy;tw=stringWidth(title,'Helvetica-Bold',15)
  self.c.setFillColorRGB(1,1,1);self.c.rect(tx-2,H-ty-16,tw+4,18,fill=1,stroke=0)
  self.text(tx,ty,title,15,True,color=color)
 def head(self,title,subtitle):
  self.text(40,28,'TRANSOM OPENER / PHOTO WIRING',20,True);self.text(1560,28,f'T21 / {self.page} OF 4',16,True,'right')
  self.line([(40,60),(1560,60)],width=.8);self.text(40,78,title,31,True);self.text(40,121,subtitle,17)
 def notes(self,items):
  self.line([(40,925),(1560,925)],width=.8)
  for i,t in enumerate(items):self.text(40,944+i*29,t,17)
  self.text(40,1072,'Original board photos; same boards repeated across sheets. G0 ports are the SAME insulated ground splice.',14)
  self.text(1560,1072,'2026-12-01',14,align='right')

def sheet1(s):
 s.head('1. Motor power and input harness','Unplug the factory 12 V adapter. Input contact numbers below are a wiring list, not a connector-face drawing.')
 s.text(750,190,'U1  Pololu 1364 SMC G2 24v12',21,True);s.photo('smc','U1',750,250,500)
 s.rect(45,205,200,220);s.text(60,220,'J1  KPJX-CM-4S',18,True)
 for p,y in [('1',250),('4',290),('2',350),('3',390)]:s.anchor('J1.'+p,245,y);s.text(65,y-9,'Contact '+p,17)
 s.anchor('JR',285,290);s.mark((285,290),fill=True)
 s.anchor('F1.IN',350,290);s.anchor('F1.OUT',450,290);s.rect(350,275,100,30);s.line([(350,290),(365,290),(380,282),(395,298),(410,282),(425,290),(450,290)],width=1);s.text(400,224,'F1 / 5 A',20,True,'center')
 s.text(350,320,'0287005.U',16);s.text(350,343,'FHAC holder',16)
 s.anchor('JP',1220,650);s.mark((1220,650),fill=True)
 s.port('JG',285,720,'');s.text(160,775,'G0 / COMMON GROUND',17,True)
 s.wire('W01',[(285,250)],'red',(248,219));s.wire('W02',color='red',label=(247,309));s.wire('W03',color='red',label=(294,270))
 s.wire('W04',[(570,290),(570,650)],'red',(700,627))
 vx,vy=s.anchors['U1.VIN'];s.wire('W05',[(1330,650),(1330,vy)],'red',(1253,566));s.pinlabel('U1.VIN',-60,-10,'VIN','red')
 gx,gy=s.anchors['U1.PGND'];s.wire('W10',color='black',ends=((1430,gy),(gx,gy)),label=(1325,gy-23));s.port('G0power',1430,gy,'G0');s.pinlabel('U1.PGND',-63,-8,'GND')
 s.wire('W08',[(310,350),(310,720)],label=(316,480));s.wire('W09',[(270,390),(270,720)],label=(204,615))
 s.anchor('D1.A',1220,735);s.anchor('D1.B',1220,815);s.rect(1205,752,30,45)
 s.line([(1220,735),(1220,752)]);s.line([(1220,797),(1220,815)])
 s.wire('W06',color='red',label=(1235,686));s.wire('W11',ends=((1410,815),(1220,815)),label=(1310,792));s.port('G0tvs',1410,815,'G0')
 s.text(980,754,'D1  1.5KE18CA',18,True);s.text(980,783,'Bidirectional TVS',16)
 s.text(890,672,'JP / FUSED +12 V',17,True);s.text(890,697,'W07 continues to U2 on sheet 2.',16)
 s.anchor('M1.A',1440,425);s.anchor('M1.B',1440,480)
 s.c.setStrokeColorRGB(0,0,0);s.c.circle(1490,H-451,45);s.line([(1440,425),(1460,425)]);s.line([(1440,480),(1460,480)]);s.text(1490,439,'M',25,True,'center');s.text(1490,515,'MOTOR',17,True,'center')
 ax,ay=s.anchors['U1.OUTA'];bx,by=s.anchors['U1.OUTB']
 s.wire('W14',[(1380,ay),(1380,425)],'blue',(1293,ay-22));s.wire('W15',[(1405,by),(1405,480)],'green',(1293,by+9))
 s.pinlabel('U1.OUTA',-70,-10,'OUTA','blue');s.pinlabel('U1.OUTB',-70,-9,'OUTB','green')
 s.notes(['G0 connects J1 contacts 2 + 3, SMC power GND, TVS, regulator GND, Feather GND and Hall GND.',
 'JP is the fused +12 V junction. D1 is across VIN and GND; it is never in series with a motor lead.',
 'Use 16 AWG for motor/power leads. Confirm connector contact IDs and 12 V polarity before connecting boards.',
 'SMC photo omits its supplied connectors: use the matching blue screw-terminal positions, not small signal pins.'])

def sheet2(s):
 s.head('2. Feather power and antenna','The external adapter is the only 12 V source. No battery is fitted to the Feather.')
 s.text(280,212,'U2  Pololu 2858 / D24V22F5',21,True);s.photo('reg','U2',300,300,230)
 s.text(900,190,'U3  Adafruit 5885 / ESP32-S3 Feather',21,True);s.photo('feather','U3',900,350,550)
 s.port('JP',100,345,'JP / +12 V FUSED');s.port('JG',100,425,'G0')
 vx,vy=s.anchors['U2.VIN'];gx,gy=s.anchors['U2.GND'];ox,oy=s.anchors['U2.VOUT']
 s.wire('W07',[(250,345),(250,vy)],'red',(265,vy-24));s.wire('W12',[(180,425),(180,gy)],label=(220,gy+12))
 s.pinlabel('U2.VIN',14,-10,'VIN','red');s.pinlabel('U2.GND',14,-9,'GND');s.pinlabel('U2.VOUT',14,-9,'VOUT','gold')
 s.anchor('D2.A',450,730);s.anchor('D2.K',550,730)
 s.rect(468,717,64,26);s.c.setFillColor(HexColor('#333333'));s.c.rect(468,H-743,64,26,fill=1,stroke=0)
 s.c.setFillColor(HexColor('#cccccc'));s.c.rect(520,H-743,7,26,fill=1,stroke=0)
 s.line([(450,730),(468,730)]);s.line([(532,730),(550,730)])
 s.text(500,658,'D2  1N5819',19,True,'center');s.text(500,685,'Band faces Feather >',16,True,'center')
 s.anchor('J2.IN',680,730);s.anchor('J2.OUT',780,730);s.rect(695,712,30,36);s.rect(735,712,30,36)
 s.line([(680,730),(780,730)],'gold',2);s.text(730,785,'J2 / 5V SERVICE',19,True,'center')
 s.text(730,813,'One matched contact only;',16,align='center');s.text(730,836,'insulate the unused leads.',16,align='center')
 s.wire('W16',[(230,oy),(230,730)],'gold',(280,704));s.wire('W17',color='gold',label=(590,705))
 ux,uy=s.anchors['U3.USB'];s.wire('W18',[(835,730),(835,230),(ux,230)],'gold',(848,620));s.pinlabel('U3.USB',14,-40,'USB / 5V','gold')
 fgx,fgy=s.anchors['U3.GND'];s.wire('W13',[(fgx,760)],ends=((1080,760),(fgx,fgy)),label=(1087,673));s.port('G0feather',1080,760,'G0');s.pinlabel('U3.GND',13,11,'GND')
 s.anchor('ANT.RF',1510,230);rx,ry=s.anchors['U3.RF'];s.wire('W29',[(1450,ry),(1450,230)],color='gray',label=(1460,331))
 s.rect(1500,175,60,120);s.text(1530,316,'ANT',17,True,'center');s.text(1260,178,'Factory w.FL / MHF3 coax',16)
 s.text(300,566,'EN and PG are unused.',16);s.text(1130,685,'BAT / EN unused.',16);s.text(1130,710,'3V sensor lead: sheet 4.',16)
 s.notes(['Use short 22 AWG pigtails for regulator/Feather power. Feather 5 V goes ONLY to its USB/5V pad.',
 'D2 banded cathode goes toward J2 and Feather. Ground W13 remains connected when J2 is unplugged.',
 'Unplug wall power and disconnect J2 before computer USB. Also USB-power U1 or unplug its UART harness.',
 'Verify regulator output is 5 V nominal before connecting Feather. Snap the antenna coax on; do not solder it.'])

def switch(s,ref,x,title):
 s.rect(x-45,725,150,48);s.text(x+30,665,title,20,True,'center');s.text(x+30,695,'D2HW-C222M',15,align='center')
 s.anchor(ref+'.NC',x,820);s.anchor(ref+'.COM',x+50,820)
 s.line([(x,820),(x,750)],'red');s.line([(x+50,820),(x+50,750)])
 s.mark((x,750));s.mark((x+50,750));s.line([(x,750),(x+50,750)])
 s.text(x+7,780,'NC',12,True);s.text(x+7,798,'RED',12)
 s.text(x+57,780,'COM',12,True);s.text(x+57,798,'BLACK',12)

def sheet3(s):
 s.head('3. UART and endpoint switches','U1 and U3 are the same boards as sheets 1-2. Their power wiring remains connected as shown there.')
 s.text(100,215,'U3  Feather',22,True);s.photo('feather','U3',100,280,600)
 s.text(950,215,'U1  Motor controller',22,True);s.photo('smc','U1',950,280,500)
 fx,fy=s.anchors['U3.TX'];sx,sy=s.anchors['U1.RX'];s.wire('W19',[(750,fy),(750,sy)],'purple',(773,sy+14))
 tx,ty=s.anchors['U1.TX'];frx,fry=s.anchors['U3.RX'];s.wire('W20',[(710,ty),(710,595),(frx,595)],'blue',(775,ty-25))
 s.pinlabel('U3.TX',17,14,'TX / GPIO39','purple');s.pinlabel('U3.RX',-112,14,'RX / GPIO38','blue')
 s.pinlabel('U1.TX',18,-15,'TX','blue');s.pinlabel('U1.RX',18,7,'RX / SDA','purple')
 switch(s,'S1',1040,'OPEN LIMIT');switch(s,'S2',1310,'CLOSE LIMIT')
 a1x,a1y=s.anchors['U1.A1'];a2x,a2y=s.anchors['U1.A2']
 s.wire('W21',[(a1x,635),(975,635),(975,865),(1040,865)],'brown',(978,688))
 s.wire('W22',[(a2x,620),(1240,620),(1240,865),(1310,865)],'orange',(1160,598))
 s.pinlabel('U1.A1',-38,12,'A1','brown');s.pinlabel('U1.A2',13,12,'A2','orange')
 s.anchor('JS',1200,900);s.wire('W23',[(1090,875),(1200,875)],label=(1098,850));s.wire('W24',[(1360,900)],label=(1374,865))
 sgx,sgy=s.anchors['U1.SGND'];s.wire('W25',[(900,900),(900,sgy)],label=(844,730));s.mark((1200,900),fill=True);s.pinlabel('U1.SGND',17,2,'GND')
 s.text(65,675,'One wire crossing here:',16,True);s.text(65,700,'white gap = NOT connected.',16)
 s.notes(['W19 is TX -> RX. W20 is TX -> RX in the opposite direction. Do not use Feather DB instead of TX.',
 'The factory switch RED leads are NC and BLACK leads are COM. No NO terminals are present on this model.',
 'JS is an insulated splice joining the two black switch leads to one female-header GND pigtail (W25).',
 'Load the SMC settings, then test that OPEN trips A1 and CLOSE trips A2; the opposite direction must back away.'])

def sheet4(s):
 s.head('4. Hall pickup','This sheet has exactly three sensor wires. Feather GND W13 is already connected on sheet 2.')
 s.text(100,195,'U3  Feather',22,True);s.photo('feather','U3',100,280,650)
 s.text(900,370,'H1  Waveshare 9522',22,True);s.photo('hall','H1',900,420,440)
 vx,vy=s.anchors['U3.3V'];hvx,hvy=s.anchors['H1.VCC']
 s.wire('W26',[(vx,855),(1390,855),(1390,hvy)],'orange',(780,831));s.pinlabel('U3.3V',20,14,'3V / 3.3 V','orange');s.pinlabel('H1.VCC',22,21,'VCC','orange')
 dx,dy=s.anchors['U3.D9'];hdx,hdy=s.anchors['H1.DOUT'];s.wire('W27',[(1450,hdy),(1450,190),(dx,190)],'green',(1462,480));s.pinlabel('U3.D9',12,-41,'9 / D9 / GPIO9','green');s.pinlabel('H1.DOUT',40,-24,'DOUT','green')
 hgx,hgy=s.anchors['H1.GND'];s.wire('W28',color='black',ends=((hgx,hgy),(1490,hgy)),label=(1385,hgy-24));s.port('G0hall',1490,hgy,'G0');s.pinlabel('H1.GND',90,-15,'GND')
 ax,ay=s.anchors['H1.AOUT'];s.line([(ax-4,ay-4),(ax+4,ay+4)],'gray');s.line([(ax-4,ay+4),(ax+4,ay-4)],'gray')
 s.text(900,762,'AOUT (second pin): leave disconnected.',17)
 s.text(330,785,'3V and GND are separate pads and separate nets.',19,True)
 s.text(330,815,'Neither Feather 3V pad connects to G0.',19,True,'left','orange')
 s.notes(['W26: Feather 3V -> Hall VCC. W27: Hall DOUT -> Feather D9. W28: Hall GND -> the common G0 splice.',
 'The sensor pin order in this photo is DOUT, AOUT, GND, VCC. Use its printed labels if your received board differs.',
 'Keep Hall leads clear of the spring/pulley. Restrain female pigtails and leave slack before the Feather solder pads.',
 'With power off, inspect every wire ID and check for shorts. Then adjust H1 threshold and verify eight pulses per turn.'])

SHEETS=[sheet1,sheet2,sheet3,sheet4]
def build(path,overview=False,audit=True):
 global ALL,AUDIT,TEXT_BOXES,PHOTO_INSTANCES,SHEET_ANCHORS
 ALL=[];AUDIT=[];TEXT_BOXES=[];PHOTO_INSTANCES=[];SHEET_ANCHORS=[]
 c=canvas.Canvas(str(path),pagesize=(1600,1100)if overview else(800,550));c.setTitle('T21 photo wiring - checked assembly sheets')
 for i,fn in enumerate(SHEETS,1):
  c.saveState()
  if overview:
   # Four vector sheets in a two-by-two layout. No photo pixels are edited.
   col=(i-1)%2;row=(i-1)//2;c.translate(col*800,(1-row)*550);c.scale(.5,.5)
  else:c.scale(.5,.5)
  sh=Sheet(c,i);fn(sh)
  SHEET_ANCHORS.append({'page':i,'anchors':sh.anchors})
  for junction in ['JR','JP','JG','JS']:
   if junction in sh.anchors:sh.mark(sh.anchors[junction], 'red' if junction in ['JR','JP'] else 'black', True)
  c.restoreState()
  if not overview:c.showPage()
 c.save()
 assert sorted(ALL)==sorted(WIRES),'Every ledger wire must appear exactly once'
 if audit:
  receipt={'revision':DATA['revision'],'wire_count':len(ALL),'wire_paths':AUDIT,'photo_instances':PHOTO_INSTANCES,'sheet_anchors':SHEET_ANCHORS,'pin_anchors_source_pixels':PINS,'source_photo_sha256':{n:hashlib.sha256((D/'photos'/n).read_bytes()).hexdigest()for n,_ in PHOTOS.values()}}
  (P/'drawing_audit.json').write_text(json.dumps(receipt,indent=2)+'\n')
 return AUDIT
if __name__=='__main__':
 OUT.mkdir(exist_ok=True,parents=True)
 build(OUT/'T21-photo-wiring.pdf')
 build(OUT/'T21-photo-wiring-overview.pdf',True,False)
 subprocess.run(['pdftoppm','-scale-to','2400','-png',str(OUT/'T21-photo-wiring.pdf'),str(D/'T21-photo-wiring')],check=True)
 subprocess.run(['pdftoppm','-singlefile','-scale-to','4800','-png',str(OUT/'T21-photo-wiring-overview.pdf'),str(D/'T21-photo-wiring-overview')],check=True)
 print('Rendered four sheets and photo-wiring overview; all 29 ledger connections drawn exactly once.')
