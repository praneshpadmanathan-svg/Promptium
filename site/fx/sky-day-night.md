# Day to Night Sky (Backgrounds)

> A sky that slowly moves from day to sunset to night and back, with a sun crossing it.

Source: https://promptium-jet.vercel.app/fx/sky-day-night.md · Live demo: https://promptium-jet.vercel.app/fx/run.html#sky-day-night · Library: https://promptium-jet.vercel.app

Tags: css, pattern, background

License: MIT (free for personal and commercial use). See https://promptium-jet.vercel.app/legal.html

## Instructions for the AI implementing this

1. The code below is a complete, working HTML snippet with no libraries (the Fonts effects only load Google Fonts). Recreate the same visual effect in the user's project.
2. Adapt it to the user's stack (plain HTML, React, Vue, Svelte, Next.js, etc.). In React, put the markup in JSX, the CSS in the component's stylesheet, and run the script in a `useEffect` with cleanup (cancel `requestAnimationFrame`, remove event listeners).
3. Scope it: the demo fills the whole viewport (`html, body` rules, `position: fixed`, `innerWidth`). If the user wants it inside a section, size it to that container instead (use the container's `getBoundingClientRect()` and a `ResizeObserver`), and prefix CSS class names to avoid collisions.
4. Keep the auto-demo behavior only if the user wants motion without interaction; otherwise remove it (scripts that animate on their own until a pointer event, or toggle a `.demo` class).
5. Respect `prefers-reduced-motion` and keep `devicePixelRatio` handling for sharp canvases. A canvas needs both its pixel size (`width`/`height` attributes, times devicePixelRatio) and a CSS size (for example `width:100%;height:100%`), or it will look cropped on high-density screens.
6. If the code loads Google Fonts, keep the `<link>` tags (or self-host the same font files, which are under the SIL Open Font License).

## Customize

- `colors`: hex values in the CSS
- `size`: background-size / dimensions
- `duration`: animation speed

## Code

```html
<i class="sun"></i>
<style>
html,body{margin:0;height:100%;overflow:hidden}
body{background:linear-gradient(#4aa3ff,#bfe3ff);animation:s 16s ease-in-out infinite}.sun{position:fixed;left:50%;top:50%;width:14vmin;height:14vmin;margin:-7vmin;border-radius:50%;background:#ffe27a;box-shadow:0 0 60px #ffd84a;offset-path:path('M -400 200 Q 0 -300 400 200');animation:o 16s ease-in-out infinite}@keyframes s{0%,100%{background:linear-gradient(#4aa3ff,#bfe3ff)}40%{background:linear-gradient(#ff7a59,#ffcf8a)}60%{background:linear-gradient(#0b1030,#2a1a50)}}@keyframes o{0%,100%{offset-distance:20%}60%{offset-distance:95%}}
@media (prefers-reduced-motion:reduce){*{animation:none!important}}
</style>
```
