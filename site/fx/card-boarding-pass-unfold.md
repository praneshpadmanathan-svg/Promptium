# Unfolding Boarding Pass (Cards)

> A paper boarding pass folded in thirds: open it and the lower panels swing down one after another on real 3D hinges, with shading that lifts as each fold flattens, revealing seat details and a perforated barcode stub.

Source: https://promptium-jet.vercel.app/fx/card-boarding-pass-unfold.md · Live demo: https://promptium-jet.vercel.app/fx/run.html#card-boarding-pass-unfold · Library: https://promptium-jet.vercel.app

Tags: cards, 3d, fold, ticket, hinge

License: MIT (free for personal and commercial use). See https://promptium-jet.vercel.app/legal.html

## Instructions for the AI implementing this

1. The code below is a complete, working HTML snippet with no libraries (the Fonts effects only load Google Fonts). Recreate the same visual effect in the user's project.
2. Adapt it to the user's stack (plain HTML, React, Vue, Svelte, Next.js, etc.). In React, put the markup in JSX, the CSS in the component's stylesheet, and run the script in a `useEffect` with cleanup (cancel `requestAnimationFrame`, remove event listeners).
3. Scope it: the demo fills the whole viewport (`html, body` rules, `position: fixed`, `innerWidth`). If the user wants it inside a section, size it to that container instead (use the container's `getBoundingClientRect()` and a `ResizeObserver`), and prefix CSS class names to avoid collisions.
4. Keep the auto-demo behavior only if the user wants motion without interaction; otherwise remove it (scripts that animate on their own until a pointer event, or toggle a `.demo` class).
5. Respect `prefers-reduced-motion` and keep `devicePixelRatio` handling for sharp canvases. A canvas needs both its pixel size (`width`/`height` attributes, times devicePixelRatio) and a CSS size (for example `width:100%;height:100%`), or it will look cropped on high-density screens.
6. If the code loads Google Fonts, keep the `<link>` tags (or self-host the same font files, which are under the SIL Open Font License).

## Customize

- `--ph (26vh)`: height of each folded panel
- `hinge timing (.85s, second panel +.32s)`: how the folds follow each other
- `fold angle (178deg)`: how far each panel tucks behind
- `fields`: passenger, flight, gate, seat and boarding values
- `paper colours`: #f6f2ea face, #e4ddcf back

## Code

```html
<div class="bp" id="bp"><section class="pp p1" aria-label="Flight summary"><div class="tp"><span>Boarding pass</span><button id="tg" aria-expanded="false" aria-controls="det">Details</button></div><div class="rt"><div class="cd">LIS<small>Lisbon · 07:40</small></div><svg class="arc" viewBox="0 0 120 34" preserveAspectRatio="none" aria-hidden="true"><path d="M4 30 Q60 -8 116 30"/><circle cx="4" cy="30" r="3"/><circle cx="116" cy="30" r="3"/></svg><div class="cd" style="text-align:right">KEF<small>Reykjavik · 10:15</small></div></div></section><div class="h h2" id="det"><section class="pp" aria-label="Seat details"><div class="fl"><div><small>Passenger</small><b>A. Osei</b></div><div><small>Flight</small><b>NX 214</b></div><div><small>Gate</small><b>B12</b></div><div><small>Seat</small><b>14A</b></div><div><small>Boards</small><b>07:05</b></div><div><small>Zone</small><b>2</b></div></div></section><i class="bk"></i><div class="h h3"><section class="pp p3" aria-label="Barcode"><i class="n2"></i><svg class="bc" id="bc" viewBox="0 0 200 40" preserveAspectRatio="none" role="img" aria-label="Barcode"></svg><p>Scan at the gate. Doors close 15 min before departure.</p></section><i class="bk"></i></div></div></div>
<style>
html,body{margin:0;height:100%;overflow:hidden}
*,*::before,*::after{box-sizing:border-box}button,input,select,textarea{font:inherit;color:inherit}button{cursor:pointer}:focus-visible{outline:2px solid var(--ring,#8ab4ff);outline-offset:3px}.sr{position:absolute;width:1px;height:1px;overflow:hidden;clip:rect(0 0 0 0);white-space:nowrap}body{background:#0b0c10;color:#eef0f6;font-family:-apple-system,BlinkMacSystemFont,'Segoe UI',system-ui,sans-serif;-webkit-font-smoothing:antialiased;margin:0}body{display:grid;place-items:center}.bp{--ph:clamp(70px,26vh,124px);position:relative;width:min(92vw,430px);height:calc(var(--ph)*3);perspective:1100px;transform:translateY(var(--ph));transition:transform .9s cubic-bezier(.16,1,.3,1)}.bp.open{transform:none}.pp{position:absolute;left:0;right:0;height:var(--ph);background:#f6f2ea;color:#1c1b19;padding:clamp(10px,2.4vmin,18px) clamp(14px,3vmin,22px);backface-visibility:hidden;-webkit-backface-visibility:hidden}.p1{top:0;border-radius:18px 18px 0 0;z-index:3;display:flex;flex-direction:column;justify-content:space-between;box-shadow:0 30px 60px -30px #000c}.h{position:absolute;left:0;right:0;height:var(--ph);transform-origin:50% 0;transform-style:preserve-3d;transition:transform .85s cubic-bezier(.16,1,.3,1)}.h2{top:var(--ph);transform:rotateX(-178deg);transition-delay:.32s}.h3{top:100%;transform:rotateX(178deg);transition-delay:0s}.open .h2{transform:none;transition-delay:0s}.open .h3{transform:none;transition-delay:.32s}.h>.pp{top:0}.bk{position:absolute;inset:0;background:#e4ddcf;transform:rotateX(180deg);backface-visibility:hidden;-webkit-backface-visibility:hidden}.h3>.pp,.h3>.bk{border-radius:0 0 18px 18px}.pp::after{content:'';position:absolute;inset:0;background:linear-gradient(#0000,#0000004d);opacity:1;transition:opacity .85s cubic-bezier(.16,1,.3,1);pointer-events:none;border-radius:inherit}.open .pp::after{opacity:0}.p1::after{display:none}.rt{display:flex;align-items:center;justify-content:space-between;gap:10px}.cd{font:300 clamp(26px,8vmin,46px)/1 -apple-system,BlinkMacSystemFont,'Segoe UI',system-ui,sans-serif;letter-spacing:-.03em}.cd small{display:block;font:500 clamp(9px,1.6vmin,11px) -apple-system,BlinkMacSystemFont,'Segoe UI',system-ui,sans-serif;letter-spacing:.12em;text-transform:uppercase;color:#7a756b;margin-top:4px}.arc{flex:1;height:34px;min-width:40px}.arc path{fill:none;stroke:#b5ad9d;stroke-dasharray:3 4}.arc circle{fill:#1c1b19}.tp{display:flex;justify-content:space-between;align-items:center;font:600 clamp(8px,1.4vmin,10px) ui-monospace,SFMono-Regular,Menlo,Consolas,monospace;letter-spacing:.18em;text-transform:uppercase;color:#7a756b}.tp button{border:0;border-radius:99px;padding:5px 11px;background:#1c1b19;color:#f6f2ea;font:600 11px -apple-system,BlinkMacSystemFont,'Segoe UI',system-ui,sans-serif;letter-spacing:.04em;text-transform:none}.fl{display:grid;grid-template-columns:repeat(3,1fr);gap:clamp(4px,1.4vmin,12px) 10px;height:100%;align-content:center}.fl div{min-width:0}.fl small{display:block;font:600 clamp(8px,1.3vmin,9.5px) ui-monospace,SFMono-Regular,Menlo,Consolas,monospace;letter-spacing:.16em;text-transform:uppercase;color:#8a8478}.fl b{display:block;font:500 clamp(13px,2.8vmin,18px) -apple-system,BlinkMacSystemFont,'Segoe UI',system-ui,sans-serif;white-space:nowrap;overflow:hidden;text-overflow:ellipsis}.p3{display:flex;align-items:center;gap:14px;border-top:2px dashed #cfc7b6}.p3::before,.p3 .n2{content:'';position:absolute;top:-9px;left:-9px;width:16px;height:16px;border-radius:50%;background:#0b0c10}.p3 .n2{left:auto;right:-9px}.bc{flex:1;height:70%;min-width:0}.bc rect{fill:#1c1b19}.p3 p{margin:0;font:500 clamp(9px,1.6vmin,11px)/1.4 -apple-system,BlinkMacSystemFont,'Segoe UI',system-ui,sans-serif;color:#6f6a60;max-width:9em}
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
const bp=$('#bp'),tg=$('#tg');let s=7,x=0,h='';const rnd=()=>(s=(s*16807)%2147483647)/2147483647;while(x<196){const w=1+Math.floor(rnd()*3.2);h+=`<rect x="${x}" y="0" width="${w}" height="40"/>`;x+=w+1+Math.floor(rnd()*2.4)}$('#bc').innerHTML=h;
function set(o){bp.classList.toggle('open',o);tg.setAttribute('aria-expanded',o);tg.textContent=o?'Close':'Details'}
tg.onclick=()=>set(!bp.classList.contains('open'));if(RM)$$('.bp,.h,.pp').forEach(e=>e.style.transition='none');
later(()=>set(true),700);demo(()=>set(!bp.classList.contains('open')),3400);
</script>
```
