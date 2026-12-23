# Deco Frame Title (Text)

> A stepped Art Deco frame and sunburst fan trace themselves in gold around a spaced Marcellus title, then the title fades up inside.

Source: https://promptium-jet.vercel.app/fx/deco-frame-title.md · Live demo: https://promptium-jet.vercel.app/fx/run.html#deco-frame-title · Library: https://promptium-jet.vercel.app

Tags: text, art-deco, svg, frame, css-only

License: MIT (free for personal and commercial use). See https://promptium-jet.vercel.app/legal.html

## Instructions for the AI implementing this

1. The code below is a complete, working HTML snippet with no libraries (the Fonts effects only load Google Fonts). Recreate the same visual effect in the user's project.
2. Adapt it to the user's stack (plain HTML, React, Vue, Svelte, Next.js, etc.). In React, put the markup in JSX, the CSS in the component's stylesheet, and run the script in a `useEffect` with cleanup (cancel `requestAnimationFrame`, remove event listeners).
3. Scope it: the demo fills the whole viewport (`html, body` rules, `position: fixed`, `innerWidth`). If the user wants it inside a section, size it to that container instead (use the container's `getBoundingClientRect()` and a `ResizeObserver`), and prefix CSS class names to avoid collisions.
4. Keep the auto-demo behavior only if the user wants motion without interaction; otherwise remove it (scripts that animate on their own until a pointer event, or toggle a `.demo` class).
5. Respect `prefers-reduced-motion` and keep `devicePixelRatio` handling for sharp canvases. A canvas needs both its pixel size (`width`/`height` attributes, times devicePixelRatio) and a CSS size (for example `width:100%;height:100%`), or it will look cropped on high-density screens.
6. If the code loads Google Fonts, keep the `<link>` tags (or self-host the same font files, which are under the SIL Open Font License).

## Customize

- `frame path`: stepped-corner outline
- `fan angles`: range(200,341,20) lines of the sunburst
- `8s`: cycle length

## Code

```html
<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin><link href="https://fonts.googleapis.com/css2?family=Marcellus&family=Jost:wght@400&display=swap" rel="stylesheet">

<div class="d"><svg viewBox="0 0 600 360" aria-hidden="true"><path pathLength="1" d="M40 10 H560 V30 H590 V330 H560 V350 H40 V330 H10 V30 H40 Z"/><path pathLength="1" class="i" d="M52 22 H548 V42 H578 V318 H548 V338 H52 V318 H22 V42 H52 Z"/><path pathLength="1" class="fan" d="M300 92 L256.8 76.3"/><path pathLength="1" class="fan" d="M300 92 L264.8 62.4"/><path pathLength="1" class="fan" d="M300 92 L277.0 52.2"/><path pathLength="1" class="fan" d="M300 92 L292.0 46.7"/><path pathLength="1" class="fan" d="M300 92 L308.0 46.7"/><path pathLength="1" class="fan" d="M300 92 L323.0 52.2"/><path pathLength="1" class="fan" d="M300 92 L335.2 62.4"/><path pathLength="1" class="fan" d="M300 92 L343.2 76.3"/><path pathLength="1" class="i" d="M286 300 L300 286 L314 300 L300 314 Z"/></svg><div class="t"><h1>The Grand Foyer</h1><p>Opening season</p></div></div>
<style>
html,body{margin:0;height:100%;overflow:hidden;display:grid;place-items:center;background:#0d1312;color:#f2ede4;font-family:-apple-system,BlinkMacSystemFont,system-ui,sans-serif}
.d{position:relative;width:min(92vw,120vmin)}
svg{display:block;width:100%;overflow:visible}
path{fill:none;stroke:#c9a96e;stroke-width:1.4;stroke-dasharray:1;stroke-dashoffset:0;animation:dr 8s cubic-bezier(.65,0,.35,1) infinite}
path.i{stroke-width:.8;stroke:#c9a96e99;animation-delay:.3s}
path.fan{stroke-width:1;animation-delay:.6s}
.t{position:absolute;inset:0;display:grid;place-content:center;text-align:center;padding-top:6%}
h1{margin:0;font:400 6.8vmin/1 'Marcellus',serif;letter-spacing:.2em;padding-left:.2em;text-transform:uppercase;color:#efe6d6;animation:tt 8s ease infinite backwards}
p{margin:2.4vmin 0 0;font:400 1.6vmin 'Jost',sans-serif;letter-spacing:.5em;padding-left:.5em;text-transform:uppercase;color:#a8946c;animation:tt 8s ease infinite backwards .3s}
@keyframes dr{0%{stroke-dashoffset:1;opacity:1}32%,86%{stroke-dashoffset:0;opacity:1}100%{stroke-dashoffset:0;opacity:0}}
@keyframes tt{0%,30%{opacity:0;transform:translateY(8px)}46%,86%{opacity:1;transform:none}100%{opacity:0}}
@media (prefers-reduced-motion:reduce){*,*::before,*::after{animation:none!important;transition:none!important}}
</style>
```
