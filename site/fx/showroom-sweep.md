# Showroom Sweep (Backgrounds)

> A dark brushed-metal panel where a soft specular sweep passes now and then, like light crossing a car in a showroom.

Source: https://promptium-jet.vercel.app/fx/showroom-sweep.md · Live demo: https://promptium-jet.vercel.app/fx/run.html#showroom-sweep · Library: https://promptium-jet.vercel.app

Tags: css, background, metal, light, dark

License: MIT (free for personal and commercial use). See https://promptium-jet.vercel.app/legal.html

## Instructions for the AI implementing this

1. The code below is a complete, working HTML snippet with no libraries (the Fonts effects only load Google Fonts). Recreate the same visual effect in the user's project.
2. Adapt it to the user's stack (plain HTML, React, Vue, Svelte, Next.js, etc.). In React, put the markup in JSX, the CSS in the component's stylesheet, and run the script in a `useEffect` with cleanup (cancel `requestAnimationFrame`, remove event listeners).
3. Scope it: the demo fills the whole viewport (`html, body` rules, `position: fixed`, `innerWidth`). If the user wants it inside a section, size it to that container instead (use the container's `getBoundingClientRect()` and a `ResizeObserver`), and prefix CSS class names to avoid collisions.
4. Keep the auto-demo behavior only if the user wants motion without interaction; otherwise remove it (scripts that animate on their own until a pointer event, or toggle a `.demo` class).
5. Respect `prefers-reduced-motion` and keep `devicePixelRatio` handling for sharp canvases. A canvas needs both its pixel size (`width`/`height` attributes, times devicePixelRatio) and a CSS size (for example `width:100%;height:100%`), or it will look cropped on high-density screens.
6. If the code loads Google Fonts, keep the `<link>` tags (or self-host the same font files, which are under the SIL Open Font License).

## Customize

- `repeating-linear-gradient`: brush lines
- `s duration`: time between sweeps
- `#ffffff40`: sweep strength

## Code

```html
<div class="v"></div>
<style>
html,body{margin:0;height:100%;overflow:hidden}
body{background:repeating-linear-gradient(90deg,#ffffff06 0 1px,#0000 1px 3px),repeating-linear-gradient(90deg,#00000022 0 2px,#0000 2px 7px),linear-gradient(#1c1d21,#0b0c0e)}body::before{content:'';position:fixed;left:0;right:0;top:62%;height:1px;background:linear-gradient(90deg,#0000,#ffffff26,#0000)}body::after{content:'';position:fixed;inset:0 -60%;background:linear-gradient(100deg,#0000 42%,#ffffff10 46%,#ffffff40 50%,#ffffff10 54%,#0000 58%);transform:translateX(-60%);animation:s 8s cubic-bezier(.6,0,.3,1) infinite}.v{position:fixed;inset:0;background:radial-gradient(ellipse at 50% 45%,#0000 35%,#000b)}@keyframes s{0%{transform:translateX(-60%)}60%,100%{transform:translateX(60%)}}
@media (prefers-reduced-motion:reduce){*{animation:none!important}}
</style>
```
