"""Generate the current two-sheet assembly wiring manual (ReportLab)."""
from pathlib import Path
import shutil
import subprocess
from reportlab.pdfgen import canvas
from reportlab.lib.pagesizes import landscape, A4

HERE = Path(__file__).resolve().parent
OUT = HERE / 'output' / 'pdf' / 'T21-wiring-manual.pdf'
OUT.parent.mkdir(parents=True, exist_ok=True)
W, H = 1120, 790
c = canvas.Canvas(str(OUT), pagesize=landscape(A4))
c.setTitle('Transom opener - T21 wiring and assembly')
c.setAuthor('Window opener project')
scale = landscape(A4)[0] / W

def text(x,y,s,size=14,bold=False,align='left'):
    c.setFont('Helvetica-Bold' if bold else 'Helvetica',size)
    if align=='center': c.drawCentredString(x,H-y-size*.75,s)
    elif align=='right': c.drawRightString(x,H-y-size*.75,s)
    else: c.drawString(x,H-y-size*.75,s)

def line(*pts,width=1.6):
    c.setLineWidth(width)
    p=c.beginPath();p.moveTo(pts[0],H-pts[1])
    for i in range(2,len(pts),2):p.lineTo(pts[i],H-pts[i+1])
    c.drawPath(p)

def rect(x,y,w,h,width=1):
    c.setLineWidth(width);c.rect(x,H-y-h,w,h)

def circle(x,y,r,fill=0):c.circle(x,H-y,r,stroke=1,fill=fill)
def dot(x,y):circle(x,y,3,1)
def terminal(x,y):circle(x,y,3)
def ground(x,y):
    line(x,y,x,y+12,x-12,y+12);line(x-12,y+12,x+12,y+12)
    line(x-8,y+17,x+8,y+17);line(x-4,y+22,x+4,y+22)
    text(x+17,y+8,'G0',12,bold=True)

def block(x,y,w,h,ref,name,part):
    rect(x,y,w,h);text(x+12,y+10,ref+'  '+name,15,True);text(x+12,y+31,part,12)

def header(page,section,subtitle):
    c.saveState();c.scale(scale,scale)
    text(38,28,'TRANSOM OPENER',13,True)
    text(1082,28,'ASSEMBLY MANUAL  /  T21',12,align='right')
    line(38,53,1082,53,width=.8)
    text(38,69,section,25,True);text(38,105,subtitle,13)
    text(38,749,'T21 / M6  -  30 NOV 2026   |   Terminal placement is schematic; use the printed pad labels.',11)
    text(1082,749,f'{page} / 2',11,align='right')
    line(38,737,1082,737,width=.8)

def footer():c.restoreState();c.showPage()
def note(y,n,title,body):
    text(40,y,f'{n:02d}',18,True);text(80,y,title,14,True);text(80,y+22,body,13)

header(1,'1. Power wiring','Assemble unpowered. All wiring shown below is low voltage; the factory adapter stays outside the housing.')
# Source connector, incoming separate cores.
block(40,175,175,153,'J1','12 V input','Kycon KPJX-CM-4S')
text(52,226,'Contacts 1 + 4',13);terminal(215,230)
text(52,289,'Contacts 2 + 3',13);terminal(215,294)
line(215,230,295,230,width=2.5);text(226,207,'W01 / W02',11)
rect(295,221,65,18);line(300,230,355,230,width=.8)
text(293,179,'F1  5 A',14,True);text(293,197,'0287005.U',11)
line(360,230,610,230,width=2.5);text(402,208,'W05  FUSED +12 V',12,True)
line(215,294,248,294,248,355,width=2.5);ground(248,355);text(259,311,'W03 / W04',11)
text(40,409,'W01-W04: four separate 16 AWG cores.',12)
text(40,428,'Confirm contact numbers by continuity;',12)
text(40,447,'the socket view can reverse left/right.',12)
# SMC and motor.
block(610,177,235,165,'U1','Motor controller','Pololu 1364 / SMC G2 24v12')
terminal(610,230);text(622,221,'VIN',13,True)
terminal(665,342);text(654,318,'GND',12,True);line(665,342,665,363,width=2.5);ground(665,363)
text(773,233,'OUTA',12,True);terminal(845,242)
text(773,290,'OUTB',12,True);terminal(845,299)
circle(972,271,32);text(972,262,'M',22,True,'center')
line(845,242,907,242,907,250,948,250,width=2.5)
line(845,299,907,299,907,292,948,292,width=2.5)
text(884,202,'W07 / W08',12,True);text(906,318,'16 AWG twisted pair',11)
# TVS across input, short leads, ground is same net.
dot(548,230);line(548,230,548,261,width=2.5)
rect(541,261,14,29);line(548,290,548,313,width=2.5);ground(548,313)
text(450,271,'D1  TVS',12,True);text(431,289,'1.5KE18CA',11)
# Buck regulator below fused positive.
dot(390,230);line(390,230,390,350,width=2.5)
block(350,350,220,121,'U2','5 V regulator','Pololu 2858 / D24V22F5')
terminal(390,350);text(400,330,'VIN',12,True);text(401,285,'W06',11,True)
terminal(390,471);text(402,446,'GND',12,True);line(390,471,390,488,width=2.5);ground(390,488)
terminal(570,415);text(512,406,'VOUT',12,True)
# Series diode, explicit band on right.
line(570,415,618,415);line(618,401,618,429,643,415,618,401);line(646,400,646,430);line(646,415,700,415)
text(594,444,'D2  1N5819',12,True);text(609,387,'band >',12)
# Single-circuit two-position service disconnect.
rect(700,403,23,24);rect(727,403,23,24);line(750,415,790,415)
text(684,447,'J2  5V SERVICE',12,True);text(684,465,'One contact wired;',11);text(684,480,'insulate unused leads.',11)
block(790,361,245,155,'U3','ESP32-S3 Feather','Adafruit 5885 / 8 MB / w.FL')
terminal(790,415);text(802,406,'USB / 5V',13,True)
terminal(960,516);text(970,492,'GND',12,True);line(960,516,960,533);ground(960,533)
text(790,539,'W09: 5 V through D2 and J2.',12)
# Ground splice callout and connector cores.
text(40,486,'G0 = one insulated common-ground splice.',13,True)
text(40,509,'Join PSU contacts 2 + 3, U1 GND, U2 GND,',12)
text(40,528,'U3 GND and the sensor/switch returns (sheet 2).',12)
line(38,583,1082,583,width=.8)
note(600,1,'Make the power harness','Clamp the intact cable jacket. Heat-shrink the TVS, diode and every splice; anchor the harness before the terminals.')
note(655,2,'Check power before connecting U3','Verify 12 V polarity and regulator VOUT = 5 V nominal. D2 band faces U3. The 5 V feed must go to USB/5V, never 3V.')
footer()

header(2,'2. Signals and final checks','These are the same U1 and U3 boards as sheet 1. Solder six leads to the Feather; do not fit header strips.')
# Signals diagram carefully separates UART, Hall and endpoint groups.
block(55,177,263,330,'U3','ESP32-S3 Feather','Adafruit 5885')
text(70,240,'TX  (GPIO39)',13,True);terminal(318,248)
text(70,281,'RX  (GPIO38)',13,True);terminal(318,289)
text(70,382,'3V  (3.3 V)',13,True);terminal(318,390)
text(70,423,'D9  (GPIO9)',13,True);terminal(318,431)
text(70,464,'GND',13,True);terminal(318,472)
block(730,177,335,168,'U1','Motor controller','Pololu 1364 / SMC G2 24v12')
terminal(730,248);text(742,240,'RX',13,True)
terminal(730,289);text(742,281,'TX',13,True)
line(318,248,730,248);text(505,226,'W10  TX to RX',12,True,'center')
line(318,289,730,289);text(505,267,'W11  RX from TX',12,True,'center')
# Hall board functional block.
block(470,328,225,190,'H1','Hall pickup','Waveshare 9522')
terminal(470,390);text(482,382,'VCC',12,True)
terminal(470,431);text(482,423,'DOUT',12,True)
terminal(470,472);text(482,464,'GND',12,True)
line(318,390,470,390);text(355,369,'W12',12,True)
line(318,431,470,431);text(355,410,'W13',12,True)
line(318,472,470,472);dot(412,472);line(412,472,412,511);ground(412,511)
text(482,496,'AOUT: leave disconnected.',11)
# Endpoint contacts, real NC symbols shown closed.
for x,name,port,wid in [(770,'OPEN','A1','W14'),(965,'CLOSE','A2','W15')]:
    terminal(x,345);text(x+10,319,port,12,True)
    line(x,345,x,399,x+10,399,x+10,407)
    text(x-5,368,wid,11,True,'right')
    circle(x+10,410,3);circle(x,454,3)
    line(x,454,x+10,410)
    line(x,457,x,478);ground(x,478)
    text(x+25,402,'NC',11,True);text(x+15,447,'COM',11,True)
    text(x-25,520,name,13,True)
text(754,552,'S1 / S2: sealed NC switches. NO contacts unused.',12)
text(55,520,'Feather USB/5V is on sheet 1.',12)
text(55,541,'G0 is shared with the power grounds.',12)
text(55,562,'W10-W15: 26 AWG signal leads; label both ends.',12)
line(38,583,1082,583,width=.8)
note(598,3,'Wire limits and pickup','Each limit opens its NC loop at its endpoint. Hall VCC uses Feather 3V (3.3 V). Leave unused pads disconnected.')
note(650,4,'Before motor tests','Load U1 settings: NC direction limits, current limit and 250 ms timeout. Confirm OPEN polarity and both stops on the bench.')
text(40,703,'USB SERVICE',12,True)
text(157,703,'Unplug wall power and J2 first. If U3 uses USB, also USB-power U1 or disconnect the UART harness.',12)
footer()
c.save()
print(OUT)
renderer = shutil.which('pdftoppm')
if renderer:
    subprocess.run([renderer, '-scale-to', '2200', '-png', str(OUT), str(HERE / 'T21-wiring')], check=True)
else:
    print('PNG previews require pdftoppm (Poppler); the vector PDF is ready.')
