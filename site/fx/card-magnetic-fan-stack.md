# Magnetic Fan Stack (Cards)

> A tidy stack of collection cards that fans out into an arc when the pointer arrives, with the card under the cursor lifting and its neighbours leaning toward it; click any card to send it to the front.

Source: https://promptium-jet.vercel.app/fx/card-magnetic-fan-stack.md · Live demo: https://promptium-jet.vercel.app/fx/run.html#card-magnetic-fan-stack · Library: https://promptium-jet.vercel.app

Tags: cards, stack, fan, magnetic, spring

License: MIT (free for personal and commercial use). See https://promptium-jet.vercel.app/legal.html

## Instructions for the AI implementing this

1. The code below is a complete, working HTML snippet with no libraries (the Fonts effects only load Google Fonts). Recreate the same visual effect in the user's project.
2. Adapt it to the user's stack (plain HTML, React, Vue, Svelte, Next.js, etc.). In React, put the markup in JSX, the CSS in the component's stylesheet, and run the script in a `useEffect` with cleanup (cancel `requestAnimationFrame`, remove event listeners).
3. Scope it: the demo fills the whole viewport (`html, body` rules, `position: fixed`, `innerWidth`). If the user wants it inside a section, size it to that container instead (use the container's `getBoundingClientRect()` and a `ResizeObserver`), and prefix CSS class names to avoid collisions.
4. Keep the auto-demo behavior only if the user wants motion without interaction; otherwise remove it (scripts that animate on their own until a pointer event, or toggle a `.demo` class).
5. Respect `prefers-reduced-motion` and keep `devicePixelRatio` handling for sharp canvases. A canvas needs both its pixel size (`width`/`height` attributes, times devicePixelRatio) and a CSS size (for example `width:100%;height:100%`), or it will look cropped on high-density screens.
6. If the code loads Google Fonts, keep the `<link>` tags (or self-host the same font files, which are under the SIL Open Font License).

## Customize

- `FAN`: titles, volume labels and the three colours of each card
- `spread (2.6 card widths)`: how wide the arc opens
- `rot (28deg)`: total rotation across the arc
- `lift (26px) / falloff (3.2)`: how high the hovered card rises and how quickly neighbours drop off
- `spring (.12)`: follow speed of the fan and the lean

## Code

```html
<div class="stage" id="st" role="group" aria-label="Collections"><button class="fc" style="--a:#d9c3a5;--b:#6b4f3a;--ink:#f4e9da" aria-label="Salt and Stone, Vol. 01"><span class="art"><i class="o1"></i><i class="o2"></i><i class="o3"></i></span><span class="meta"><small>Vol. 01</small><b>Salt &amp; Stone</b><em>Field recordings · 12 tracks</em></span></button><button class="fc" style="--a:#1f3b34;--b:#8fbfa6;--ink:#e7f2ea" aria-label="Night Garden, Vol. 02"><span class="art"><i class="o1"></i><i class="o2"></i><i class="o3"></i></span><span class="meta"><small>Vol. 02</small><b>Night Garden</b><em>Field recordings · 12 tracks</em></span></button><button class="fc" style="--a:#2a2742;--b:#c9b7ff;--ink:#efeaff" aria-label="Paper Moon, Vol. 03"><span class="art"><i class="o1"></i><i class="o2"></i><i class="o3"></i></span><span class="meta"><small>Vol. 03</small><b>Paper Moon</b><em>Field recordings · 12 tracks</em></span></button><button class="fc" style="--a:#20384f;--b:#9cc7e0;--ink:#e6f2fa" aria-label="Low Tide, Vol. 04"><span class="art"><i class="o1"></i><i class="o2"></i><i class="o3"></i></span><span class="meta"><small>Vol. 04</small><b>Low Tide</b><em>Field recordings · 12 tracks</em></span></button><button class="fc" style="--a:#4a2320;--b:#ffb38a;--ink:#fff0e6" aria-label="Ember Hours, Vol. 05"><span class="art"><i class="o1"></i><i class="o2"></i><i class="o3"></i></span><span class="meta"><small>Vol. 05</small><b>Ember Hours</b><em>Field recordings · 12 tracks</em></span></button></div><p class="hint" aria-hidden="true">Hover to fan · click to bring forward</p><p class="sr" id="live" aria-live="polite"></p>
<style>
html,body{margin:0;height:100%;overflow:hidden}
*,*::before,*::after{box-sizing:border-box}button,input,select,textarea{font:inherit;color:inherit}button{cursor:pointer}:focus-visible{outline:2px solid var(--ring,#8ab4ff);outline-offset:3px}.sr{position:absolute;width:1px;height:1px;overflow:hidden;clip:rect(0 0 0 0);white-space:nowrap}body{background:#0b0c10;color:#eef0f6;font-family:-apple-system,BlinkMacSystemFont,'Segoe UI',system-ui,sans-serif;-webkit-font-smoothing:antialiased;margin:0}body{display:grid;place-items:center}.stage{position:relative;width:min(96vw,760px);height:min(86vh,440px);display:grid;place-items:center;touch-action:none}.fc{position:absolute;left:50%;top:50%;width:clamp(118px,22vmin,200px);aspect-ratio:3/4.2;margin:0;padding:0;border:0;border-radius:clamp(12px,2vmin,18px);background:var(--a);color:var(--ink);text-align:left;transform-origin:50% 135%;translate:-50% -50%;box-shadow:0 1px 0 #ffffff1a inset,0 24px 48px -22px #000d,0 2px 6px #0006;overflow:hidden;will-change:transform}.art{position:absolute;inset:0;background:radial-gradient(120% 80% at 20% 0,color-mix(in srgb,var(--b) 55%,transparent),transparent 60%),linear-gradient(170deg,var(--a),color-mix(in srgb,var(--a) 70%,#000))}.art i{position:absolute;border-radius:50%}.o1{width:70%;aspect-ratio:1;left:-12%;top:14%;background:radial-gradient(circle at 35% 35%,var(--b),color-mix(in srgb,var(--b) 30%,var(--a)) 70%);opacity:.9}.o2{width:36%;aspect-ratio:1;right:10%;top:9%;border:1.5px solid color-mix(in srgb,var(--ink) 55%,transparent)}.o3{width:120%;height:40%;left:-10%;bottom:-18%;border-radius:50% 50% 0 0!important;background:color-mix(in srgb,var(--a) 60%,#000)}.meta{position:absolute;left:0;right:0;bottom:0;padding:clamp(10px,1.8vmin,16px);display:grid;gap:2px;background:linear-gradient(transparent,#0008)}.meta small{font:600 clamp(8px,1.3vmin,10px) ui-monospace,SFMono-Regular,Menlo,Consolas,monospace;letter-spacing:.18em;text-transform:uppercase;opacity:.75}.meta b{font:400 clamp(14px,2.6vmin,21px)/1.1 Georgia,'Times New Roman',serif;letter-spacing:-.01em}.meta em{font-style:normal;font-size:clamp(8px,1.3vmin,11px);opacity:.7}.hint{position:fixed;bottom:clamp(8px,3vh,22px);left:0;right:0;text-align:center;font-size:12px;letter-spacing:.08em;color:#9aa0ae}
@media (prefers-reduced-motion:reduce){*{animation:none!important}}
</style>
<script>
const RM=matchMedia('(prefers-reduced-motion: reduce)').matches;let LIVE=true;const _stop=[];
function stopDemo(){if(!LIVE)return;LIVE=false;_stop.forEach(f=>f())}
['pointerdown','pointermove','keydown','wheel','touchstart'].forEach(t=>addEventListener(t,stopDemo,{once:true,passive:true,capture:true}));
function demo(fn,ms){const id=setInterval(()=>{if(LIVE)fn()},ms);_stop.push(()=>clearInterval(id));return id}
function later(fn,ms){const id=setTimeout(()=>{if(LIVE)fn()},ms);_stop.push(()=>clearTimeout(id));return id}
function loop(fn){let last=performance.now();(function f(n){const dt=Math.min(.05,(n-last)/1000);last=n;if(!document.hidden)fn(dt,n);requestAnimationFrame(f)})(last)}
const clamp=(v,a,b)=>v<a?a:v>b?b:v,lerp=(a,b,k)=>a+(b-a)*k,$=(s,r=document)=>r.querySelector(s),$$=(s,r=document)=>[...r.querySelectorAll(s)];
const ease=k=>1-Math.pow(1-k,4);function tween(dur,f){return new Promise(r=>{if(RM||!dur){f(1);r();return}const t0=performance.now();let done=false;(function st(n){if(done)return;const k=Math.min(1,(n-t0)/dur);f(ease(k));if(k<1)requestAnimationFrame(st);else{done=true;r()}})(t0);setTimeout(()=>{if(!done){done=true;f(1);r()}},dur+200)})}
const st=$('#st'),C=$$('.fc',st),N=C.length;let order=C.map((_,i)=>i),fan=0,fanT=0,px=.5,pxT=.5;
const S=C.map(()=>({x:0,y:0,r:0,s:1}));
function bring(ci){order=order.filter(i=>i!==ci).concat(ci);$('#live').textContent=C[ci].getAttribute('aria-label')+' moved to the front'}
st.addEventListener('pointermove',e=>{const r=st.getBoundingClientRect();fanT=1;pxT=clamp((e.clientX-r.left)/r.width,0,1)});
st.addEventListener('pointerleave',()=>{fanT=0;pxT=.5});
C.forEach((c,ci)=>{c.addEventListener('click',()=>bring(ci));c.addEventListener('focus',()=>{fanT=1;pxT=order.indexOf(ci)/(N-1)});c.addEventListener('blur',()=>{fanT=0})});
loop(()=>{const k=RM?1:.12;fan=lerp(fan,fanT,k);px=lerp(px,pxT,RM?1:.15);const cw=C[0].offsetWidth,spread=Math.min(st.clientWidth*.66,cw*2.6);
 order.forEach((ci,pos)=>{const t=pos/(N-1)-.5,back=N-1-pos,d=Math.abs(t+.5-px),near=Math.max(0,1-d*3.2);
  const tx=t*spread*fan+(px-.5)*14*fan*(1-near),ty=-near*26*fan+(1-fan)*back*-7,tr=t*28*fan+(px-.5)*4*fan,ts=1-(1-fan)*back*.035+near*.04*fan;
  const s=S[ci];s.x=lerp(s.x,tx,k);s.y=lerp(s.y,ty,k);s.r=lerp(s.r,tr,k);s.s=lerp(s.s,ts,k);
  C[ci].style.transform=`translate(${s.x.toFixed(2)}px,${s.y.toFixed(2)}px) rotate(${s.r.toFixed(3)}deg) scale(${s.s.toFixed(4)})`;C[ci].style.zIndex=fan>.5&&near>.7?50:pos+1})});
let ph=0;demo(()=>{ph=(ph+1)%220;if(ph<36||ph>=190)fanT=0;else{fanT=1;pxT=.5+.46*Math.sin((ph-36)/154*Math.PI*2)}if(ph===205)bring(order[0])},45);
</script>
```
