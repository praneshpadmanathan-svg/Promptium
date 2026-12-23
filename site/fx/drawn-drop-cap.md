# Drawn Drop Cap (Text)

> An oxblood Bodoni drop cap is traced in outline inside a gold frame, fills with ink, then the justified paragraph around it fades in.

Source: https://promptium-jet.vercel.app/fx/drawn-drop-cap.md · Live demo: https://promptium-jet.vercel.app/fx/run.html#drawn-drop-cap · Library: https://promptium-jet.vercel.app

Tags: text, drop-cap, svg, editorial, css-only

License: MIT (free for personal and commercial use). See https://promptium-jet.vercel.app/legal.html

## Instructions for the AI implementing this

1. The code below is a complete, working HTML snippet with no libraries (the Fonts effects only load Google Fonts). Recreate the same visual effect in the user's project.
2. Adapt it to the user's stack (plain HTML, React, Vue, Svelte, Next.js, etc.). In React, put the markup in JSX, the CSS in the component's stylesheet, and run the script in a `useEffect` with cleanup (cancel `requestAnimationFrame`, remove event listeners).
3. Scope it: the demo fills the whole viewport (`html, body` rules, `position: fixed`, `innerWidth`). If the user wants it inside a section, size it to that container instead (use the container's `getBoundingClientRect()` and a `ResizeObserver`), and prefix CSS class names to avoid collisions.
4. Keep the auto-demo behavior only if the user wants motion without interaction; otherwise remove it (scripts that animate on their own until a pointer event, or toggle a `.demo` class).
5. Respect `prefers-reduced-motion` and keep `devicePixelRatio` handling for sharp canvases. A canvas needs both its pixel size (`width`/`height` attributes, times devicePixelRatio) and a CSS size (for example `width:100%;height:100%`), or it will look cropped on high-density screens.
6. If the code loads Google Fonts, keep the `<link>` tags (or self-host the same font files, which are under the SIL Open Font License).

## Customize

- `drop cap letter`: the <text> in the SVG and the hidden .sr copy
- `4.6em`: drop cap size, about three lines
- `#7a2e2e`: ink color

## Code

```html
<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin><link href="https://fonts.googleapis.com/css2?family=Bodoni+Moda:wght@400&family=EB+Garamond:wght@400&family=Jost:wght@500&display=swap" rel="stylesheet">

<article><small>Chapter one &middot; The bench</small><p><svg class="dc" viewBox="0 0 100 100" aria-hidden="true"><rect x="2" y="2" width="96" height="96" pathLength="1"/><text x="50" y="86" text-anchor="middle">T</text></svg><span class="sr">T</span><span class="tx">he workshop wakes before the town. Brass is polished, springs are tested, and every movement is listened to like a heartbeat before it leaves the bench. Nothing here is hurried, because nothing here is meant to be replaced.</span></p></article>
<style>
html,body{margin:0;height:100%;overflow:hidden;display:grid;place-items:center;background:#f5f0e6;color:#2b251d;font-family:-apple-system,BlinkMacSystemFont,system-ui,sans-serif}
article{width:min(80vw,66vmin);color:#2b251d}
small{display:block;font:500 1.6vmin 'Jost',sans-serif;letter-spacing:.35em;text-transform:uppercase;color:#9c7a3c;margin-bottom:2.6vmin}
p{margin:0;font:400 2.9vmin/1.55 'EB Garamond',serif;text-align:justify;hyphens:auto}
.sr{position:absolute;width:1px;height:1px;overflow:hidden;clip-path:inset(50%)}
.dc{float:left;width:4.6em;height:4.6em;margin:.3em .55em 0 0;overflow:visible}
.dc rect{fill:none;stroke:#c9a96e;stroke-width:.8;stroke-dasharray:1;stroke-dashoffset:0;animation:b 8s cubic-bezier(.65,0,.35,1) infinite}
.dc text{font:400 98px 'Bodoni Moda',serif;fill:#7a2e2e;stroke:#7a2e2e;stroke-width:.8;stroke-dasharray:700;stroke-dashoffset:0;animation:l 8s ease infinite}
.tx{animation:t 8s ease infinite}
@keyframes b{0%{stroke-dashoffset:1;opacity:1}25%,86%{stroke-dashoffset:0;opacity:1}100%{stroke-dashoffset:0;opacity:0}}
@keyframes l{0%,8%{stroke-dashoffset:700;fill-opacity:0;opacity:1}38%{stroke-dashoffset:0;fill-opacity:0}52%,86%{stroke-dashoffset:0;fill-opacity:1;opacity:1}100%{opacity:0}}
@keyframes t{0%,40%{opacity:0;filter:blur(3px)}60%,86%{opacity:1;filter:blur(0)}100%{opacity:0}}
@media (prefers-reduced-motion:reduce){*,*::before,*::after{animation:none!important;transition:none!important}}
</style>
```
