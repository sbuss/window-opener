(function () {
  const root = document.getElementById('stellar-gate-concept');
  const data = JSON.parse(root.querySelector('[data-systems]').textContent);
  const base = JSON.parse(root.querySelector('[data-parameters]').textContent);
  const wedding = JSON.parse(root.querySelector('[data-wedding]').textContent);
  const holder = root.querySelector('[data-scene]');
  const mode = root.querySelector('[data-mode]');
  const time = root.querySelector('[data-time]');
  const timeField = root.querySelector('[data-time-field]');
  const web = root.querySelector('[data-web]');
  const shield = root.querySelector('[data-shield]');
  const map = root.querySelector('[data-map]');
  const detail = root.querySelector('[data-detail]');
  const state = { mode: base.default_projection, time:wedding.event.default_time, web: base.web_mm, shield: base.shield_radius_mm, map: false };
  function restore(saved) {
    const value = saved && saved.modelContent;
    if (!value || value.concept !== 'stellar-gate-c') return;
    if (['hemisphere', 'compressed', 'wedding'].includes(value.mode)) state.mode = value.mode;
    if (wedding.frames.some(f=>f.time===value.time)) state.time=value.time;
    if (Number.isFinite(value.web)) state.web = Math.max(6, Math.min(14, value.web));
    if (Number.isFinite(value.shield)) state.shield = Math.max(140, Math.min(300, value.shield));
    state.map = !!value.map;
  }
  restore(window.openai && window.openai.widgetState);
  function esc(text) { return String(text).replace(/[&<>"']/g, c => ({'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;',"'":'&#39;'}[c])); }
  function render() {
    mode.value = state.mode; web.value = state.web; shield.value = state.shield; map.checked = state.map;
    time.value=state.time; timeField.hidden=state.mode!=='wedding';
    root.querySelector('[data-web-value]').textContent = state.web + ' mm';
    root.querySelector('[data-shield-value]').textContent = state.shield + ' mm';
    const frame=wedding.frames.find(f=>f.time===state.time);
    const systems = state.mode==='wedding'
      ? frame.systems.filter(s=>s.above_horizon).map(s=>({...data.systems[s.rank-1],...s}))
      : data.systems.filter(s => state.mode === 'compressed' || s.visible);
    const description=state.mode==='wedding'
      ? `${systems.length} of the same 100 nearby systems above the geometric horizon in San Francisco on 27 April 2024 at ${frame.label}. North is up the fan, zenith points inward, south is down. Commemorative time is approximate. Above the horizon does not imply visible in daylight or unaided.`
      : state.mode === 'compressed' ? 'All 100 system azimuths compressed two to one.' : '61 of 100 system directions in the densest searched hemisphere.';
    let rays = '', nodes = '', overlay = '', hits = '';
    systems.forEach(s => {
      // Full signed azimuth [-pi,pi] is halved in compressed mode.
      const a = s.angle_rad / (state.mode === 'compressed' ? 2 : 1);
      const dx = Math.cos(a), dy = -Math.sin(a);
      const x = base.handle_x_mm, y = base.handle_y_mm;
      const rx = x + 2500*dx, ry = y + 2500*dy;
      rays += `<path d="M${x} ${y}L${rx} ${ry}" stroke="white" stroke-width="${state.web}"/>`;
      // A common physical scale locates the solid star nodes; rays continue to frame.
      const r = s.distance_ly * 30;
      const nx = x + r*dx, ny = y + r*dy;
      nodes += `<circle cx="${nx}" cy="${ny}" r="13" fill="white"/>`;
      if (state.map) {
        overlay += `<path d="M${x} ${y}L${rx} ${ry}" stroke="#d69a43" stroke-width="1.5" opacity=".75"/>`;
        overlay += `<circle cx="${nx}" cy="${ny}" r="6" fill="#eac17e"/>`;
      }
      const label = `${s.name} · ${s.distance_ly.toFixed(2)} light-years${state.mode==='wedding' ? ' · altitude '+s.altitude_deg.toFixed(1)+'°' : ''}`;
      hits += `<circle cx="${nx}" cy="${ny}" r="22" fill="transparent" data-rank="${s.rank}" data-tooltip="${esc(label)}" aria-label="${esc(label)}"/>`;
    });
    const x=base.handle_x_mm, y=base.handle_y_mm, w=base.width_mm, h=base.height_mm, f=base.frame_mm;
    const steel = `<mask id="sg-steel" maskUnits="userSpaceOnUse" x="0" y="0" width="${w}" height="${h}"><rect width="${w}" height="${h}" fill="black"/><rect width="${x}" height="${h}" fill="white"/><rect width="${w}" height="${h}" fill="none" stroke="white" stroke-width="${f*2}"/><circle cx="${x}" cy="${y}" r="${state.shield}" fill="white"/>${rays}${nodes}</mask>`;
    const scene = `<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 720 920" role="img" aria-labelledby="sg-title sg-desc" class="sg-drawing">
      <title id="sg-title">${systems.length} nearby-system rays retained in a charcoal steel gate</title>
      <desc id="sg-desc">Front elevation. The Sun is the handle at the left edge. Pale and green spaces are cut away; dark rays, circular star nodes, border and handle shield remain steel. ${description} Assumed gate 900 by 1800 millimeters.</desc>
      <defs>
        <linearGradient id="sg-stone" x2="1" y2=".2"><stop stop-color="#d9d0c0"/><stop offset="1" stop-color="#bfb6a6"/></linearGradient>
        <linearGradient id="sg-yard" x2="0" y2="1"><stop stop-color="#e3dfd2"/><stop offset=".48" stop-color="#b4b9a2"/><stop offset="1" stop-color="#777f67"/></linearGradient>
        <linearGradient id="sg-metal" x2="1" y2=".1"><stop stop-color="#1b2427"/><stop offset=".5" stop-color="#303a3c"/><stop offset="1" stop-color="#20292b"/></linearGradient>
        <linearGradient id="sg-brass" x2="1" y2="1"><stop stop-color="#eed4a0"/><stop offset=".5" stop-color="#ad8649"/><stop offset="1" stop-color="#e6c98c"/></linearGradient>
        <clipPath id="sg-door-clip"><rect width="900" height="1800"/></clipPath>
        ${steel}
      </defs>
      <rect x="35" y="17" width="650" height="860" rx="2" fill="#e9e4d9"/>
      <rect x="156" y="61" width="408" height="790" fill="#6b7064"/>
      <rect x="168" y="70" width="384" height="775" fill="url(#sg-yard)"/>
      <path d="M170 500Q310 460 550 390V850H170Z" fill="#989c85"/>
      <path d="M170 650Q370 540 550 570V850H170Z" fill="#7f886e"/>
      <path d="M420 845L360 590L440 390L480 260M361 590L260 460M440 390L530 350" fill="none" stroke="#58684d" stroke-width="9" opacity=".48"/>
      <g fill="#5f7554" opacity=".6"><ellipse cx="463" cy="331" rx="48" ry="18" transform="rotate(-36 463 331)"/><ellipse cx="405" cy="420" rx="52" ry="17" transform="rotate(34 405 420)"/><ellipse cx="314" cy="508" rx="48" ry="17" transform="rotate(24 314 508)"/><ellipse cx="477" cy="497" rx="48" ry="17" transform="rotate(-39 477 497)"/></g>
      <rect x="58" y="45" width="102" height="812" fill="url(#sg-stone)"/>
      <rect x="560" y="45" width="102" height="812" fill="url(#sg-stone)"/>
      <g stroke="#b1a997" stroke-width="1" opacity=".7"><path d="M58 220H160M58 405H160M58 590H160M58 775H160M560 220H662M560 405H662M560 590H662M560 775H662"/></g>
      <rect x="49" y="38" width="120" height="16" fill="#dcd3c2"/><rect x="551" y="38" width="120" height="16" fill="#dcd3c2"/>
      <path d="M35 857H685V887H35Z" fill="#c6bfaf"/>
      <path d="M170 865H550" stroke="#aaa491" stroke-width="2"/>
      <g transform="translate(170 80) scale(.42)">
        <rect width="900" height="1800" fill="url(#sg-metal)" mask="url(#sg-steel)"/>
        <g clip-path="url(#sg-door-clip)">${overlay}${hits}</g>
        <path d="M${x} ${y-state.shield}A${state.shield} ${state.shield} 0 0 1 ${x} ${y+state.shield}" fill="none" stroke="#5b6565" stroke-width="1.5" opacity=".6"/>
        <circle cx="${x}" cy="${y}" r="31" fill="#172022"/><circle cx="${x}" cy="${y}" r="26" fill="url(#sg-brass)"/>
        <path d="M${x} ${y}H${x+135}" stroke="#151b1d" stroke-width="21" stroke-linecap="round" transform="translate(3 6)"/>
        <rect x="${x-8}" y="${y-8}" width="151" height="16" rx="8" fill="url(#sg-brass)"/>
        <circle cx="${x}" cy="${y+76}" r="19" fill="#172022"/><rect x="${x-5}" y="${y+67}" width="10" height="19" rx="4" fill="#b19d74"/>
      </g>
      <g fill="#273033"><rect x="542" y="188" width="16" height="48" rx="3"/><rect x="542" y="670" width="16" height="48" rx="3"/></g>
    </svg>`;
    holder.innerHTML = scene;
    root.querySelector('[data-count]').textContent = state.mode === 'wedding'
      ? `${systems.length} / 100 systems · 27 Apr 2024 · ${frame.label} · San Francisco`
      : state.mode === 'hemisphere' ? '61 / 100 systems · densest hemisphere' : '100 / 100 systems · 360° compressed to 180°';
    detail.textContent = state.mode === 'wedding' ? 'North ↑ · zenith → · south ↓ · geometric horizon, independent of daylight'
      : state.mode === 'hemisphere' ? 'True projected bearings · rays extend to the frame' : 'Angular order retained · angular separations halved';
    holder.querySelectorAll('[data-rank]').forEach(el => el.addEventListener('click', () => {
      const s = data.systems.find(v => v.rank === Number(el.dataset.rank));
      const above=frame.systems.find(v=>v.rank===s.rank);
      detail.textContent = `${s.name} · ${s.distance_ly.toFixed(2)} light-years${state.mode==='wedding' ? ' · altitude '+above.altitude_deg.toFixed(1)+'°' : ' · catalog rank '+s.rank}`;
    }));
  }
  function save() {
    if (window.openai && window.openai.setWidgetState) {
      window.openai.setWidgetState({modelContent:{concept:'stellar-gate-c', ...state},privateContent:null}).catch(()=>{});
    }
  }
  mode.addEventListener('change', () => {state.mode=mode.value;render();save();});
  time.addEventListener('change', () => {state.time=time.value;render();save();});
  web.addEventListener('input', () => {state.web=Number(web.value);render();});
  web.addEventListener('change', save);
  shield.addEventListener('input', () => {state.shield=Number(shield.value);render();});
  shield.addEventListener('change', save);
  map.addEventListener('change', () => {state.map=map.checked;render();save();});
  window.addEventListener('openai:set_globals', event => {
    if (event.detail && event.detail.globals && event.detail.globals.widgetState) {restore(event.detail.globals.widgetState);render();}
  });
  render();
})();
