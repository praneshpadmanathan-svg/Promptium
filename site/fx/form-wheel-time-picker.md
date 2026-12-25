# 3D Wheel Time Picker (Forms & Inputs)

> A pickup time picker made of three rotating drums for hour, minute and AM or PM: drag, fling or scroll each one and it spins on a cylinder with friction and settles on the nearest value under a glass lens.

Source: https://promptium-jet.vercel.app/fx/form-wheel-time-picker.md · Live demo: https://promptium-jet.vercel.app/fx/run.html#form-wheel-time-picker · Library: https://promptium-jet.vercel.app

Tags: form, time-picker, 3d, wheel, inertia

License: MIT (free for personal and commercial use). See https://promptium-jet.vercel.app/legal.html

## Instructions for the AI implementing this

1. The code below is a complete, working HTML snippet with no libraries (the Fonts effects only load Google Fonts). Recreate the same visual effect in the user's project.
2. Adapt it to the user's stack (plain HTML, React, Vue, Svelte, Next.js, etc.). In React, put the markup in JSX, the CSS in the component's stylesheet, and run the script in a `useEffect` with cleanup (cancel `requestAnimationFrame`, remove event listeners).
3. Scope it: the demo fills the whole viewport (`html, body` rules, `position: fixed`, `innerWidth`). If the user wants it inside a section, size it to that container instead (use the container's `getBoundingClientRect()` and a `ResizeObserver`), and prefix CSS class names to avoid collisions.
4. Keep the auto-demo behavior only if the user wants motion without interaction; otherwise remove it (scripts that animate on their own until a pointer event, or toggle a `.demo` class).
5. Respect `prefers-reduced-motion` and keep `devicePixelRatio` handling for sharp canvases. A canvas needs both its pixel size (`width`/`height` attributes, times devicePixelRatio) and a CSS size (for example `width:100%;height:100%`), or it will look cropped on high-density screens.
6. If the code loads Google Fonts, keep the `<link>` tags (or self-host the same font files, which are under the SIL Open Font License).

## Customize

- `ITEM (36px)`: row height on the drum
- `ANG (20deg)`: angle between rows
- `R`: drum radius, from row height and angle
- `values`: hours 1 to 12, minutes in steps of 5, AM and PM

## Code

```html
<div class="fm"><h2>Pickup time</h2><p id="sum" aria-live="polite">Ready at <b>7:30 PM</b></p><div class="wh"><i class="lens" aria-hidden="true"></i><div class="col" id="c0" role="spinbutton" tabindex="0" aria-label="Hour"></div><span class="colon" aria-hidden="true">:</span><div class="col" id="c1" role="spinbutton" tabindex="0" aria-label="Minute"></div><div class="col ap" id="c2" role="spinbutton" tabindex="0" aria-label="AM or PM"></div></div><button class="btn" id="cf" type="button">Confirm pickup</button></div>
<style>
html,body{margin:0;height:100%;overflow:hidden}
*,*::before,*::after{box-sizing:border-box}button,input,select,textarea{font:inherit;color:inherit}button{cursor:pointer}:focus-visible{outline:2px solid var(--ring,#d9b27c);outline-offset:3px}.sr{position:absolute;width:1px;height:1px;overflow:hidden;clip:rect(0 0 0 0);white-space:nowrap}body{background:radial-gradient(120% 80% at 50% 0,#1c1b20,#0b0b0d 70%);color:#ece8e1;font-family:-apple-system,BlinkMacSystemFont,'Segoe UI',system-ui,sans-serif;-webkit-font-smoothing:antialiased;margin:0}body{display:grid;place-items:center}:root{--ac:#d9b27c;--ring:#d9b27c}html,body{overflow-y:auto!important;overflow-x:hidden!important}body{place-items:safe center;padding:14px 0}.fm{width:min(92vw,400px);padding:clamp(18px,4vw,28px);border-radius:22px;background:#141418;box-shadow:inset 0 0 0 1px #ffffff10,0 50px 100px -40px #000}.fm h2{margin:0 0 4px;font:600 18px -apple-system,BlinkMacSystemFont,'Segoe UI',system-ui,sans-serif;letter-spacing:-.01em}.fm>p{margin:0 0 18px;font-size:13px;line-height:1.5;color:#8d8a93}.fl{display:block;margin-bottom:14px}.fl>span{display:block;font-size:12px;color:#9d99a2;margin-bottom:6px}.fl input{width:100%;height:46px;padding:0 14px;border-radius:12px;border:1px solid #2a2a31;background:#0e0e11;outline:0;transition:border-color .3s,box-shadow .3s}.fl input:focus,.fl.is input{border-color:var(--ac);box-shadow:0 0 0 4px #d9b27c22}.fl input::placeholder{color:#55535b}.btn{width:100%;height:48px;border:0;border-radius:14px;background:var(--ac);color:#17130d;font-weight:650;transition:transform .4s cubic-bezier(.16,1,.3,1),background .3s}.btn:hover{transform:translateY(-1px)}.btn:disabled{background:#2a2a31;color:#77747d;cursor:default;transform:none}.wh{position:relative;display:flex;justify-content:center;align-items:center;gap:6px;height:min(190px,52vh);margin:4px 0 18px;border-radius:16px;background:#0e0e11;box-shadow:inset 0 0 0 1px #24242b;overflow:hidden;-webkit-mask:linear-gradient(transparent,#000 22%,#000 78%,transparent);mask:linear-gradient(transparent,#000 22%,#000 78%,transparent)}.col{position:relative;width:70px;height:100%;perspective:700px;touch-action:none;cursor:grab;border-radius:10px;outline-offset:-4px}.col.ap{width:60px}.col:active{cursor:grabbing}.col span{position:absolute;left:0;right:0;top:50%;height:36px;margin-top:-18px;display:grid;place-items:center;font:400 24px 'Iowan Old Style','Palatino Linotype',Palatino,'Book Antiqua',Georgia,serif;font-variant-numeric:tabular-nums;color:#77747d;backface-visibility:hidden;transition:color .2s}.col span.on{color:#f4efe6}.ap span{font:600 15px -apple-system,BlinkMacSystemFont,'Segoe UI',system-ui,sans-serif;letter-spacing:.06em}.colon{font:400 24px 'Iowan Old Style','Palatino Linotype',Palatino,'Book Antiqua',Georgia,serif;color:#77747d;margin:0 -2px 4px}.lens{position:absolute;left:10px;right:10px;top:50%;height:40px;margin-top:-20px;border-radius:10px;background:#ffffff09;box-shadow:inset 0 0 0 1px #ffffff14;pointer-events:none}#sum{font-size:14px;color:#b8b4bd}#sum b{color:#f4efe6;font-weight:600}
@media (prefers-reduced-motion:reduce){*{animation:none!important}}
</style>
<script>
const RM=matchMedia('(prefers-reduced-motion: reduce)').matches;let LIVE=true;const _stop=[];
function stopDemo(){if(!LIVE)return;LIVE=false;_stop.forEach(f=>f())}
['pointerdown','pointermove','keydown','wheel','touchstart'].forEach(t=>addEventListener(t,stopDemo,{once:true,passive:true,capture:true}));
function demo(fn,ms){const id=setInterval(()=>{if(LIVE&&!document.hidden)fn()},ms);_stop.push(()=>clearInterval(id));return id}
function later(fn,ms){const id=setTimeout(()=>{if(LIVE)fn()},ms);_stop.push(()=>clearTimeout(id));return id}
const clamp=(v,a,b)=>v<a?a:v>b?b:v,lerp=(a,b,k)=>a+(b-a)*k,$=(s,r=document)=>r.querySelector(s),$$=(s,r=document)=>[...r.querySelectorAll(s)];
function typeInto(el,s,ms,done){let i=0;el.value='';el.dispatchEvent(new Event('input',{bubbles:true}));const id=setInterval(()=>{if(!LIVE){clearInterval(id);return}el.value=s.slice(0,++i);el.dispatchEvent(new Event('input',{bubbles:true}));if(i>=s.length){clearInterval(id);if(done)later(done,0)}},ms);_stop.push(()=>clearInterval(id))}
function Inertia(o){const s={p:o.v,vel:0,drag:false,tgt:null};let raf=0;const kick=()=>{if(!raf)raf=requestAnimationFrame(frame)};
 function frame(){raf=0;if(s.drag)return;if(s.tgt!==null){s.p+=(s.tgt-s.p)*(RM?1:.18);if(Math.abs(s.tgt-s.p)<.002){s.p=s.tgt;s.tgt=null;o.render(s.p,true);return}}
  else{s.p+=s.vel;s.vel*=.9;if(s.p<o.min||s.p>o.max){s.p=clamp(s.p,o.min,o.max);s.vel=0}if(Math.abs(s.vel)<.05)s.tgt=clamp(Math.round(s.p),o.min,o.max)}o.render(s.p,false);kick()}
 return{s,kick,to(v){s.vel=0;s.tgt=clamp(Math.round(v),o.min,o.max);kick()},
  bind(el,axis,px){let last=0;el.addEventListener('pointerdown',e=>{s.drag=true;s.tgt=null;s.vel=0;last=axis==='x'?e.clientX:e.clientY;try{el.setPointerCapture(e.pointerId)}catch(_){}});
   el.addEventListener('pointermove',e=>{if(!s.drag)return;const c=axis==='x'?e.clientX:e.clientY,d=-(c-last)/px();last=c;s.p=clamp(s.p+d,o.min-.45,o.max+.45);s.vel=s.vel*.4+d*.6;o.render(s.p,false)});
   const up=()=>{if(!s.drag)return;s.drag=false;if(RM)s.vel=0;kick()};el.addEventListener('pointerup',up);el.addEventListener('pointercancel',up);
   el.addEventListener('wheel',e=>{e.preventDefault();s.tgt=null;const d=Math.abs(e.deltaX)>Math.abs(e.deltaY)?e.deltaX:e.deltaY;s.vel=clamp(s.vel+d/px()*.12,-3,3);if(RM){s.vel=0;s.tgt=clamp(Math.round(s.p+Math.sign(d)),o.min,o.max)}kick()},{passive:false})}}}
const V=[["1", "2", "3", "4", "5", "6", "7", "8", "9", "10", "11", "12"],["00", "05", "10", "15", "20", "25", "30", "35", "40", "45", "50", "55"],["AM","PM"]],ITEM=36,ANG=20,R=ITEM/2/Math.tan(ANG/2*Math.PI/180),sum=$('#sum'),cf=$('#cf');
const cols=V.map((vals,c)=>{const el=$('#c'+c);el.innerHTML=vals.map(v=>`<span>${v}</span>`).join('');const it=$$('span',el);
 const o={el,vals,it,render(p,settled){it.forEach((s,k)=>{const a=(k-p)*ANG;if(Math.abs(a)>95){s.style.visibility='hidden';return}s.style.visibility='';s.style.transform=`translateZ(${-R}px) rotateX(${-a}deg) translateZ(${R}px)`;s.style.opacity=Math.max(.08,Math.cos(a*Math.PI/180)**2);s.classList.toggle('on',Math.abs(k-p)<.5)});
  const i=clamp(Math.round(p),0,vals.length-1);el.setAttribute('aria-valuenow',i);el.setAttribute('aria-valuetext',vals[i]);el.setAttribute('aria-valuemin',0);el.setAttribute('aria-valuemax',vals.length-1);summary()}};
 o.I=Inertia({v:[6,6,1][c],min:0,max:vals.length-1,render:(p,s)=>o.render(p,s)});o.I.bind(el,'y',()=>ITEM);
 el.addEventListener('keydown',e=>{const m={ArrowDown:1,ArrowUp:-1,PageDown:3,PageUp:-3}[e.key];const cur=o.I.s.tgt!==null?o.I.s.tgt:Math.round(o.I.s.p);if(m){e.preventDefault();o.I.to(cur+m)}else if(e.key==='Home'){e.preventDefault();o.I.to(0)}else if(e.key==='End'){e.preventDefault();o.I.to(vals.length-1)}});
 return o});
function val(o){return o.vals[clamp(Math.round(o.I?o.I.s.p:0),0,o.vals.length-1)]}
function summary(){if(cols.length<3||!cols[2].I)return;sum.innerHTML=`Ready at <b>${val(cols[0])}:${val(cols[1])} ${val(cols[2])}</b>`}
cols.forEach(o=>o.render(o.I.s.p,true));
cf.addEventListener('click',()=>{cf.textContent=`Confirmed for ${val(cols[0])}:${val(cols[1])} ${val(cols[2])}`;setTimeout(()=>cf.textContent='Confirm pickup',2000)});
demo(()=>cols.forEach((o,c)=>later(()=>o.I.to(c===2?Math.round(Math.random()):Math.floor(Math.random()*12)),c*160)),2500);
</script>
```
