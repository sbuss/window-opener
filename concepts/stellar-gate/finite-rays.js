(function(){
  const root=document.getElementById('finite-wedding-rays');
  const data=JSON.parse(root.querySelector('[data-finite]').textContent);
  const count=root.querySelector('[data-count]'),example=root.querySelector('[data-example]');
  const state={count:data.parameters.default_count,example:'hip-24436'};
  function restore(saved){
    const v=saved&&saved.modelContent;if(!v||v.concept!=='stellar-gate-f')return;
    if(data.parameters.counts.includes(v.count))state.count=v.count;
    if(['none','hip-24436','hip-27989','hip-67301'].includes(v.example))state.example=v.example;
  }
  restore(window.openai&&window.openai.widgetState);
  function render(){
    count.value=String(state.count);example.value=state.example;
    root.querySelector('[data-scene]').innerHTML=renderFiniteStarGate(data,state.count,state.example);
    const selected=data.stars.find(s=>s.key===state.example);
    root.querySelector('[data-detail]').textContent=selected?'Gold: handle to '+selected.name+'; the line stops at that star.':'Every line ends at its own star; no continuation beyond it.';
    const stats=data.density_stats.find(x=>x.count===state.count);
    root.querySelector('[data-depth]').textContent=state.count.toLocaleString()+' catalog stars · faintest V '+stats.faintest_magnitude.toFixed(2)+' · deeper samples include stars too faint unaided';
    root.querySelectorAll('[data-star-key]').forEach(el=>el.addEventListener('click',()=>{
      const s=data.stars.find(s=>s.key===el.dataset.starKey);
      root.querySelector('[data-detail]').textContent=s.name+' · V '+s.magnitude.toFixed(2)+' · line endpoint ('+s.x_mm.toFixed(0)+', '+s.y_mm.toFixed(0)+') mm';
    }));
  }
  function save(){if(window.openai&&window.openai.setWidgetState)window.openai.setWidgetState({modelContent:{concept:'stellar-gate-f',...state},privateContent:null}).catch(()=>{});}
  count.addEventListener('change',()=>{state.count=Number(count.value);render();save();});
  example.addEventListener('change',()=>{state.example=example.value;render();save();});
  window.addEventListener('openai:set_globals',event=>{if(event.detail&&event.detail.globals&&event.detail.globals.widgetState){restore(event.detail.globals.widgetState);render();}});
  render();
})();
