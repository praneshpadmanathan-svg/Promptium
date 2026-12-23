# Balance Wheel (Loaders)

> A screwed gold balance wheel swings back and forth on its blued hairspring, which coils and breathes with each beat.

Source: https://promptium-jet.vercel.app/fx/balance-wheel-loader.md · Live demo: https://promptium-jet.vercel.app/fx/run.html#balance-wheel-loader · Library: https://promptium-jet.vercel.app

Tags: loader, svg, watchmaking, oscillate

License: MIT (free for personal and commercial use). See https://promptium-jet.vercel.app/legal.html

## Instructions for the AI implementing this

1. The code below is a complete, working HTML snippet with no libraries (the Fonts effects only load Google Fonts). Recreate the same visual effect in the user's project.
2. Adapt it to the user's stack (plain HTML, React, Vue, Svelte, Next.js, etc.). In React, put the markup in JSX, the CSS in the component's stylesheet, and run the script in a `useEffect` with cleanup (cancel `requestAnimationFrame`, remove event listeners).
3. Scope it: the demo fills the whole viewport (`html, body` rules, `position: fixed`, `innerWidth`). If the user wants it inside a section, size it to that container instead (use the container's `getBoundingClientRect()` and a `ResizeObserver`), and prefix CSS class names to avoid collisions.
4. Keep the auto-demo behavior only if the user wants motion without interaction; otherwise remove it (scripts that animate on their own until a pointer event, or toggle a `.demo` class).
5. Respect `prefers-reduced-motion` and keep `devicePixelRatio` handling for sharp canvases. A canvas needs both its pixel size (`width`/`height` attributes, times devicePixelRatio) and a CSS size (for example `width:100%;height:100%`), or it will look cropped on high-density screens.
6. If the code loads Google Fonts, keep the `<link>` tags (or self-host the same font files, which are under the SIL Open Font License).

## Customize

- `150deg`: swing amplitude
- `1.3s`: half a beat
- `spiral`: Archimedean hairspring generated in Python

## Code

```html
<div><svg viewBox="-80 -80 160 160" width="200"><defs><linearGradient id="br" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#f1dca6"/><stop offset=".5" stop-color="#b8904c"/><stop offset="1" stop-color="#e8cd8e"/></linearGradient></defs><circle r="74" fill="#14171d" stroke="#ffffff12"/><g class="hs"><path d="M0 0 L2.17 0.26 L2.30 0.56 L2.39 0.90 L2.43 1.27 L2.42 1.65 L2.34 2.05 L2.20 2.46 L2.00 2.86 L1.73 3.24 L1.40 3.60 L1.00 3.92 L0.55 4.20 L0.05 4.42 L-0.50 4.58 L-1.09 4.66 L-1.70 4.68 L-2.33 4.60 L-2.97 4.45 L-3.60 4.20 L-4.22 3.86 L-4.80 3.44 L-5.34 2.93 L-5.83 2.34 L-6.24 1.67 L-6.58 0.94 L-6.83 0.15 L-6.99 -0.69 L-7.04 -1.56 L-6.97 -2.45 L-6.80 -3.35 L-6.50 -4.25 L-6.09 -5.11 L-5.56 -5.94 L-4.92 -6.71 L-4.17 -7.42 L-3.33 -8.04 L-2.39 -8.55 L-1.38 -8.96 L-0.30 -9.25 L0.83 -9.40 L1.98 -9.42 L3.16 -9.29 L4.33 -9.01 L5.48 -8.59 L6.58 -8.01 L7.63 -7.30 L8.60 -6.44 L9.47 -5.46 L10.22 -4.36 L10.85 -3.16 L11.33 -1.87 L11.66 -0.50 L11.82 0.91 L11.81 2.36 L11.62 3.81 L11.25 5.25 L10.70 6.66 L9.97 8.01 L9.07 9.28 L8.01 10.44 L6.79 11.49 L5.44 12.39 L3.98 13.13 L2.41 13.69 L0.76 14.07 L-0.94 14.24 L-2.67 14.21 L-4.41 13.97 L-6.13 13.51 L-7.80 12.84 L-9.40 11.96 L-10.89 10.88 L-12.26 9.61 L-13.48 8.17 L-14.53 6.57 L-15.39 4.84 L-16.04 3.00 L-16.47 1.07 L-16.67 -0.92 L-16.62 -2.94 L-16.33 -4.97 L-15.79 -6.96 L-15.00 -8.89 L-13.97 -10.74 L-12.72 -12.46 L-11.25 -14.04 L-9.59 -15.45 L-7.75 -16.65 L-5.76 -17.64 L-3.64 -18.38 L-1.43 -18.87 L0.85 -19.09 L3.16 -19.04 L5.47 -18.70 L7.74 -18.08 L9.94 -17.19 L12.04 -16.02 L14.00 -14.60 L15.79 -12.94 L17.38 -11.05 L18.75 -8.97 L19.86 -6.72 L20.71 -4.34 L21.26 -1.84 L21.52 0.72 L21.46 3.32 L21.09 5.92 L20.40 8.47 L19.40 10.94 L18.10 13.30 L16.51 15.50 L14.66 17.50 L12.56 19.29 L10.24 20.82 L7.74 22.07 L5.08 23.02 L2.31 23.65 L-0.55 23.94 L-3.44 23.89 L-6.32 23.48 L-9.15 22.73 L-11.90 21.64 L-14.51 20.21 L-16.95 18.46 L-19.18 16.42 L-21.16 14.11 L-22.87 11.56 L-24.26 8.80 L-25.32 5.87 L-26.03 2.82 L-26.36 -0.32 L-26.32 -3.50 L-25.89 -6.67 L-25.08 -9.79 L-23.89 -12.81 L-22.34 -15.68 L-20.44 -18.37 L-18.22 -20.82 L-15.70 -23.01 L-12.92 -24.89 L-9.91 -26.43 L-6.72 -27.61 L-3.39 -28.40 L0.04 -28.78 L3.50 -28.76 L6.97 -28.31 L10.37 -27.45 L13.67 -26.17 L16.81 -24.50 L19.74 -22.45 L22.43 -20.05 L24.82 -17.33 L26.88 -14.32 L28.58 -11.07 L29.87 -7.61 L30.76 -4.01 L31.20 -0.30 L31.20 3.46 L30.74 7.21" fill="none" stroke="#4a6fb3" stroke-width="1.1"/></g><g class="bw"><circle r="55" fill="none" stroke="url(#br)" stroke-width="6"/><circle cx="58.00" cy="0.00" r="2.4" fill="#e8cd8e"/><circle cx="50.23" cy="29.00" r="2.4" fill="#e8cd8e"/><circle cx="29.00" cy="50.23" r="2.4" fill="#e8cd8e"/><circle cx="0.00" cy="58.00" r="2.4" fill="#e8cd8e"/><circle cx="-29.00" cy="50.23" r="2.4" fill="#e8cd8e"/><circle cx="-50.23" cy="29.00" r="2.4" fill="#e8cd8e"/><circle cx="-58.00" cy="0.00" r="2.4" fill="#e8cd8e"/><circle cx="-50.23" cy="-29.00" r="2.4" fill="#e8cd8e"/><circle cx="-29.00" cy="-50.23" r="2.4" fill="#e8cd8e"/><circle cx="-0.00" cy="-58.00" r="2.4" fill="#e8cd8e"/><circle cx="29.00" cy="-50.23" r="2.4" fill="#e8cd8e"/><circle cx="50.23" cy="-29.00" r="2.4" fill="#e8cd8e"/><path d="M-55 0H55M0 -55V55" stroke="url(#br)" stroke-width="3.4"/><circle r="7" fill="url(#br)"/></g><circle r="3" fill="#9b2335"/></svg><p class="cp">Regulating</p></div>
<style>
html,body{margin:0;height:100%;overflow:hidden;display:grid;place-items:center;background:#0c0d10;color:#f5f5f7;font-family:-apple-system,BlinkMacSystemFont,system-ui,sans-serif}
.bw{animation:os 1.3s cubic-bezier(.45,0,.55,1) infinite alternate}.hs{animation:hs 1.3s cubic-bezier(.45,0,.55,1) infinite alternate}@keyframes os{from{transform:rotate(-150deg)}to{transform:rotate(150deg)}}@keyframes hs{from{transform:rotate(-40deg) scale(.94)}to{transform:rotate(40deg) scale(1.05)}}svg{display:block;max-width:60vw;height:auto}.cp{margin-top:22px;font:500 10px/1 system-ui;letter-spacing:.45em;text-transform:uppercase;color:#c9a96e;text-align:center}
@media (prefers-reduced-motion:reduce){*,*::before,*::after{animation:none!important;transition:none!important}}
</style>
```
