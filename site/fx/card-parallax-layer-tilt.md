# Parallax Layer Tilt Card (Cards)

> A poster card that tilts toward the pointer while its sky, two mountain ridges and title float at different depths, with a soft glare that slides across the surface.

Source: https://promptium-jet.vercel.app/fx/card-parallax-layer-tilt.md · Live demo: https://promptium-jet.vercel.app/fx/run.html#card-parallax-layer-tilt · Library: https://promptium-jet.vercel.app

Tags: card, 3d, parallax, tilt, pointer

License: MIT (free for personal and commercial use). See https://promptium-jet.vercel.app/legal.html

## Instructions for the AI implementing this

1. The code below is a complete, working HTML snippet with no libraries (the Fonts effects only load Google Fonts). Recreate the same visual effect in the user's project.
2. Adapt it to the user's stack (plain HTML, React, Vue, Svelte, Next.js, etc.). In React, put the markup in JSX, the CSS in the component's stylesheet, and run the script in a `useEffect` with cleanup (cancel `requestAnimationFrame`, remove event listeners).
3. Scope it: the demo fills the whole viewport (`html, body` rules, `position: fixed`, `innerWidth`). If the user wants it inside a section, size it to that container instead (use the container's `getBoundingClientRect()` and a `ResizeObserver`), and prefix CSS class names to avoid collisions.
4. Keep the auto-demo behavior only if the user wants motion without interaction; otherwise remove it (scripts that animate on their own until a pointer event, or toggle a `.demo` class).
5. Respect `prefers-reduced-motion` and keep `devicePixelRatio` handling for sharp canvases. A canvas needs both its pixel size (`width`/`height` attributes, times devicePixelRatio) and a CSS size (for example `width:100%;height:100%`), or it will look cropped on high-density screens.
6. If the code loads Google Fonts, keep the `<link>` tags (or self-host the same font files, which are under the SIL Open Font License).

## Customize

- `MAX_TILT (24deg / 20deg)`: rotation range on each axis
- `--z per layer`: depth of sky, ridges and title
- `spring 0.08`: how quickly the card follows

## Code

```html
<div class="sc"><div class="cd" id="cd" role="img" aria-label="Poster card: Summit Hours, a mountain sunset"><div class="ly sky" style="--z:0px"></div><div class="ly" style="--z:24px"><svg viewBox="0 0 300 160" preserveAspectRatio="none" height="55%"><path d="M0 160V90l40-30 34 22 46-52 44 40 30-18 46 36 60-30v102z" fill="#3a2550"/></svg></div><div class="ly" style="--z:48px"><svg viewBox="0 0 300 120" preserveAspectRatio="none" height="34%"><path d="M0 120V70l52-34 38 26 50-40 58 46 40-22 62 30v44z" fill="#1a1230"/></svg></div><div class="ly tx" style="--z:80px"><small>Edition 07</small><h3>Summit<br>Hours</h3></div><span class="ly bd" style="--z:60px">LIMITED</span><div class="ly gl" style="--z:1px"></div></div></div>
<style>
html,body{margin:0;height:100%;overflow:hidden}
*,*::before,*::after{box-sizing:border-box}button,input,select,textarea{font:inherit;color:inherit}button{cursor:pointer}:focus-visible{outline:2px solid var(--ring,#8ab4ff);outline-offset:3px}.sr{position:absolute;width:1px;height:1px;overflow:hidden;clip:rect(0 0 0 0);white-space:nowrap}body{background:radial-gradient(circle at 50% 40%,#2b1d40,#09070f 70%);color:#eef0f6;font-family:-apple-system,BlinkMacSystemFont,'Segoe UI',system-ui,sans-serif;-webkit-font-smoothing:antialiased;margin:0}body{display:grid;place-items:center}.sc{perspective:1100px}.cd{--rx:0deg;--ry:0deg;--gx:50%;--gy:30%;position:relative;width:min(78vw,300px);aspect-ratio:3/4;border-radius:26px;transform-style:preserve-3d;transform:rotateX(var(--rx)) rotateY(var(--ry));box-shadow:0 40px 70px -30px #000c,0 0 0 1px #ffffff14}.ly{position:absolute;inset:0;border-radius:26px;clip-path:inset(0 round 26px);transform:translateZ(var(--z,0px))}.sky{background:radial-gradient(circle at 68% 30%,#ffe2b0 0 9%,#ffb27a55 10%,transparent 32%),linear-gradient(#23173f,#6b3a6e 55%,#f08a5d)}.ly svg{position:absolute;left:-6%;width:112%;bottom:0}.tx{display:flex;flex-direction:column;justify-content:flex-end;padding:24px;color:#fff;clip-path:none}.tx small{font-size:11px;letter-spacing:.28em;text-transform:uppercase;opacity:.75}.tx h3{margin:6px 0 0;font:700 34px/1 Georgia,'Times New Roman',serif;text-shadow:0 8px 24px #0008}.gl{background:radial-gradient(circle at var(--gx) var(--gy),#ffffff40,transparent 45%);mix-blend-mode:soft-light}.bd{position:absolute;top:18px;right:18px;padding:6px 10px;border-radius:99px;background:#ffffff22;backdrop-filter:blur(6px);font-size:11px;color:#fff;letter-spacing:.1em;clip-path:none;inset:auto 18px auto auto}
@media (prefers-reduced-motion:reduce){*{animation:none!important}}
</style>
<script>
const RM=matchMedia('(prefers-reduced-motion: reduce)').matches;let LIVE=true;const _stop=[];
function stopDemo(){if(!LIVE)return;LIVE=false;_stop.forEach(f=>f())}
['pointerdown','pointermove','keydown','wheel','touchstart'].forEach(t=>addEventListener(t,stopDemo,{once:true,passive:true,capture:true}));
function demo(fn,ms){const id=setInterval(()=>{if(LIVE)fn()},ms);_stop.push(()=>clearInterval(id));return id}
function later(fn,ms){const id=setTimeout(()=>{if(LIVE)fn()},ms);_stop.push(()=>clearTimeout(id));return id}
const clamp=(v,a,b)=>v<a?a:v>b?b:v,lerp=(a,b,k)=>a+(b-a)*k,$=(s,r=document)=>r.querySelector(s),$$=(s,r=document)=>[...r.querySelectorAll(s)];
const cd=$('#cd');let tx=0,ty=0,x=0,y=0,t=0;
function aim(cx,cy){const r=cd.getBoundingClientRect();tx=clamp((cx-r.left)/r.width-.5,-.6,.6);ty=clamp((cy-r.top)/r.height-.5,-.6,.6)}
addEventListener('pointermove',e=>aim(e.clientX,e.clientY));document.documentElement.addEventListener('pointerleave',()=>{tx=ty=0});
function loop(){if(LIVE){t+=.016;tx=Math.sin(t*1.1)*.42;ty=Math.sin(t*1.7+1)*.3}x=lerp(x,tx,.08);y=lerp(y,ty,.08);
 cd.style.setProperty('--ry',(x*24).toFixed(2)+'deg');cd.style.setProperty('--rx',(-y*20).toFixed(2)+'deg');cd.style.setProperty('--gx',(50+x*120)+'%');cd.style.setProperty('--gy',(40+y*120)+'%');requestAnimationFrame(loop)}
if(!RM)loop();
</script>
```
