# Grid Beams (Backgrounds)

> Comet-like beams of light shoot along the lines of a faint square grid, vertically and horizontally, behind a vignetted hero.

Source: https://promptium-jet.vercel.app/fx/grid-beams.md · Live demo: https://promptium-jet.vercel.app/fx/run.html#grid-beams · Library: https://promptium-jet.vercel.app

Tags: css, grid, beams, hero, js

License: MIT (free for personal and commercial use). See https://promptium-jet.vercel.app/legal.html

## Instructions for the AI implementing this

1. The code below is a complete, working HTML snippet with no libraries (the Fonts effects only load Google Fonts). Recreate the same visual effect in the user's project.
2. Adapt it to the user's stack (plain HTML, React, Vue, Svelte, Next.js, etc.). In React, put the markup in JSX, the CSS in the component's stylesheet, and run the script in a `useEffect` with cleanup (cancel `requestAnimationFrame`, remove event listeners).
3. Scope it: the demo fills the whole viewport (`html, body` rules, `position: fixed`, `innerWidth`). If the user wants it inside a section, size it to that container instead (use the container's `getBoundingClientRect()` and a `ResizeObserver`), and prefix CSS class names to avoid collisions.
4. Keep the auto-demo behavior only if the user wants motion without interaction; otherwise remove it (scripts that animate on their own until a pointer event, or toggle a `.demo` class).
5. Respect `prefers-reduced-motion` and keep `devicePixelRatio` handling for sharp canvases. A canvas needs both its pixel size (`width`/`height` attributes, times devicePixelRatio) and a CSS size (for example `width:100%;height:100%`), or it will look cropped on high-density screens.
6. If the code loads Google Fonts, keep the `<link>` tags (or self-host the same font files, which are under the SIL Open Font License).

## Customize

- `G`: grid cell size in px (match background-size)
- `520 (ms)`: time between beams
- `beam gradients`: .bm.v / .bm.hz colours and length

## Code

```html
<div class="hc"><small>Infrastructure</small><h1>Every request,<br>accounted for.</h1></div>
<style>
html,body{margin:0;height:100%;overflow:hidden}
body{background:#07070b;color:#ededf2;font-family:-apple-system,BlinkMacSystemFont,'Segoe UI',system-ui,sans-serif;-webkit-font-smoothing:antialiased}.bm{position:fixed;pointer-events:none;will-change:transform}.bm.v{top:0;width:1px;height:160px;background:linear-gradient(transparent,#8b7cff,#fff);box-shadow:0 0 10px #8b7cff}.bm.hz{left:0;height:1px;width:160px;background:linear-gradient(90deg,transparent,#22d3ee,#fff);box-shadow:0 0 10px #22d3ee}.bm.v.rv{background:linear-gradient(#fff,#8b7cff,transparent)}.bm.hz.rv{background:linear-gradient(90deg,#fff,#22d3ee,transparent)}body{background-image:linear-gradient(#ffffff0e 1px,transparent 1px),linear-gradient(90deg,#ffffff0e 1px,transparent 1px);background-size:64px 64px}body::after{content:'';position:fixed;inset:0;background:radial-gradient(ellipse 60% 55% at 50% 45%,transparent,#07070b 85%);pointer-events:none;z-index:2}.hc{position:fixed;inset:0;z-index:3;display:grid;place-content:center;justify-items:center;gap:14px;text-align:center}.hc small{font:500 11px ui-monospace,SFMono-Regular,Menlo,Consolas,monospace;letter-spacing:.2em;text-transform:uppercase;color:#a5a3ff}.hc h1{margin:0;font-size:clamp(28px,7.5vmin,68px);line-height:1.02;letter-spacing:-.045em;font-weight:650;background:linear-gradient(#fff,#a1a1b5);-webkit-background-clip:text;background-clip:text;color:transparent}
@media (prefers-reduced-motion:reduce){*{animation:none!important}}
</style>
<script>
const RM=matchMedia('(prefers-reduced-motion: reduce)').matches;
const G=64;
function beam(){const v=Math.random()<.6,back=Math.random()<.3,e=document.createElement('i');e.className='bm '+(v?'v':'hz')+(back?' rv':'');const n=Math.floor((v?innerWidth:innerHeight)/G),k=1+Math.floor(Math.random()*Math.max(1,n-1));
 if(v)e.style.left=k*G+'px';else e.style.top=k*G+'px';document.body.appendChild(e);const L=(v?innerHeight:innerWidth)+160,ax=v?'Y':'X';
 const fr=[{transform:`translate${ax}(-160px)`},{transform:`translate${ax}(${L}px)`}];if(back)fr.reverse();
 const a=e.animate(fr,{duration:1700+Math.random()*1700,easing:'cubic-bezier(.45,0,.25,1)'});a.onfinish=()=>e.remove()}
if(RM){for(let i=0;i<5;i++)beam();document.getAnimations().forEach(a=>{a.currentTime=700;a.pause()})}else{beam();setInterval(beam,520)}
</script>
```
