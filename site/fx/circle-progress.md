# Circular Progress (Loaders)

> A ring that fills up to 100 percent with a counting number in the middle.

Source: https://promptium-jet.vercel.app/fx/circle-progress.md · Live demo: https://promptium-jet.vercel.app/fx/run.html#circle-progress · Library: https://promptium-jet.vercel.app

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
<div class="w"><svg viewBox="0 0 100 100" width="140"><circle cx="50" cy="50" r="42" fill="none" stroke="#2c2c2e" stroke-width="8"/><circle id="r" cx="50" cy="50" r="42" fill="none" stroke="#0a84ff" stroke-width="8" stroke-linecap="round" pathLength="100" stroke-dasharray="100" stroke-dashoffset="100" transform="rotate(-90 50 50)"/></svg><b id="n">0%</b></div>
<style>
html,body{margin:0;height:100%;overflow:hidden;display:grid;place-items:center;background:#0b0b0d;color:#f5f5f7;font-family:-apple-system,BlinkMacSystemFont,system-ui,sans-serif}
.w{position:relative;display:grid;place-items:center}.w b{position:absolute;font-size:28px;font-variant-numeric:tabular-nums}
@media (prefers-reduced-motion:reduce){*,*::before,*::after{animation:none!important;transition:none!important}}
</style>
<script>const r=document.getElementById('r'),n=document.getElementById('n');let v=0;setInterval(()=>{v=v>=100?0:v+1;r.setAttribute('stroke-dashoffset',100-v);n.textContent=v+'%'},30)</script>
```
