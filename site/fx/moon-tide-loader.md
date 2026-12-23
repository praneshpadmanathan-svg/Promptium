# Moon Tide Loader (Loaders)

> A pale moon waxes and wanes above a little bay while the water below rises and falls with it, a slow lunar clock for longer waits.

Source: https://promptium-jet.vercel.app/fx/moon-tide-loader.md · Live demo: https://promptium-jet.vercel.app/fx/run.html#moon-tide-loader · Library: https://promptium-jet.vercel.app

Tags: loader, css, moon, water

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
- `6s`: one lunar and tidal cycle
- `translateY(30% / -4%)`: low and high tide levels

## Code

```html
<div class="l"><i class="mn"></i><div class="bay"><i class="wv"></i><i class="wv b"></i></div></div>
<style>
html,body{margin:0;height:100%;overflow:hidden;display:grid;place-items:center;background:#0a0f1a;color:#f5f5f7;font-family:-apple-system,BlinkMacSystemFont,system-ui,sans-serif}
.l{--s:120px;position:relative;width:var(--s);height:var(--s);border-radius:50%;overflow:hidden;background:radial-gradient(circle at 50% 30%,#1f3352,#0b1424 75%);box-shadow:0 0 0 2px #ffffff14}.mn{position:absolute;left:50%;top:16%;width:30%;height:30%;margin-left:-15%;border-radius:50%;background:#f1ead4;box-shadow:0 0 18px #f1ead455;overflow:hidden}.mn::after{content:'';position:absolute;inset:0;border-radius:50%;background:#1a2b47;animation:ph 6s linear infinite}.bay{position:absolute;left:0;right:0;bottom:0;height:46%;animation:td 6s ease-in-out infinite}.wv{position:absolute;left:-50%;width:200%;top:0;bottom:-20px;border-radius:42%;background:#3d6f8a;animation:rl 4s linear infinite}.wv.b{top:8px;background:#2a5470;animation-duration:6.5s;animation-direction:reverse}@keyframes ph{0%{transform:translateX(0)}50%{transform:translateX(110%)}50.01%{transform:translateX(-110%)}100%{transform:translateX(0)}}@keyframes td{0%,100%{transform:translateY(30%)}50%{transform:translateY(-4%)}}@keyframes rl{to{transform:translateX(25%) rotate(1turn)}}
@media (prefers-reduced-motion:reduce){*,*::before,*::after{animation:none!important;transition:none!important}}
</style>
```
