# Gem Facet Loader (Loaders)

> The side profile of a brilliant-cut stone draws itself facet by facet in hairline gold, then a soft light sweeps across the crown.

Source: https://promptium-jet.vercel.app/fx/gem-facet-loader.md · Live demo: https://promptium-jet.vercel.app/fx/run.html#gem-facet-loader · Library: https://promptium-jet.vercel.app

Tags: loader, svg, jewellery, stroke

License: MIT (free for personal and commercial use). See https://promptium-jet.vercel.app/legal.html

## Instructions for the AI implementing this

1. The code below is a complete, working HTML snippet with no libraries (the Fonts effects only load Google Fonts). Recreate the same visual effect in the user's project.
2. Adapt it to the user's stack (plain HTML, React, Vue, Svelte, Next.js, etc.). In React, put the markup in JSX, the CSS in the component's stylesheet, and run the script in a `useEffect` with cleanup (cancel `requestAnimationFrame`, remove event listeners).
3. Scope it: the demo fills the whole viewport (`html, body` rules, `position: fixed`, `innerWidth`). If the user wants it inside a section, size it to that container instead (use the container's `getBoundingClientRect()` and a `ResizeObserver`), and prefix CSS class names to avoid collisions.
4. Keep the auto-demo behavior only if the user wants motion without interaction; otherwise remove it (scripts that animate on their own until a pointer event, or toggle a `.demo` class).
5. Respect `prefers-reduced-motion` and keep `devicePixelRatio` handling for sharp canvases. A canvas needs both its pixel size (`width`/`height` attributes, times devicePixelRatio) and a CSS size (for example `width:100%;height:100%`), or it will look cropped on high-density screens.
6. If the code loads Google Fonts, keep the `<link>` tags (or self-host the same font files, which are under the SIL Open Font License).

## Customize

- `outline / facets paths`: the stone profile
- `4s`: cycle length
- `#hl gradient`: the light that sweeps the crown

## Code

```html
<div><svg viewBox="0 0 120 112" width="170"><defs><linearGradient id="hl" x1="0" x2="1"><stop offset="0" stop-color="#fff" stop-opacity="0"/><stop offset=".5" stop-color="#fff6dc" stop-opacity=".55"/><stop offset="1" stop-color="#fff" stop-opacity="0"/></linearGradient><clipPath id="gc"><path d="M38 28 H82 L110 48 L60 104 L10 48 Z"/></clipPath></defs><g clip-path="url(#gc)"><rect class="sw" x="-40" y="0" width="34" height="112" fill="url(#hl)"/></g><path class="o" d="M38 28 H82 L110 48 L60 104 L10 48 Z" pathLength="1"/><path class="f" d="M10 48 H110 M38 28 L26 48 M82 28 L94 48 M60 28 L46 48 M60 28 L74 48 M26 48 L60 104 M46 48 L60 104 M74 48 L60 104 M94 48 L60 104" pathLength="1"/></svg><p class="cp">Cutting</p></div>
<style>
html,body{margin:0;height:100%;overflow:hidden;display:grid;place-items:center;background:#0b0b0d;color:#f5f5f7;font-family:-apple-system,BlinkMacSystemFont,system-ui,sans-serif}
svg{display:block;overflow:visible}.o,.f{fill:none;stroke:#c9a96e;stroke-width:1;stroke-linejoin:round;stroke-dasharray:1;stroke-dashoffset:1;animation:gd 4s cubic-bezier(.65,0,.35,1) infinite}.f{stroke-width:.6;animation-delay:.35s}.sw{animation:sw 4s ease-in-out infinite}@keyframes gd{0%{stroke-dashoffset:1;opacity:1}42%,82%{stroke-dashoffset:0;opacity:1}96%,100%{stroke-dashoffset:0;opacity:0}}@keyframes sw{0%,45%{transform:translateX(0);opacity:0}50%{opacity:1}78%{transform:translateX(170px);opacity:1}80%,100%{transform:translateX(170px);opacity:0}}.cp{margin-top:22px;font:500 10px/1 system-ui;letter-spacing:.45em;text-transform:uppercase;color:#c9a96e;text-align:center}
@media (prefers-reduced-motion:reduce){*,*::before,*::after{animation:none!important;transition:none!important}}
</style>
```
