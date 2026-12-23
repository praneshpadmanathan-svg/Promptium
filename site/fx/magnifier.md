# Magnifier Lens (Cursor & Trails)

> A round lens follows the pointer and magnifies what is underneath.

Source: https://promptium-jet.vercel.app/fx/magnifier.md · Live demo: https://promptium-jet.vercel.app/fx/run.html#magnifier · Library: https://promptium-jet.vercel.app

Tags: cursor, interactive

License: MIT (free for personal and commercial use). See https://promptium-jet.vercel.app/legal.html

## Instructions for the AI implementing this

1. The code below is a complete, working HTML snippet with no libraries (the Fonts effects only load Google Fonts). Recreate the same visual effect in the user's project.
2. Adapt it to the user's stack (plain HTML, React, Vue, Svelte, Next.js, etc.). In React, put the markup in JSX, the CSS in the component's stylesheet, and run the script in a `useEffect` with cleanup (cancel `requestAnimationFrame`, remove event listeners).
3. Scope it: the demo fills the whole viewport (`html, body` rules, `position: fixed`, `innerWidth`). If the user wants it inside a section, size it to that container instead (use the container's `getBoundingClientRect()` and a `ResizeObserver`), and prefix CSS class names to avoid collisions.
4. Keep the auto-demo behavior only if the user wants motion without interaction; otherwise remove it (scripts that animate on their own until a pointer event, or toggle a `.demo` class).
5. Respect `prefers-reduced-motion` and keep `devicePixelRatio` handling for sharp canvases. A canvas needs both its pixel size (`width`/`height` attributes, times devicePixelRatio) and a CSS size (for example `width:100%;height:100%`), or it will look cropped on high-density screens.
6. If the code loads Google Fonts, keep the `<link>` tags (or self-host the same font files, which are under the SIL Open Font License).

## Customize

- `colors`: hex values
- `size`: effect size in px
- `auto-demo`: moves on its own until the pointer moves; keep or remove

## Code

```html
<main id="m"><h1>Look at the details</h1><p>Every pixel, on purpose.</p></main><div id="lens"></div>
<style>
html,body{margin:0;height:100%;overflow:hidden}
body{background:#fff;font-family:-apple-system,system-ui,sans-serif}main{position:fixed;inset:0;display:grid;place-content:center;text-align:center;color:#1d1d1f}h1{font-size:8vmin;margin:0;letter-spacing:-.04em}p{color:#86868b;font-size:3vmin}#lens{position:fixed;width:150px;height:150px;margin:-75px;border-radius:50%;box-shadow:0 0 0 3px #fff,0 10px 30px #0004;overflow:hidden;pointer-events:none;background:#fff}#lens>main{transform-origin:0 0}
@media (prefers-reduced-motion:reduce){*{animation:none!important}}
</style>
<script>
const lens=document.getElementById('lens'),cl=document.getElementById('m').cloneNode(true);cl.removeAttribute('id');lens.appendChild(cl);let auto=true;const Z=2;function at(px,py){lens.style.left=px+'px';lens.style.top=py+'px';cl.style.width=innerWidth+'px';cl.style.height=innerHeight+'px';cl.style.transform=`translate(${75-px*Z}px,${75-py*Z}px) scale(${Z})`}addEventListener('pointermove',e=>{auto=false;at(e.clientX,e.clientY)});(function l(t){if(auto){at(innerWidth/2+Math.cos(t/1000)*innerWidth*.3,innerHeight/2+Math.sin(t/800)*innerHeight*.12);requestAnimationFrame(l)}})(0);
</script>
```
