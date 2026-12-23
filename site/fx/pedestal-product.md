# Pedestal Product (3D)

> A glass flacon with a gilt cap floats and turns above a marble pedestal, its glow pooling on the stone as it rises and falls, tilting toward the pointer.

Source: https://promptium-jet.vercel.app/fx/pedestal-product.md · Live demo: https://promptium-jet.vercel.app/fx/run.html#pedestal-product · Library: https://promptium-jet.vercel.app

Tags: css, 3d, product, perfume

License: MIT (free for personal and commercial use). See https://promptium-jet.vercel.app/legal.html

## Instructions for the AI implementing this

1. The code below is a complete, working HTML snippet with no libraries (the Fonts effects only load Google Fonts). Recreate the same visual effect in the user's project.
2. Adapt it to the user's stack (plain HTML, React, Vue, Svelte, Next.js, etc.). In React, put the markup in JSX, the CSS in the component's stylesheet, and run the script in a `useEffect` with cleanup (cancel `requestAnimationFrame`, remove event listeners).
3. Scope it: the demo fills the whole viewport (`html, body` rules, `position: fixed`, `innerWidth`). If the user wants it inside a section, size it to that container instead (use the container's `getBoundingClientRect()` and a `ResizeObserver`), and prefix CSS class names to avoid collisions.
4. Keep the auto-demo behavior only if the user wants motion without interaction; otherwise remove it (scripts that animate on their own until a pointer event, or toggle a `.demo` class).
5. Respect `prefers-reduced-motion` and keep `devicePixelRatio` handling for sharp canvases. A canvas needs both its pixel size (`width`/`height` attributes, times devicePixelRatio) and a CSS size (for example `width:100%;height:100%`), or it will look cropped on high-density screens.
6. If the code loads Google Fonts, keep the `<link>` tags (or self-host the same font files, which are under the SIL Open Font License).

## Customize

- `16s / 5s`: turn and float periods
- `face gradients`: glass and liquid tint
- `-14deg / 24deg`: pointer tilt range

## Code

```html
<div class="sc"><div class="pd"><i class="bd"></i><i class="tp"></i><i class="rf"></i></div><div class="tl" id="tl"><div class="ob"><div class="bx"><i class="f fr"></i><i class="f bk"></i><i class="f rt"></i><i class="f lt"></i><i class="f top"></i><i class="f bt"></i><div class="cp"><i></i><i></i><i></i><i></i><i class="ct"></i></div></div></div></div></div>
<style>
html,body{margin:0;height:100%;overflow:hidden;display:grid;place-items:center;background:#0a0a0b;color:#f3eee4;font-family:-apple-system,BlinkMacSystemFont,system-ui,sans-serif}
body{background:radial-gradient(ellipse at 50% 22%,#3b3127,#0e0c0a 70%)!important}.sc{position:relative;width:340px;height:420px;perspective:1000px;transform:scale(var(--k,1))}.tl{position:absolute;inset:0;transform-style:preserve-3d}
.ob{position:absolute;left:125px;top:90px;width:90px;height:130px;transform-style:preserve-3d;animation:fl 5s ease-in-out infinite}.bx{position:absolute;inset:0;transform-style:preserve-3d;animation:sp 16s linear infinite}
.f{position:absolute;box-sizing:border-box;border:1px solid #ffffff3a;background:linear-gradient(90deg,#ffffff38,#ffffff00 35%,#ffffff00 70%,#ffffff2e),linear-gradient(#ffffff0e 0 24%,#d39646b0 24%,#8a4f1cd0)}
.fr,.bk{left:0;top:0;width:90px;height:130px}.fr{transform:translateZ(20px)}.bk{transform:rotateY(180deg) translateZ(20px)}.rt,.lt{left:25px;top:0;width:40px;height:130px}.rt{transform:rotateY(90deg) translateZ(45px)}.lt{transform:rotateY(-90deg) translateZ(45px)}
.top,.bt{left:0;top:45px;width:90px;height:40px}.top{transform:rotateX(90deg) translateZ(65px);background:#ffffff22}.bt{transform:rotateX(-90deg) translateZ(65px);background:#8a4f1c}
.fr::after{content:'AMBRE';position:absolute;left:13px;right:13px;top:58px;padding:7px 0;background:#f4ede0;color:#2a2016;font:400 9px Georgia,serif;letter-spacing:.34em;text-indent:.34em;text-align:center}
.cp{position:absolute;left:27px;top:-34px;width:36px;height:34px;transform-style:preserve-3d}.cp i{position:absolute;left:0;top:0;width:36px;height:34px;background:linear-gradient(90deg,#8a6a32,#f1dca6 50%,#8a6a32)}
.cp i:nth-child(1){transform:translateZ(18px)}.cp i:nth-child(2){transform:rotateY(90deg) translateZ(18px)}.cp i:nth-child(3){transform:rotateY(180deg) translateZ(18px)}.cp i:nth-child(4){transform:rotateY(270deg) translateZ(18px)}.cp .ct{height:36px;top:-1px;transform:rotateX(90deg) translateZ(18px);background:radial-gradient(#f6e4b4,#b48a45)}
.pd{position:absolute;left:60px;top:270px;width:220px;height:140px}.bd{position:absolute;left:0;top:28px;width:220px;height:110px;border-radius:0 0 50% 50%/0 0 28px 28px;background:linear-gradient(90deg,#8f877a,#e9e2d5 40%,#f5efe4 55%,#a39b8b)}
.tp{position:absolute;left:0;top:0;width:220px;height:56px;border-radius:50%;background:radial-gradient(ellipse at 50% 40%,#fbf7f0,#ddd4c5 70%,#c4baa9)}.rf{position:absolute;left:70px;top:14px;width:80px;height:28px;border-radius:50%;background:radial-gradient(closest-side,#d39646aa,#0000);filter:blur(3px);animation:gw 5s ease-in-out infinite}
@keyframes fl{0%,100%{transform:translateY(0)}50%{transform:translateY(-16px)}}@keyframes sp{to{transform:rotateY(360deg)}}@keyframes gw{50%{transform:scale(.78);opacity:.55}}
@media (prefers-reduced-motion:reduce){*,*::before,*::after{animation:none!important;transition:none!important}}
</style>
<script>
const fit=()=>document.body.style.setProperty('--k',Math.min(1,innerWidth/380,innerHeight/460));addEventListener('resize',fit);fit();const RM=matchMedia('(prefers-reduced-motion:reduce)').matches;let mx=innerWidth/2,my=innerHeight/2,auto=true;
addEventListener('pointermove',e=>{auto=false;mx=e.clientX;my=e.clientY});
function pt(t){if(!auto)return;const s=RM?.25:1,W=innerWidth,H=innerHeight;mx=W/2+Math.sin(t*.0011*s)*W*.32+Math.sin(t*.0029*s)*W*.05;my=H/2+Math.sin(t*.0017*s+1)*H*.28}
const tl=document.getElementById('tl');(function l(t){pt(t);tl.style.transform=`rotateX(${((my/innerHeight-.5)*-14).toFixed(2)}deg) rotateY(${((mx/innerWidth-.5)*24).toFixed(2)}deg)`;requestAnimationFrame(l)})(0);
</script>
```
