# Italic Reveal Lens (Cursor & Trails)

> A circular lens follows the pointer and reveals a second version of the page beneath: the bold upright headline turns into gold italic serif on deep navy.

Source: https://promptium-jet.vercel.app/fx/italic-lens.md · Live demo: https://promptium-jet.vercel.app/fx/run.html#italic-lens · Library: https://promptium-jet.vercel.app

Tags: cursor, clip-path, reveal, typography

License: MIT (free for personal and commercial use). See https://promptium-jet.vercel.app/legal.html

## Instructions for the AI implementing this

1. The code below is a complete, working HTML snippet with no libraries (the Fonts effects only load Google Fonts). Recreate the same visual effect in the user's project.
2. Adapt it to the user's stack (plain HTML, React, Vue, Svelte, Next.js, etc.). In React, put the markup in JSX, the CSS in the component's stylesheet, and run the script in a `useEffect` with cleanup (cancel `requestAnimationFrame`, remove event listeners).
3. Scope it: the demo fills the whole viewport (`html, body` rules, `position: fixed`, `innerWidth`). If the user wants it inside a section, size it to that container instead (use the container's `getBoundingClientRect()` and a `ResizeObserver`), and prefix CSS class names to avoid collisions.
4. Keep the auto-demo behavior only if the user wants motion without interaction; otherwise remove it (scripts that animate on their own until a pointer event, or toggle a `.demo` class).
5. Respect `prefers-reduced-motion` and keep `devicePixelRatio` handling for sharp canvases. A canvas needs both its pixel size (`width`/`height` attributes, times devicePixelRatio) and a CSS size (for example `width:100%;height:100%`), or it will look cropped on high-density screens.
6. If the code loads Google Fonts, keep the `<link>` tags (or self-host the same font files, which are under the SIL Open Font License).

## Customize

- `64 / 170 (px)`: lens radius at rest and over the headline
- `.b styles`: the hidden second design
- `.14`: follow smoothing

## Code

```html
<section class="a"><p>Form</p><p>follows</p><p>feeling.</p></section><section class="b" aria-hidden="true"><p>Form</p><p>follows</p><p>feeling.</p></section><i class="rg"></i>
<style>
html,body{margin:0;height:100%;overflow:hidden}
body{background:#0a0a0b;color:#f3eee4;font-family:-apple-system,BlinkMacSystemFont,system-ui,sans-serif;-webkit-font-smoothing:antialiased}section{position:fixed;inset:0;display:grid;place-content:center;text-align:center}p{margin:0}.a{background:#0b0b0d;color:#e9e4da;font:800 16vmin/.95 system-ui,sans-serif;letter-spacing:-.06em;text-transform:uppercase}.b{background:#0f1a2e;color:#e2c58f;font:italic 400 17vmin/.95 Georgia,Times New Roman,serif;letter-spacing:-.02em;clip-path:circle(var(--r,60px) at var(--x,50%) var(--y,50%));pointer-events:none}.rg{position:fixed;left:0;top:0;border-radius:50%;border:1px solid #c9a96e88;pointer-events:none}
@media (prefers-reduced-motion:reduce){*{animation:none!important}}
</style>
<script>
const RM=matchMedia('(prefers-reduced-motion:reduce)').matches;let mx=innerWidth/2,my=innerHeight/2,auto=true;
addEventListener('pointermove',e=>{auto=false;mx=e.clientX;my=e.clientY});
function pt(t){if(!auto)return;const s=RM?.25:1,W=innerWidth,H=innerHeight;mx=W/2+Math.sin(t*.0011*s)*W*.32+Math.sin(t*.0029*s)*W*.05;my=H/2+Math.sin(t*.0017*s+1)*H*.28}
const b=document.querySelector('.b'),rg=document.querySelector('.rg');let px=mx,py=my,r=60;
(function l(t){pt(t);px+=(mx-px)*.14;py+=(my-py)*.14;const el=document.elementFromPoint(mx,my),on=el&&el.tagName==='P';r+=((on?170:64)-r)*.09;
 b.style.setProperty('--x',px.toFixed(1)+'px');b.style.setProperty('--y',py.toFixed(1)+'px');b.style.setProperty('--r',r.toFixed(1)+'px');
 rg.style.width=rg.style.height=(r*2)+'px';rg.style.transform=`translate(${px-r}px,${py-r}px)`;requestAnimationFrame(l)})(0);
</script>
```
