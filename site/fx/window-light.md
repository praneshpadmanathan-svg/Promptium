# Window Light (Backgrounds)

> A four-pane patch of afternoon sun slides slowly across a dim room, stretching and warming in colour as it goes.

Source: https://promptium-jet.vercel.app/fx/window-light.md · Live demo: https://promptium-jet.vercel.app/fx/run.html#window-light · Library: https://promptium-jet.vercel.app

Tags: css, background, light, interior, warm

License: MIT (free for personal and commercial use). See https://promptium-jet.vercel.app/legal.html

## Instructions for the AI implementing this

1. The code below is a complete, working HTML snippet with no libraries (the Fonts effects only load Google Fonts). Recreate the same visual effect in the user's project.
2. Adapt it to the user's stack (plain HTML, React, Vue, Svelte, Next.js, etc.). In React, put the markup in JSX, the CSS in the component's stylesheet, and run the script in a `useEffect` with cleanup (cancel `requestAnimationFrame`, remove event listeners).
3. Scope it: the demo fills the whole viewport (`html, body` rules, `position: fixed`, `innerWidth`). If the user wants it inside a section, size it to that container instead (use the container's `getBoundingClientRect()` and a `ResizeObserver`), and prefix CSS class names to avoid collisions.
4. Keep the auto-demo behavior only if the user wants motion without interaction; otherwise remove it (scripts that animate on their own until a pointer event, or toggle a `.demo` class).
5. Respect `prefers-reduced-motion` and keep `devicePixelRatio` handling for sharp canvases. A canvas needs both its pixel size (`width`/`height` attributes, times devicePixelRatio) and a CSS size (for example `width:100%;height:100%`), or it will look cropped on high-density screens.
6. If the code loads Google Fonts, keep the `<link>` tags (or self-host the same font files, which are under the SIL Open Font License).

## Customize

- `.win size`: window patch size
- `mv duration`: how slowly the sun moves
- `#ffe3b3`: light colour

## Code

```html
<i class="hz"></i><i class="win"></i>
<style>
html,body{margin:0;height:100%;overflow:hidden}
body{background:radial-gradient(ellipse at 40% 60%,#2b231b,#15110d 80%)}.win{position:fixed;left:18vw;top:14vh;width:36vw;height:66vh;background:linear-gradient(90deg,#0000 47.5%,#15110d 47.5% 52.5%,#0000 52.5%),linear-gradient(#0000 47%,#15110d 47% 53%,#0000 53%),linear-gradient(135deg,#ffe8c2,#f2c58a);filter:blur(7px);opacity:.55;mix-blend-mode:screen;transform:skewX(-22deg);animation:mv 34s ease-in-out infinite alternate}.win::after{content:'';position:absolute;inset:0;background:#ff9b4a;mix-blend-mode:multiply;opacity:0;animation:wm 34s ease-in-out infinite alternate}.hz{position:fixed;inset:0;background:radial-gradient(ellipse at 45% 50%,#ffd9a018,#0000 60%)}@keyframes mv{from{transform:skewX(-22deg) translateX(-6vw)}to{transform:skewX(-34deg) translateX(30vw) scaleY(.92)}}@keyframes wm{to{opacity:.55}}
@media (prefers-reduced-motion:reduce){*{animation:none!important}}
</style>
```
