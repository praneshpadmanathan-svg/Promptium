# Soft Serif Morph (Text)

> A variable Fraunces word slowly breathes through its weight, softness and wonk axes, with three fine gauges showing each axis as it moves.

Source: https://promptium-jet.vercel.app/fx/soft-serif-morph.md · Live demo: https://promptium-jet.vercel.app/fx/run.html#soft-serif-morph · Library: https://promptium-jet.vercel.app

Tags: text, variable-font, serif, css-only, axes

License: MIT (free for personal and commercial use). See https://promptium-jet.vercel.app/legal.html

## Instructions for the AI implementing this

1. The code below is a complete, working HTML snippet with no libraries (the Fonts effects only load Google Fonts). Recreate the same visual effect in the user's project.
2. Adapt it to the user's stack (plain HTML, React, Vue, Svelte, Next.js, etc.). In React, put the markup in JSX, the CSS in the component's stylesheet, and run the script in a `useEffect` with cleanup (cancel `requestAnimationFrame`, remove event listeners).
3. Scope it: the demo fills the whole viewport (`html, body` rules, `position: fixed`, `innerWidth`). If the user wants it inside a section, size it to that container instead (use the container's `getBoundingClientRect()` and a `ResizeObserver`), and prefix CSS class names to avoid collisions.
4. Keep the auto-demo behavior only if the user wants motion without interaction; otherwise remove it (scripts that animate on their own until a pointer event, or toggle a `.demo` class).
5. Respect `prefers-reduced-motion` and keep `devicePixelRatio` handling for sharp canvases. A canvas needs both its pixel size (`width`/`height` attributes, times devicePixelRatio) and a CSS size (for example `width:100%;height:100%`), or it will look cropped on high-density screens.
6. If the code loads Google Fonts, keep the `<link>` tags (or self-host the same font files, which are under the SIL Open Font License).

## Customize

- `font-variation-settings`: start and end values of wght, SOFT and WONK
- `7s alternate`: breathing speed
- `#e3b98a`: gauge accent

## Code

```html
<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin><link href="https://fonts.googleapis.com/css2?family=Fraunces:opsz,wght,SOFT,WONK@9..144,300..800,0..100,0..1&family=Jost:wght@400&display=swap" rel="stylesheet">

<div class="w"><h1>Velvet</h1><ul><li><span>Weight</span><i class="g1"></i></li><li><span>Softness</span><i class="g2"></i></li><li><span>Wonk</span><i class="g3"></i></li></ul></div>
<style>
html,body{margin:0;height:100%;overflow:hidden;display:grid;place-items:center;background:#2a0f16;color:#f6e8dc;font-family:-apple-system,BlinkMacSystemFont,system-ui,sans-serif}
.w{display:grid;justify-items:center;gap:5vmin}
h1{margin:0;font-family:'Fraunces',serif;font-size:22vmin;line-height:1;color:#f6e8dc;font-variation-settings:"opsz" 144,"wght" 550,"SOFT" 50,"WONK" 0;animation:v 7s ease-in-out infinite alternate}
ul{list-style:none;margin:0;padding:0;display:grid;gap:1.4vmin;width:min(50vmin,70vw)}
li{display:grid;grid-template-columns:12em 1fr;align-items:center;font:400 1.5vmin 'Jost',sans-serif;letter-spacing:.3em;text-transform:uppercase;color:#b89a8c}
li i{position:relative;height:1px;background:#ffffff26}
li i::after{content:'';position:absolute;left:0;top:-1px;height:3px;width:100%;background:#e3b98a;transform-origin:left;transform:scaleX(.5);animation:g 7s ease-in-out infinite alternate}
.g1::after{--a:.25}.g3::after{animation-timing-function:steps(2,jump-none)}
@keyframes v{0%{font-variation-settings:"opsz" 144,"wght" 300,"SOFT" 0,"WONK" 0}100%{font-variation-settings:"opsz" 144,"wght" 800,"SOFT" 100,"WONK" 1}}
@keyframes g{0%{transform:scaleX(var(--a,0))}100%{transform:scaleX(1)}}
@media (prefers-reduced-motion:reduce){*,*::before,*::after{animation:none!important;transition:none!important}}
</style>
```
