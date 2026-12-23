# Inspector Cursor (Cursor & Trails)

> Hovering a mock app outlines the element under the pointer like a design inspector, with crosshair guides and a label showing its name and size.

Source: https://promptium-jet.vercel.app/fx/inspector-cursor.md · Live demo: https://promptium-jet.vercel.app/fx/run.html#inspector-cursor · Library: https://promptium-jet.vercel.app

Tags: cursor, inspector, devtools, js, ui

License: MIT (free for personal and commercial use). See https://promptium-jet.vercel.app/legal.html

## Instructions for the AI implementing this

1. The code below is a complete, working HTML snippet with no libraries (the Fonts effects only load Google Fonts). Recreate the same visual effect in the user's project.
2. Adapt it to the user's stack (plain HTML, React, Vue, Svelte, Next.js, etc.). In React, put the markup in JSX, the CSS in the component's stylesheet, and run the script in a `useEffect` with cleanup (cancel `requestAnimationFrame`, remove event listeners).
3. Scope it: the demo fills the whole viewport (`html, body` rules, `position: fixed`, `innerWidth`). If the user wants it inside a section, size it to that container instead (use the container's `getBoundingClientRect()` and a `ResizeObserver`), and prefix CSS class names to avoid collisions.
4. Keep the auto-demo behavior only if the user wants motion without interaction; otherwise remove it (scripts that animate on their own until a pointer event, or toggle a `.demo` class).
5. Respect `prefers-reduced-motion` and keep `devicePixelRatio` handling for sharp canvases. A canvas needs both its pixel size (`width`/`height` attributes, times devicePixelRatio) and a CSS size (for example `width:100%;height:100%`), or it will look cropped on high-density screens.
6. If the code loads Google Fonts, keep the `<link>` tags (or self-host the same font files, which are under the SIL Open Font License).

## Customize

- `data-n`: label shown for each inspectable element
- `.ix`: class that makes an element inspectable
- `#f472b6`: inspector highlight colour

## Code

```html
<div class="app"><nav class="ix" data-n="nav.topbar"><b class="ix" data-n="div.logo"></b><i class="ix" data-n="a.link"></i><i class="ix" data-n="a.link"></i><i class="ix" data-n="a.link"></i><u class="ix" data-n="button.cta">Sign up</u></nav><aside class="ix" data-n="aside.sidebar"><i class="ix" data-n="li.item"></i><i class="ix" data-n="li.item"></i><i class="ix" data-n="li.item"></i><i class="ix" data-n="li.item"></i><i class="ix" data-n="li.item"></i><i class="ix" data-n="li.item"></i></aside><main><section class="ix hero" data-n="section.hero"><h2 class="ix" data-n="h2.title">Usage this month</h2><p class="ix" data-n="p.subtitle">Requests across all projects</p></section><div class="ix card" data-n="div.card"><s class="ix" data-n="span.metric">48.2k</s></div><div class="ix card" data-n="div.card"><s class="ix" data-n="span.metric">99.98%</s></div><div class="ix card" data-n="div.card"><s class="ix" data-n="span.metric">212ms</s></div></main></div><i class="gx"></i><i class="gy"></i><div class="ov"><span></span></div>
<style>
html,body{margin:0;height:100%;overflow:hidden}
body{background:#07070b;color:#ededf2;font-family:-apple-system,BlinkMacSystemFont,'Segoe UI',system-ui,sans-serif;-webkit-font-smoothing:antialiased}.app{position:fixed;inset:0;display:grid;grid-template:56px 1fr/200px 1fr;gap:14px;padding:14px;box-sizing:border-box}nav{grid-column:1/3;display:flex;align-items:center;gap:14px;padding:0 16px;border-radius:12px;background:#11111a}nav b{width:26px;height:26px;border-radius:8px;background:linear-gradient(135deg,#818cf8,#22d3ee)}nav i{width:58px;height:10px;border-radius:5px;background:#ffffff1a}nav u{margin-left:auto;text-decoration:none;font-size:13px;padding:8px 14px;border-radius:8px;background:#ededf2;color:#000}aside{border-radius:12px;background:#0e0e16;padding:16px;display:grid;align-content:start;gap:12px}aside i{height:12px;border-radius:6px;background:#ffffff14}aside i:first-child{background:#818cf855}main{display:grid;grid-template:auto 1fr/repeat(3,1fr);gap:14px}.hero{grid-column:1/4;padding:20px;border-radius:12px;background:#0e0e16}.hero h2{margin:0;font-size:22px;letter-spacing:-.02em;display:inline-block}.hero p{margin:6px 0 0;color:#8a8aa0;font-size:13px}.card{border-radius:12px;background:#0e0e16;box-shadow:inset 0 0 0 1px #ffffff10;display:grid;place-items:center}.card s{text-decoration:none;font-size:26px;font-weight:600;letter-spacing:-.03em}.gx,.gy{position:fixed;pointer-events:none;background:#f472b655}.gx{left:0;right:0;height:1px;top:0}.gy{top:0;bottom:0;width:1px;left:0}.ov{position:fixed;left:0;top:0;pointer-events:none;border:1px solid #f472b6;background:#f472b614;border-radius:3px;transition:all .16s cubic-bezier(.2,.8,.2,1)}.ov span{position:absolute;left:-1px;bottom:calc(100% + 4px);white-space:nowrap;font:500 11px ui-monospace,SFMono-Regular,Menlo,Consolas,monospace;padding:3px 7px;border-radius:4px;background:#f472b6;color:#1a0010}@media (max-width:560px){.app{grid-template-columns:90px 1fr}}
@media (prefers-reduced-motion:reduce){*{animation:none!important}}
</style>
<script>
const RM=matchMedia('(prefers-reduced-motion: reduce)').matches;
let mx=innerWidth/2,my=innerHeight/2,auto=true;addEventListener('pointermove',e=>{auto=false;mx=e.clientX;my=e.clientY});
function pt(t){if(!auto||RM)return;const s=1,W=innerWidth,H=innerHeight;mx=W/2+Math.sin(t*.0009*s)*W*.3+Math.sin(t*.0023*s)*W*.05;my=H/2+Math.sin(t*.0014*s+1)*H*.26}
const ov=document.querySelector('.ov'),lb=ov.querySelector('span'),gx=document.querySelector('.gx'),gy=document.querySelector('.gy');let cur=null;
(function l(t){pt(t);gx.style.transform=`translateY(${my}px)`;gy.style.transform=`translateX(${mx}px)`;const el=document.elementFromPoint(mx,my),ix=el&&el.closest('.ix');
 if(ix&&ix!==cur){cur=ix;const r=ix.getBoundingClientRect();Object.assign(ov.style,{left:r.left+'px',top:r.top+'px',width:r.width+'px',height:r.height+'px',opacity:1});lb.textContent=`${ix.dataset.n}  ${Math.round(r.width)} \u00d7 ${Math.round(r.height)}`}
 else if(!ix){cur=null;ov.style.opacity=0}requestAnimationFrame(l)})(0);
</script>
```
