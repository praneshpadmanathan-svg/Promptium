# Snapping Bottom Sheet (Navigation & Menus)

> A draggable bottom sheet that snaps between peek, half and full heights with a springy settle, dimming the map-like screen behind it in proportion to how far it is raised.

Source: https://promptium-jet.vercel.app/fx/nav-snap-bottom-sheet.md · Live demo: https://promptium-jet.vercel.app/fx/run.html#nav-snap-bottom-sheet · Library: https://promptium-jet.vercel.app

Tags: navigation, bottom-sheet, mobile, drag, spring

License: MIT (free for personal and commercial use). See https://promptium-jet.vercel.app/legal.html

## Instructions for the AI implementing this

1. The code below is a complete, working HTML snippet with no libraries (the Fonts effects only load Google Fonts). Recreate the same visual effect in the user's project.
2. Adapt it to the user's stack (plain HTML, React, Vue, Svelte, Next.js, etc.). In React, put the markup in JSX, the CSS in the component's stylesheet, and run the script in a `useEffect` with cleanup (cancel `requestAnimationFrame`, remove event listeners).
3. Scope it: the demo fills the whole viewport (`html, body` rules, `position: fixed`, `innerWidth`). If the user wants it inside a section, size it to that container instead (use the container's `getBoundingClientRect()` and a `ResizeObserver`), and prefix CSS class names to avoid collisions.
4. Keep the auto-demo behavior only if the user wants motion without interaction; otherwise remove it (scripts that animate on their own until a pointer event, or toggle a `.demo` class).
5. Respect `prefers-reduced-motion` and keep `devicePixelRatio` handling for sharp canvases. A canvas needs both its pixel size (`width`/`height` attributes, times devicePixelRatio) and a CSS size (for example `width:100%;height:100%`), or it will look cropped on high-density screens.
6. If the code loads Google Fonts, keep the `<link>` tags (or self-host the same font files, which are under the SIL Open Font License).

## Customize

- `SNAPS [.16,.5,.9]`: snap heights as a share of the screen
- `spring k .18 / damping .72`: settle feel
- `flick threshold .5 px/ms`: velocity that skips to the next snap

## Code

```html
<div class="ph" id="ph"><div class="mp"></div><i class="pin"></i><i class="dim" id="dim"></i><section class="sh" id="sh" role="dialog" aria-label="Nearby places"><div class="hd" id="hd" role="slider" tabindex="0" aria-label="Sheet height" aria-valuemin="0" aria-valuemax="2" aria-valuenow="0" aria-valuetext="Peek"><i></i></div><h3>Nearby coffee</h3><p class="s">12 places within a 10 minute walk</p><div class="ch"><b>Open now</b><b>Outdoor</b><b>Quiet</b></div><div class="rw"><i></i><span><b></b><u></u></span></div><div class="rw"><i></i><span><b></b><u></u></span></div><div class="rw"><i></i><span><b></b><u></u></span></div><div class="rw"><i></i><span><b></b><u></u></span></div><div class="rw"><i></i><span><b></b><u></u></span></div><div class="rw"><i></i><span><b></b><u></u></span></div><div class="rw"><i></i><span><b></b><u></u></span></div></section></div>
<style>
html,body{margin:0;height:100%;overflow:hidden}
*,*::before,*::after{box-sizing:border-box}button,input,select,textarea{font:inherit;color:inherit}button{cursor:pointer}:focus-visible{outline:2px solid var(--ring,#8ab4ff);outline-offset:3px}.sr{position:absolute;width:1px;height:1px;overflow:hidden;clip:rect(0 0 0 0);white-space:nowrap}body{background:#0e120f;color:#eef0f6;font-family:-apple-system,BlinkMacSystemFont,'Segoe UI',system-ui,sans-serif;-webkit-font-smoothing:antialiased;margin:0}body{display:grid;place-items:center}.ph{width:min(86vw,360px);height:min(88vh,660px);border-radius:44px;position:relative;overflow:hidden;background:#cfe3d6;box-shadow:0 40px 80px -30px #0007,inset 0 0 0 8px #101410;touch-action:none}.mp{position:absolute;inset:0;background:linear-gradient(90deg,#ffffff55 2px,transparent 2px) 0 0/60px 60px,linear-gradient(#ffffff55 2px,transparent 2px) 0 0/60px 60px,radial-gradient(circle at 30% 40%,#a8d4b9,transparent 30%),radial-gradient(circle at 75% 65%,#bcd9f0,transparent 35%),#d7e9dc}.pin{position:absolute;left:46%;top:34%;width:22px;height:22px;border-radius:50% 50% 50% 0;transform:rotate(-45deg);background:#ff5a4f;box-shadow:0 6px 12px #0004}.pin::after{content:'';position:absolute;inset:6px;border-radius:50%;background:#fff}.dim{position:absolute;inset:0;background:#0b0f0c;opacity:0;pointer-events:none}.sh{position:absolute;left:0;right:0;bottom:0;height:92%;border-radius:28px 28px 0 0;background:#fdfdfb;box-shadow:0 -10px 30px #0002;will-change:transform}.hd{padding:10px 0 4px;display:grid;place-items:center;cursor:grab}.hd i{width:40px;height:5px;border-radius:3px;background:#d3d6d0}.sh h3{margin:6px 22px 2px;font:700 21px -apple-system,BlinkMacSystemFont,'Segoe UI',system-ui,sans-serif;letter-spacing:-.03em}.sh .s{margin:0 22px 14px;color:#6f766f;font-size:13.5px}.ch{display:flex;gap:8px;padding:0 22px 14px}.ch b{padding:8px 12px;border-radius:999px;background:#eef3ee;font-size:12.5px;font-weight:600;color:#2c3a2f}.rw{display:flex;gap:12px;align-items:center;padding:12px 22px;border-top:1px solid #eef0ec}.rw i{flex:none;width:44px;height:44px;border-radius:12px;background:linear-gradient(135deg,#f6c99b,#ef8f6b)}.rw:nth-child(2n) i{background:linear-gradient(135deg,#a9d8ff,#6aa8ef)}.rw span{flex:1;display:grid;gap:6px}.rw span b{height:11px;width:60%;border-radius:6px;background:#dfe3dc}.rw span u{height:9px;width:40%;border-radius:6px;background:#eceee9}
@media (prefers-reduced-motion:reduce){*{animation:none!important}}
</style>
<script>
const RM=matchMedia('(prefers-reduced-motion: reduce)').matches;let LIVE=true;const _stop=[];
function stopDemo(){if(!LIVE)return;LIVE=false;_stop.forEach(f=>f())}
['pointerdown','pointermove','keydown','wheel','touchstart'].forEach(t=>addEventListener(t,stopDemo,{once:true,passive:true,capture:true}));
function demo(fn,ms){const id=setInterval(()=>{if(LIVE)fn()},ms);_stop.push(()=>clearInterval(id));return id}
function later(fn,ms){const id=setTimeout(()=>{if(LIVE)fn()},ms);_stop.push(()=>clearTimeout(id));return id}
const clamp=(v,a,b)=>v<a?a:v>b?b:v,lerp=(a,b,k)=>a+(b-a)*k,$=(s,r=document)=>r.querySelector(s),$$=(s,r=document)=>[...r.querySelectorAll(s)];
const ph=$('#ph'),sh=$('#sh'),hd=$('#hd'),dim=$('#dim');const SNAPS=[.16,.5,.9],NAMES=['Peek','Half','Full'];let H=0,y=0,v=0,goal=0,si=0,drag=null;
function hOf(i){return ph.clientHeight*SNAPS[i]}function size(){H=sh.offsetHeight;goal=hOf(si);if(!drag&&!v)y=goal}
function snap(i){si=clamp(i,0,2);goal=hOf(si);hd.setAttribute('aria-valuenow',si);hd.setAttribute('aria-valuetext',NAMES[si])}
function loop(){if(!drag){if(RM){y=goal;v=0}else{v=(v+(goal-y)*.18)*.72;y+=v}}const ty=H-y;sh.style.transform=`translateY(${ty}px)`;dim.style.opacity=(clamp((y-hOf(0))/(hOf(2)-hOf(0)),0,1)*.45).toFixed(3);requestAnimationFrame(loop)}
hd.addEventListener('pointerdown',e=>{drag={y0:e.clientY,h0:y,t:performance.now(),ly:e.clientY,vel:0};hd.setPointerCapture(e.pointerId)});
hd.addEventListener('pointermove',e=>{if(!drag)return;const n=performance.now();drag.vel=(drag.ly-e.clientY)/Math.max(1,n-drag.t);drag.t=n;drag.ly=e.clientY;y=clamp(drag.h0+(drag.y0-e.clientY),hOf(0)*.7,hOf(2)*1.03)});
hd.addEventListener('pointerup',()=>{if(!drag)return;const vel=drag.vel;drag=null;v=0;if(Math.abs(vel)>.5)snap(si+(vel>0?1:-1));else{let b=0;SNAPS.forEach((s,i)=>{if(Math.abs(hOf(i)-y)<Math.abs(hOf(b)-y))b=i});snap(b)}});
hd.addEventListener('keydown',e=>{if(e.key==='ArrowUp'){e.preventDefault();snap(si+1)}if(e.key==='ArrowDown'){e.preventDefault();snap(si-1)}});
addEventListener('resize',size);size();y=goal;loop();const seq=[1,2,1,0];let q=0;demo(()=>{snap(seq[q++%4])},1500);
</script>
```
