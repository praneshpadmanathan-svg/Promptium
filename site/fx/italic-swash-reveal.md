# Italic Swash Reveal (Text)

> A sweeping italic word is unveiled by a slanted wipe, then a gold swash draws itself beneath it and a tracked subtitle settles in.

Source: https://promptium-jet.vercel.app/fx/italic-swash-reveal.md · Live demo: https://promptium-jet.vercel.app/fx/run.html#italic-swash-reveal · Library: https://promptium-jet.vercel.app

Tags: text, italic, svg, mask, css-only

License: MIT (free for personal and commercial use). See https://promptium-jet.vercel.app/legal.html

## Instructions for the AI implementing this

1. The code below is a complete, working HTML snippet with no libraries (the Fonts effects only load Google Fonts). Recreate the same visual effect in the user's project.
2. Adapt it to the user's stack (plain HTML, React, Vue, Svelte, Next.js, etc.). In React, put the markup in JSX, the CSS in the component's stylesheet, and run the script in a `useEffect` with cleanup (cancel `requestAnimationFrame`, remove event listeners).
3. Scope it: the demo fills the whole viewport (`html, body` rules, `position: fixed`, `innerWidth`). If the user wants it inside a section, size it to that container instead (use the container's `getBoundingClientRect()` and a `ResizeObserver`), and prefix CSS class names to avoid collisions.
4. Keep the auto-demo behavior only if the user wants motion without interaction; otherwise remove it (scripts that animate on their own until a pointer event, or toggle a `.demo` class).
5. Respect `prefers-reduced-motion` and keep `devicePixelRatio` handling for sharp canvases. A canvas needs both its pixel size (`width`/`height` attributes, times devicePixelRatio) and a CSS size (for example `width:100%;height:100%`), or it will look cropped on high-density screens.
6. If the code loads Google Fonts, keep the `<link>` tags (or self-host the same font files, which are under the SIL Open Font License).

## Customize

- `105deg`: slant of the wipe
- `path d`: shape of the swash
- `animation duration`: 6s cycle, keep all three equal

## Code

```html
<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin><link href="https://fonts.googleapis.com/css2?family=Playfair+Display:ital@1&family=Jost:wght@400&display=swap" rel="stylesheet">

<div class="w"><h1>Reverie</h1><svg class="sw" viewBox="0 0 600 80" aria-hidden="true"><path d="M20 52 C 140 18, 260 74, 380 40 S 540 22, 584 50" pathLength="1"/></svg><p>An evening fragrance</p></div>
<style>
html,body{margin:0;height:100%;overflow:hidden;display:grid;place-items:center;background:#0d0b0a;color:#f2ede4;font-family:-apple-system,BlinkMacSystemFont,system-ui,sans-serif}
.w{text-align:center}
h1{margin:0;padding:0 .14em;font:italic 400 19vmin/1.05 'Playfair Display',serif;color:#efe4d0;-webkit-mask:linear-gradient(105deg,#000 45%,#0000 55%) 0 0/260% 100% no-repeat;mask:linear-gradient(105deg,#000 45%,#0000 55%) 0 0/260% 100% no-repeat;animation:w 6s cubic-bezier(.7,0,.2,1) infinite}
.sw{display:block;width:62vmin;margin:-3vmin auto 0;overflow:visible}
.sw path{fill:none;stroke:#c9a96e;stroke-width:1.6;stroke-linecap:round;stroke-dasharray:1;stroke-dashoffset:0;animation:d 6s cubic-bezier(.65,0,.35,1) infinite}
p{margin:2.4vmin 0 0;font:400 1.8vmin 'Jost',sans-serif;letter-spacing:.45em;padding-left:.45em;text-transform:uppercase;color:#9c8c70;animation:f 6s ease infinite}
@keyframes w{0%{-webkit-mask-position:100% 0;mask-position:100% 0;opacity:1}40%,86%{-webkit-mask-position:0 0;mask-position:0 0;opacity:1}100%{-webkit-mask-position:0 0;mask-position:0 0;opacity:0}}
@keyframes d{0%,25%{stroke-dashoffset:1;opacity:1}55%,86%{stroke-dashoffset:0;opacity:1}100%{stroke-dashoffset:0;opacity:0}}
@keyframes f{0%,45%{opacity:0;transform:translateY(6px)}60%,86%{opacity:1;transform:none}100%{opacity:0}}
@media (prefers-reduced-motion:reduce){*,*::before,*::after{animation:none!important;transition:none!important}}
</style>
```
