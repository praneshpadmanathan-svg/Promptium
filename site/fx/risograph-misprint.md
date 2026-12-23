# Risograph Misprint (Text)

> A zine headline printed in fluorescent pink and blue risograph inks: halftone-graded letters overprint into purple, the speckled ink sits slightly off register and the plates drift a hair now and then.

Source: https://promptium-jet.vercel.app/fx/risograph-misprint.md · Live demo: https://promptium-jet.vercel.app/fx/run.html#risograph-misprint · Library: https://promptium-jet.vercel.app

Tags: text, risograph, print, halftone, css

License: MIT (free for personal and commercial use). See https://promptium-jet.vercel.app/legal.html

## Instructions for the AI implementing this

1. The code below is a complete, working HTML snippet with no libraries (the Fonts effects only load Google Fonts). Recreate the same visual effect in the user's project.
2. Adapt it to the user's stack (plain HTML, React, Vue, Svelte, Next.js, etc.). In React, put the markup in JSX, the CSS in the component's stylesheet, and run the script in a `useEffect` with cleanup (cancel `requestAnimationFrame`, remove event listeners).
3. Scope it: the demo fills the whole viewport (`html, body` rules, `position: fixed`, `innerWidth`). If the user wants it inside a section, size it to that container instead (use the container's `getBoundingClientRect()` and a `ResizeObserver`), and prefix CSS class names to avoid collisions.
4. Keep the auto-demo behavior only if the user wants motion without interaction; otherwise remove it (scripts that animate on their own until a pointer event, or toggle a `.demo` class).
5. Respect `prefers-reduced-motion` and keep `devicePixelRatio` handling for sharp canvases. A canvas needs both its pixel size (`width`/`height` attributes, times devicePixelRatio) and a CSS size (for example `width:100%;height:100%`), or it will look cropped on high-density screens.
6. If the code loads Google Fonts, keep the `<link>` tags (or self-host the same font files, which are under the SIL Open Font License).

## Customize

- `#ff4fa3 / #1b6fd1`: the two ink colours
- `background-size 7px / 6px`: halftone dot pitch per ink
- `translate(.06em,.04em)`: registration offset of the blue plate

## Code

```html
<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin><link href="https://fonts.googleapis.com/css2?family=Bricolage+Grotesque:opsz,wght@12..96,800&family=Karla:wght@500&display=swap" rel="stylesheet">

<svg width="0" height="0" style="position:absolute"><filter id="ink"><feTurbulence type="fractalNoise" baseFrequency=".9" numOctaves="2" seed="3" result="n"/><feColorMatrix in="n" type="matrix" values="0 0 0 0 0  0 0 0 0 0  0 0 0 0 0  0 0 0 -2.4 2.05" result="k"/><feComposite in="SourceGraphic" in2="k" operator="in" result="g"/><feTurbulence type="fractalNoise" baseFrequency=".035" numOctaves="2" seed="8" result="wv"/><feDisplacementMap in="g" in2="wv" scale="6"/></filter></svg><div class="w"><small>Issue 07 &middot; Wild Edges</small><div class="hd"><h1 class="a">Field<br>Notes</h1><h1 class="b" aria-hidden="true">Field<br>Notes</h1></div><small>Printed in two inks on recycled stock</small></div><i class="grain" aria-hidden="true"></i>
<style>
html,body{margin:0;height:100%;overflow:hidden;display:grid;place-items:center;background:#f3eee2;color:#1b6fd1;font-family:-apple-system,BlinkMacSystemFont,system-ui,sans-serif}
.w{text-align:center;display:grid;gap:3vmin;justify-items:center}
small{font:500 1.8vmin 'Karla',sans-serif;letter-spacing:.3em;text-transform:uppercase;color:#1b6fd1;mix-blend-mode:multiply}
.hd{display:grid}
h1{grid-area:1/1;margin:0;font:800 19vmin/.86 'Bricolage Grotesque',sans-serif;letter-spacing:-.04em;mix-blend-mode:multiply;filter:url(#ink);-webkit-background-clip:text;background-clip:text;color:transparent}
.a{background-image:linear-gradient(#ff4fa3 45%,#0000 45%),radial-gradient(circle,#ff4fa3 0 42%,#0000 46%);background-size:100% 100%,7px 7px;animation:ma 5s steps(1) infinite}
.b{background-image:linear-gradient(#0000 40%,#1b6fd1 40%),radial-gradient(circle,#1b6fd1 0 40%,#0000 44%);background-size:100% 100%,6px 6px;background-position:0 0,3px 3px;transform:translate(.06em,.04em);animation:mb 5s steps(1) infinite}
@keyframes ma{0%{transform:translate(0,0)}40%{transform:translate(-2px,1px)}75%{transform:translate(1px,-1px)}}
@keyframes mb{0%{transform:translate(.06em,.04em)}30%{transform:translate(calc(.06em + 2px),.04em)}65%{transform:translate(calc(.06em - 1px),calc(.04em + 2px))}}.grain{position:fixed;inset:0;pointer-events:none;background:url("data:image/svg+xml,%3Csvg%20xmlns%3D%27http%3A//www.w3.org/2000/svg%27%20width%3D%27240%27%20height%3D%27240%27%3E%3Cfilter%20id%3D%27n%27%3E%3CfeTurbulence%20type%3D%27fractalNoise%27%20baseFrequency%3D%27.8%27%20numOctaves%3D%273%27%20stitchTiles%3D%27stitch%27/%3E%3CfeColorMatrix%20type%3D%27saturate%27%20values%3D%270%27/%3E%3C/filter%3E%3Crect%20width%3D%27100%25%27%20height%3D%27100%25%27%20filter%3D%27url%28%23n%29%27/%3E%3C/svg%3E");opacity:.32;mix-blend-mode:multiply}.grain::after{content:'';position:absolute;inset:0;background:url("data:image/svg+xml,%3Csvg%20xmlns%3D%27http%3A//www.w3.org/2000/svg%27%20width%3D%27400%27%20height%3D%27400%27%3E%3Cfilter%20id%3D%27f%27%3E%3CfeTurbulence%20type%3D%27fractalNoise%27%20baseFrequency%3D%27.012%20.09%27%20numOctaves%3D%273%27%20seed%3D%274%27%20stitchTiles%3D%27stitch%27/%3E%3CfeColorMatrix%20type%3D%27saturate%27%20values%3D%270%27/%3E%3C/filter%3E%3Crect%20width%3D%27100%25%27%20height%3D%27100%25%27%20filter%3D%27url%28%23f%29%27/%3E%3C/svg%3E");opacity:.35;mix-blend-mode:multiply}
@media (prefers-reduced-motion:reduce){*,*::before,*::after{animation:none!important;transition:none!important}}
</style>
```
