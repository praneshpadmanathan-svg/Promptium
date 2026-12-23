# 3D Extrude (Text)

> Chunky letters with a long stacked shadow, like a retro poster.

Source: https://promptium-jet.vercel.app/fx/extrude-3d.md · Live demo: https://promptium-jet.vercel.app/fx/run.html#extrude-3d · Library: https://promptium-jet.vercel.app

Tags: text, typography, css

License: MIT (free for personal and commercial use). See https://promptium-jet.vercel.app/legal.html

## Instructions for the AI implementing this

1. The code below is a complete, working HTML snippet with no libraries (the Fonts effects only load Google Fonts). Recreate the same visual effect in the user's project.
2. Adapt it to the user's stack (plain HTML, React, Vue, Svelte, Next.js, etc.). In React, put the markup in JSX, the CSS in the component's stylesheet, and run the script in a `useEffect` with cleanup (cancel `requestAnimationFrame`, remove event listeners).
3. Scope it: the demo fills the whole viewport (`html, body` rules, `position: fixed`, `innerWidth`). If the user wants it inside a section, size it to that container instead (use the container's `getBoundingClientRect()` and a `ResizeObserver`), and prefix CSS class names to avoid collisions.
4. Keep the auto-demo behavior only if the user wants motion without interaction; otherwise remove it (scripts that animate on their own until a pointer event, or toggle a `.demo` class).
5. Respect `prefers-reduced-motion` and keep `devicePixelRatio` handling for sharp canvases. A canvas needs both its pixel size (`width`/`height` attributes, times devicePixelRatio) and a CSS size (for example `width:100%;height:100%`), or it will look cropped on high-density screens.
6. If the code loads Google Fonts, keep the `<link>` tags (or self-host the same font files, which are under the SIL Open Font License).

## Customize

- `text`: edit the words in the HTML
- `font-size`: headline size
- `colors`: hex values in the CSS

## Code

```html
<h1>BOLD</h1>
<style>
html,body{margin:0;height:100%;overflow:hidden;display:grid;place-items:center;background:#2c0b1a;color:#f5f5f7;font-family:-apple-system,BlinkMacSystemFont,system-ui,sans-serif}
h1{margin:0;font-size:12vmin;letter-spacing:-.045em;font-weight:700;text-align:center}h1{font-size:22vmin;font-weight:900;color:#ffd60a;text-shadow:1px 1px 0 #ff375f,2px 2px 0 #ff375f,3px 3px 0 #ff375f,4px 4px 0 #ff375f,5px 5px 0 #ff375f,6px 6px 0 #ff375f,7px 7px 0 #ff375f,8px 8px 0 #ff375f,9px 9px 0 #ff375f,10px 10px 0 #ff375f,11px 11px 0 #ff375f,12px 12px 0 #c81e45,13px 13px 0 #c81e45,14px 14px 0 #c81e45,15px 15px 0 #c81e45;animation:t 4s ease-in-out infinite}@keyframes t{50%{transform:translate(-6px,-6px)}}
@media (prefers-reduced-motion:reduce){*,*::before,*::after{animation:none!important;transition:none!important}}
</style>
```
