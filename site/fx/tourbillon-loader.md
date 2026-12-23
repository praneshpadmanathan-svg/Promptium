# Tourbillon (Loaders)

> A tourbillon cage turns once every few seconds while the balance inside swings and the escape wheel steps, all on separate rhythms.

Source: https://promptium-jet.vercel.app/fx/tourbillon-loader.md · Live demo: https://promptium-jet.vercel.app/fx/run.html#tourbillon-loader · Library: https://promptium-jet.vercel.app

Tags: loader, svg, watchmaking, complication

License: MIT (free for personal and commercial use). See https://promptium-jet.vercel.app/legal.html

## Instructions for the AI implementing this

1. The code below is a complete, working HTML snippet with no libraries (the Fonts effects only load Google Fonts). Recreate the same visual effect in the user's project.
2. Adapt it to the user's stack (plain HTML, React, Vue, Svelte, Next.js, etc.). In React, put the markup in JSX, the CSS in the component's stylesheet, and run the script in a `useEffect` with cleanup (cancel `requestAnimationFrame`, remove event listeners).
3. Scope it: the demo fills the whole viewport (`html, body` rules, `position: fixed`, `innerWidth`). If the user wants it inside a section, size it to that container instead (use the container's `getBoundingClientRect()` and a `ResizeObserver`), and prefix CSS class names to avoid collisions.
4. Keep the auto-demo behavior only if the user wants motion without interaction; otherwise remove it (scripts that animate on their own until a pointer event, or toggle a `.demo` class).
5. Respect `prefers-reduced-motion` and keep `devicePixelRatio` handling for sharp canvases. A canvas needs both its pixel size (`width`/`height` attributes, times devicePixelRatio) and a CSS size (for example `width:100%;height:100%`), or it will look cropped on high-density screens.
6. If the code loads Google Fonts, keep the `<link>` tags (or self-host the same font files, which are under the SIL Open Font License).

## Customize

- `6s`: one cage rotation
- `.5s`: balance half-beat
- `steps(15)`: escape wheel ticking tooth by tooth

## Code

```html
<svg viewBox="-100 -100 200 200" width="220"><defs><linearGradient id="br" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#f1dca6"/><stop offset=".5" stop-color="#b8904c"/><stop offset="1" stop-color="#e8cd8e"/></linearGradient></defs><circle r="92" fill="#13161c"/><circle r="86" fill="none" stroke="url(#br)" stroke-width="2"/><g class="cage"><circle r="62" fill="none" stroke="#cfd4da" stroke-width="2.2"/><path d="M0 0 L62.0 0.0" stroke="#cfd4da" stroke-width="5" stroke-linecap="round"/><circle cx="62.0" cy="0.0" r="4" fill="#9b2335"/><path d="M0 0 L-31.0 53.7" stroke="#cfd4da" stroke-width="5" stroke-linecap="round"/><circle cx="-31.0" cy="53.7" r="4" fill="#9b2335"/><path d="M0 0 L-31.0 -53.7" stroke="#cfd4da" stroke-width="5" stroke-linecap="round"/><circle cx="-31.0" cy="-53.7" r="4" fill="#9b2335"/><g transform="translate(0 40)"><path class="esc" d="M10.40 0.00 L10.36 0.87 L14.41 2.07 L14.01 3.97 L9.82 3.42 L9.50 4.23 L9.11 5.01 L12.33 7.75 L11.18 9.33 L7.58 7.12 L6.96 7.73 L6.29 8.28 L8.11 12.09 L6.42 13.07 L4.03 9.59 L3.21 9.89 L2.37 10.13 L2.49 14.35 L0.55 14.55 L-0.22 10.40 L-1.09 10.34 L-1.95 10.22 L-3.56 14.12 L-5.42 13.51 L-4.43 9.41 L-5.20 9.01 L-5.94 8.54 L-9.00 11.45 L-10.45 10.14 L-7.87 6.80 L-8.41 6.11 L-8.90 5.39 L-12.87 6.80 L-13.67 5.02 L-9.96 3.01 L-10.17 2.16 L-10.32 1.30 L-14.53 0.98 L-14.53 -0.98 L-10.32 -1.30 L-10.17 -2.16 L-9.96 -3.01 L-13.67 -5.02 L-12.87 -6.80 L-8.90 -5.39 L-8.41 -6.11 L-7.87 -6.80 L-10.45 -10.14 L-9.00 -11.45 L-5.94 -8.54 L-5.20 -9.01 L-4.43 -9.41 L-5.42 -13.51 L-3.56 -14.12 L-1.95 -10.22 L-1.09 -10.34 L-0.22 -10.40 L0.55 -14.55 L2.49 -14.35 L2.37 -10.13 L3.21 -9.89 L4.03 -9.59 L6.42 -13.07 L8.11 -12.09 L6.29 -8.28 L6.96 -7.73 L7.58 -7.12 L11.18 -9.33 L12.33 -7.75 L9.11 -5.01 L9.50 -4.23 L9.82 -3.42 L14.01 -3.97 L14.41 -2.07 L10.36 -0.87Z M-1.04 0 a1.04 1.04 0 1 0 2.08 0 a1.04 1.04 0 1 0 -2.08 0" fill="url(#br)" fill-rule="evenodd"/></g><g class="bal"><circle r="30" fill="none" stroke="url(#br)" stroke-width="3.5"/><path d="M-30 0H30M0 -30V30" stroke="url(#br)" stroke-width="2"/></g><circle r="5" fill="#9b2335"/></g></svg>
<style>
html,body{margin:0;height:100%;overflow:hidden;display:grid;place-items:center;background:#0c0d10;color:#f5f5f7;font-family:-apple-system,BlinkMacSystemFont,system-ui,sans-serif}
svg{display:block;max-width:80vw;height:auto;filter:drop-shadow(0 20px 40px #0009)}.cage{animation:cg 6s linear infinite}.bal{animation:bl .5s cubic-bezier(.45,0,.55,1) infinite alternate}.esc{animation:es 4s steps(15) infinite}@keyframes cg{to{transform:rotate(360deg)}}@keyframes bl{from{transform:rotate(-120deg)}to{transform:rotate(120deg)}}@keyframes es{to{transform:rotate(360deg)}}
@media (prefers-reduced-motion:reduce){*,*::before,*::after{animation:none!important;transition:none!important}}
</style>
```
