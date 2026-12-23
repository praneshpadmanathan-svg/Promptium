# Pinstripe Sheen (Backgrounds)

> Navy twill with fine chalk pinstripes and a soft sheen of light that follows the pointer across the cloth.

Source: https://promptium-jet.vercel.app/fx/pinstripe-sheen.md · Live demo: https://promptium-jet.vercel.app/fx/run.html#pinstripe-sheen · Library: https://promptium-jet.vercel.app

Tags: css, background, fabric, interactive, tailoring

License: MIT (free for personal and commercial use). See https://promptium-jet.vercel.app/legal.html

## Instructions for the AI implementing this

1. The code below is a complete, working HTML snippet with no libraries (the Fonts effects only load Google Fonts). Recreate the same visual effect in the user's project.
2. Adapt it to the user's stack (plain HTML, React, Vue, Svelte, Next.js, etc.). In React, put the markup in JSX, the CSS in the component's stylesheet, and run the script in a `useEffect` with cleanup (cancel `requestAnimationFrame`, remove event listeners).
3. Scope it: the demo fills the whole viewport (`html, body` rules, `position: fixed`, `innerWidth`). If the user wants it inside a section, size it to that container instead (use the container's `getBoundingClientRect()` and a `ResizeObserver`), and prefix CSS class names to avoid collisions.
4. Keep the auto-demo behavior only if the user wants motion without interaction; otherwise remove it (scripts that animate on their own until a pointer event, or toggle a `.demo` class).
5. Respect `prefers-reduced-motion` and keep `devicePixelRatio` handling for sharp canvases. A canvas needs both its pixel size (`width`/`height` attributes, times devicePixelRatio) and a CSS size (for example `width:100%;height:100%`), or it will look cropped on high-density screens.
6. If the code loads Google Fonts, keep the `<link>` tags (or self-host the same font files, which are under the SIL Open Font License).

## Customize

- `22px`: pinstripe spacing
- `#5a6f9a55`: sheen colour
- `--x / --y`: sheen position (pointer or auto drift)

## Code

```html
<style>
html,body{margin:0;height:100%;overflow:hidden}
body{background:radial-gradient(40vmax 30vmax at var(--x,60%) var(--y,40%),#5a6f9a50,#0000 70%),repeating-linear-gradient(90deg,#0000 0 22px,#c8cfdc30 22px 23px),repeating-linear-gradient(45deg,#ffffff06 0 1px,#0000 1px 3px),repeating-linear-gradient(-45deg,#0000001c 0 1px,#0000 1px 3px),linear-gradient(#111b2e,#0a1120)}
@media (prefers-reduced-motion:reduce){*{animation:none!important}}
</style>
<script>
const RM=matchMedia('(prefers-reduced-motion: reduce)').matches;let auto=true;function at(a,b){document.body.style.setProperty('--x',a+'px');document.body.style.setProperty('--y',b+'px')}addEventListener('pointermove',e=>{auto=false;at(e.clientX,e.clientY)});at(innerWidth*.62,innerHeight*.38);if(!RM)(function l(t){if(auto){at(innerWidth/2+Math.sin(t/2600)*innerWidth*.3,innerHeight/2+Math.sin(t/1900)*innerHeight*.25);requestAnimationFrame(l)}})(0);
</script>
```
