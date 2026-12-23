# Sun Arc Loader (Loaders)

> A small sun rises from behind rolling hills, arcs across the sky and sets on the other side while the sky warms from dawn pink to gold and back.

Source: https://promptium-jet.vercel.app/fx/sun-arc-loader.md · Live demo: https://promptium-jet.vercel.app/fx/run.html#sun-arc-loader · Library: https://promptium-jet.vercel.app

Tags: loader, css, sun, landscape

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
- `4s`: sunrise to sunset
- `rotate(-75deg / 75deg)`: arc span
- `sky stops`: dawn and noon colours

## Code

```html
<div class="l"><div class="sky"></div><div class="arm"><i class="sun"></i></div><svg class="hl" viewBox="0 0 120 40" preserveAspectRatio="none" aria-hidden="true"><path d="M0 22 C 20 8, 40 30, 60 18 S 100 6, 120 20 V40 H0Z" fill="#6f8f5a"/><path d="M0 30 C 30 18, 50 36, 80 26 S 110 22, 120 28 V40 H0Z" fill="#4f7340"/></svg></div>
<style>
html,body{margin:0;height:100%;overflow:hidden;display:grid;place-items:center;background:#f3ede2;color:#f5f5f7;font-family:-apple-system,BlinkMacSystemFont,system-ui,sans-serif}
.l{--s:130px;position:relative;width:var(--s);height:calc(var(--s)*.7);border-radius:14px;overflow:hidden;box-shadow:0 10px 24px #0003}.sky{position:absolute;inset:0;background:linear-gradient(#f6b99a,#fbe2c2);animation:sk 4s ease-in-out infinite}.arm{position:absolute;left:50%;bottom:-22%;width:0;height:0;animation:ar 4s linear infinite}.sun{position:absolute;left:calc(var(--s)*-.075);top:calc(var(--s)*-.62);width:calc(var(--s)*.15);height:calc(var(--s)*.15);border-radius:50%;background:#ffd46b;box-shadow:0 0 14px #ffc94a}.hl{position:absolute;left:0;right:0;bottom:0;width:100%;height:45%}@keyframes ar{from{transform:rotate(-75deg)}to{transform:rotate(75deg)}}@keyframes sk{0%,100%{background:linear-gradient(#e7a0a0,#f8d2b8)}50%{background:linear-gradient(#8fc3ea,#fbe9c6)}}
@media (prefers-reduced-motion:reduce){*,*::before,*::after{animation:none!important;transition:none!important}}
</style>
```
