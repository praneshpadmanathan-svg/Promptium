# Odometer KPI Cards (Cards)

> Dashboard stat cards whose digits roll like a mechanical odometer to each new value while a sparkline redraws beneath and the change chip flips colour.

Source: https://promptium-jet.vercel.app/fx/card-odometer-kpi.md · Live demo: https://promptium-jet.vercel.app/fx/run.html#card-odometer-kpi · Library: https://promptium-jet.vercel.app

Tags: card, dashboard, numbers, odometer, sparkline

License: MIT (free for personal and commercial use). See https://promptium-jet.vercel.app/legal.html

## Instructions for the AI implementing this

1. The code below is a complete, working HTML snippet with no libraries (the Fonts effects only load Google Fonts). Recreate the same visual effect in the user's project.
2. Adapt it to the user's stack (plain HTML, React, Vue, Svelte, Next.js, etc.). In React, put the markup in JSX, the CSS in the component's stylesheet, and run the script in a `useEffect` with cleanup (cancel `requestAnimationFrame`, remove event listeners).
3. Scope it: the demo fills the whole viewport (`html, body` rules, `position: fixed`, `innerWidth`). If the user wants it inside a section, size it to that container instead (use the container's `getBoundingClientRect()` and a `ResizeObserver`), and prefix CSS class names to avoid collisions.
4. Keep the auto-demo behavior only if the user wants motion without interaction; otherwise remove it (scripts that animate on their own until a pointer event, or toggle a `.demo` class).
5. Respect `prefers-reduced-motion` and keep `devicePixelRatio` handling for sharp canvases. A canvas needs both its pixel size (`width`/`height` attributes, times devicePixelRatio) and a CSS size (for example `width:100%;height:100%`), or it will look cropped on high-density screens.
6. If the code loads Google Fonts, keep the `<link>` tags (or self-host the same font files, which are under the SIL Open Font License).

## Customize

- `KPI`: label, start value, prefix, suffix
- `roll .9s cubic-bezier`: digit roll timing
- `REFRESH (3200ms)`: demo update interval

## Code

```html
<svg width="0" height="0" style="position:absolute" aria-hidden="true"><defs><linearGradient id="kg" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#5468ff" stop-opacity=".25"/><stop offset="1" stop-color="#5468ff" stop-opacity="0"/></linearGradient></defs></svg><div class="rw" id="rw"></div>
<style>
html,body{margin:0;height:100%;overflow:hidden}
*,*::before,*::after{box-sizing:border-box}button,input,select,textarea{font:inherit;color:inherit}button{cursor:pointer}:focus-visible{outline:2px solid var(--ring,#8ab4ff);outline-offset:3px}.sr{position:absolute;width:1px;height:1px;overflow:hidden;clip:rect(0 0 0 0);white-space:nowrap}body{background:#eef1f8;color:#141a2e;font-family:-apple-system,BlinkMacSystemFont,'Segoe UI',system-ui,sans-serif;-webkit-font-smoothing:antialiased;margin:0}body{display:grid;place-items:center}.rw{display:flex;flex-wrap:wrap;gap:14px;justify-content:center;padding:16px}.kc{width:200px;padding:18px 18px 12px;border-radius:20px;background:linear-gradient(#ffffff,#f6f7fb);box-shadow:0 1px 0 #fff inset,0 18px 40px -24px #2b3a6b55,0 0 0 1px #e4e8f2}.kc small{display:flex;justify-content:space-between;align-items:center;font-size:12px;color:#6a7390;font-weight:600}.ch{padding:3px 8px;border-radius:99px;font-size:11px;background:#e2f8ee;color:#0f8a5f;transition:background .4s,color .4s}.ch.dn{background:#fde8ea;color:#c33a4c}.nm{display:flex;margin:10px 0 6px;font:700 30px/1 -apple-system,BlinkMacSystemFont,'Segoe UI',system-ui,sans-serif;letter-spacing:-.03em;color:#141a2e;height:32px;overflow:hidden;font-variant-numeric:tabular-nums}.dg{display:inline-block;height:32px;overflow:hidden}.dg span{display:flex;flex-direction:column;transition:transform .9s cubic-bezier(.2,.9,.2,1)}.dg span i{font-style:normal;height:32px;line-height:32px}svg{width:100%;height:44px;display:block}svg path.l{fill:none;stroke:#5468ff;stroke-width:2;stroke-linecap:round;stroke-linejoin:round;transition:stroke-dashoffset 1s ease}svg path.f{fill:url(#kg);transition:opacity .6s}
@media (prefers-reduced-motion:reduce){*{animation:none!important}}
</style>
<script>
const RM=matchMedia('(prefers-reduced-motion: reduce)').matches;let LIVE=true;const _stop=[];
function stopDemo(){if(!LIVE)return;LIVE=false;_stop.forEach(f=>f())}
['pointerdown','pointermove','keydown','wheel','touchstart'].forEach(t=>addEventListener(t,stopDemo,{once:true,passive:true,capture:true}));
function demo(fn,ms){const id=setInterval(()=>{if(LIVE)fn()},ms);_stop.push(()=>clearInterval(id));return id}
function later(fn,ms){const id=setTimeout(()=>{if(LIVE)fn()},ms);_stop.push(()=>clearTimeout(id));return id}
const clamp=(v,a,b)=>v<a?a:v>b?b:v,lerp=(a,b,k)=>a+(b-a)*k,$=(s,r=document)=>r.querySelector(s),$$=(s,r=document)=>[...r.querySelectorAll(s)];
const KPI=[["Revenue", 48210, "$", "", "+12.4%"], ["Active users", 9384, "", "", "+3.1%"], ["Churn", 2.4, "", "%", "-0.6%"]],rw=$('#rw');
const fmt=(v,dec)=>dec?v.toFixed(1):Math.round(v).toLocaleString('en-US');
const cards=KPI.map(([lab,v,pre,suf,ch])=>{const e=document.createElement('article');e.className='kc';e.innerHTML=`<small>${lab}<b class="ch">${ch}</b></small><div class="nm" aria-hidden="true"></div><p class="sr" aria-live="polite"></p><svg viewBox="0 0 160 44" preserveAspectRatio="none"><path class="f"/><path class="l"/></svg>`;rw.appendChild(e);return{e,v,pre,suf,dec:v%1!==0,pts:Array.from({length:12},()=>Math.random())}});
function digits(el,str){const old=[...el.children];el.innerHTML='';[...str].forEach((ch,i)=>{if(/\d/.test(ch)){const d=document.createElement('b');d.className='dg';d.innerHTML='<span>'+Array.from({length:10},(_,k)=>'<i>'+k+'</i>').join('')+'</span>';const s=d.firstChild;const prev=old[i]&&old[i].dataset.v;s.style.transform=`translateY(${-(prev?+prev:0)*32}px)`;d.dataset.v=ch;el.appendChild(d);requestAnimationFrame(()=>requestAnimationFrame(()=>{s.style.transform=`translateY(${-ch*32}px)`}))}else{const t=document.createElement('b');t.textContent=ch;t.style.fontWeight='inherit';el.appendChild(t)}})}
function spark(c){const P=c.pts,W=160,H=44;const d=P.map((p,i)=>(i?'L':'M')+(i/(P.length-1)*W).toFixed(1)+' '+(H-4-p*(H-10)).toFixed(1)).join(' ');const l=$('path.l',c.e),f=$('path.f',c.e);l.setAttribute('d',d);f.setAttribute('d',d+` L${W} ${H} L0 ${H}Z`);const len=l.getTotalLength?l.getTotalLength():300;l.style.transition='none';l.style.strokeDasharray=len;l.style.strokeDashoffset=RM?0:len;l.getBoundingClientRect();l.style.transition='';l.style.strokeDashoffset=0}
function show(c,delta){const s=c.pre+fmt(c.v,c.dec)+c.suf;digits($('.nm',c.e),s);$('.sr',c.e).textContent=s;if(delta!=null){const ch=$('.ch',c.e);ch.textContent=(delta>=0?'+':'')+delta.toFixed(1)+'%';ch.classList.toggle('dn',delta<0)}spark(c)}
cards.forEach(c=>show(c));
demo(()=>cards.forEach(c=>{const d=(Math.random()-.4)*8;c.v=Math.max(0,c.v*(1+d/100));c.pts.shift();c.pts.push(clamp(c.pts[c.pts.length-1]+(Math.random()-.45)*.5,0,1));show(c,d)}),3200);
</script>
```
