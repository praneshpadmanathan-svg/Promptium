# Venetian Slats (Text)

> Eight navy blind slats tilt open in a ripple to reveal a sunlit serif title behind them, hold, then close again from the top.

Source: https://promptium-jet.vercel.app/fx/venetian-slats.md · Live demo: https://promptium-jet.vercel.app/fx/run.html#venetian-slats · Library: https://promptium-jet.vercel.app

Tags: text, reveal, 3d, blinds, css-only

License: MIT (free for personal and commercial use). See https://promptium-jet.vercel.app/legal.html

## Instructions for the AI implementing this

1. The code below is a complete, working HTML snippet with no libraries (the Fonts effects only load Google Fonts). Recreate the same visual effect in the user's project.
2. Adapt it to the user's stack (plain HTML, React, Vue, Svelte, Next.js, etc.). In React, put the markup in JSX, the CSS in the component's stylesheet, and run the script in a `useEffect` with cleanup (cancel `requestAnimationFrame`, remove event listeners).
3. Scope it: the demo fills the whole viewport (`html, body` rules, `position: fixed`, `innerWidth`). If the user wants it inside a section, size it to that container instead (use the container's `getBoundingClientRect()` and a `ResizeObserver`), and prefix CSS class names to avoid collisions.
4. Keep the auto-demo behavior only if the user wants motion without interaction; otherwise remove it (scripts that animate on their own until a pointer event, or toggle a `.demo` class).
5. Respect `prefers-reduced-motion` and keep `devicePixelRatio` handling for sharp canvases. A canvas needs both its pixel size (`width`/`height` attributes, times devicePixelRatio) and a CSS size (for example `width:100%;height:100%`), or it will look cropped on high-density screens.
6. If the code loads Google Fonts, keep the `<link>` tags (or self-host the same font files, which are under the SIL Open Font License).

## Customize

- `slat count`: rows in .sl and its grid
- `rotateX(88deg)`: how far the slats open
- `--i*.07s`: ripple stagger

## Code

```html
<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin><link href="https://fonts.googleapis.com/css2?family=Playfair+Display:wght@700&family=Jost:wght@400&display=swap" rel="stylesheet">

<div class="v"><h1>Riviera</h1><p>Summer residence &middot; By the sea</p><div class="sl"><i style="--i:0"></i><i style="--i:1"></i><i style="--i:2"></i><i style="--i:3"></i><i style="--i:4"></i><i style="--i:5"></i><i style="--i:6"></i><i style="--i:7"></i></div></div>
<style>
html,body{margin:0;height:100%;overflow:hidden;display:grid;place-items:center;background:#efe5d3;color:#0f1a2e;font-family:-apple-system,BlinkMacSystemFont,system-ui,sans-serif}
.v{position:relative;padding:6vmin 8vmin;text-align:center}
h1{margin:0;font:700 17vmin/1 'Playfair Display',serif;color:#0f1a2e;letter-spacing:-.01em}
p{margin:2vmin 0 0;font:400 1.8vmin 'Jost',sans-serif;letter-spacing:.45em;padding-left:.45em;text-transform:uppercase;color:#5d6577}
.sl{position:absolute;inset:0;display:grid;grid-template-rows:repeat(8,1fr);perspective:900px;pointer-events:none}
.sl i{background:linear-gradient(#22345a,#0f1a2e 60%,#0a1222);box-shadow:0 1px 0 #ffffff14 inset,0 2px 3px #0005;transform:rotateX(90deg);animation:o 7s cubic-bezier(.65,0,.35,1) infinite backwards;animation-delay:calc(var(--i)*.07s)}
@keyframes o{0%,10%{transform:rotateX(0)}36%,76%{transform:rotateX(88deg)}96%,100%{transform:rotateX(0)}}
@media (prefers-reduced-motion:reduce){*,*::before,*::after{animation:none!important;transition:none!important}}
</style>
```
