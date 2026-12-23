# Holographic Profile Card (Cards)

> A profile card that tilts toward the pointer while an iridescent foil sheen and fine diffraction lines slide across it, with a generated gradient avatar and a soft glare that tracks the light.

Source: https://promptium-jet.vercel.app/fx/card-holo-profile.md · Live demo: https://promptium-jet.vercel.app/fx/run.html#card-holo-profile · Library: https://promptium-jet.vercel.app

Tags: card, 3d, tilt, holographic, profile

License: MIT (free for personal and commercial use). See https://promptium-jet.vercel.app/legal.html

## Instructions for the AI implementing this

1. The code below is a complete, working HTML snippet with no libraries (the Fonts effects only load Google Fonts). Recreate the same visual effect in the user's project.
2. Adapt it to the user's stack (plain HTML, React, Vue, Svelte, Next.js, etc.). In React, put the markup in JSX, the CSS in the component's stylesheet, and run the script in a `useEffect` with cleanup (cancel `requestAnimationFrame`, remove event listeners).
3. Scope it: the demo fills the whole viewport (`html, body` rules, `position: fixed`, `innerWidth`). If the user wants it inside a section, size it to that container instead (use the container's `getBoundingClientRect()` and a `ResizeObserver`), and prefix CSS class names to avoid collisions.
4. Keep the auto-demo behavior only if the user wants motion without interaction; otherwise remove it (scripts that animate on their own until a pointer event, or toggle a `.demo` class).
5. Respect `prefers-reduced-motion` and keep `devicePixelRatio` handling for sharp canvases. A canvas needs both its pixel size (`width`/`height` attributes, times devicePixelRatio) and a CSS size (for example `width:100%;height:100%`), or it will look cropped on high-density screens.
6. If the code loads Google Fonts, keep the `<link>` tags (or self-host the same font files, which are under the SIL Open Font License).

## Customize

- `max tilt (14deg)`: rotation range
- `--hx / --hy`: foil and glare position
- `foil gradient`: iridescent colors in .fo
- `auto path`: figure-eight demo motion

## Code

```html
<div class="sc"><article class="cd" id="cd" aria-label="Profile card"><i class="fo"></i><i class="ln"></i><i class="gl"></i><span class="bd">PRO</span><div class="av" aria-hidden="true"></div><h2 class="nm">Ines Calder</h2><p class="rl">Motion designer &middot; Lisbon</p><div class="st"><div><b>148</b><small>Projects</small></div><div><b>12.4k</b><small>Followers</small></div><div><b>4.9</b><small>Rating</small></div></div></article></div>
<style>
html,body{margin:0;height:100%;overflow:hidden}
*,*::before,*::after{box-sizing:border-box}button,input,select,textarea{font:inherit;color:inherit}button{cursor:pointer}:focus-visible{outline:2px solid var(--ring,#8ab4ff);outline-offset:3px}.sr{position:absolute;width:1px;height:1px;overflow:hidden;clip:rect(0 0 0 0);white-space:nowrap}body{background:radial-gradient(circle at 50% 40%,#22263a,#07080c 70%);color:#eef0f6;font-family:-apple-system,BlinkMacSystemFont,'Segoe UI',system-ui,sans-serif;-webkit-font-smoothing:antialiased;margin:0}body{display:grid;place-items:center}.sc{perspective:900px}.cd{position:relative;width:min(78vw,300px);aspect-ratio:5/7;border-radius:26px;padding:26px;display:flex;flex-direction:column;background:linear-gradient(160deg,#1d2030,#0f1119);box-shadow:0 40px 80px -30px #000,inset 0 0 0 1px #ffffff1a;transform-style:preserve-3d;transform:rotateX(var(--rx)) rotateY(var(--ry));overflow:hidden;--rx:0deg;--ry:0deg;--hx:50%;--hy:50%}.fo{position:absolute;inset:0;background:repeating-linear-gradient(115deg,#ff8ad855 0,#8afff055 6%,#ffe38a55 12%,#8aa8ff55 18%,#ff8ad855 24%);background-size:300% 300%;background-position:var(--hx) var(--hy);mix-blend-mode:color-dodge;opacity:.7;filter:saturate(1.4)}.ln{position:absolute;inset:0;background:repeating-linear-gradient(90deg,#ffffff0d 0 1px,transparent 1px 4px);mix-blend-mode:overlay;-webkit-mask:radial-gradient(circle at var(--hx) var(--hy),#000,transparent 60%);mask:radial-gradient(circle at var(--hx) var(--hy),#000,transparent 60%)}.gl{position:absolute;inset:0;background:radial-gradient(circle at var(--hx) var(--hy),#ffffff44,transparent 45%);mix-blend-mode:soft-light}.av{position:relative;width:84px;height:84px;border-radius:50%;background:radial-gradient(circle at 35% 30%,#ffd0a8,#ff7a9a 45%,#6b5bff 100%);box-shadow:0 0 0 4px #ffffff14,0 10px 24px -6px #ff7a9a88;transform:translateZ(40px)}.av::after{content:'';position:absolute;inset:22% 30% 46% 30%;border-radius:50%;background:#ffffff40}.nm{position:relative;margin:auto 0 4px;font:700 26px/1.05 -apple-system,BlinkMacSystemFont,'Segoe UI',system-ui,sans-serif;letter-spacing:-.03em;transform:translateZ(30px)}.rl{position:relative;font-size:13px;color:#a7acc2;transform:translateZ(20px)}.st{position:relative;display:flex;gap:18px;margin-top:18px;padding-top:16px;border-top:1px solid #ffffff14;transform:translateZ(16px)}.st div{display:grid;gap:2px}.st b{font-size:17px}.st small{font-size:11px;color:#8d93a8;letter-spacing:.06em;text-transform:uppercase}.bd{position:absolute;top:24px;right:24px;padding:6px 10px;border-radius:999px;font-size:11px;font-weight:700;letter-spacing:.08em;background:#ffffff14;box-shadow:inset 0 0 0 1px #ffffff26;transform:translateZ(36px)}
@media (prefers-reduced-motion:reduce){*{animation:none!important}}
</style>
<script>
const RM=matchMedia('(prefers-reduced-motion: reduce)').matches;let LIVE=true;const _stop=[];
function stopDemo(){if(!LIVE)return;LIVE=false;_stop.forEach(f=>f())}
['pointerdown','pointermove','keydown','wheel','touchstart'].forEach(t=>addEventListener(t,stopDemo,{once:true,passive:true,capture:true}));
function demo(fn,ms){const id=setInterval(()=>{if(LIVE)fn()},ms);_stop.push(()=>clearInterval(id));return id}
function later(fn,ms){const id=setTimeout(()=>{if(LIVE)fn()},ms);_stop.push(()=>clearTimeout(id));return id}
const clamp=(v,a,b)=>v<a?a:v>b?b:v,lerp=(a,b,k)=>a+(b-a)*k,$=(s,r=document)=>r.querySelector(s),$$=(s,r=document)=>[...r.querySelectorAll(s)];
const cd=$('#cd');let tx=.5,ty=.5,cx=.5,cy=.5,auto=true;
addEventListener('pointermove',e=>{auto=false;const r=cd.getBoundingClientRect();tx=clamp((e.clientX-r.left)/r.width,0,1);ty=clamp((e.clientY-r.top)/r.height,0,1)});
cd.addEventListener('pointerleave',()=>{tx=.5;ty=.5});
(function loop(ms){if(auto&&!RM){const t=ms/1000;tx=.5+Math.sin(t*.9)*.45;ty=.5+Math.sin(t*1.8)*.35}cx=lerp(cx,tx,.08);cy=lerp(cy,ty,.08);
 cd.style.setProperty('--ry',((cx-.5)*28).toFixed(2)+'deg');cd.style.setProperty('--rx',((.5-cy)*28).toFixed(2)+'deg');cd.style.setProperty('--hx',(cx*100).toFixed(1)+'%');cd.style.setProperty('--hy',(cy*100).toFixed(1)+'%');
 if(!RM||!auto)requestAnimationFrame(loop)})(0);
</script>
```
