(function(){
  const root=document.getElementById('punched-wedding-stars');
  const data=JSON.parse(root.querySelector('[data-punch]').textContent);
  const scope=root.querySelector('[data-scope]'),group=root.querySelector('[data-group]'),detail=root.querySelector('[data-detail]');
  const state={scope:'window',group:'none'};
  function restore(saved){
    const v=saved&&saved.modelContent;
    if(!v||v.concept!=='stellar-gate-e')return;
    if(['window','full'].includes(v.scope))state.scope=v.scope;
    if(['none','Orion','Big Dipper'].includes(v.group))state.group=v.group;
  }
  restore(window.openai&&window.openai.widgetState);
  function render(){
    scope.value=state.scope;group.value=state.group;
    root.querySelectorAll('[data-view]').forEach(el=>{el.hidden=el.dataset.view!==state.scope;});
    const stars=data.layout[state.scope].stars;
    const keys=new Set(stars.filter(s=>s.groups.includes(state.group)).map(s=>s.key));
    root.querySelectorAll('[data-highlight-key]').forEach(el=>{el.style.display=keys.has(el.dataset.highlightKey)?'':'none';});
    detail.textContent=stars.length+' star positions · '+(state.group==='none'?'round cutouts · solid steel background':state.group+' · seven star openings highlighted');
  }
  function save(){if(window.openai&&window.openai.setWidgetState)window.openai.setWidgetState({modelContent:{concept:'stellar-gate-e',...state},privateContent:null}).catch(()=>{});}
  scope.addEventListener('change',()=>{state.scope=scope.value;render();save();});
  group.addEventListener('change',()=>{state.group=group.value;render();save();});
  root.querySelectorAll('[data-star-key]').forEach(el=>el.addEventListener('click',()=>{
    const s=data.layout[state.scope].stars.find(s=>s.key===el.dataset.starKey);
    detail.textContent=s.name+' · visual magnitude '+s.magnitude.toFixed(2);
  }));
  window.addEventListener('openai:set_globals',event=>{if(event.detail&&event.detail.globals&&event.detail.globals.widgetState){restore(event.detail.globals.widgetState);render();}});
  render();
})();
