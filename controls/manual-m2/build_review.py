from pathlib import Path
import html,re
ROOT=Path(__file__).resolve().parents[2];R=ROOT/'revisions/rev-t8-compact-drive'
md=Path(__file__).with_name('README.md').read_text();parts=[]
for b in md.split('\n\n'):
 if b.startswith('## '):parts.append('<h2>'+html.escape(b[3:])+'</h2>')
 elif b.startswith('# '):continue
 elif b.startswith('|'):parts.append('<pre>'+html.escape(b)+'</pre>')
 else:
  t=html.escape(b);t=re.sub(r'\[([^\]]+)\]\(([^)]+)\)',lambda m:m[1]+' ('+m[2]+')',t);t=re.sub(r'\*\*([^*]+)\*\*',r'<strong>\1</strong>',t)
  parts.append('<p>'+t.replace('\n','<br>')+'</p>')
(R/'output/manual_wiring.html').write_text('<!doctype html><html lang="en"><meta charset="utf-8"><meta name="viewport" content="width=device-width"><title>M2 manual wiring</title><style>body{font:17px/1.6 system-ui;margin:0;background:#f5f4ee;color:#263c43}main{max-width:1050px;margin:auto;padding:25px}img{width:100%}a{color:#166d78}pre{overflow:auto;font:14px monospace;background:white;padding:15px}</style><main><h1>M2 / Hold-to-run manual controls</h1><p><a href="parts_list.html">Parts</a> · <a href="comparison.html">Current model</a></p><img src="manual_wiring.svg" alt="Manual control wiring overview">'+''.join(parts)+'</main></html>')
