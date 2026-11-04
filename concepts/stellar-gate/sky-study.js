(function(){
  const root=document.getElementById('wedding-sky-study');
  const study=JSON.parse(root.querySelector('[data-study]').textContent);
  const group=root.querySelector('[data-group]');
  const scope=root.querySelector('[data-scope]');
  const rays=root.querySelector('[data-rays]');
  const detail=root.querySelector('[data-detail]');
  const state={group:'Orion',rays:true,scope:'window'};
  function restore(saved){
    const value=saved&&saved.modelContent;
    if(!value||value.concept!=='stellar-gate-d')return;
    if(['none','Orion','Big Dipper'].includes(value.group))state.group=value.group;
    if(typeof value.rays==='boolean')state.rays=value.rays;
    if(['window','full'].includes(value.scope))state.scope=value.scope;
  }
  restore(window.openai&&window.openai.widgetState);
  function render(){
    group.value=state.group;rays.checked=state.rays;scope.value=state.scope;
    const sky=state.scope==='window'?study.window:study;
    const keys=new Set(sky.bright.filter(s=>s.groups.includes(state.group)).map(s=>s.key));
    root.querySelectorAll('[data-view]').forEach(el=>{el.hidden=el.dataset.view!==state.scope;});
    root.querySelector('[data-count="nearby"]').textContent=sky.nearby.length+' nearby systems '+(state.scope==='window'?'in this sky window':'above the horizon');
    root.querySelector('[data-count="bright"]').textContent=sky.bright.length+' bright stars '+(state.scope==='window'?'in this sky window':'above the horizon, including Megrez');
    root.querySelectorAll('[data-highlight-key]').forEach(el=>{el.style.display=keys.has(el.dataset.highlightKey)?'':'none';});
    root.querySelectorAll('[data-support-ray]').forEach(el=>{el.style.display=state.rays?'':'none';});
    detail.textContent=(state.group==='none'?'No constellation highlights':state.group+' · '+keys.size+' separate stars highlighted')+(state.rays?'':' · star-pattern inspection; support rays hidden');
  }
  function save(){
    if(window.openai&&window.openai.setWidgetState)window.openai.setWidgetState({modelContent:{concept:'stellar-gate-d',...state},privateContent:null}).catch(()=>{});
  }
  group.addEventListener('change',()=>{state.group=group.value;render();save();});
  scope.addEventListener('change',()=>{state.scope=scope.value;render();save();});
  rays.addEventListener('change',()=>{state.rays=rays.checked;render();save();});
  root.querySelectorAll('[data-star-key]').forEach(el=>el.addEventListener('click',()=>{
    const s=[...study.nearby,...study.bright,...study.window.nearby,...study.window.bright].find(v=>v.key===el.dataset.starKey);
    detail.textContent=s.name+' · '+('magnitude'in s?'visual magnitude '+s.magnitude.toFixed(2):s.distance_ly.toFixed(2)+' light-years')+' · altitude '+s.altitude_deg.toFixed(1)+'°';
  }));
  window.addEventListener('openai:set_globals',event=>{
    if(event.detail&&event.detail.globals&&event.detail.globals.widgetState){restore(event.detail.globals.widgetState);render();}
  });
  render();
})();
