# Raw Concrete (Backgrounds)

> Board-formed architectural concrete with tie holes and faint joints, raked by low sunlight that drifts slowly across it.

Source: https://promptium-jet.vercel.app/fx/raw-concrete.md · Live demo: https://promptium-jet.vercel.app/fx/run.html#raw-concrete · Library: https://promptium-jet.vercel.app

Tags: css, background, architecture, texture, light

License: MIT (free for personal and commercial use). See https://promptium-jet.vercel.app/legal.html

## Instructions for the AI implementing this

1. The code below is a complete, working HTML snippet with no libraries (the Fonts effects only load Google Fonts). Recreate the same visual effect in the user's project.
2. Adapt it to the user's stack (plain HTML, React, Vue, Svelte, Next.js, etc.). In React, put the markup in JSX, the CSS in the component's stylesheet, and run the script in a `useEffect` with cleanup (cancel `requestAnimationFrame`, remove event listeners).
3. Scope it: the demo fills the whole viewport (`html, body` rules, `position: fixed`, `innerWidth`). If the user wants it inside a section, size it to that container instead (use the container's `getBoundingClientRect()` and a `ResizeObserver`), and prefix CSS class names to avoid collisions.
4. Keep the auto-demo behavior only if the user wants motion without interaction; otherwise remove it (scripts that animate on their own until a pointer event, or toggle a `.demo` class).
5. Respect `prefers-reduced-motion` and keep `devicePixelRatio` handling for sharp canvases. A canvas needs both its pixel size (`width`/`height` attributes, times devicePixelRatio) and a CSS size (for example `width:100%;height:100%`), or it will look cropped on high-density screens.
6. If the code loads Google Fonts, keep the `<link>` tags (or self-host the same font files, which are under the SIL Open Font License).

## Customize

- `#8d8a85`: concrete tone
- `24vmin 18vmin`: tie-hole grid
- `mv duration`: light drift speed

## Code

```html
<i class="t"></i><i class="j"></i><i class="lt"></i>
<style>
html,body{margin:0;height:100%;overflow:hidden}
body{background:#8d8a85}.t{position:fixed;inset:0;background:url("data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' width='600' height='600'%3E%3Cfilter id='n'%3E%3CfeTurbulence type='fractalNoise' baseFrequency='.007' numOctaves='5' seed='7' stitchTiles='stitch'/%3E%3CfeColorMatrix type='saturate' values='0'/%3E%3C/filter%3E%3Crect width='100%25' height='100%25' filter='url(%23n)'/%3E%3C/svg%3E") 0 0/600px 600px;opacity:.6;mix-blend-mode:multiply}.t::after{content:'';position:fixed;inset:0;background:url("data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' width='220' height='220'%3E%3Cfilter id='n'%3E%3CfeTurbulence type='fractalNoise' baseFrequency='.85' numOctaves='3' stitchTiles='stitch'/%3E%3CfeColorMatrix type='saturate' values='0'/%3E%3C/filter%3E%3Crect width='100%25' height='100%25' filter='url(%23n)'/%3E%3C/svg%3E");opacity:.25;mix-blend-mode:overlay}.j{position:fixed;inset:0;background:linear-gradient(#0000 calc(100% - 1px),#00000022 0) 0 0/48vmin 36vmin,linear-gradient(90deg,#0000 calc(100% - 1px),#00000022 0) 0 0/48vmin 36vmin,radial-gradient(circle,#46433f 0 .45vmin,#6b6864 .5vmin .75vmin,#0000 .8vmin) 12vmin 9vmin/24vmin 18vmin}.lt{position:fixed;inset:-20%;background:linear-gradient(100deg,#00000088,#0000 35%,#fff4e255 55%,#0000 75%,#00000066);mix-blend-mode:soft-light;animation:mv 24s ease-in-out infinite alternate}@keyframes mv{from{transform:translateX(-12%)}to{transform:translateX(12%)}}
@media (prefers-reduced-motion:reduce){*{animation:none!important}}
</style>
```
