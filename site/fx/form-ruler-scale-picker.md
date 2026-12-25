# Ruler Scale Picker (Forms & Inputs)

> A budget picker built like a measuring tape: drag or fling the ruler under a fixed needle, it glides with friction and snaps to the nearest step while the large figure counts along.

Source: https://promptium-jet.vercel.app/fx/form-ruler-scale-picker.md · Live demo: https://promptium-jet.vercel.app/fx/run.html#form-ruler-scale-picker · Library: https://promptium-jet.vercel.app

Tags: form, slider, ruler, inertia, canvas

License: MIT (free for personal and commercial use). See https://promptium-jet.vercel.app/legal.html

## Instructions for the AI implementing this

1. The code below is a complete, working HTML snippet with no libraries (the Fonts effects only load Google Fonts). Recreate the same visual effect in the user's project.
2. Adapt it to the user's stack (plain HTML, React, Vue, Svelte, Next.js, etc.). In React, put the markup in JSX, the CSS in the component's stylesheet, and run the script in a `useEffect` with cleanup (cancel `requestAnimationFrame`, remove event listeners).
3. Scope it: the demo fills the whole viewport (`html, body` rules, `position: fixed`, `innerWidth`). If the user wants it inside a section, size it to that container instead (use the container's `getBoundingClientRect()` and a `ResizeObserver`), and prefix CSS class names to avoid collisions.
4. Keep the auto-demo behavior only if the user wants motion without interaction; otherwise remove it (scripts that animate on their own until a pointer event, or toggle a `.demo` class).
5. Respect `prefers-reduced-motion` and keep `devicePixelRatio` handling for sharp canvases. A canvas needs both its pixel size (`width`/`height` attributes, times devicePixelRatio) and a CSS size (for example `width:100%;height:100%`), or it will look cropped on high-density screens.
6. If the code loads Google Fonts, keep the `<link>` tags (or self-host the same font files, which are under the SIL Open Font License).

## Customize

- `STEP ($50)`: value per tick
- `PX (12)`: pixels between ticks
- `range ($0 to $10,000)`: min and max
- `friction (0.9)`: fling decay per frame

## Code

```html
<div class="fm"><h2>Monthly budget</h2><p>Drag or fling the ruler, or focus it and use the arrow keys.</p><div class="val" aria-hidden="true"><span>$</span><b id="vb">2,400</b><small>/ month</small></div><div class="rl" id="rl" role="slider" tabindex="0" aria-label="Monthly budget" aria-valuemin="0" aria-valuemax="10000" aria-valuenow="2400"><canvas id="rc"></canvas><i class="nd"></i></div><div class="pr"><button type="button" data-v="1000" aria-pressed="false">$1k</button><button type="button" data-v="2500" aria-pressed="false">$2.5k</button><button type="button" data-v="5000" aria-pressed="false">$5k</button><button type="button" data-v="8000" aria-pressed="false">$8k</button></div></div>
<style>
html,body{margin:0;height:100%;overflow:hidden}
*,*::before,*::after{box-sizing:border-box}button,input,select,textarea{font:inherit;color:inherit}button{cursor:pointer}:focus-visible{outline:2px solid var(--ring,#d9b27c);outline-offset:3px}.sr{position:absolute;width:1px;height:1px;overflow:hidden;clip:rect(0 0 0 0);white-space:nowrap}body{background:radial-gradient(120% 80% at 50% 0,#1c1b20,#0b0b0d 70%);color:#ece8e1;font-family:-apple-system,BlinkMacSystemFont,'Segoe UI',system-ui,sans-serif;-webkit-font-smoothing:antialiased;margin:0}body{display:grid;place-items:center}:root{--ac:#d9b27c;--ring:#d9b27c}html,body{overflow-y:auto!important;overflow-x:hidden!important}body{place-items:safe center;padding:14px 0}.fm{width:min(92vw,400px);padding:clamp(18px,4vw,28px);border-radius:22px;background:#141418;box-shadow:inset 0 0 0 1px #ffffff10,0 50px 100px -40px #000}.fm h2{margin:0 0 4px;font:600 18px -apple-system,BlinkMacSystemFont,'Segoe UI',system-ui,sans-serif;letter-spacing:-.01em}.fm>p{margin:0 0 18px;font-size:13px;line-height:1.5;color:#8d8a93}.fl{display:block;margin-bottom:14px}.fl>span{display:block;font-size:12px;color:#9d99a2;margin-bottom:6px}.fl input{width:100%;height:46px;padding:0 14px;border-radius:12px;border:1px solid #2a2a31;background:#0e0e11;outline:0;transition:border-color .3s,box-shadow .3s}.fl input:focus,.fl.is input{border-color:var(--ac);box-shadow:0 0 0 4px #d9b27c22}.fl input::placeholder{color:#55535b}.btn{width:100%;height:48px;border:0;border-radius:14px;background:var(--ac);color:#17130d;font-weight:650;transition:transform .4s cubic-bezier(.16,1,.3,1),background .3s}.btn:hover{transform:translateY(-1px)}.btn:disabled{background:#2a2a31;color:#77747d;cursor:default;transform:none}.val{display:flex;align-items:baseline;justify-content:center;gap:6px;margin:6px 0 16px;font-variant-numeric:tabular-nums}.val span{font:400 26px 'Iowan Old Style','Palatino Linotype',Palatino,'Book Antiqua',Georgia,serif;color:#8d8a93}.val b{font:400 clamp(44px,13vw,64px)/1 'Iowan Old Style','Palatino Linotype',Palatino,'Book Antiqua',Georgia,serif;letter-spacing:-.03em}.val small{font-size:13px;color:#8d8a93}.rl{position:relative;height:76px;border-radius:14px;background:#0e0e11;box-shadow:inset 0 0 0 1px #24242b;touch-action:none;cursor:grab;outline-offset:3px;-webkit-mask:linear-gradient(90deg,transparent,#000 18%,#000 82%,transparent);mask:linear-gradient(90deg,transparent,#000 18%,#000 82%,transparent)}.rl:active{cursor:grabbing}.rl canvas{position:absolute;inset:0;width:100%;height:100%}.nd{position:absolute;left:50%;top:8px;bottom:8px;width:2px;margin-left:-1px;border-radius:2px;background:var(--ac);box-shadow:0 0 14px #d9b27c88}.nd::before{content:'';position:absolute;top:-6px;left:-4px;border:5px solid transparent;border-top-color:var(--ac)}.pr{display:flex;gap:8px;margin-top:16px}.pr button{flex:1;height:36px;border-radius:10px;border:1px solid #2a2a31;background:none;font-size:13px;color:#b8b4bd;transition:border-color .3s,color .3s,background .3s}.pr button:hover{border-color:#d9b27c88;color:#fff}.pr button[aria-pressed=true]{background:#d9b27c1c;border-color:var(--ac);color:#fff}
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
const rl=$('#rl'),cv=$('#rc'),g=cv.getContext('2d'),vb=$('#vb'),PB=$$('.pr button');const STEP=50,PX=12,MAX=10000/STEP;let W=0,H=0,dpr=1;
const fmt=v=>v.toLocaleString('en-US');
function fit(){dpr=Math.min(devicePixelRatio||1,2);W=rl.clientWidth;H=rl.clientHeight;cv.width=W*dpr;cv.height=H*dpr;g.setTransform(dpr,0,0,dpr,0,0);render(I.s.p,true)}
function render(p,settled){g.clearRect(0,0,W,H);const c=W/2,span=Math.ceil(c/PX)+1;g.textAlign='center';g.font='500 10px ui-monospace,Menlo,monospace';
 for(let u=Math.floor(p)-span;u<=Math.ceil(p)+span;u++){if(u<0||u>MAX)continue;const x=c+(u-p)*PX,dist=Math.abs(x-c)/c,a=clamp(1-dist*.85,0,1),mj=u%10===0,md=u%5===0,h=mj?30:md?20:12;
  g.strokeStyle=`rgba(236,232,225,${(mj?.9:.45)*a})`;g.lineWidth=mj?1.5:1;g.beginPath();g.moveTo(x,H-12);g.lineTo(x,H-12-h);g.stroke();
  if(mj){g.fillStyle=`rgba(236,232,225,${.7*a})`;g.fillText((u*STEP/1000)+'k',x,16)}}
 const v=clamp(Math.round(p),0,MAX)*STEP;vb.textContent=fmt(v);if(settled){rl.setAttribute('aria-valuenow',v);rl.setAttribute('aria-valuetext','$'+fmt(v)+' per month');PB.forEach(b=>b.setAttribute('aria-pressed',+b.dataset.v===v))}}
const I=Inertia({v:2400/STEP,min:0,max:MAX,render});I.bind(rl,'x',()=>PX);
rl.addEventListener('keydown',e=>{const m={ArrowRight:1,ArrowUp:1,ArrowLeft:-1,ArrowDown:-1,PageUp:10,PageDown:-10}[e.key];const cur=I.s.tgt!==null?I.s.tgt:Math.round(I.s.p);
 if(m){e.preventDefault();I.to(cur+m)}else if(e.key==='Home'){e.preventDefault();I.to(0)}else if(e.key==='End'){e.preventDefault();I.to(MAX)}});
PB.forEach(b=>b.addEventListener('click',()=>I.to(+b.dataset.v/STEP)));
addEventListener('resize',fit);fit();
demo(()=>I.to(Math.round(Math.random()*160+10)),2300);
</script>
```
