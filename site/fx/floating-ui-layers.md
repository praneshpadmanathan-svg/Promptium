# Floating UI Layers (3D)

> A dashboard window tilted in 3D splits into floating layers, sidebar, chart and stat cards hovering at different depths and tilting with the pointer.

Source: https://promptium-jet.vercel.app/fx/floating-ui-layers.md · Live demo: https://promptium-jet.vercel.app/fx/run.html#floating-ui-layers · Library: https://promptium-jet.vercel.app

Tags: 3d, ui, layers, dashboard, interactive

License: MIT (free for personal and commercial use). See https://promptium-jet.vercel.app/legal.html

## Instructions for the AI implementing this

1. The code below is a complete, working HTML snippet with no libraries (the Fonts effects only load Google Fonts). Recreate the same visual effect in the user's project.
2. Adapt it to the user's stack (plain HTML, React, Vue, Svelte, Next.js, etc.). In React, put the markup in JSX, the CSS in the component's stylesheet, and run the script in a `useEffect` with cleanup (cancel `requestAnimationFrame`, remove event listeners).
3. Scope it: the demo fills the whole viewport (`html, body` rules, `position: fixed`, `innerWidth`). If the user wants it inside a section, size it to that container instead (use the container's `getBoundingClientRect()` and a `ResizeObserver`), and prefix CSS class names to avoid collisions.
4. Keep the auto-demo behavior only if the user wants motion without interaction; otherwise remove it (scripts that animate on their own until a pointer event, or toggle a `.demo` class).
5. Respect `prefers-reduced-motion` and keep `devicePixelRatio` handling for sharp canvases. A canvas needs both its pixel size (`width`/`height` attributes, times devicePixelRatio) and a CSS size (for example `width:100%;height:100%`), or it will look cropped on high-density screens.
6. If the code loads Google Fonts, keep the `<link>` tags (or self-host the same font files, which are under the SIL Open Font License).

## Customize

- `translateZ values`: depth of each layer (30 to 170px)
- `--rx / --ry`: base tilt, offset by the pointer
- `perspective:1200px`: camera depth

## Code

```html
<div class="sc"><div class="wn"><div class="ly base"></div><div class="ly side"><i></i><i></i><i></i><i></i><i></i></div><div class="ly chart"><svg viewBox="0 0 200 80" preserveAspectRatio="none"><path d="M0 70 C25 62 40 30 70 38 S115 70 140 40 S180 12 200 18 V80 H0Z"/></svg></div><div class="ly kpi k1"><small>MRR</small><b>$84.2k</b></div><div class="ly kpi k2"><small>Churn</small><b>1.8%</b></div><div class="ly tip">+12% this week</div></div></div>
<style>
html,body{margin:0;height:100%;overflow:hidden}
body{background:#06060b;color:#ededf2;font-family:-apple-system,BlinkMacSystemFont,'Segoe UI',system-ui,sans-serif;-webkit-font-smoothing:antialiased}.sc{position:fixed;inset:0;display:grid;place-items:center;perspective:1200px}.wn{position:relative;width:min(80vw,520px);aspect-ratio:16/10;transform-style:preserve-3d;transform:rotateX(var(--rx,22deg)) rotateY(var(--ry,-24deg));transition:transform .25s}.ly{position:absolute;border-radius:12px;transform-style:preserve-3d}.base{inset:0;border-radius:16px;background:#0d0d16;box-shadow:inset 0 0 0 1px #ffffff17,0 60px 100px #000c}.side{left:3%;top:5%;bottom:5%;width:20%;background:#13131e;display:grid;align-content:start;gap:8%;padding:5% 3%;box-sizing:border-box;transform:translateZ(30px);box-shadow:0 0 0 1px #ffffff12}.side i{height:7px;border-radius:4px;background:#ffffff18}.side i:first-child{background:#818cf888}.chart{left:27%;right:3%;top:28%;bottom:5%;background:#13131e;box-shadow:0 0 0 1px #ffffff12,0 20px 40px #0008;transform:translateZ(60px);overflow:hidden}.chart svg{position:absolute;inset:10% 4% 0;width:92%;height:90%}.chart path{fill:#6366f133;stroke:#818cf8;stroke-width:2;vector-effect:non-scaling-stroke}.kpi{top:5%;height:19%;width:33%;padding:2% 3%;box-sizing:border-box;background:#171726;box-shadow:0 0 0 1px #ffffff14,0 18px 36px #0009;display:grid;align-content:center}.kpi small{font-size:clamp(9px,1.6vmin,12px);color:#8a8aa0}.kpi b{font-size:clamp(14px,3.2vmin,24px);letter-spacing:-.03em}.k1{left:27%;transform:translateZ(90px)}.k2{left:64%;transform:translateZ(120px)}.tip{right:-4%;top:44%;padding:8px 12px;font:600 12px -apple-system,BlinkMacSystemFont,'Segoe UI',system-ui,sans-serif;background:#16a34a;color:#fff;border-radius:9px;box-shadow:0 10px 30px #16a34a66;transform:translateZ(170px);animation:bob 4s ease-in-out infinite}.k1,.k2,.chart{animation:fl 6s ease-in-out infinite}.k2{animation-delay:-2s}.chart{animation-delay:-4s}@keyframes bob{50%{transform:translateZ(190px) translateY(-6px)}}@keyframes fl{50%{translate:0 -5px}}
@media (prefers-reduced-motion:reduce){*{animation:none!important}}
</style>
<script>
const RM=matchMedia('(prefers-reduced-motion: reduce)').matches;
let mx=innerWidth/2,my=innerHeight/2,auto=true;addEventListener('pointermove',e=>{auto=false;mx=e.clientX;my=e.clientY});
function pt(t){if(!auto||RM)return;const s=1,W=innerWidth,H=innerHeight;mx=W/2+Math.sin(t*.0009*s)*W*.3+Math.sin(t*.0023*s)*W*.05;my=H/2+Math.sin(t*.0014*s+1)*H*.26}
const wn=document.querySelector('.wn');(function l(t){pt(t);const px=mx/innerWidth-.5,py=my/innerHeight-.5;wn.style.setProperty('--ry',(-24+px*30).toFixed(2)+'deg');wn.style.setProperty('--rx',(22-py*24).toFixed(2)+'deg');requestAnimationFrame(l)})(0);
</script>
```
