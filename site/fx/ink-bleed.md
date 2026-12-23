# Ink Bleed (Text)

> Serif lines soak into paper from a blurry, wavering blot and settle into crisp ink, then fade and repeat.

Source: https://promptium-jet.vercel.app/fx/ink-bleed.md · Live demo: https://promptium-jet.vercel.app/fx/run.html#ink-bleed · Library: https://promptium-jet.vercel.app

Tags: text, svg-filter, serif, entrance

License: MIT (free for personal and commercial use). See https://promptium-jet.vercel.app/legal.html

## Instructions for the AI implementing this

1. The code below is a complete, working HTML snippet with no libraries (the Fonts effects only load Google Fonts). Recreate the same visual effect in the user's project.
2. Adapt it to the user's stack (plain HTML, React, Vue, Svelte, Next.js, etc.). In React, put the markup in JSX, the CSS in the component's stylesheet, and run the script in a `useEffect` with cleanup (cancel `requestAnimationFrame`, remove event listeners).
3. Scope it: the demo fills the whole viewport (`html, body` rules, `position: fixed`, `innerWidth`). If the user wants it inside a section, size it to that container instead (use the container's `getBoundingClientRect()` and a `ResizeObserver`), and prefix CSS class names to avoid collisions.
4. Keep the auto-demo behavior only if the user wants motion without interaction; otherwise remove it (scripts that animate on their own until a pointer event, or toggle a `.demo` class).
5. Respect `prefers-reduced-motion` and keep `devicePixelRatio` handling for sharp canvases. A canvas needs both its pixel size (`width`/`height` attributes, times devicePixelRatio) and a CSS size (for example `width:100%;height:100%`), or it will look cropped on high-density screens.
6. If the code loads Google Fonts, keep the `<link>` tags (or self-host the same font files, which are under the SIL Open Font License).

## Customize

- `scale values`: how far the ink wanders before it settles
- `baseFrequency`: grain of the bleed
- `dur`: cycle length, keep CSS and SVG equal

## Code

```html
<svg width="0" height="0" style="position:absolute"><filter id="ink" x="-20%" y="-40%" width="140%" height="180%">
<feTurbulence type="fractalNoise" baseFrequency=".035" numOctaves="3" seed="4"/>
<feDisplacementMap in="SourceGraphic" scale="0" xChannelSelector="R" yChannelSelector="G"><animate attributeName="scale" dur="6s" repeatCount="indefinite" values="46;0;0;46" keyTimes="0;.42;.82;1" calcMode="spline" keySplines=".2 .8 .2 1;0 0 1 1;.7 0 .84 0"/></feDisplacementMap>
<feGaussianBlur stdDeviation="0"><animate attributeName="stdDeviation" dur="6s" repeatCount="indefinite" values="5;0;0;5" keyTimes="0;.42;.82;1" calcMode="spline" keySplines=".2 .8 .2 1;0 0 1 1;.7 0 .84 0"/></feGaussianBlur></filter></svg>
<div class="w"><h1>Slow ink,<br>quiet pages.</h1><p>Words settle into the paper.</p></div>
<style>
html,body{margin:0;height:100%;overflow:hidden;display:grid;place-items:center;background:#f4f1ea;color:#1c1a17;font-family:-apple-system,BlinkMacSystemFont,system-ui,sans-serif}
h1{margin:0;font-size:12vmin;letter-spacing:-.045em;font-weight:700;text-align:center}h1{font-size:10vmin;font-family:Georgia,'Times New Roman',serif;font-weight:700;line-height:1.02;letter-spacing:-.02em}p{text-align:center;margin:3vmin 0 0;font:italic 3vmin Georgia,serif;color:#6b645a}.w{filter:url(#ink);animation:o 6s infinite}@keyframes o{0%{opacity:0}30%,82%{opacity:1}100%{opacity:0}}
@media (prefers-reduced-motion:reduce){*,*::before,*::after{animation:none!important;transition:none!important}}
</style>
<script>
if(matchMedia('(prefers-reduced-motion: reduce)').matches)document.querySelectorAll('animate').forEach(a=>a.remove());
</script>
```
