# Heat Shimmer Text (Text)

> A warm gradient headline shimmers gently as if seen through rising heat, using an animated SVG turbulence filter.

Source: https://promptium-jet.vercel.app/fx/heat-shimmer-text.md · Live demo: https://promptium-jet.vercel.app/fx/run.html#heat-shimmer-text · Library: https://promptium-jet.vercel.app

Tags: text, svg-filter, distortion

License: MIT (free for personal and commercial use). See https://promptium-jet.vercel.app/legal.html

## Instructions for the AI implementing this

1. The code below is a complete, working HTML snippet with no libraries (the Fonts effects only load Google Fonts). Recreate the same visual effect in the user's project.
2. Adapt it to the user's stack (plain HTML, React, Vue, Svelte, Next.js, etc.). In React, put the markup in JSX, the CSS in the component's stylesheet, and run the script in a `useEffect` with cleanup (cancel `requestAnimationFrame`, remove event listeners).
3. Scope it: the demo fills the whole viewport (`html, body` rules, `position: fixed`, `innerWidth`). If the user wants it inside a section, size it to that container instead (use the container's `getBoundingClientRect()` and a `ResizeObserver`), and prefix CSS class names to avoid collisions.
4. Keep the auto-demo behavior only if the user wants motion without interaction; otherwise remove it (scripts that animate on their own until a pointer event, or toggle a `.demo` class).
5. Respect `prefers-reduced-motion` and keep `devicePixelRatio` handling for sharp canvases. A canvas needs both its pixel size (`width`/`height` attributes, times devicePixelRatio) and a CSS size (for example `width:100%;height:100%`), or it will look cropped on high-density screens.
6. If the code loads Google Fonts, keep the `<link>` tags (or self-host the same font files, which are under the SIL Open Font License).

## Customize

- `scale`: strength of the shimmer
- `baseFrequency`: size of the ripples
- `dur`: speed of the drift

## Code

```html
<svg width="0" height="0" style="position:absolute"><filter id="hz" x="-10%" y="-20%" width="120%" height="140%"><feTurbulence type="turbulence" baseFrequency=".008 .06" numOctaves="2" seed="2"><animate attributeName="baseFrequency" dur="9s" values=".008 .06;.012 .09;.008 .06" repeatCount="indefinite"/></feTurbulence><feDisplacementMap in="SourceGraphic" scale="10"/></filter></svg>
<div class="h"><h1>Mirage</h1><p>Heat rising off a long road.</p></div>
<style>
html,body{margin:0;height:100%;overflow:hidden;display:grid;place-items:center;background:#1a0d07;color:#f5f5f7;font-family:-apple-system,BlinkMacSystemFont,system-ui,sans-serif}
h1{margin:0;font-size:12vmin;letter-spacing:-.045em;font-weight:700;text-align:center}.h{filter:url(#hz)}h1{font-size:18vmin;font-weight:800;background:linear-gradient(180deg,#ffd27a,#ff6a3d 60%,#c2185b);-webkit-background-clip:text;background-clip:text;color:transparent}p{margin:1vmin 0 0;text-align:center;font-size:3.2vmin;color:#c9a27e}
@media (prefers-reduced-motion:reduce){*,*::before,*::after{animation:none!important;transition:none!important}}
</style>
<script>
if(matchMedia('(prefers-reduced-motion: reduce)').matches)document.querySelectorAll('animate').forEach(a=>a.remove());
</script>
```
