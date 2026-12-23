# Depth Spin (Text)

> A word built from twelve stacked layers swings slowly in 3D, showing a solid colored side.

Source: https://promptium-jet.vercel.app/fx/depth-spin-text.md · Live demo: https://promptium-jet.vercel.app/fx/run.html#depth-spin-text · Library: https://promptium-jet.vercel.app

Tags: text, 3d, css-only

License: MIT (free for personal and commercial use). See https://promptium-jet.vercel.app/legal.html

## Instructions for the AI implementing this

1. The code below is a complete, working HTML snippet with no libraries (the Fonts effects only load Google Fonts). Recreate the same visual effect in the user's project.
2. Adapt it to the user's stack (plain HTML, React, Vue, Svelte, Next.js, etc.). In React, put the markup in JSX, the CSS in the component's stylesheet, and run the script in a `useEffect` with cleanup (cancel `requestAnimationFrame`, remove event listeners).
3. Scope it: the demo fills the whole viewport (`html, body` rules, `position: fixed`, `innerWidth`). If the user wants it inside a section, size it to that container instead (use the container's `getBoundingClientRect()` and a `ResizeObserver`), and prefix CSS class names to avoid collisions.
4. Keep the auto-demo behavior only if the user wants motion without interaction; otherwise remove it (scripts that animate on their own until a pointer event, or toggle a `.demo` class).
5. Respect `prefers-reduced-motion` and keep `devicePixelRatio` handling for sharp canvases. A canvas needs both its pixel size (`width`/`height` attributes, times devicePixelRatio) and a CSS size (for example `width:100%;height:100%`), or it will look cropped on high-density screens.
6. If the code loads Google Fonts, keep the `<link>` tags (or self-host the same font files, which are under the SIL Open Font License).

## Customize

- `layer count`: number of back spans (depth)
- `translateZ step`: spacing between layers
- `rotateY range`: how far it swings

## Code

```html
<div class="st"><div class="d"><span class="f">Depth</span><span style="--i:1" aria-hidden="true">Depth</span><span style="--i:2" aria-hidden="true">Depth</span><span style="--i:3" aria-hidden="true">Depth</span><span style="--i:4" aria-hidden="true">Depth</span><span style="--i:5" aria-hidden="true">Depth</span><span style="--i:6" aria-hidden="true">Depth</span><span style="--i:7" aria-hidden="true">Depth</span><span style="--i:8" aria-hidden="true">Depth</span><span style="--i:9" aria-hidden="true">Depth</span><span style="--i:10" aria-hidden="true">Depth</span><span style="--i:11" aria-hidden="true">Depth</span><span style="--i:12" aria-hidden="true">Depth</span></div></div>
<style>
html,body{margin:0;height:100%;overflow:hidden;display:grid;place-items:center;background:#0b0b10;color:#f5f5f7;font-family:-apple-system,BlinkMacSystemFont,system-ui,sans-serif}
.st{perspective:900px}.d{display:grid;transform-style:preserve-3d;animation:r 7s cubic-bezier(.45,0,.55,1) infinite}.d span{grid-area:1/1;font-size:20vmin;font-weight:800;letter-spacing:-.05em;line-height:1;transform:translateZ(calc(var(--i)*-.018em));color:hsl(calc(250 + var(--i)*4),70%,calc(62% - var(--i)*3.5%))}.d .f{transform:none;color:#fff}@keyframes r{0%,100%{transform:rotateY(-28deg) rotateX(12deg)}50%{transform:rotateY(28deg) rotateX(-8deg)}}
@media (prefers-reduced-motion:reduce){*,*::before,*::after{animation:none!important;transition:none!important}}
</style>
```
