function renderFiniteStarGate(data,count,selectedKey){
  const p=data.parameters,stars=data.stars.slice(0,count),[ox,oy]=p.origin_mm;
  let mask='',hits='',highlight='';
  const esc=v=>String(v).replace(/[&<>"']/g,c=>({'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;',"'":'&#39;'}[c]));
  for(const s of stars){
    const d=`M${ox} ${oy}L${s.x_mm} ${s.y_mm}`;
    mask+=`<path d="${d}" fill="none" stroke="white" stroke-width="${p.web_mm}" stroke-linecap="butt" data-finite-ray="${s.key}"/><circle cx="${s.x_mm}" cy="${s.y_mm}" r="${s.radius_mm}" fill="white" data-terminal-star="${s.key}"/>`;
    const label=esc(s.name+' · V '+s.magnitude.toFixed(2));
    hits+=`<circle cx="${s.x_mm}" cy="${s.y_mm}" r="12" fill="transparent" data-star-key="${s.key}" data-tooltip="${label}" aria-label="${label}"/>`;
    if(s.key===selectedKey){
      highlight=`<path d="${d}" fill="none" stroke="#e7b35b" stroke-width="${p.web_mm}" stroke-linecap="butt" data-example-ray="${s.key}"/><circle cx="${s.x_mm}" cy="${s.y_mm}" r="${s.radius_mm+2}" fill="#e7b35b"/>`;
    }
  }
  return data.base_svg.replace('__FINITE_STEEL__',mask).replace('__FINITE_HITS__',hits+highlight)
    .replace('__FINITE_TITLE__',count+' retained steel rays, each ending at its catalog star');
}
