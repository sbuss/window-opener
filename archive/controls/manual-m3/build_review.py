from pathlib import Path
import html,re,shutil
ROOT=Path(__file__).resolve().parents[2];C=Path(__file__).resolve().parent;R=ROOT/'revisions/rev-t9-value-drive'
parts=[]
for b in (C/'README.md').read_text().split('\n\n'):
 if b.startswith('# '):continue
 if b.startswith('## '):parts.append('<h2>'+html.escape(b[3:])+'</h2>');continue
 t=html.escape(b);t=re.sub(r'\[([^\]]+)\]\(([^)]+)\)',r'<a href="\2">\1</a>',t);t=re.sub(r'\*\*([^*]+)\*\*',r'<strong>\1</strong>',t)
 parts.append(('<pre>' if b.startswith('|') else '<p>')+t.replace('\n','<br>')+('</pre>' if b.startswith('|') else '</p>'))
(R/'output/manual_wiring.html').write_text('<!doctype html><meta charset="utf-8"><meta name="viewport" content="width=device-width"><title>M3 manual wiring</title><style>body{font:17px/1.6 system-ui;background:#f5f4ee;color:#263c43}main{max-width:1050px;margin:auto;padding:20px}img{width:100%}pre{overflow:auto;background:white;padding:12px;font:14px monospace}a{color:#176977}</style><main><h1>M3 / Lower-current manual control</h1><p><a href="parts_list.html">Current buying list</a> · <a href="comparison.html">Model</a></p><img src="manual_wiring.svg" alt="M3 signal and power overview"><img src="wall_box_layout.svg" alt="Wall box component keepouts">'+''.join(parts)+'</main>')
for a,b in [('wiring.svg','manual_wiring.svg'),('wall_box_layout.svg','wall_box_layout.svg'),('verification.json','control_verification.json'),('README.md','MANUAL_M3.md')]:shutil.copyfile(C/a,R/'output'/b)
