# Floating Watch Head (3D)

> A gold watch head with real case depth, sunburst navy dial and live sweeping hands floats and tilts toward the pointer, its crystal glare sliding across the glass.

Source: https://promptium-jet.vercel.app/fx/floating-watch-head.md · Live demo: https://promptium-jet.vercel.app/fx/run.html#floating-watch-head · Library: https://promptium-jet.vercel.app

Tags: css, 3d, watch, realtime

License: MIT (free for personal and commercial use). See https://promptium-jet.vercel.app/legal.html

## Instructions for the AI implementing this

1. The code below is a complete, working HTML snippet with no libraries (the Fonts effects only load Google Fonts). Recreate the same visual effect in the user's project.
2. Adapt it to the user's stack (plain HTML, React, Vue, Svelte, Next.js, etc.). In React, put the markup in JSX, the CSS in the component's stylesheet, and run the script in a `useEffect` with cleanup (cancel `requestAnimationFrame`, remove event listeners).
3. Scope it: the demo fills the whole viewport (`html, body` rules, `position: fixed`, `innerWidth`). If the user wants it inside a section, size it to that container instead (use the container's `getBoundingClientRect()` and a `ResizeObserver`), and prefix CSS class names to avoid collisions.
4. Keep the auto-demo behavior only if the user wants motion without interaction; otherwise remove it (scripts that animate on their own until a pointer event, or toggle a `.demo` class).
5. Respect `prefers-reduced-motion` and keep `devicePixelRatio` handling for sharp canvases. A canvas needs both its pixel size (`width`/`height` attributes, times devicePixelRatio) and a CSS size (for example `width:100%;height:100%`), or it will look cropped on high-density screens.
6. If the code loads Google Fonts, keep the `<link>` tags (or self-host the same font files, which are under the SIL Open Font License).

## Customize

- `10 case rings x 1.7px`: case thickness
- `translateZ per hand`: hands float at different depths
- `-34deg / 40deg`: pointer tilt range

## Code

```html
<div class="sc"><div class="wt" id="wt"><i class="sp t"></i><i class="sp b"></i><i class="lg a"></i><i class="lg b2"></i><i class="lg c"></i><i class="lg d"></i><div class="ca"><i style="--i:0"></i><i style="--i:1"></i><i style="--i:2"></i><i style="--i:3"></i><i style="--i:4"></i><i style="--i:5"></i><i style="--i:6"></i><i style="--i:7"></i><i style="--i:8"></i><i style="--i:9"></i></div><div class="dl"><i class="ix" style="transform:rotate(0deg) translateY(-92px)"></i><i class="ix" style="transform:rotate(30deg) translateY(-92px)"></i><i class="ix" style="transform:rotate(60deg) translateY(-92px)"></i><i class="ix" style="transform:rotate(90deg) translateY(-92px)"></i><i class="ix" style="transform:rotate(120deg) translateY(-92px)"></i><i class="ix" style="transform:rotate(150deg) translateY(-92px)"></i><i class="ix" style="transform:rotate(180deg) translateY(-92px)"></i><i class="ix" style="transform:rotate(210deg) translateY(-92px)"></i><i class="ix" style="transform:rotate(240deg) translateY(-92px)"></i><i class="ix" style="transform:rotate(270deg) translateY(-92px)"></i><i class="ix" style="transform:rotate(300deg) translateY(-92px)"></i><i class="ix" style="transform:rotate(330deg) translateY(-92px)"></i><span>AUTOMATIQUE</span></div><i class="hd hh" id="hh"></i><i class="hd mh" id="mh"></i><i class="hd sh" id="sh"></i><i class="pin"></i><i class="gl" id="gl"></i></div></div>
<style>
html,body{margin:0;height:100%;overflow:hidden;display:grid;place-items:center;background:radial-gradient(ellipse at 50% 40%,#1f2330,#07080b 70%);color:#f3eee4;font-family:-apple-system,BlinkMacSystemFont,system-ui,sans-serif}
.sc{perspective:900px;transform:scale(var(--k,1))}.wt{position:relative;width:240px;height:240px;transform-style:preserve-3d}.wt>*{position:absolute}
.ca{inset:0;transform-style:preserve-3d}.ca i{position:absolute;inset:0;border-radius:50%;background:linear-gradient(135deg,#f6e4b4,#9c7a3c 45%,#efd8a2 62%,#7d5f2c);transform:translateZ(calc(var(--i) * 1.7px))}
.dl{inset:16px;border-radius:50%;transform:translateZ(18px);background:repeating-conic-gradient(from 0deg,#0f1b33 0 2deg,#15233f 2deg 4deg);box-shadow:inset 0 0 20px #0009}.ix{position:absolute;left:50%;top:50%;width:4px;height:14px;margin:-7px -2px;background:linear-gradient(#f6e4b4,#b48a45)}
.dl span{position:absolute;left:0;right:0;top:64%;text-align:center;font:500 6px system-ui;letter-spacing:.3em;color:#c9a96e}
.hd{left:50%;top:50%;transform-origin:50% 100%;border-radius:3px}.hh{width:6px;height:56px;margin:-56px 0 0 -3px;background:linear-gradient(#f6e4b4,#a8843f)}.mh{width:4px;height:84px;margin:-84px 0 0 -2px;background:linear-gradient(#f6e4b4,#a8843f)}.sh{width:1.4px;height:96px;margin:-96px 0 0 -.7px;background:#e0b25e}
.pin{left:50%;top:50%;width:10px;height:10px;margin:-5px;border-radius:50%;background:#f1dca6;transform:translateZ(22px)}.gl{inset:16px;border-radius:50%;transform:translateZ(24px);background:radial-gradient(circle at var(--gx,35%) var(--gy,30%),#ffffff45,#ffffff0a 34%,#0000 60%);pointer-events:none}
.lg{width:30px;height:44px;background:linear-gradient(90deg,#8a6a32,#f1dca6,#8a6a32);transform:translateZ(9px)}.lg.a{left:58px;top:-28px}.lg.b2{left:152px;top:-28px}.lg.c{left:58px;top:224px}.lg.d{left:152px;top:224px}
.sp{left:64px;width:112px;height:130px;background:linear-gradient(#0000,#2a1c14 40%);border:1px dashed #c9a96e44;border-width:0 1px;transform:translateZ(4px)}.sp.t{top:-140px;background:linear-gradient(#0000,#2a1c14 45%)}.sp.b{top:250px;background:linear-gradient(#2a1c14 55%,#0000)}
@media (prefers-reduced-motion:reduce){*,*::before,*::after{animation:none!important;transition:none!important}}
</style>
<script>
const fit=()=>document.body.style.setProperty('--k',Math.min(1,innerWidth/360,innerHeight/520));addEventListener('resize',fit);fit();const RM=matchMedia('(prefers-reduced-motion:reduce)').matches;let mx=innerWidth/2,my=innerHeight/2,auto=true;
addEventListener('pointermove',e=>{auto=false;mx=e.clientX;my=e.clientY});
function pt(t){if(!auto)return;const s=RM?.25:1,W=innerWidth,H=innerHeight;mx=W/2+Math.sin(t*.0011*s)*W*.32+Math.sin(t*.0029*s)*W*.05;my=H/2+Math.sin(t*.0017*s+1)*H*.28}
const wt=document.getElementById('wt'),hh=document.getElementById('hh'),mh=document.getElementById('mh'),sh=document.getElementById('sh'),gl=document.getElementById('gl');
(function l(t){pt(t);const ax=(my/innerHeight-.5)*-34,ay=(mx/innerWidth-.5)*40;wt.style.transform=`rotateX(${ax.toFixed(2)}deg) rotateY(${ay.toFixed(2)}deg)`;gl.style.setProperty('--gx',(50-ay*1.4).toFixed(1)+'%');gl.style.setProperty('--gy',(45+ax*1.4).toFixed(1)+'%');
 const d=new Date(),s=d.getSeconds()+d.getMilliseconds()/1000,m=d.getMinutes()+s/60,h=d.getHours()%12+m/60;hh.style.transform=`translateZ(19px) rotate(${h*30}deg)`;mh.style.transform=`translateZ(20px) rotate(${m*6}deg)`;sh.style.transform=`translateZ(21px) rotate(${s*6}deg)`;requestAnimationFrame(l)})(0);
</script>
```
