# Color Shift (Scroll)

> The page background and text color glide smoothly to a new palette as each section takes over the screen.

Source: https://promptium-jet.vercel.app/fx/bg-shift-scroll.md · Live demo: https://promptium-jet.vercel.app/fx/run.html#bg-shift-scroll · Library: https://promptium-jet.vercel.app

Tags: scroll, color, sections, js

License: MIT (free for personal and commercial use). See https://promptium-jet.vercel.app/legal.html

## Instructions for the AI implementing this

1. The code below is a complete, working HTML snippet with no libraries (the Fonts effects only load Google Fonts). Recreate the same visual effect in the user's project.
2. Adapt it to the user's stack (plain HTML, React, Vue, Svelte, Next.js, etc.). In React, put the markup in JSX, the CSS in the component's stylesheet, and run the script in a `useEffect` with cleanup (cancel `requestAnimationFrame`, remove event listeners).
3. Scope it: the demo fills the whole viewport (`html, body` rules, `position: fixed`, `innerWidth`). If the user wants it inside a section, size it to that container instead (use the container's `getBoundingClientRect()` and a `ResizeObserver`), and prefix CSS class names to avoid collisions.
4. Keep the auto-demo behavior only if the user wants motion without interaction; otherwise remove it (scripts that animate on their own until a pointer event, or toggle a `.demo` class).
5. Respect `prefers-reduced-motion` and keep `devicePixelRatio` handling for sharp canvases. A canvas needs both its pixel size (`width`/`height` attributes, times devicePixelRatio) and a CSS size (for example `width:100%;height:100%`), or it will look cropped on high-density screens.
6. If the code loads Google Fonts, keep the `<link>` tags (or self-host the same font files, which are under the SIL Open Font License).

## Customize

- `data-bg / data-fg`: colors for each section
- `threshold`: how much of a section must show
- `auto-scroll script`: demo only; delete it in production

## Code

```html
<section data-bg="#f5f5f7" data-fg="#1d1d1f"><h2>Morning</h2><p>Soft light, slow start.</p></section><section data-bg="#ffd9c2" data-fg="#3b1f12"><h2>Midday</h2><p>Warm and bright.</p></section><section data-bg="#c9e4ff" data-fg="#0d2c4d"><h2>Afternoon</h2><p>Clear skies, steady pace.</p></section><section data-bg="#2b1d45" data-fg="#f1e9ff"><h2>Dusk</h2><p>Colors deepen.</p></section><section data-bg="#0b0b12" data-fg="#f5f5f7"><h2>Night</h2><p>Quiet, at last.</p></section>
<style>
html,body{margin:0;height:100%;overflow:hidden}
html,body{overflow:auto!important;height:auto}body{margin:0;font-family:-apple-system,BlinkMacSystemFont,system-ui,sans-serif;-webkit-font-smoothing:antialiased}body{background:#f5f5f7;color:#1d1d1f;transition:background-color .9s cubic-bezier(.22,1,.36,1),color .9s cubic-bezier(.22,1,.36,1)}section{min-height:90vh;display:grid;place-content:center;text-align:center}h2{margin:0;font-size:12vmin;letter-spacing:-.05em}section p{opacity:.65;font-size:3vmin}
@media (prefers-reduced-motion:reduce){*{animation:none!important}}
</style>
<script>
const io=new IntersectionObserver(es=>es.forEach(e=>{if(e.isIntersecting){document.body.style.backgroundColor=e.target.dataset.bg;document.body.style.color=e.target.dataset.fg}}),{threshold:.55});document.querySelectorAll('section').forEach(s=>io.observe(s));let au=true;addEventListener('wheel',()=>au=false,{once:true});addEventListener('touchstart',()=>au=false,{once:true});let dir=1;(function as(){if(!au)return;scrollBy(0,dir*1.5);if(innerHeight+scrollY>=document.body.scrollHeight-2)dir=-1;if(scrollY<=0)dir=1;requestAnimationFrame(as)})();if(matchMedia('(prefers-reduced-motion: reduce)').matches)au=false;
</script>
```
