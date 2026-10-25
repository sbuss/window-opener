from pathlib import Path
import html,json,re,shutil
R=Path(__file__).resolve().parent;ROOT=R.parents[2];M=ROOT/'revisions/rev-t9-value-drive'
rank=json.loads((R/'ranked_parts.json').read_text());cand=json.loads((R/'candidates.json').read_text());selected=json.loads((R/'selected_set.json').read_text())
md=(R/'README.md').read_text();parts=[]
for b in md.split('\n\n'):
 if b.startswith('# '):continue
 t=html.escape(b);t=re.sub(r'\[([^\]]+)\]\(([^)]+)\)',lambda m:'<a href="'+(m[2] if m[2].startswith('https:') else {'../BUYING_LIST.md':'parts_list.html','ranked_parts.csv':'ranked_parts.csv','candidates.json':'value_candidates.json','selected_set.json':'value_selected_set.json','evidence/quotes.json':'value_quotes.json','builder_review.md':'builder_review.md'}.get(m[2],'#'))+'">'+m[1]+'</a>',t);t=re.sub(r'\*\*([^*]+)\*\*',r'<strong>\1</strong>',t)
 if b.startswith('## '):parts.append('<h2>'+t[3:]+'</h2>')
 elif b.startswith('|'):
  lines=b.splitlines();body=['<div class="scroll"><table>']
  for i,line in enumerate(lines):
   if i==1:continue
   cells=line.strip('|').split('|');tag='th' if i==0 else 'td';body.append('<tr>'+''.join(f'<{tag}>{c}</{tag}>' for c in cells)+'</tr>')
  parts.append(''.join(body)+'</table></div>')
 else:parts.append('<p>'+t.replace('\n','<br>')+'</p>')
style='body{font:16px/1.6 system-ui;color:#263c43;background:#f5f4ee;margin:0}main{max-width:1180px;margin:auto;padding:28px}h1{font-size:30px}h2{margin-top:38px}table{border-collapse:collapse;width:100%;background:white}td,th{text-align:left;padding:10px;border-bottom:1px solid #d8dfda;vertical-align:top}a{color:#176977}.scroll{overflow:auto}.hero{padding:18px;background:#e5ede4;border-left:5px solid #5d7d68}.cards{display:flex;gap:30px;flex-wrap:wrap}.cards strong{font-size:28px;display:block}small{font-size:13px}details{background:white;padding:15px;border:1px solid #d8dfda;margin:10px 0}summary{cursor:pointer}'
page=[f'<!doctype html><html lang="en"><meta charset="utf-8"><meta name="viewport" content="width=device-width"><title>Value comparison / T9</title><style>{style}</style><main><h1>Transom opener / functional value comparison</h1><p><a href="parts_list.html">Current buying list</a> · <a href="comparison.html">Current cutaway model</a> · <a href="manual_wiring.html">M3 wiring</a> · <a href="sendcutsend_rev_t9.zip">Updated SendCutSend ZIP</a></p>',f'<div class="hero"><div class="cards"><div><strong>${selected["stock_subtotal_usd"]:.2f}</strong>stock parts</div><div><strong>${selected["quoted_subtotal_before_tax_and_mcmaster_shipping_usd"]:.2f}</strong>with freight allowances + tariffs</div><div><strong>${selected["comparable_reduction_usd"]:.2f}</strong>reduction before freight changes</div></div><p>Tax, McMaster freight, fabrication and printing are additional. No order placed.<br>54 original lines ranked · {len(cand)} candidates screened · approved 30–35 second target</p></div>']+parts
page+=['<h2>All candidate decisions</h2>']
for c in cand:page.append(f'<details><summary>{html.escape(c["decision"])} · {html.escape(c["candidate"])}'+('' if c['merchandise_price_usd'] is None else f' · ${c["merchandise_price_usd"]:.2f} merchandise')+f'</summary><p>{html.escape(c["reason"])}</p><a href="{html.escape(c["url"])}">Source</a></details>')
page+=['<h2>All original purchase lines ranked</h2><div class="scroll"><table><tr><th>Priority</th><th>Ref / part</th><th>Cost</th><th>Likelihood</th></tr>']
for r in rank:page.append(f'<tr><td>{r["priority"]}</td><td>{html.escape(r["id"]+" / "+r["item"])}</td><td>${r["baseline_cost"]:.2f}</td><td>{r["cheaper_likelihood"]}</td></tr>')
page+=['</table></div><p>Source observations are dated24October2026. Prices may change; unqualified alternatives are not buying instructions.</p></main></html>']
(M/'output/value_comparison.html').write_text('\n'.join(page)+'\n')
for source,dest in [('ranked_parts.csv','ranked_parts.csv'),('candidates.json','value_candidates.json'),('selected_set.json','value_selected_set.json'),('evidence/quotes.json','value_quotes.json')]:shutil.copyfile(R/source,M/'output'/dest)

shutil.copyfile(R/'builder_review.md',M/'output/builder_review.md')
