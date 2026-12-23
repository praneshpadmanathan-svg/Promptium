# Plaster Spotlight (Backgrounds)

> A single warm gallery spotlight washes a textured plaster wall, its cone swaying a touch and its pool of light breathing slowly.

Source: https://promptium-jet.vercel.app/fx/plaster-spotlight.md · Live demo: https://promptium-jet.vercel.app/fx/run.html#plaster-spotlight · Library: https://promptium-jet.vercel.app

Tags: css, background, light, gallery, warm

License: MIT (free for personal and commercial use). See https://promptium-jet.vercel.app/legal.html

## Instructions for the AI implementing this

1. The code below is a complete, working HTML snippet with no libraries (the Fonts effects only load Google Fonts). Recreate the same visual effect in the user's project.
2. Adapt it to the user's stack (plain HTML, React, Vue, Svelte, Next.js, etc.). In React, put the markup in JSX, the CSS in the component's stylesheet, and run the script in a `useEffect` with cleanup (cancel `requestAnimationFrame`, remove event listeners).
3. Scope it: the demo fills the whole viewport (`html, body` rules, `position: fixed`, `innerWidth`). If the user wants it inside a section, size it to that container instead (use the container's `getBoundingClientRect()` and a `ResizeObserver`), and prefix CSS class names to avoid collisions.
4. Keep the auto-demo behavior only if the user wants motion without interaction; otherwise remove it (scripts that animate on their own until a pointer event, or toggle a `.demo` class).
5. Respect `prefers-reduced-motion` and keep `devicePixelRatio` handling for sharp canvases. A canvas needs both its pixel size (`width`/`height` attributes, times devicePixelRatio) and a CSS size (for example `width:100%;height:100%`), or it will look cropped on high-density screens.
6. If the code loads Google Fonts, keep the `<link>` tags (or self-host the same font files, which are under the SIL Open Font License).

## Customize

- `#17130f`: wall colour
- `.cone clip-path`: beam spread
- `sw / br durations`: sway and breathing speed

## Code

```html
<div class="cone"></div><div class="pool"></div><div class="fix"></div>
<style>
html,body{margin:0;height:100%;overflow:hidden}
body{background:radial-gradient(ellipse at 50% 60%,#241d16,#120f0c 75%)}body::before{content:'';position:fixed;inset:0;background:url("data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' width='220' height='220'%3E%3Cfilter id='n'%3E%3CfeTurbulence type='fractalNoise' baseFrequency='.85' numOctaves='3' stitchTiles='stitch'/%3E%3CfeColorMatrix type='saturate' values='0'/%3E%3C/filter%3E%3Crect width='100%25' height='100%25' filter='url(%23n)'/%3E%3C/svg%3E");opacity:.45;mix-blend-mode:overlay}.cone{position:fixed;left:50%;top:0;width:80vmin;height:100vh;margin-left:-40vmin;background:linear-gradient(#fff4e0aa,#f1d8b133 60%,#0000);clip-path:polygon(46% 0,54% 0,92% 100%,8% 100%);filter:blur(28px);opacity:.5;transform-origin:50% 0;animation:sw 14s ease-in-out infinite alternate}.pool{position:fixed;left:50%;top:36vh;width:92vmin;height:72vmin;margin-left:-46vmin;border-radius:50%;background:radial-gradient(closest-side,#f6e2c2 0,#e2bf8f88 40%,#b8946200 100%);filter:blur(10px);mix-blend-mode:screen;animation:br 9s ease-in-out infinite alternate,px 14s ease-in-out infinite alternate}.fix{position:fixed;left:50%;top:-1.4vmin;width:5vmin;height:2.8vmin;margin-left:-2.5vmin;border-radius:0 0 50% 50%;background:#2a241d;box-shadow:0 1vmin 3vmin #ffefd0aa}@keyframes sw{from{transform:rotate(-3deg)}to{transform:rotate(3deg)}}@keyframes br{from{opacity:.78}to{opacity:1}}@keyframes px{from{transform:translateX(5vh)}to{transform:translateX(-5vh)}}
@media (prefers-reduced-motion:reduce){*{animation:none!important}}
</style>
```
