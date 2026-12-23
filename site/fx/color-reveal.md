# Ink Reveal (Cursor & Trails)

> A grayscale scene that turns full color in a circle around the pointer.

Source: https://promptium-jet.vercel.app/fx/color-reveal.md · Live demo: https://promptium-jet.vercel.app/fx/run.html#color-reveal · Library: https://promptium-jet.vercel.app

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
<div class="sc g"></div><div class="sc c" id="c"></div>
<style>
html,body{margin:0;height:100%;overflow:hidden}
body{background:#000}.sc{position:fixed;inset:0;background:radial-gradient(circle at 30% 35%,#ff9f0a,transparent 30%),radial-gradient(circle at 70% 60%,#5e5ce6,transparent 35%),radial-gradient(circle at 50% 85%,#30d158,transparent 30%),linear-gradient(135deg,#ff375f,#0a84ff)}.g{filter:grayscale(1) brightness(.6)}.c{-webkit-mask:radial-gradient(circle 18vmin at var(--x,50%) var(--y,50%),#000 60%,transparent 100%);mask:radial-gradient(circle 18vmin at var(--x,50%) var(--y,50%),#000 60%,transparent 100%)}
@media (prefers-reduced-motion:reduce){*{animation:none!important}}
</style>
<script>
const c=document.getElementById('c');let auto=true;function at(px,py){c.style.setProperty('--x',px+'px');c.style.setProperty('--y',py+'px')}addEventListener('pointermove',e=>{auto=false;at(e.clientX,e.clientY)});(function l(t){if(auto){at(innerWidth/2+Math.sin(t/900)*innerWidth*.3,innerHeight/2+Math.cos(t/1300)*innerHeight*.3);requestAnimationFrame(l)}})(0);
</script>
```
