"""Photo pad map: original manufacturer pixels with measured vector callouts.

The PDF clips photos without retouching them. Source-coordinate pad anchors
come from visible silkscreen/manufacturer pinout images in photos/.
"""
from pathlib import Path
import subprocess
from reportlab.pdfgen import canvas
from reportlab.lib.colors import HexColor
P=Path(__file__).resolve().parent
W,H=1600,1400
out=P/'output/pdf/T21-photo-connections.pdf'
c=canvas.Canvas(str(out),pagesize=(800,700));c.scale(.5,.5)
c.setTitle('T21 board photos and connection points')
def text(x,y,s,size=18,bold=False,align='left'):
 c.setFillColorRGB(0,0,0);c.setFont('Helvetica-Bold' if bold else 'Helvetica',size)
 if align=='right':c.drawRightString(x,H-y-size*.75,s)
 elif align=='center':c.drawCentredString(x,H-y-size*.75,s)
 else:c.drawString(x,H-y-size*.75,s)
def line(pts,color='#222222',width=1.6):
 c.setStrokeColor(HexColor(color));c.setLineWidth(width);p=c.beginPath();p.moveTo(pts[0],H-pts[1])
 for i in range(2,len(pts),2):p.lineTo(pts[i],H-pts[i+1])
 c.drawPath(p)
def photo(name,crop,x,y,w,h):
 from PIL import Image
 iw,ih=Image.open(P/'photos'/name).size
 l,t,r,b=crop;sx=w/(r-l);sy=h/(b-t)
 c.saveState();p=c.beginPath();p.rect(x,H-y-h,w,h);c.clipPath(p,stroke=0)
 c.drawImage(str(P/'photos'/name),x-l*sx,H-y-(ih-t)*sy,width=iw*sx,height=ih*sy)
 c.restoreState()
 return lambda u,v:(x+(u-l)*sx,y+(v-t)*sy)
anchors=[]
def call(mapper,source,route,label,tx,ty,align='left'):
 x,y=mapper(*source);anchors.append((label,source))
 line([x,y,*route]);c.setFillColorRGB(1,1,1);c.setStrokeColorRGB(0,0,0);c.circle(x,H-y,5,stroke=1,fill=1)
 text(tx,ty,label,18,True,align)
text(40,25,'TRANSOM OPENER',18,True);text(1560,25,'PHOTO CONNECTION GUIDE / T21',18,True,'right')
line([40,57,1560,57]);text(40,77,'Find the pads and terminals',34,True)
text(40,122,'Original manufacturer photos. Callout lines identify connection points; they are not wire routing.',19)
text(60,165,'U3  Adafruit 5885 Feather',23,True)
f=photo('feather.jpg',(85,207,885,562),90,240,610,271)
call(f,(435,229),[357,217], 'USB / 5V',357,193,'center')
call(f,(628,229),[504,217], '9 / D9',504,193,'center')
call(f,(240,537),[208,550,180,550], '3V',180,563,'center')
call(f,(318,537),[268,585], 'GND',268,598,'center')
call(f,(702,537),[560,550], 'RX',560,563,'center')
call(f,(740,537),[590,585,650,585], 'TX',650,598,'center')
text(60,642,'Solder six flexible leads; no pin headers.',18)
text(855,165,'U1  Pololu 1364 motor controller',23,True)
s=photo('smc-pinout.jpg',(424,82,1042,408),900,240,600,317)
for source,label in [((1011,199),'GND'),((1011,257),'OUTA'),((1011,313),'OUTB'),((1011,371),'VIN')]:
 x,y=s(*source);call(s,source,[1510,y],label,1520,y-8)
for source,label in [((435,242),'TX'),((435,272),'RX / SDA'),((435,331),'GND')]:
 x,y=s(*source);call(s,source,[850,y],label,837,y-8,'right')
call(s,(554,392),[1026,596,1000,596],'A1',1000,608,'center')
call(s,(584,392),[1055,625,1130,625],'A2',1130,637,'center')
text(855,681,'Manufacturer pad view; purchased board has headers',17)
text(855,702,'and blue screw terminals already soldered on.',17)
line([40,738,1560,738],width=.7)
text(60,758,'U2  Pololu 2858 / 5 V regulator',23,True)
r=photo('regulator-pinout.jpg',(333,119,1172,955),270,807,290,289)
for source,label in [((397,418),'VIN'),((397,537),'GND'),((397,657),'VOUT')]:
 x,y=r(*source);call(r,source,[208,y],label,194,y-8,'right')
text(60,1112,'Solder pigtails. EN and PG are unused.',17)
text(855,758,'H1  Waveshare 9522 Hall sensor',23,True)
h=photo('hall.jpg',(0,0,677,508),1030,785,400,300)
call(h,(550,319),[1380,973,1380,925,1490,925],'DOUT',1500,917)
call(h,(534,340),[1435,986,1435,970,1490,970],'AOUT',1500,957)
text(1500,980,'unused',15)
call(h,(520,362),[1420,999,1420,1020,1490,1020],'GND',1500,1012)
call(h,(505,383),[1405,1011,1405,1060,1490,1060],'VCC',1500,1052)
text(855,1112,'Female crimp leads plug onto the header pins.',17)
line([40,1150,1560,1150],width=.7)
text(40,1167,'CONNECT BY LABEL',20,True)
rows=[
 ('12 V + -> 5 A fuse -> U1 VIN and U2 VIN','U3 TX -> U1 RX/SDA; U3 RX <- U1 TX'),
 ('U2 VOUT -> 1N5819 -> 5V SERVICE -> U3 USB/5V','U3 3V -> H1 VCC; U3 D9 <- H1 DOUT'),
 ('Diode band faces Feather. Ground stays connected.','U1 A1 -> OPEN NC; U1 A2 -> CLOSE NC'),
 ('U1 OUTA / OUTB -> the two motor wires','Both switch COMs and every GND -> common ground'),
]
for i,(a,b) in enumerate(rows):
 text(40,1205+i*31,a,18);text(830,1205+i*31,b,18)
text(40,1342,'Disconnect 5V SERVICE before computer USB. Full power/limit instructions: T21 wiring manual.',17,True)
text(40,1371,'Photos: Adafruit, Pololu, Waveshare. Regulator photo shows the shared D24V22Fx pad layout. / 2026-12-01',14)
c.save()
subprocess.run(['pdftoppm','-singlefile','-scale-to','3200','-png',str(out),str(P/'T21-photo-connections')],check=True)
print(out)
