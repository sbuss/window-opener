(function(){
  const root=document.getElementById('finite-wedding-rays');
  if(!root)return;
  const data=JSON.parse(root.querySelector('[data-options]').textContent);
  const count=root.querySelector('[data-count]'),example=root.querySelector('[data-example]');
  const state={count:data.default_count,example:'hip-24436'};
  function restore(saved){
    const v=saved&&saved.modelContent;if(!v||v.concept!=='stellar-gate-f-display')return;
    if(data.counts.includes(v.count))state.count=v.count;
    if(['none','hip-24436','hip-27989','hip-67301'].includes(v.example))state.example=v.example;
  }
  try{restore(window.openai&&window.openai.widgetState);}catch(e){/* Optional host persistence must not block the drawing. */}
  function render(){
    count.value=String(state.count);example.value=state.example;
    root.querySelectorAll('[data-density-layer]').forEach(el=>{el.style.display=Number(el.dataset.densityLayer)<=state.count?'':'none';});
    root.querySelectorAll('[data-example-key]').forEach(el=>{el.style.display=el.dataset.exampleKey===state.example?'':'none';});
    const selected=data.examples[state.example];
    root.querySelector('[data-chart-title]').textContent=state.count+' retained steel rays, each ending at its catalog star';
    root.querySelector('[data-detail]').textContent=selected?'Gold: handle to '+selected+'; the line stops at that star.':'Every line ends at its own star; no continuation beyond it.';
    const stats=data.density_stats.find(x=>x.count===state.count);
    root.querySelector('[data-depth]').textContent=state.count.toLocaleString()+' catalog stars · faintest V '+stats.faintest_magnitude.toFixed(2)+' · deeper samples include stars too faint unaided';
  }
  function save(){try{if(window.openai&&window.openai.setWidgetState)Promise.resolve(window.openai.setWidgetState({modelContent:{concept:'stellar-gate-f-display',...state},privateContent:null})).catch(()=>{});}catch(e){/* Local controls work without host persistence. */}}
  count.addEventListener('change',()=>{state.count=Number(count.value);render();save();});
  example.addEventListener('change',()=>{state.example=example.value;render();save();});
  window.addEventListener('openai:set_globals',event=>{if(event.detail&&event.detail.globals&&event.detail.globals.widgetState){restore(event.detail.globals.widgetState);render();}});
  render();
})();
