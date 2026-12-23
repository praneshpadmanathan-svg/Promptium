# Dot Matrix Spotlight (Backgrounds)

> A faint dot matrix lights up in an indigo-to-cyan gradient wherever the pointer hovers, with a soft halo, behind a frosted card.

Source: https://promptium-jet.vercel.app/fx/cursor-dot-spotlight.md · Live demo: https://promptium-jet.vercel.app/fx/run.html#cursor-dot-spotlight · Library: https://promptium-jet.vercel.app

Tags: css, mask, dots, cursor, interactive

License: MIT (free for personal and commercial use). See https://promptium-jet.vercel.app/legal.html

## Instructions for the AI implementing this

1. The code below is a complete, working HTML snippet with no libraries (the Fonts effects only load Google Fonts). Recreate the same visual effect in the user's project.
2. Adapt it to the user's stack (plain HTML, React, Vue, Svelte, Next.js, etc.). In React, put the markup in JSX, the CSS in the component's stylesheet, and run the script in a `useEffect` with cleanup (cancel `requestAnimationFrame`, remove event listeners).
3. Scope it: the demo fills the whole viewport (`html, body` rules, `position: fixed`, `innerWidth`). If the user wants it inside a section, size it to that container instead (use the container's `getBoundingClientRect()` and a `ResizeObserver`), and prefix CSS class names to avoid collisions.
4. Keep the auto-demo behavior only if the user wants motion without interaction; otherwise remove it (scripts that animate on their own until a pointer event, or toggle a `.demo` class).
5. Respect `prefers-reduced-motion` and keep `devicePixelRatio` handling for sharp canvases. A canvas needs both its pixel size (`width`/`height` attributes, times devicePixelRatio) and a CSS size (for example `width:100%;height:100%`), or it will look cropped on high-density screens.
6. If the code loads Google Fonts, keep the `<link>` tags (or self-host the same font files, which are under the SIL Open Font License).

## Customize

- `18px`: dot spacing (keep both masks equal)
- `220px circle`: spotlight radius
- `linear-gradient(120deg,...)`: lit dot colours

## Code

```html
<div class="dt"></div><div class="lit"></div><div class="halo"></div><div class="card"><small>Realtime</small><b>Insights the moment<br>they happen.</b></div>
<style>
html,body{margin:0;height:100%;overflow:hidden}
body{background:#07070b;color:#ededf2;font-family:-apple-system,BlinkMacSystemFont,'Segoe UI',system-ui,sans-serif;-webkit-font-smoothing:antialiased}.dt,.lit,.halo{position:fixed;inset:0;pointer-events:none}.dt{background:radial-gradient(#ffffff18 1.1px,transparent 1.5px) 0 0/18px 18px}.lit{background:linear-gradient(120deg,#818cf8,#22d3ee 50%,#f0abfc);-webkit-mask:radial-gradient(#000 1.3px,transparent 1.7px) 0 0/18px 18px,radial-gradient(220px circle at var(--x,50%) var(--y,50%),#000,transparent 70%);-webkit-mask-composite:source-in;mask:radial-gradient(#000 1.3px,transparent 1.7px) 0 0/18px 18px,radial-gradient(220px circle at var(--x,50%) var(--y,50%),#000,transparent 70%);mask-composite:intersect}.halo{background:radial-gradient(360px circle at var(--x,50%) var(--y,50%),#6366f11f,transparent 70%)}.card{position:fixed;left:50%;top:50%;transform:translate(-50%,-50%);padding:28px 34px;border-radius:18px;background:#0b0b12b3;backdrop-filter:blur(10px);-webkit-backdrop-filter:blur(10px);box-shadow:inset 0 0 0 1px #ffffff1a,0 30px 60px #0008}.card small{display:block;font:500 11px ui-monospace,SFMono-Regular,Menlo,Consolas,monospace;letter-spacing:.18em;text-transform:uppercase;color:#7dd3fc;margin-bottom:10px}.card b{font-size:clamp(20px,4.4vmin,34px);line-height:1.1;letter-spacing:-.035em;font-weight:600}
@media (prefers-reduced-motion:reduce){*{animation:none!important}}
</style>
<script>
const RM=matchMedia('(prefers-reduced-motion: reduce)').matches;
let mx=innerWidth/2,my=innerHeight/2,auto=true;addEventListener('pointermove',e=>{auto=false;mx=e.clientX;my=e.clientY});
function pt(t){if(!auto||RM)return;const s=1,W=innerWidth,H=innerHeight;mx=W/2+Math.sin(t*.0009*s)*W*.3+Math.sin(t*.0023*s)*W*.05;my=H/2+Math.sin(t*.0014*s+1)*H*.26}
const b=document.body.style,set=()=>{b.setProperty('--x',mx+'px');b.setProperty('--y',my+'px')};
if(RM){set();addEventListener('pointermove',set)}else(function l(t){pt(t);set();requestAnimationFrame(l)})(0);
</script>
```
