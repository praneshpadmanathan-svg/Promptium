# Text on a Wave (Text)

> A sentence glides endlessly along a curved SVG wave, filled with a soft color gradient.

Source: https://promptium-jet.vercel.app/fx/text-wave-path.md · Live demo: https://promptium-jet.vercel.app/fx/run.html#text-wave-path · Library: https://promptium-jet.vercel.app

Tags: text, svg, path, js

License: MIT (free for personal and commercial use). See https://promptium-jet.vercel.app/legal.html

## Instructions for the AI implementing this

1. The code below is a complete, working HTML snippet with no libraries (the Fonts effects only load Google Fonts). Recreate the same visual effect in the user's project.
2. Adapt it to the user's stack (plain HTML, React, Vue, Svelte, Next.js, etc.). In React, put the markup in JSX, the CSS in the component's stylesheet, and run the script in a `useEffect` with cleanup (cancel `requestAnimationFrame`, remove event listeners).
3. Scope it: the demo fills the whole viewport (`html, body` rules, `position: fixed`, `innerWidth`). If the user wants it inside a section, size it to that container instead (use the container's `getBoundingClientRect()` and a `ResizeObserver`), and prefix CSS class names to avoid collisions.
4. Keep the auto-demo behavior only if the user wants motion without interaction; otherwise remove it (scripts that animate on their own until a pointer event, or toggle a `.demo` class).
5. Respect `prefers-reduced-motion` and keep `devicePixelRatio` handling for sharp canvases. A canvas needs both its pixel size (`width`/`height` attributes, times devicePixelRatio) and a CSS size (for example `width:100%;height:100%`), or it will look cropped on high-density screens.
6. If the code loads Google Fonts, keep the `<link>` tags (or self-host the same font files, which are under the SIL Open Font License).

## Customize

- `PHRASE`: the sentence inside <textPath>, repeated four times
- `path d`: shape of the wave
- `dt*.05`: flow speed

## Code

```html
<svg viewBox="0 0 800 320" width="96%" role="img" aria-label="gentle currents carry every word along the line">
<defs><linearGradient id="g" x1="0" x2="1"><stop offset="0" stop-color="#64d2ff"/><stop offset=".5" stop-color="#bf5af2"/><stop offset="1" stop-color="#ff9f0a"/></linearGradient>
<path id="wv" d="M-160 170 C -60 80 40 80 140 170 S 340 260 440 170 S 640 80 740 170 S 940 260 1040 170"/></defs>
<use href="#wv" fill="none" stroke="#ffffff14" stroke-width="1.5"/>
<text font-size="38" font-weight="600" letter-spacing="1" fill="url(#g)"><textPath id="tp" href="#wv">gentle currents carry every word along the line · gentle currents carry every word along the line · gentle currents carry every word along the line · gentle currents carry every word along the line · </textPath></text></svg>
<style>
html,body{margin:0;height:100%;overflow:hidden;display:grid;place-items:center;background:#0b0b0d;color:#f5f5f7;font-family:-apple-system,BlinkMacSystemFont,system-ui,sans-serif}
svg{overflow:visible}
@media (prefers-reduced-motion:reduce){*,*::before,*::after{animation:none!important;transition:none!important}}
</style>
<script>
const RM=matchMedia('(prefers-reduced-motion: reduce)').matches;
const tp=document.getElementById('tp'),L=(tp.parentNode.getComputedTextLength()/4)||1000;let o=0,last=0;
function f(t){const dt=Math.min(50,t-last);last=t;o=(o+dt*.05)%L;tp.setAttribute('startOffset',-o);requestAnimationFrame(f)}
if(!RM)requestAnimationFrame(t=>{last=t;f(t)});
</script>
```
