/* Champions template kit v1: behaviour. No dependencies. Every hook is opt-in by class or data attribute. */
(function(){
const D=document,R=D.documentElement,$=(s,c)=>(c||D).querySelector(s),$$=(s,c)=>Array.from((c||D).querySelectorAll(s));
const reduce=matchMedia('(prefers-reduced-motion: reduce)').matches;
const isStatic=/[?&]static=1/.test(location.search)||/static/.test(location.hash)||reduce;
if(isStatic)R.classList.add('static');
const K=window.K={$,$$,reduce,isStatic};

/* Brand: remembered per viewer, switchable in previews */
if(/embed/.test(location.hash))R.classList.add('embed');
{const m=/hero-(\w+)/.exec(location.hash);if(m)R.dataset.hero=m[1]}
$$('.bswitch button').forEach(b=>{b.setAttribute('aria-pressed',b.dataset.b===R.dataset.brand);b.addEventListener('click',()=>{R.dataset.brand=b.dataset.b;
 $$('.bswitch button').forEach(x=>x.setAttribute('aria-pressed',x===b));D.dispatchEvent(new Event('brand'))})});

/* Number formatting */
const fmt=K.fmt=(v,f)=>{f=f||'int';
 if(f==='money')return '$'+(v>=1e6?(v/1e6).toFixed(1).replace(/\.0$/,'')+'M':v>=1e3?Math.round(v/1e3)+'K':Math.round(v));
 if(f==='money0')return '$'+Math.round(v).toLocaleString('en-US');
 if(f==='pct')return Math.round(v)+'%';
 if(f==='dec1')return v.toFixed(1);
 if(f==='x')return v.toFixed(1)+'x';
 return Math.round(v).toLocaleString('en-US')};

/* Count-up */
function countUp(el){const to=+el.dataset.to,f=el.dataset.f,pre=el.dataset.pre||'',suf=el.dataset.suf||'';
 if(isStatic){el.textContent=pre+fmt(to,f)+suf;return}
 const t0=performance.now(),dur=+(el.dataset.dur||1400);
 const step=t=>{const p=Math.min(1,(t-t0)/dur),e=1-Math.pow(1-p,4);el.textContent=pre+fmt(to*e,f)+suf;if(p<1)requestAnimationFrame(step)};requestAnimationFrame(step)}
$$('.cu').forEach(el=>{el.textContent=(el.dataset.pre||'')+fmt(isStatic?+el.dataset.to:0,el.dataset.f)+(el.dataset.suf||'')});

/* Reveal: adds .in once, runs count-ups and draws inside */
const seen=new IntersectionObserver(es=>es.forEach(e=>{if(!e.isIntersecting)return;const t=e.target;t.classList.add('in');$$('.cu',t).concat(t.matches('.cu')?[t]:[]).forEach(c=>{if(!c._d){c._d=1;countUp(c)}});seen.unobserve(t)}),{threshold:.18,rootMargin:'0px 0px -6% 0px'});
$$('[data-r],.kpi,.ibar,.hbars,.fig,.cu,.track').forEach(el=>{if(isStatic){el.classList.add('in');$$('.cu',el).forEach(c=>{c._d=1;countUp(c)});if(el.matches('.cu')){el._d=1;countUp(el)}}else seen.observe(el)});

/* Hero words: pre-split headline into .w spans (keeps inner highlight spans) */
$$('[data-words]').forEach(h=>{let i=0;const walk=n=>{Array.from(n.childNodes).forEach(c=>{if(c.nodeType===3){const f=D.createDocumentFragment();c.textContent.split(/(\s+)/).forEach(s=>{if(!s)return;if(/^\s+$/.test(s)){f.appendChild(D.createTextNode(s));return}const w=D.createElement('span');w.className='w';w.style.setProperty('--i',i++);w.textContent=s;f.appendChild(w)});c.replaceWith(f)}else if(c.nodeType===1)walk(c)})};walk(h)});

/* Nav: solid once past the first band; scroll progress */
const nav=$('.nav'),prog=$('.progress'),hero=$('.hero');
const onScroll=()=>{const y=scrollY,h=D.documentElement.scrollHeight-innerHeight;if(prog)prog.style.setProperty('--sp',h>0?(y/h).toFixed(4):0);
 if(nav&&!nav.classList.contains('light'))nav.classList.toggle('solid',y>(hero?hero.offsetHeight-90:40));
 $$('.tl').forEach(tl=>{const r=tl.getBoundingClientRect(),p=Math.min(1,Math.max(0,(innerHeight*.6-r.top)/r.height));tl.style.setProperty('--p',p.toFixed(3));$$('.it',tl).forEach(it=>it.classList.toggle('on',it.getBoundingClientRect().top<innerHeight*.6))})};
addEventListener('scroll',onScroll,{passive:true});onScroll();

/* Letter swap */
$$('[data-ls]').forEach(a=>{const t=a.textContent;a.textContent='';const w=D.createElement('span');w.className='ls';w.setAttribute('aria-hidden','true');[...t].forEach((c,i)=>{const s=D.createElement('span');s.textContent=c===' '?' ':c;s.dataset.c=c===' '?' ':c;s.style.setProperty('--i',i);w.appendChild(s)});a.appendChild(w);a.setAttribute('aria-label',t)});

/* Arrow markup for .ar */
const ARR='<svg viewBox="0 0 16 16" fill="none" stroke="currentColor" stroke-width="1.7" stroke-linecap="round" stroke-linejoin="round"><path d="M3 8h10M9 4l4 4-4 4"/></svg>';
$$('.ar').forEach(a=>a.innerHTML=ARR+ARR);

/* Pointer effects: glow follow, spotlight, tilt with sheen, magnetic */
if(!reduce){
 $$('.btn-pri,.spot,.tilt').forEach(el=>el.addEventListener('pointermove',e=>{const r=el.getBoundingClientRect(),x=e.clientX-r.left,y=e.clientY-r.top;el.style.setProperty('--gx',x+'px');el.style.setProperty('--gy',y+'px');el.style.setProperty('--mx',x+'px');el.style.setProperty('--my',y+'px');
  if(el.classList.contains('tilt')){const rx=((y/r.height)-.5)*-6,ry=((x/r.width)-.5)*8;el.style.transform=`perspective(900px) rotateX(${rx}deg) rotateY(${ry}deg) translateY(-4px)`}}));
 $$('.tilt').forEach(el=>el.addEventListener('pointerleave',()=>el.style.transform=''));
 $$('.btn-mag').forEach(el=>{el.addEventListener('pointermove',e=>{const r=el.getBoundingClientRect();el.style.transform=`translate(${(e.clientX-r.left-r.width/2)*.22}px,${(e.clientY-r.top-r.height/2)*.32}px)`});el.addEventListener('pointerleave',()=>el.style.transform='')});
}

/* Sliding pill tabs: <div class="seg" data-for="groupName"> buttons with data-v */
K.seg=seg=>{if(seg._w)return;seg._w=1;const ind=D.createElement('span');ind.className='ind';seg.prepend(ind);const bs=$$('button',seg);seg.setAttribute('role','tablist');
 const place=b=>{ind.style.width=b.offsetWidth+'px';ind.style.transform=`translateX(${b.offsetLeft-4}px)`};
 const pick=(b,quiet)=>{bs.forEach(x=>{x.setAttribute('aria-selected',x===b);x.tabIndex=x===b?0:-1});place(b);if(!quiet)seg.dispatchEvent(new CustomEvent('pick',{detail:b.dataset.v}));
  if(seg.dataset.for)$$(`[data-pane="${seg.dataset.for}"]`).forEach(p=>p.hidden=p.dataset.v!==b.dataset.v)};
 bs.forEach((b,i)=>{b.setAttribute('role','tab');b.addEventListener('click',()=>pick(b));b.addEventListener('keydown',e=>{const d=e.key==='ArrowRight'?1:e.key==='ArrowLeft'?-1:0;if(!d)return;e.preventDefault();const n=bs[(i+d+bs.length)%bs.length];n.focus();pick(n)})});
 const start=bs.find(b=>b.getAttribute('aria-selected')==='true')||bs[0];requestAnimationFrame(()=>pick(start,true));new ResizeObserver(()=>place(bs.find(b=>b.getAttribute('aria-selected')==='true')||start)).observe(seg)};
$$('.seg').forEach(K.seg);

/* Step rail: the step nearest the reading line lights up */
$$('.steps').forEach(list=>{const its=$$('.step',list);const io=new IntersectionObserver(es=>es.forEach(e=>{if(e.isIntersecting){its.forEach(s=>s.classList.toggle('on',s===e.target));list.dispatchEvent(new CustomEvent('step',{detail:its.indexOf(e.target)}))}}),{rootMargin:'-45% 0px -50% 0px'});its.forEach(s=>io.observe(s));if(its[0])its[0].classList.add('on')});

/* Sortable tables */
K.sortable=t=>{if(t._w)return;t._w=1;const ths=$$('th[data-k]',t);ths.forEach((th,ci)=>{th.tabIndex=0;const go=()=>{const idx=Array.from(th.parentNode.children).indexOf(th),asc=th.getAttribute('aria-sort')!=='ascending';ths.forEach(x=>x.removeAttribute('aria-sort'));th.setAttribute('aria-sort',asc?'ascending':'descending');
 const tb=t.tBodies[0],rows=Array.from(tb.rows),first=new Map(rows.map(r=>[r,r.getBoundingClientRect().top]));
 rows.sort((a,b)=>{const x=a.cells[idx].dataset.s??a.cells[idx].textContent,y=b.cells[idx].dataset.s??b.cells[idx].textContent,nx=parseFloat(x),ny=parseFloat(y);const c=(!isNaN(nx)&&!isNaN(ny))?nx-ny:String(x).localeCompare(String(y));return asc?c:-c}).forEach(r=>tb.appendChild(r));
 if(!reduce)rows.forEach(r=>{const d=first.get(r)-r.getBoundingClientRect().top;if(d)r.animate([{transform:`translateY(${d}px)`},{transform:'none'}],{duration:420,easing:'cubic-bezier(.22,1,.36,1)'})})};
 th.addEventListener('click',go);th.addEventListener('keydown',e=>{if(e.key==='Enter'||e.key===' '){e.preventDefault();go()}})})};
$$('table[data-sortable]').forEach(K.sortable);

/* Comparison table: spotlight column + differences only */
$$('.ctab').forEach(c=>{const heads=$$('thead th[data-col]',c),n=heads.length,stage=$('.stage',c);stage.style.setProperty('--n',n);
 const pick=i=>{stage.style.setProperty('--ci',i);$$('tbody td',c).forEach(td=>td.classList.toggle('sel',+td.dataset.col===i));heads.forEach((h,j)=>$('.pn',h).setAttribute('aria-pressed',j===i));
  if(!reduce)$$(`tbody td[data-col="${i}"] .ck, tbody td[data-col="${i}"] span`,c).forEach((el,k)=>el.animate([{transform:'scale(.7)',opacity:.3},{transform:'none',opacity:1}],{duration:320,delay:k*35,easing:'ease-out',fill:'backwards'}))};
 heads.forEach((h,i)=>$('.pn',h).addEventListener('click',()=>pick(i)));
 $$('tr.feat',c).forEach(tr=>{const v=$$('td',tr).map(td=>td.dataset.v);if(v.every(x=>x===v[0]))tr.classList.add('same')});
 $$('tr.grp',c).forEach(g=>{let k=0,s=g.nextElementSibling;while(s&&!s.classList.contains('grp')){if(s.classList.contains('same'))k++;s=s.nextElementSibling}const h=$('.hid',g);if(h)h.textContent=k?k+' shared, hidden':'';});
 const sw=$('.sw-t',c);if(sw)sw.addEventListener('click',()=>{const on=sw.getAttribute('aria-checked')!=='true';sw.setAttribute('aria-checked',on);c.classList.toggle('diff',on)});
 pick(+(c.dataset.start||0))});

/* Range fill */
$$('input[type=range]').forEach(r=>{const f=()=>r.style.setProperty('--fill',((r.value-r.min)/(r.max-r.min)*100)+'%');r.addEventListener('input',f);f()});

/* Halftone sparkline with scrub (21st.dev #39900): <div class="spark" data-v="1,2,3" data-labels="a,b,c" data-f="money"> */
K.spark=el=>{const v=el.dataset.v.split(',').map(Number),lab=(el.dataset.labels||'').split(','),f=el.dataset.f,id='spk'+(K._n=(K._n||0)+1);
 const draw=()=>{const W=el.clientWidth,H=el.clientHeight;if(!W)return;const lo=Math.min(...v),hi=Math.max(...v),sp=(hi-lo)||1,y0=lo-sp*.15,y1=hi+sp*.1;
  const X=i=>4+i*(W-8)/(v.length-1),Y=x=>4+(1-(x-y0)/(y1-y0))*(H-6);const pts=v.map((x,i)=>[X(i),Y(x)]);
  let d='M'+pts[0][0]+','+pts[0][1];for(let i=1;i<pts.length;i++){const[p0,p1]=[pts[i-1],pts[i]],cx=(p0[0]+p1[0])/2;d+=`C${cx},${p0[1]} ${cx},${p1[1]} ${p1[0]},${p1[1]}`}
  const L=Math.round(W*1.6),last=pts[pts.length-1];
  el.innerHTML=`<svg aria-hidden="true"><defs><pattern id="${id}" width="4" height="4" patternUnits="userSpaceOnUse"><circle cx="2" cy="2" r="1" style="fill:var(--a)"/></pattern><clipPath id="${id}c"><rect x="-8" y="-8" height="${H+16}" width="${W+16}" class="clipr"/></clipPath></defs><g clip-path="url(#${id}c)"><path d="${d}L${last[0]},${H}L${pts[0][0]},${H}Z" fill="url(#${id})" opacity=".45"/><path d="${d}L${last[0]},${H}L${pts[0][0]},${H}Z" style="fill:var(--a)" opacity=".06"/></g><path class="ln draw" style="--L:${L}" d="${d}"/><line class="cur" x1="0" x2="0" y1="0" y2="${H}" style="stroke:var(--mute)" stroke-dasharray="2 3" opacity="0"/><circle class="dot" cx="${last[0]}" cy="${last[1]}" r="4" style="fill:var(--a)" stroke="#fff" stroke-width="2"/></svg><span class="tip"></span>`;
  const svg=$('svg',el),cur=$('.cur',svg),dot=$('.dot',svg),tip=$('.tip',el);
  el.onpointermove=e=>{const r=el.getBoundingClientRect(),i=Math.max(0,Math.min(v.length-1,Math.round((e.clientX-r.left-4)/(W-8)*(v.length-1)))),p=pts[i];cur.setAttribute('x1',p[0]);cur.setAttribute('x2',p[0]);cur.setAttribute('opacity',.5);dot.setAttribute('cx',p[0]);dot.setAttribute('cy',p[1]);tip.style.left=p[0]+'px';tip.textContent=(lab[i]?lab[i]+': ':'')+fmt(v[i],f)};
  el.onpointerleave=()=>{cur.setAttribute('opacity',0);dot.setAttribute('cx',last[0]);dot.setAttribute('cy',last[1])}};
 draw();new ResizeObserver(draw).observe(el)};
$$('.spark').forEach(K.spark);

/* Line chart: K.line(figEl,{labels,series:[{v,ghost,name}],f}) */
K.line=(fig,o)=>{const draw=()=>{const W=fig.clientWidth,H=fig.clientHeight;if(!W)return;const all=o.series.flatMap(s=>s.v),hi=Math.max(...all)*1.12,lo=0,pl=W<520?34:48,pb=28,pt=12,pr=12,n=o.labels.length;
 const X=i=>pl+i*(W-pl-pr)/(n-1),Y=v=>pt+(1-(v-lo)/(hi-lo))*(H-pt-pb);let g='';for(let k=0;k<=4;k++){const v=lo+(hi-lo)*k/4,y=Y(v);g+=`<line class="gridl" x1="${pl}" x2="${W-pr}" y1="${y}" y2="${y}"/><text class="ax" x="${pl-8}" y="${y+4}" text-anchor="end">${fmt(v,o.f)}</text>`}
 const step=W<520?Math.ceil(n/4):1;o.labels.forEach((l,i)=>{if(i%step===0||i===n-1)g+=`<text class="ax" x="${X(i)}" y="${H-6}" text-anchor="middle">${l}</text>`});
 o.series.forEach(s=>{const pts=s.v.map((v,i)=>[X(i),Y(v)]);const d='M'+pts.map(p=>p.join(',')).join('L');if(!s.ghost)g+=`<path d="${d}L${pts[n-1][0]},${Y(0)}L${pts[0][0]},${Y(0)}Z" style="fill:var(--a)" opacity=".08"/>`;g+=`<path class="ln ${s.ghost?'ghost':'draw'}" style="--L:${Math.round(W*2)}" d="${d}"/>`;
  if(!s.ghost){const p=pts[n-1];g+=`<circle cx="${p[0]}" cy="${p[1]}" r="5" style="fill:var(--a)" stroke="#fff" stroke-width="2"/><text x="${p[0]-8}" y="${p[1]-12}" text-anchor="end" style="font:700 13px var(--f-m);fill:var(--ink)">${fmt(s.v[n-1],o.f)}</text>`}});
 fig.innerHTML=`<svg role="img" aria-label="${o.aria||'Line chart'}">${g}</svg>`};draw();if(fig._ro)fig._ro.disconnect();fig._ro=new ResizeObserver(draw);fig._ro.observe(fig)};

/* Column chart: K.cols(figEl,{labels,v,f,hi:index}) */
K.cols=(fig,o)=>{const draw=()=>{const W=fig.clientWidth,H=fig.clientHeight;if(!W)return;const n=o.v.length,mx=Math.max(...o.v)*1.15,pb=30,pt=24,slot=W/n,bw=Math.min(64,slot*.58);let g='';
 o.v.forEach((v,i)=>{const h=(v/mx)*(H-pb-pt),x=slot*i+(slot-bw)/2,y=H-pb-h,hiI=o.hi===i||(o.hi==null&&i===n-1);g+=`<rect x="${x}" y="${fig.classList.contains('in')||K.isStatic?y:H-pb}" width="${bw}" height="${fig.classList.contains('in')||K.isStatic?h:0}" data-y="${y}" data-h="${h}" rx="4" style="fill:${hiI?'var(--a)':'color-mix(in oklab,var(--a) 30%,var(--line2))'}"/><text class="ax" x="${x+bw/2}" y="${H-8}" text-anchor="middle">${o.labels[i]}</text><text x="${x+bw/2}" y="${y-8}" text-anchor="middle" style="font:600 12.5px var(--f-m);fill:var(--ink)">${fmt(v,o.f)}</text>`});
 fig.innerHTML=`<svg class="vb" role="img" aria-label="${o.aria||'Column chart'}">${g}</svg>`};draw();if(fig._ro)fig._ro.disconnect();fig._ro=new ResizeObserver(draw);fig._ro.observe(fig);
 const grow=()=>$$('rect',fig).forEach(r=>{r.setAttribute('y',r.dataset.y);r.setAttribute('height',r.dataset.h)});new MutationObserver(()=>{if(fig.classList.contains('in'))grow()}).observe(fig,{attributes:true,attributeFilter:['class']})};

/* ===== Kit v2 ===== */
/* Hero layers: one markup, five looks (html[data-hero]) */
$$('.hero[data-hv]').forEach(h=>{if($('.hbg',h))return;const bg=D.createElement('div');bg.className='hbg';bg.setAttribute('aria-hidden','true');
 const rays='<i class="ray" style="top:80px"></i>';
 bg.innerHTML=`<div class="hz"><b></b><i></i><i></i></div><div class="au"><i></i><i></i><i></i></div><div class="bm"><div class="gd"></div><div class="sp"></div>${rays}</div>`;h.prepend(bg)});
/* Preview hero picker */
$$('.bswitch [data-h]').forEach(b=>{b.setAttribute('aria-pressed',b.dataset.h===R.dataset.hero);b.addEventListener('click',()=>{R.dataset.hero=b.dataset.h;$$('.bswitch [data-h]').forEach(x=>x.setAttribute('aria-pressed',x===b));onScroll()})});

/* Flip and expand, wired on demand so injected markup can call K.wire(root) */
K.wire=root=>{
 $$('.seg',root).forEach(K.seg);$$('table[data-sortable]',root).forEach(K.sortable);
 $$('.flip',root).forEach(f=>{if(f._w)return;f._w=1;f.tabIndex=0;f.setAttribute('role','button');f.setAttribute('aria-pressed','false');if(!f.getAttribute('aria-label'))f.setAttribute('aria-label','Flip card for detail');
  const t=e=>{if(e.target.closest('a,input,.xbtn'))return;f.classList.toggle('flipped');f.setAttribute('aria-pressed',f.classList.contains('flipped'))};f.addEventListener('click',t);f.addEventListener('keydown',e=>{if(e.key==='Enter'||e.key===' '){e.preventDefault();t(e)}})});
 $$('[data-x]',root).forEach(c=>{if(c._w)return;c._w=1;const b=D.createElement('button');b.type='button';b.className='xbtn';b.setAttribute('aria-label','Open '+(c.dataset.x||'detail'));b.innerHTML='<svg width="14" height="14" viewBox="0 0 16 16" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round"><path d="M8 3v10M3 8h10"/></svg>';c.appendChild(b);
  c.addEventListener('click',e=>{if(e.target.closest('a,input,.seg')&&!e.target.closest('.xbtn'))return;K.openX(c)})})};
K.openX=card=>{const more=$('.xmore',card);if(!more)return;const ov=D.createElement('div');ov.className='xov';ov.innerHTML=`<div class="xp" role="dialog" aria-modal="true" aria-label="${card.dataset.x||'Detail'}"><button class="xclose" type="button" aria-label="Close">×</button><h2>${card.dataset.x||''}</h2><div class="xbody in">${more.innerHTML}</div></div>`;
 D.body.appendChild(ov);D.documentElement.style.overflow='hidden';const p=$('.xp',ov),a=card.getBoundingClientRect(),z=p.getBoundingClientRect();
 requestAnimationFrame(()=>ov.classList.add('on'));
 if(!reduce)p.animate([{transform:`translate(${a.left-z.left}px,${a.top-z.top}px) scale(${a.width/z.width},${a.height/z.height})`,opacity:.6},{transform:'none',opacity:1}],{duration:560,easing:'cubic-bezier(.22,1,.36,1)'});
 $$('.spark',p).forEach(K.spark);$$('.cu',p).forEach(c=>{c._d=1;countUp(c)});K.wire(p);card.dispatchEvent(new CustomEvent('xopen',{detail:p}));
 const close=()=>{D.removeEventListener('keydown',esc);const z2=p.getBoundingClientRect(),a2=card.getBoundingClientRect();ov.classList.remove('on');D.documentElement.style.overflow='';
  const fin=()=>{ov.remove();const xb=$('.xbtn',card);if(xb)xb.focus()};if(reduce){fin();return}p.animate([{transform:'none',opacity:1},{transform:`translate(${a2.left-z2.left}px,${a2.top-z2.top}px) scale(${a2.width/z2.width},${a2.height/z2.height})`,opacity:0}],{duration:380,easing:'cubic-bezier(.4,0,.2,1)'}).finished.then(fin,fin)};
 const esc=e=>{if(e.key==='Escape')close()};D.addEventListener('keydown',esc);$('.xclose',p).addEventListener('click',close);ov.addEventListener('click',e=>{if(e.target===ov)close()});$('.xclose',p).focus()};

/* Morph card: open on hover, keyboard focus or tap; arrows and dots move the frame carousel */
K.morph=mc=>{if(mc._w)return;mc._w=1;const tr=$('.mtrack',mc),n=$$('.msl',mc).length;let i=0;mc.tabIndex=0;mc.setAttribute('role','group');
 const ctl=D.createElement('div');ctl.className='mctl';ctl.innerHTML=`<button type="button" class="marr p" aria-label="Previous view"><svg width="14" height="14" viewBox="0 0 16 16" fill="none" stroke="currentColor" stroke-width="1.7" stroke-linecap="round"><path d="M10 3.5 5.5 8l4.5 4.5"/></svg></button><button type="button" class="marr n" aria-label="Next view"><svg width="14" height="14" viewBox="0 0 16 16" fill="none" stroke="currentColor" stroke-width="1.7" stroke-linecap="round"><path d="M6 3.5 10.5 8 6 12.5"/></svg></button><div class="mdots">${Array.from({length:n},(_,k)=>`<button type="button" aria-label="View ${k+1} of ${n}"></button>`).join('')}</div>`;$('.mf',mc).appendChild(ctl);
 const go=k=>{i=(k+n)%n;tr.style.transform=`translateX(${-i*100}%)`;$$('.mdots button',mc).forEach((b,j)=>b.setAttribute('aria-current',j===i))};go(0);
 $('.marr.p',ctl).onclick=e=>{e.stopPropagation();go(i-1)};$('.marr.n',ctl).onclick=e=>{e.stopPropagation();go(i+1)};$$('.mdots button',ctl).forEach((b,k)=>b.onclick=e=>{e.stopPropagation();go(k)});
 const set=o=>mc.classList.toggle('open',o);let tapped=false;
 mc.addEventListener('pointerenter',e=>{if(e.pointerType==='mouse')set(true)});mc.addEventListener('pointerleave',e=>{if(e.pointerType==='mouse'&&!tapped)set(false)});
 mc.addEventListener('pointerup',e=>{if(e.pointerType==='mouse'||e.target.closest('button'))return;tapped=!tapped;set(tapped)});
 mc.addEventListener('focus',()=>{try{if(mc.matches(':focus-visible'))set(true)}catch(x){set(true)}});mc.addEventListener('focusout',e=>{if(!mc.contains(e.relatedTarget)&&!tapped)set(false)});
 mc.addEventListener('keydown',e=>{if(e.key==='Escape'){tapped=false;set(false)}if(!mc.classList.contains('open'))return;if(e.key==='ArrowRight'){e.preventDefault();go(i+1)}if(e.key==='ArrowLeft'){e.preventDefault();go(i-1)}})};
$$('.mc').forEach(K.morph);

/* Deck engine: <main class="dk"> with <section class="ds"> slides, plus .dk-top/.dk-bar/.dk-idx built here */
K.deck=dk=>{R.classList.add('has-dk');const sl=$$('.ds',dk),N=sl.length;let cur=-1;const prog=$('.progress');
 const bar=D.createElement('div');bar.className='dk-bar';bar.innerHTML=`<button class="btn btn-ghost sm" type="button" data-p style="color:#fff">Back</button><button class="btn btn-pri sm" type="button" data-n><span class="sw"><span>Next slide</span><span>Next slide</span></span></button><span class="ctr"></span><span class="sp"></span><span class="pips">${sl.map((s,i)=>`<button type="button" aria-label="Slide ${i+1}"></button>`).join('')}</span><span class="label hint" style="color:rgba(255,255,255,.6)">Arrows move, G shows all slides</span>`;D.body.appendChild(bar);
 const idx=D.createElement('div');idx.className='dk-idx';idx.setAttribute('role','dialog');idx.setAttribute('aria-label','All slides');idx.innerHTML=`<button class="btn btn-ghost sm x" type="button" style="color:#fff">Close</button><ol>${sl.map((s,i)=>`<li><button type="button" data-i="${i}"><small>${i+1}</small>${(($('h1,h2',s)||{}).textContent||'').replace(/</g,'&lt;')}</button></li>`).join('')}</ol>`;D.body.appendChild(idx);
 const set=i=>{if(i===cur)return;cur=i;sl.forEach((s,j)=>s.classList.toggle('cur',j===i));R.classList.toggle('dk-light',sl[i].classList.contains('light'));$('.ctr',bar).textContent=(i+1)+' / '+N;$$('.pips button',bar).forEach((b,j)=>b.setAttribute('aria-current',j===i));if(prog)prog.style.setProperty('--sp',(i/(N-1)).toFixed(3));
  $$('.cu',sl[i]).forEach(c=>{if(!c._d){c._d=1;countUp(c)}});$$('.fig,.hbars,.ibar,.track,[data-r]',sl[i]).forEach(f=>f.classList.add('in'));sl[i].dispatchEvent(new CustomEvent('enter'));try{history.replaceState(null,'','#s'+(i+1))}catch(e){}};
 const bump=d=>{if(!reduce)dk.animate([{transform:'translateX(0)'},{transform:`translateX(${-d*34}px)`},{transform:'translateX(0)'}],{duration:420,easing:'cubic-bezier(.34,1.56,.64,1)'})};
 const go=i=>{if(i<0||i>=N){bump(i<0?-1:1);return}sl[i].scrollIntoView({behavior:reduce?'auto':'smooth',inline:'start',block:'nearest'});set(i)};K.go=go;
 dk.addEventListener('scroll',()=>set(Math.round(dk.scrollLeft/dk.clientWidth)),{passive:true});
 $('[data-n]',bar).onclick=()=>go(cur+1);$('[data-p]',bar).onclick=()=>go(cur-1);$$('.pips button',bar).forEach((b,i)=>b.onclick=()=>go(i));
 addEventListener('keydown',e=>{if(e.target.closest&&e.target.closest('input,textarea'))return;if(e.key==='ArrowRight'||e.key==='PageDown'||e.key===' '){e.preventDefault();go(cur+1)}else if(e.key==='ArrowLeft'||e.key==='PageUp'){e.preventDefault();go(cur-1)}else if(e.key==='g'||e.key==='G'){idx.classList.toggle('open')}else if(e.key==='Escape')idx.classList.remove('open')});
 $$('li button',idx).forEach(b=>b.onclick=()=>{idx.classList.remove('open');go(+b.dataset.i)});$('.x',idx).onclick=()=>idx.classList.remove('open');idx.onclick=e=>{if(e.target===idx)idx.classList.remove('open')};
 $$('[data-open-idx]').forEach(b=>b.onclick=()=>idx.classList.add('open'));$$('.ar',bar).forEach(a=>a.innerHTML=ARR+ARR);
 const h=/#s(\d+)/.exec(location.hash);const st=h?Math.min(N-1,+h[1]-1):0;requestAnimationFrame(()=>{dk.scrollLeft=st*dk.clientWidth;set(st)})};
/* ===== Kit v3 (11 Dec picks) ===== */
const vis=(el,cb)=>{if(!('IntersectionObserver' in window)){cb(true);return}new IntersectionObserver(es=>es.forEach(e=>cb(e.isIntersecting)),{threshold:0}).observe(el)};
const RAF=window.requestAnimationFrame?f=>requestAnimationFrame(f):f=>setTimeout(()=>f(Date.now()),16);
const heroIs=k=>R.dataset.hero===k;
const onHero=cb=>new MutationObserver(cb).observe(R,{attributes:true,attributeFilter:['data-hero']});
const esq=s=>String(s).replace(/&/g,'&amp;').replace(/"/g,'&quot;').replace(/</g,'&lt;');

/* Icons for orbit nodes and radar blips. Pick with "i" in the data, or a keyword in the label picks one. */
const ICO={mail:'<rect x="3" y="5" width="18" height="14" rx="2"/><path d="M3 7l9 6 9-6"/>',phone:'<path d="M5 4h4l2 5-2.5 1.5a11 11 0 0 0 5 5L15 13l5 2v4a2 2 0 0 1-2 2A16 16 0 0 1 3 6a2 2 0 0 1 2-2"/>',
 net:'<circle cx="6" cy="6" r="2"/><circle cx="18" cy="6" r="2"/><circle cx="12" cy="18" r="2"/><path d="M8 6h8M7 8l4 8M17 8l-4 8"/>',chart:'<path d="M4 20V10M10 20V4M16 20v-7M22 20H2"/>',
 users:'<circle cx="9" cy="8" r="3"/><path d="M3 20c0-3.3 2.7-6 6-6s6 2.7 6 6"/><circle cx="17" cy="9" r="2.5"/><path d="M15.5 14.2c3 .2 5.5 2.6 5.5 5.8"/>',userplus:'<circle cx="9" cy="8" r="3"/><path d="M3 20c0-3.3 2.7-6 6-6s6 2.7 6 6M18 8v6M15 11h6"/>',
 building:'<rect x="4" y="3" width="16" height="18" rx="1"/><path d="M9 7h1M14 7h1M9 11h1M14 11h1M9 15h1M14 15h1"/>',globe:'<circle cx="12" cy="12" r="9"/><path d="M3 12h18M12 3a14 14 0 0 1 0 18M12 3a14 14 0 0 0 0 18"/>',
 target:'<circle cx="12" cy="12" r="9"/><circle cx="12" cy="12" r="5"/><circle cx="12" cy="12" r="1"/>',coin:'<circle cx="12" cy="12" r="9"/><path d="M15 9.5c-.5-1-1.6-1.5-3-1.5-1.7 0-3 .8-3 2s1.3 1.7 3 2 3 .8 3 2-1.3 2-3 2c-1.4 0-2.5-.5-3-1.5M12 6v2M12 16v2"/>',
 clock:'<circle cx="12" cy="12" r="9"/><path d="M12 7v5l3 2"/>',cal:'<rect x="3" y="5" width="18" height="16" rx="2"/><path d="M3 10h18M8 3v4M16 3v4"/>',shield:'<path d="M12 3l8 3v6c0 4.5-3.4 8-8 9-4.6-1-8-4.5-8-9V6z"/><path d="M9 12l2 2 4-4"/>',
 cart:'<circle cx="9" cy="20" r="1.5"/><circle cx="18" cy="20" r="1.5"/><path d="M3 4h2l2.5 11h11l2-8H6.2"/>',zap:'<path d="M13 2L4 14h7l-1 8 9-12h-7z"/>',db:'<ellipse cx="12" cy="5" rx="8" ry="3"/><path d="M4 5v14c0 1.7 3.6 3 8 3s8-1.3 8-3V5M4 12c0 1.7 3.6 3 8 3s8-1.3 8-3"/>',
 file:'<path d="M14 3H6a1 1 0 0 0-1 1v16a1 1 0 0 0 1 1h12a1 1 0 0 0 1-1V8z"/><path d="M14 3v5h5M9 13h6M9 17h6"/>',check:'<circle cx="12" cy="12" r="9"/><path d="M8 12l3 3 5-6"/>',trend:'<path d="M3 17l6-6 4 4 8-8"/><path d="M15 7h6v6"/>',
 layers:'<path d="M12 3l9 5-9 5-9-5z"/><path d="M3 13l9 5 9-5"/>',heart:'<path d="M12 20s-7-4.4-7-10a4 4 0 0 1 7-2.6A4 4 0 0 1 19 10c0 5.6-7 10-7 10z"/>',flag:'<path d="M5 21V4M5 4h11l-2 4 2 4H5"/>',
 tag:'<path d="M3 12V4h8l10 10-8 8z"/><circle cx="7.5" cy="7.5" r="1.5"/>',pin:'<path d="M12 21s-7-6.5-7-12a7 7 0 0 1 14 0c0 5.5-7 12-7 12z"/><circle cx="12" cy="9" r="2.5"/>',swap:'<path d="M4 8h14l-3-3M20 16H6l3 3"/>',
 home:'<path d="M3 11l9-7 9 7v9a1 1 0 0 1-1 1h-5v-6H9v6H4a1 1 0 0 1-1-1z"/>',screen:'<rect x="3" y="4" width="18" height="12" rx="2"/><path d="M8 20h8M12 16v4"/>',video:'<rect x="3" y="6" width="13" height="12" rx="2"/><path d="M16 10l5-3v10l-5-3"/>',
 help:'<circle cx="12" cy="12" r="9"/><path d="M9.5 9a2.5 2.5 0 1 1 3.5 2.3c-.6.3-1 .9-1 1.7M12 17h.01"/>',leaf:'<path d="M5 19c0-8 6-14 15-14 0 9-6 15-14 15"/><path d="M5 19c3-4 6-6 10-8"/>'};
const ICK=[[/mail|email|sequence/i,'mail'],[/call|phone/i,'phone'],[/linkedin|network|partner|referr/i,'net'],[/hir|sdr|recruit|onboard|\bhr\b/i,'userplus'],[/office|texas|location|region|countr/i,'pin'],[/crm|moved|switch/i,'swap'],
 [/raise|series|fund|\$|price|cost|paid|fee|earn|share|budget|finance|saved|%/i,'coin'],[/order|cart|grocery|retail|apparel|store|resell|seller/i,'cart'],[/data|contact|list|api|record|file/i,'db'],[/week|day|time|deadline|renew|dec\b|month/i,'clock'],
 [/health|clinic|care|cycle/i,'heart'],[/\bit\b|tech|software|labs|tool/i,'layers'],[/test|match|verif|check/i,'check'],[/risk|backup|secur|safe/i,'shield'],[/option/i,'flag'],[/white label|brand|tag/i,'tag'],[/home|garden/i,'home'],
 [/screen|office screen/i,'screen'],[/video/i,'video'],[/support|help|question/i,'help'],[/ranch|farm/i,'leaf'],[/sales|marketing|team|people|delivery/i,'users'],[/report|page/i,'file'],[/agent|ask|signal/i,'zap'],[/specialty|target|gap/i,'target'],[/ops|operation/i,'chart']];
const ICF=['zap','target','trend','building','globe','chart','layers','flag'];
const icon=(it,i)=>{let k=it.i;if(!k||!ICO[k]){const m=ICK.find(([re])=>re.test(it.t+' '+(it.d||'')));k=m?m[1]:ICF[i%ICF.length]}return `<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">${ICO[k]}</svg>`};
K.icon=icon;

/* Orbit v4: icon nodes on tilted orbits that never stop on their own. Hovering a node stops the orbit and opens that node
   into a card; leaving lets it go. Tap pins a card open. 21st.dev #47167 Orbiting Circles, #29856 Expanding Icon Button, #44104 Orbit Card */
K.orbit=o=>{if(o._ob)return;o._ob=1;let items=[];try{items=JSON.parse(o.dataset.orbit)}catch(e){}const[cn,cl]=(o.dataset.center||'|').split('|');
 o.classList.add('v3','v4');const AR=1.18,H=100/AR,half=Math.ceil(items.length/2);
 const rings=[{rx:.27,ry:.12,tilt:-12,sp:-1/40},{rx:.44,ry:.2,tilt:8,sp:1/56}];
 const P=items.map((it,i)=>{const r=i<half?0:1,n=r?items.length-half:half,k=r?i-half:i;return{it,r,off:k/n*Math.PI*2+(r?.5:0)}});
 o.innerHTML=`<svg class="otrack" viewBox="0 0 100 ${H.toFixed(2)}" aria-hidden="true">${rings.map(r=>`<ellipse cx="50" cy="${(H/2).toFixed(2)}" rx="${r.rx*100}" ry="${r.ry*100}" transform="rotate(${r.tilt} 50 ${(H/2).toFixed(2)})"/>`).join('')}<line class="olink" x1="50" y1="${(H/2).toFixed(2)}" x2="50" y2="${(H/2).toFixed(2)}"/>${rings.map(()=>'<circle class="odot" r="1.1"/>').join('')}</svg><div class="core"><div><b>${cn}</b><span>${cl}</span></div></div>${P.map((p,i)=>`<span class="chip-o" style="--d:${300+i*90}ms"><button type="button" class="onode" aria-expanded="false" aria-label="${esq(p.it.t)}"><i class="oi">${icon(p.it,i)}</i><span class="ot"><b>${p.it.t}</b><em>${p.it.d||''}</em></span></button></span>`).join('')}<p class="ohint">Hover or tap an icon</p>`;
 const chips=$$('.chip-o',o),btns=$$('.onode',o),dots=$$('.odot',o),link=$('.olink',o);let t=0,last=0,open=-1,pinned=-1,on=true;const Q=[];
 const pos=(r,a)=>{const R0=rings[r],x=R0.rx*Math.cos(a),y=R0.ry*Math.sin(a),th=R0.tilt*Math.PI/180;return{X:x*Math.cos(th)-y*Math.sin(th),Y:x*Math.sin(th)+y*Math.cos(th),z:Math.sin(a)}};
 const draw=()=>{P.forEach((p,i)=>{const q=pos(p.r,p.off+t*Math.PI*2*rings[p.r].sp);Q[i]=q;const c=chips[i],act=i===open,s=act?1:.78+.24*(q.z+1)/2;
   c.style.left=(50+q.X*100).toFixed(2)+'%';c.style.top=(50+q.Y*100*AR).toFixed(2)+'%';c.style.zIndex=act?40:q.z>0?10+Math.round(q.z*5):1+Math.round((q.z+1)*2);
   c.style.setProperty('--s',s.toFixed(3));c.style.setProperty('--o',(act?1:.5+.5*(q.z+1)/2).toFixed(3));
   if(act){link.setAttribute('x2',(50+q.X*100).toFixed(2));link.setAttribute('y2',(H/2+q.Y*100).toFixed(2))}});
  dots.forEach((d,r)=>{const q=pos(r,t*Math.PI*2*rings[r].sp*2.4+r*2);d.setAttribute('cx',(50+q.X*100).toFixed(2));d.setAttribute('cy',(H/2+q.Y*100).toFixed(2))});link.style.opacity=open<0?0:1};
 const set=i=>{if(i===open)return;if(open>=0){chips[open].classList.remove('open');btns[open].setAttribute('aria-expanded','false')}open=i;
  if(i>=0){const q=Q[i]||{X:0,Y:0};chips[i].classList.toggle('sl',q.X>0.02);chips[i].classList.toggle('sb',q.Y>0.04);chips[i].classList.add('open');btns[i].setAttribute('aria-expanded','true')}o.classList.toggle('held',i>=0);draw()};
 const loop=now=>{if(!on)return;const dt=last?Math.min(now-last,60):16;last=now;if(open<0)t+=dt/1000;draw();RAF(loop)};
 btns.forEach((b,i)=>{b.addEventListener('pointerenter',e=>{if(e.pointerType==='mouse'&&pinned<0)set(i)});b.addEventListener('pointerleave',e=>{if(e.pointerType==='mouse'&&pinned<0)set(-1)});
  b.addEventListener('focus',()=>{if(pinned<0)set(i)});b.addEventListener('blur',()=>{if(pinned<0)set(-1)});
  b.addEventListener('click',()=>{if(pinned===i){pinned=-1;set(-1)}else{pinned=i;set(-1);set(i)}})});
 D.addEventListener('pointerdown',e=>{if(pinned>=0&&!e.target.closest('.onode')){pinned=-1;set(-1)}});o.addEventListener('keydown',e=>{if(e.key==='Escape'){pinned=-1;set(-1)}});
 draw();if(!reduce&&!isStatic){vis(o,v=>{if(v&&!on){on=true;last=0;RAF(loop)}else if(!v)on=false});RAF(loop)}else on=false};
$$('.orbit[data-orbit]').forEach(K.orbit);

/* Radar v4: icon blips. When the sweep passes one, a small card pops out beside it, one card at a time, so labels never overlap.
   Hover or tap a blip to read it. 21st.dev #10759 Radar Effect (Aceternity) */
$$('.hero[data-hv] .hvis').forEach(v=>{const h=v.closest('.hero'),ob=$('.orbit',v);let items=[];try{items=JSON.parse(h.dataset.radar||(ob&&ob.dataset.orbit)||'[]')}catch(e){}if(!items.length)return;
 const[cn,cl]=(h.dataset.radarCenter||(ob&&ob.dataset.center)||'|').split('|'),lab=h.dataset.radarLabel||'picked up on this scan';
 const B=items.map((it,i)=>{const a=(i*137.5+28)%360,r=.36+((i*.618)%1)*.5;return{it,a,x:50+50*r*Math.sin(a*Math.PI/180),y:50-50*r*Math.cos(a*Math.PI/180)}});
 const rd=D.createElement('div');rd.className='radar v4';
 rd.innerHTML=`<div class="rscope"><i class="rr" style="--s:1"></i><i class="rr" style="--s:.74"></i><i class="rr" style="--s:.48"></i><i class="rr" style="--s:.22"></i><i class="rx"></i><i class="ry"></i><div class="rsw"></div><i class="rc"></i>${B.map((b,i)=>`<div class="blip${b.x>50?' lft':''}${b.y<26?' top':b.y>74?' bot':''}" style="left:${b.x.toFixed(1)}%;top:${b.y.toFixed(1)}%"><button type="button" class="bd" aria-label="${esq(b.it.t)}">${icon(b.it,i)}</button><span class="bc" role="status"><b>${b.it.t}</b><em>${b.it.d||''}</em></span></div>`).join('')}</div>
 <div class="rread"><div class="rstat"><b>${cn}</b><span>${cl}</span></div><div class="rlive"><span class="label"><b class="rn">0</b> of ${B.length} ${lab}</span><p class="rlast">The first one shows as the hand passes it</p></div></div>`;
 v.appendChild(rd);const sw=$('.rsw',rd),bl=$$('.blip',rd),rn=$('.rn',rd),rl=$('.rlast',rd),seen=new Set();let ang=0,last=0,on=false,hold=-1,cur=-1,tmr=0;
 const pop=i=>{if(cur>=0&&cur!==i)bl[cur].classList.remove('pop');cur=i;if(i>=0)bl[i].classList.add('pop')};
 const hit=i=>{const e=bl[i];e.classList.remove('hit');void e.offsetWidth;e.classList.add('hit','seen');seen.add(i);rn.textContent=seen.size;rl.innerHTML=`<b>${B[i].it.t}</b> ${B[i].it.d||''}`;
  if(hold<0){pop(i);clearTimeout(tmr);tmr=setTimeout(()=>{if(hold<0&&cur===i)pop(-1)},2600)}};
 const loop=now=>{if(!on)return;const dt=last?Math.min(now-last,60):16;last=now;const prev=ang;ang=(ang+dt/7000*360)%360;sw.style.transform=`rotate(${ang}deg)`;
  B.forEach((b,i)=>{const crossed=prev<=ang?(b.a>prev&&b.a<=ang):(b.a>prev||b.a<=ang);if(crossed)hit(i)});RAF(loop)};
 $$('.bd',rd).forEach((b,i)=>{const p=b.parentNode;p.addEventListener('pointerenter',e=>{if(e.pointerType==='mouse'){hold=i;pop(i)}});p.addEventListener('pointerleave',e=>{if(e.pointerType==='mouse'&&hold===i){hold=-1;pop(-1)}});
  b.addEventListener('focus',()=>{hold=i;pop(i)});b.addEventListener('blur',()=>{if(hold===i){hold=-1;pop(-1)}});b.addEventListener('click',()=>{hold=hold===i?-1:i;pop(hold)})});
 const run=()=>{const want=heroIs('radar')&&!reduce&&!isStatic;if(want&&!on){on=true;last=0;RAF(loop)}else if(!want)on=false};
 if(reduce||isStatic){B.forEach((b,i)=>{seen.add(i);bl[i].classList.add('seen')});rn.textContent=B.length;rl.innerHTML=`<b>${B[0].it.t}</b> ${B[0].it.d||''}`;sw.style.transform='rotate(40deg)';pop(0)}
 vis(rd,v2=>{if(v2)run();else on=false});onHero(run);run()});

/* Lift hero: a ruled field at rest, Stack's cards that rise and spread as you scroll */
{const hs=$$('.hero[data-hv]');const lp=()=>hs.forEach(h=>{const p=Math.max(0,Math.min(1,scrollY/Math.max(1,h.offsetHeight*.5)));h.style.setProperty('--lp',(isStatic?0:p).toFixed(3))});addEventListener('scroll',lp,{passive:true});lp()}

/* Confluence hero: a transit map of the page's sources. Each source is one solid line with its name on it, and the lines turn
   side by side into one trunk that runs down to the figure cards. Idea from 21st.dev #48843 Data Confluence Hero, drawn flat. */
$$('.hero[data-hv]').forEach(h=>{const bg=$('.hbg',h);if(!bg)return;const ob=$('.orbit',h);let tags=[];
 try{tags=JSON.parse(h.dataset.flow||'null')}catch(e){}if(!tags){let it=[];try{it=JSON.parse(ob?ob.dataset.orbit:'[]')}catch(e){}tags=it.map(x=>['',x.t])}
 tags=tags.slice(0,6).map(t=>t[1]);const n=tags.length;if(!n)return;
 const col=['var(--g1)','var(--a)','#fff','var(--g2)','var(--a-hi)','var(--a-tint)'],W=13,gap=6,rowH=n>5?92:104,X0=8,TX=560,R=34;
 let s='';tags.forEach((t,i)=>{const y=70+i*rowH,x=TX-i*(W+gap),r=R+(n-1-i)*(W+gap)*.55;
  s+=`<path class="ln2" style="--d:${(i*.09).toFixed(2)}s" stroke="${col[i%6]}" d="M${X0+9},${y}H${x-r}Q${x},${y} ${x},${y+r}V1400"/><circle class="stn" cx="${X0+9}" cy="${y}" r="10" stroke="${col[i%6]}"/><text x="${X0+30}" y="${y-19}">${esq(t)}</text>`;
  if(!reduce&&!isStatic)s+=`<circle class="trn" r="4" opacity="0"><set attributeName="opacity" to="1" begin="${2+i*.7}s"/><animateMotion dur="9s" begin="${2+i*.7}s" repeatCount="indefinite" path="M${X0+9},${y}H${x-r}Q${x},${y} ${x},${y+r}V1400"/></circle>`});
 const box=D.createElement('div');box.className='cf';box.innerHTML=`<svg viewBox="0 0 640 ${70+n*rowH+40}" preserveAspectRatio="xMidYMin meet">${s}</svg>`;bg.appendChild(box)});

$$('.dk').forEach(K.deck);
K.wire(D);
})();
