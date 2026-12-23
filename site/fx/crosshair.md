# Crosshair Guides (Cursor & Trails)

> Full-width guide lines and live coordinates that track the pointer, like a design tool.

Source: https://promptium-jet.vercel.app/fx/crosshair.md · Live demo: https://promptium-jet.vercel.app/fx/run.html#crosshair · Library: https://promptium-jet.vercel.app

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
<i class="hx"></i><i class="vy"></i><b id="lab"></b>
<style>
html,body{margin:0;height:100%;overflow:hidden}
body{background:#fff;cursor:none;font:12px ui-monospace,monospace}.hx,.vy{position:fixed;background:#ff375f;pointer-events:none}.hx{left:0;right:0;height:1px}.vy{top:0;bottom:0;width:1px}b{position:fixed;padding:3px 6px;background:#ff375f;color:#fff;border-radius:4px;font-weight:500}body::before{content:'';position:fixed;inset:0;background:linear-gradient(#0000000a 1px,transparent 1px) 0 0/20px 20px,linear-gradient(90deg,#0000000a 1px,transparent 1px) 0 0/20px 20px}
@media (prefers-reduced-motion:reduce){*{animation:none!important}}
</style>
<script>
const hx=document.querySelector('.hx'),vy=document.querySelector('.vy'),lab=document.getElementById('lab');let auto=true;function at(px,py){hx.style.top=py+'px';vy.style.left=px+'px';lab.style.left=px+10+'px';lab.style.top=py+10+'px';lab.textContent=`${px|0}, ${py|0}`}addEventListener('pointermove',e=>{auto=false;at(e.clientX,e.clientY)});(function l(t){if(auto){at(innerWidth/2+Math.sin(t/1100)*innerWidth*.3,innerHeight/2+Math.sin(t/700)*innerHeight*.3);requestAnimationFrame(l)}})(0);
</script>
```
