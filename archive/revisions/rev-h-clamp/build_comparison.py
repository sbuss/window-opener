"""Same-scale CAD comparison; pulley hidden to expose the housing attachment."""
from pathlib import Path
import ast,json,math,itertools
import numpy as np
from PIL import Image,ImageDraw,ImageFont
R=Path(__file__).resolve().parent;project=R.parents[1]
tree=ast.parse((project/'revisions/rev-c-site/build_review.py').read_text())
exec(compile(ast.Module(body=[n for n in tree.body if isinstance(n,ast.FunctionDef) and n.name=='render'],type_ignores=[]),'<CAD renderer>','exec'))
def parts(path):
 d=json.loads(path.read_text());p=d['parameters'];out=[];a=math.radians(p['engagement_angle_deg']);c,s=math.cos(a),math.sin(a)
 for q in d['parts']:
  if q['group'] not in ('housing','adapter','follower','spring') or q['name']=='Existing_pulley':continue
  v=np.asarray(q['vertices'],dtype=float).copy()
  if q['spring_moving']:
   x=v[:,0]-p['hinge_x'];y=v[:,1]-p['hinge_y'];v[:,0]=p['hinge_x']+x*c-y*s;v[:,1]=p['hinge_y']+x*s+y*c
  out.append(q|{'vertices':v.tolist()})
 return out
old=parts(project/'revisions/rev-g-catalog/output/model_data.json');new=parts(R/'output/model_data.json')
v=np.concatenate([np.asarray(p['vertices']) for p in old+new]);lo=v.min(0);hi=v.max(0)
frame={'vertices':list(itertools.product(*zip(lo,hi))),'faces':[],'color':[0,0,0]}
font='/System/Library/Fonts/Supplemental/Arial.ttf';large=ImageFont.truetype(font,34);mid=ImageFont.truetype(font,24);small=ImageFont.truetype(font,19)
im=Image.new('RGB',(1900,1020),'#f5f4ee');draw=ImageDraw.Draw(im)
draw.text((45,27),'SMALLER HOUSING ATTACHMENT',font=large,fill='#263c43')
draw.text((45,82),'Same scale. Existing pulley hidden in these views so the mounting connection is visible.',font=small,fill='#586e74')
for x,label,objects in [(35,'REV G / fixed channel and leaf hinges',old),(980,'REV H / split rings and threaded pivots',new)]:
 draw.text((x+15,137),label,font=mid,fill='#263c43')
 im.paste(render(objects+[frame],875,700,-1.12,-.38),(x,180))
draw=ImageDraw.Draw(im);draw.text((50,910),'The 96 mm fixed U-channel is removed. Motor, tire and lower tray retain their stock dimensions.',font=mid,fill='#263c43')
draw.text((50,958),'Amber = new candidate envelopes. Clamp boss depth and final pivot/anchor hardware remain unverified.',font=small,fill='#586e74')
im.save(R/'output/comparison.png');print('Saved same-scale comparison.')
