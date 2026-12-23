# Monogram Draw (Text)

> Two interlaced serif initials are traced inside a gold circle and a slowly turning ring of dots, then flood with a brushed gold fill.

Source: https://promptium-jet.vercel.app/fx/monogram-draw.md · Live demo: https://promptium-jet.vercel.app/fx/run.html#monogram-draw · Library: https://promptium-jet.vercel.app

Tags: text, monogram, svg, gold, css-only

License: MIT (free for personal and commercial use). See https://promptium-jet.vercel.app/legal.html

## Instructions for the AI implementing this

1. The code below is a complete, working HTML snippet with no libraries (the Fonts effects only load Google Fonts). Recreate the same visual effect in the user's project.
2. Adapt it to the user's stack (plain HTML, React, Vue, Svelte, Next.js, etc.). In React, put the markup in JSX, the CSS in the component's stylesheet, and run the script in a `useEffect` with cleanup (cancel `requestAnimationFrame`, remove event listeners).
3. Scope it: the demo fills the whole viewport (`html, body` rules, `position: fixed`, `innerWidth`). If the user wants it inside a section, size it to that container instead (use the container's `getBoundingClientRect()` and a `ResizeObserver`), and prefix CSS class names to avoid collisions.
4. Keep the auto-demo behavior only if the user wants motion without interaction; otherwise remove it (scripts that animate on their own until a pointer event, or toggle a `.demo` class).
5. Respect `prefers-reduced-motion` and keep `devicePixelRatio` handling for sharp canvases. A canvas needs both its pixel size (`width`/`height` attributes, times devicePixelRatio) and a CSS size (for example `width:100%;height:100%`), or it will look cropped on high-density screens.
6. If the code loads Google Fonts, keep the `<link>` tags (or self-host the same font files, which are under the SIL Open Font License).

## Customize

- `initials`: the two <text> letters and their x/y
- `#gd`: gold gradient of the fill
- `stroke-dasharray 0 9`: spacing of the dot ring

## Code

```html
<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin><link href="https://fonts.googleapis.com/css2?family=Cormorant+Garamond:ital,wght@0,500;1,500&family=Jost:wght@400&display=swap" rel="stylesheet">

<div class="w"><svg viewBox="0 0 300 300" aria-label="Monogram A V"><defs><linearGradient id="gd" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#f6e5bb"/><stop offset=".5" stop-color="#c9a35e"/><stop offset="1" stop-color="#8a6a30"/></linearGradient></defs><circle class="o" cx="150" cy="150" r="138" pathLength="1"/><g class="dots"><circle cx="150" cy="150" r="124"/></g><text class="m a" x="128" y="200">A</text><text class="m v" x="176" y="208">V</text></svg><p>Est. MMXXVI</p></div>
<style>
html,body{margin:0;height:100%;overflow:hidden;display:grid;place-items:center;background:#0c0b0a;color:#f2ede4;font-family:-apple-system,BlinkMacSystemFont,system-ui,sans-serif}
.w{text-align:center}
svg{width:min(64vmin,70vw);overflow:visible}
.o{fill:none;stroke:#c9a96e;stroke-width:1.2;stroke-dasharray:1;stroke-dashoffset:0;animation:o 8s cubic-bezier(.65,0,.35,1) infinite}
.dots{transform-box:view-box;transform-origin:150px 150px;animation:r 40s linear infinite}
.dots circle{fill:none;stroke:#c9a96e99;stroke-width:2.4;stroke-linecap:round;stroke-dasharray:0 9}
.m{font:500 172px 'Cormorant Garamond',serif;text-anchor:middle;fill:url(#gd);stroke:#e9d3a1;stroke-width:1;stroke-dasharray:900;stroke-dashoffset:0;animation:m 8s ease infinite}
.v{font-style:italic;animation-delay:.4s}
p{margin:3vmin 0 0;font:400 1.6vmin 'Jost',sans-serif;letter-spacing:.5em;padding-left:.5em;text-transform:uppercase;color:#8e826e}
@keyframes o{0%{stroke-dashoffset:1;opacity:1}25%,86%{stroke-dashoffset:0;opacity:1}100%{opacity:0;stroke-dashoffset:0}}
@keyframes m{0%,10%{stroke-dashoffset:900;fill-opacity:0;opacity:1}45%{stroke-dashoffset:0;fill-opacity:0}60%,86%{stroke-dashoffset:0;fill-opacity:1;opacity:1}100%{opacity:0}}
@keyframes r{to{transform:rotate(1turn)}}
@media (prefers-reduced-motion:reduce){*,*::before,*::after{animation:none!important;transition:none!important}}
</style>
```
