# Tear-off Ticket (Cards)

> An event ticket card with a perforated stub: drag or press the stub and it tears away along the dotted line with a slight rotation and fall, then a fresh ticket slides back in.

Source: https://promptium-jet.vercel.app/fx/card-tear-off-ticket.md · Live demo: https://promptium-jet.vercel.app/fx/run.html#card-tear-off-ticket · Library: https://promptium-jet.vercel.app

Tags: card, ticket, drag, physics, svg

License: MIT (free for personal and commercial use). See https://promptium-jet.vercel.app/legal.html

## Instructions for the AI implementing this

1. The code below is a complete, working HTML snippet with no libraries (the Fonts effects only load Google Fonts). Recreate the same visual effect in the user's project.
2. Adapt it to the user's stack (plain HTML, React, Vue, Svelte, Next.js, etc.). In React, put the markup in JSX, the CSS in the component's stylesheet, and run the script in a `useEffect` with cleanup (cancel `requestAnimationFrame`, remove event listeners).
3. Scope it: the demo fills the whole viewport (`html, body` rules, `position: fixed`, `innerWidth`). If the user wants it inside a section, size it to that container instead (use the container's `getBoundingClientRect()` and a `ResizeObserver`), and prefix CSS class names to avoid collisions.
4. Keep the auto-demo behavior only if the user wants motion without interaction; otherwise remove it (scripts that animate on their own until a pointer event, or toggle a `.demo` class).
5. Respect `prefers-reduced-motion` and keep `devicePixelRatio` handling for sharp canvases. A canvas needs both its pixel size (`width`/`height` attributes, times devicePixelRatio) and a CSS size (for example `width:100%;height:100%`), or it will look cropped on high-density screens.
6. If the code loads Google Fonts, keep the `<link>` tags (or self-host the same font files, which are under the SIL Open Font License).

## Customize

- `TEAR (70px)`: drag distance that tears the stub
- `perforation radial-gradient`: hole size and spacing
- `fall rotation (18deg)`: stub tumble

## Code

```html
<div class="tk" id="tk"><div class="mn"><div><small>Hall C &middot; Row 7 &middot; Seat 14</small><h3>A Night of Strings</h3></div><div class="r"><div><b>Fri 12 Jun</b><span>Date</span></div><div><b>19:30</b><span>Doors</span></div><div><b>Gate 3</b><span>Entry</span></div></div></div><div class="stb" id="stb" role="button" tabindex="0" aria-label="Tear off stub"><i class="q" aria-hidden="true"></i><span>ADMIT 1</span></div><p class="msg" id="msg" aria-live="polite">Enjoy the show</p></div>
<style>
html,body{margin:0;height:100%;overflow:hidden}
*,*::before,*::after{box-sizing:border-box}button,input,select,textarea{font:inherit;color:inherit}button{cursor:pointer}:focus-visible{outline:2px solid var(--ring,#8ab4ff);outline-offset:3px}.sr{position:absolute;width:1px;height:1px;overflow:hidden;clip:rect(0 0 0 0);white-space:nowrap}body{background:#f0e4d2;color:#2a1f14;font-family:-apple-system,BlinkMacSystemFont,'Segoe UI',system-ui,sans-serif;-webkit-font-smoothing:antialiased;margin:0}body{display:grid;place-items:center}.tk{position:relative;display:flex;width:min(92vw,520px);height:190px;filter:drop-shadow(0 24px 30px #3a2a1866)}.mn,.stb{position:relative;background:#fff8ee;color:#2a1f14}.mn{flex:1;border-radius:20px 0 0 20px;padding:22px 24px;display:flex;flex-direction:column;justify-content:space-between;background:linear-gradient(120deg,#fff8ee 60%,#ffe9cc)}.mn::after,.stb::before{content:'';position:absolute;top:0;bottom:0;width:10px;background:radial-gradient(circle at 10px 50%,#00000000 5px,#fff8ee 5.5px) 0 0/10px 16px}.mn::after{right:-10px;transform:scaleX(-1)}.mn small{font-size:11px;letter-spacing:.22em;text-transform:uppercase;color:#a0744a}.mn h3{margin:4px 0 0;font:400 30px/1 Georgia,'Times New Roman',serif;letter-spacing:-.01em}.mn .r{display:flex;gap:22px}.mn .r b{display:block;font-size:15px}.mn .r span{font-size:11px;color:#9a8470}.stb{width:130px;border-radius:0 20px 20px 0;display:grid;place-items:center;align-content:center;gap:8px;border-left:2px dashed #d9c0a0;cursor:grab;touch-action:none;transform-origin:0 100%;will-change:transform}.stb::before{left:-10px}.stb .q{width:70px;height:70px;background:conic-gradient(#2a1f14 25%,#fff8ee 0 50%,#2a1f14 0 75%,#fff8ee 0) 0 0/14px 14px;border-radius:8px;box-shadow:inset 0 0 0 4px #fff8ee}.stb span{font:700 13px ui-monospace,SFMono-Regular,Menlo,Consolas,monospace;letter-spacing:.08em}.stb:focus-visible{outline:2px solid #e07a2c}.msg{position:absolute;right:20px;top:50%;transform:translateY(-50%);font:600 13px -apple-system,BlinkMacSystemFont,'Segoe UI',system-ui,sans-serif;color:#a0744a;opacity:0;transition:opacity .4s}.msg.on{opacity:1}
@media (prefers-reduced-motion:reduce){*{animation:none!important}}
</style>
<script>
const RM=matchMedia('(prefers-reduced-motion: reduce)').matches;let LIVE=true;const _stop=[];
function stopDemo(){if(!LIVE)return;LIVE=false;_stop.forEach(f=>f())}
['pointerdown','pointermove','keydown','wheel','touchstart'].forEach(t=>addEventListener(t,stopDemo,{once:true,passive:true,capture:true}));
function demo(fn,ms){const id=setInterval(()=>{if(LIVE)fn()},ms);_stop.push(()=>clearInterval(id));return id}
function later(fn,ms){const id=setTimeout(()=>{if(LIVE)fn()},ms);_stop.push(()=>clearTimeout(id));return id}
const clamp=(v,a,b)=>v<a?a:v>b?b:v,lerp=(a,b,k)=>a+(b-a)*k,$=(s,r=document)=>r.querySelector(s),$$=(s,r=document)=>[...r.querySelectorAll(s)];
const stb=$('#stb'),msg=$('#msg');const TEAR=70;let drag=null,torn=false;
function pose(dx,dy){const a=clamp(dx/6,0,14);stb.style.transform=`translate(${Math.max(0,dx)}px,${Math.max(0,dy)*.3}px) rotate(${a}deg)`}
function tear(){if(torn)return;torn=true;msg.classList.add('on');stb.setAttribute('aria-label','Stub torn');if(RM){stb.style.opacity=0}else stb.animate([{transform:getComputedStyle(stb).transform==='none'?'none':getComputedStyle(stb).transform},{transform:'translate(140px,240px) rotate(18deg)',opacity:0}],{duration:900,easing:'cubic-bezier(.5,0,.7,.4)',fill:'forwards'});later(reset,1800)}
function reset(){torn=false;stb.getAnimations().forEach(a=>a.cancel());stb.style.opacity='';stb.style.transform='translateX(60px)';stb.style.opacity=0;msg.classList.remove('on');stb.setAttribute('aria-label','Tear off stub');requestAnimationFrame(()=>{stb.style.transition='transform .6s cubic-bezier(.3,1.3,.4,1),opacity .4s';stb.style.transform='none';stb.style.opacity=1;setTimeout(()=>stb.style.transition='',650)})}
stb.addEventListener('pointerdown',e=>{if(torn)return;drag={x:e.clientX,y:e.clientY};stb.setPointerCapture(e.pointerId)});
stb.addEventListener('pointermove',e=>{if(!drag)return;const dx=e.clientX-drag.x,dy=e.clientY-drag.y;pose(dx,dy);if(dx>TEAR){drag=null;tear()}});
stb.addEventListener('pointerup',()=>{if(!drag)return;drag=null;stb.style.transition='transform .4s cubic-bezier(.3,1.5,.4,1)';stb.style.transform='none';setTimeout(()=>stb.style.transition='',420)});
stb.addEventListener('keydown',e=>{if(e.key==='Enter'||e.key===' '){e.preventDefault();torn?reset():tear()}});
demo(()=>{if(torn)return;let s=0;const id=setInterval(()=>{if(!LIVE){clearInterval(id);return}s+=6;pose(s,s*.4);if(s>=TEAR+6){clearInterval(id);tear()}},16)},3600);later(()=>{},0);
</script>
```
