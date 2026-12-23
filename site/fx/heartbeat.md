# Heartbeat (Loaders)

> A heart that beats with a double pulse, and an ECG line beneath it.

Source: https://promptium-jet.vercel.app/fx/heartbeat.md · Live demo: https://promptium-jet.vercel.app/fx/run.html#heartbeat · Library: https://promptium-jet.vercel.app

Tags: css, loader, ui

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
- `--c`: accent color
- `animation duration`: speed

## Code

```html
<div class="w"><div class="hrt">&#10084;</div><svg viewBox="0 0 200 40" width="200"><path d="M0 20h60l10-15 12 30 10-25 8 10h100" fill="none" stroke="#ff375f" stroke-width="2.5" pathLength="100" stroke-dasharray="100" class="run"/></svg></div>
<style>
html,body{margin:0;height:100%;overflow:hidden;display:grid;place-items:center;background:#0b0b0d;color:#f5f5f7;font-family:-apple-system,BlinkMacSystemFont,system-ui,sans-serif}
.w{display:grid;justify-items:center;gap:10px}.hrt{color:#ff375f;font-size:64px;animation:hb 1.2s ease-in-out infinite}@keyframes hb{0%,40%,100%{transform:scale(1)}15%{transform:scale(1.18)}25%{transform:scale(1.04)}30%{transform:scale(1.14)}}.run{animation:d 1.2s linear infinite}@keyframes d{from{stroke-dashoffset:100}to{stroke-dashoffset:-100}}
@media (prefers-reduced-motion:reduce){*,*::before,*::after{animation:none!important;transition:none!important}}
</style>
```
