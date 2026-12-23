# Enso Brush Loader (Loaders)

> A zen ensō circle is painted in one breath of sumi ink with a ragged dry-brush edge, rests a moment and dissolves, the opening shifting a little each round.

Source: https://promptium-jet.vercel.app/fx/enso-loader.md · Live demo: https://promptium-jet.vercel.app/fx/run.html#enso-loader · Library: https://promptium-jet.vercel.app

Tags: loader, svg, ink, zen

License: MIT (free for personal and commercial use). See https://promptium-jet.vercel.app/legal.html

## Instructions for the AI implementing this

1. The code below is a complete, working HTML snippet with no libraries (the Fonts effects only load Google Fonts). Recreate the same visual effect in the user's project.
2. Adapt it to the user's stack (plain HTML, React, Vue, Svelte, Next.js, etc.). In React, put the markup in JSX, the CSS in the component's stylesheet, and run the script in a `useEffect` with cleanup (cancel `requestAnimationFrame`, remove event listeners).
3. Scope it: the demo fills the whole viewport (`html, body` rules, `position: fixed`, `innerWidth`). If the user wants it inside a section, size it to that container instead (use the container's `getBoundingClientRect()` and a `ResizeObserver`), and prefix CSS class names to avoid collisions.
4. Keep the auto-demo behavior only if the user wants motion without interaction; otherwise remove it (scripts that animate on their own until a pointer event, or toggle a `.demo` class).
5. Respect `prefers-reduced-motion` and keep `devicePixelRatio` handling for sharp canvases. A canvas needs both its pixel size (`width`/`height` attributes, times devicePixelRatio) and a CSS size (for example `width:100%;height:100%`), or it will look cropped on high-density screens.
6. If the code loads Google Fonts, keep the `<link>` tags (or self-host the same font files, which are under the SIL Open Font License).

## Customize

- `--s`: overall size
- `colours`: hex values in the CSS
- `animation duration`: loop length
- `stroke-width 9 / 4`: body and dry edge of the brush
- `.08`: size of the gap left open
- `scale="5"`: brush roughness

## Code

```html
<svg class="l" viewBox="0 0 120 120" aria-hidden="true"><defs><filter id="en" x="-20%" y="-20%" width="140%" height="140%"><feTurbulence type="fractalNoise" baseFrequency=".09" numOctaves="2" seed="6"/><feDisplacementMap in="SourceGraphic" scale="5"/></filter></defs><g filter="url(#en)"><circle class="a" cx="60" cy="60" r="44" pathLength="1"/><circle class="b" cx="60" cy="60" r="42" pathLength="1"/></g></svg>
<style>
html,body{margin:0;height:100%;overflow:hidden;display:grid;place-items:center;background:#efe9dc;color:#f5f5f7;font-family:-apple-system,BlinkMacSystemFont,system-ui,sans-serif}
.l{--s:120px;width:var(--s);height:var(--s);animation:rt 9s linear infinite}.l circle{fill:none;stroke:#1b1a1e;stroke-linecap:round;stroke-dasharray:1 1;transform:rotate(-80deg);transform-origin:60px 60px}.a{stroke-width:9;animation:dw 3s cubic-bezier(.6,.1,.3,1) infinite}.b{stroke-width:4;opacity:.55;animation:dw 3s cubic-bezier(.6,.1,.3,1) infinite .08s}@keyframes dw{0%{stroke-dashoffset:1;opacity:1}45%{stroke-dashoffset:.08;opacity:1}75%{stroke-dashoffset:.08;opacity:1}100%{stroke-dashoffset:.08;opacity:0}}@keyframes rt{to{transform:rotate(1turn)}}
@media (prefers-reduced-motion:reduce){*,*::before,*::after{animation:none!important;transition:none!important}}
</style>
```
