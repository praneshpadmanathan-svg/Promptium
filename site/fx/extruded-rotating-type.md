# Extruded Rotating Type (3D)

> A bold word extruded 28 layers deep in CSS 3D sways from side to side, its gradient faces darkening into the depth under a glossy highlight.

Source: https://promptium-jet.vercel.app/fx/extruded-rotating-type.md · Live demo: https://promptium-jet.vercel.app/fx/run.html#extruded-rotating-type · Library: https://promptium-jet.vercel.app

Tags: 3d, text, extrude, css-only, headline

License: MIT (free for personal and commercial use). See https://promptium-jet.vercel.app/legal.html

## Instructions for the AI implementing this

1. The code below is a complete, working HTML snippet with no libraries (the Fonts effects only load Google Fonts). Recreate the same visual effect in the user's project.
2. Adapt it to the user's stack (plain HTML, React, Vue, Svelte, Next.js, etc.). In React, put the markup in JSX, the CSS in the component's stylesheet, and run the script in a `useEffect` with cleanup (cancel `requestAnimationFrame`, remove event listeners).
3. Scope it: the demo fills the whole viewport (`html, body` rules, `position: fixed`, `innerWidth`). If the user wants it inside a section, size it to that container instead (use the container's `getBoundingClientRect()` and a `ResizeObserver`), and prefix CSS class names to avoid collisions.
4. Keep the auto-demo behavior only if the user wants motion without interaction; otherwise remove it (scripts that animate on their own until a pointer event, or toggle a `.demo` class).
5. Respect `prefers-reduced-motion` and keep `devicePixelRatio` handling for sharp canvases. A canvas needs both its pixel size (`width`/`height` attributes, times devicePixelRatio) and a CSS size (for example `width:100%;height:100%`), or it will look cropped on high-density screens.
6. If the code loads Google Fonts, keep the `<link>` tags (or self-host the same font files, which are under the SIL Open Font License).

## Customize

- `28 layers`: extrusion depth (number of copies)
- `2.2px`: spacing between layers
- `sw keyframes`: sway angles

## Code

```html
<div class="sc"><div class="wd"><span style="--i:28" aria-hidden="true">SHIP</span><span style="--i:27" aria-hidden="true">SHIP</span><span style="--i:26" aria-hidden="true">SHIP</span><span style="--i:25" aria-hidden="true">SHIP</span><span style="--i:24" aria-hidden="true">SHIP</span><span style="--i:23" aria-hidden="true">SHIP</span><span style="--i:22" aria-hidden="true">SHIP</span><span style="--i:21" aria-hidden="true">SHIP</span><span style="--i:20" aria-hidden="true">SHIP</span><span style="--i:19" aria-hidden="true">SHIP</span><span style="--i:18" aria-hidden="true">SHIP</span><span style="--i:17" aria-hidden="true">SHIP</span><span style="--i:16" aria-hidden="true">SHIP</span><span style="--i:15" aria-hidden="true">SHIP</span><span style="--i:14" aria-hidden="true">SHIP</span><span style="--i:13" aria-hidden="true">SHIP</span><span style="--i:12" aria-hidden="true">SHIP</span><span style="--i:11" aria-hidden="true">SHIP</span><span style="--i:10" aria-hidden="true">SHIP</span><span style="--i:9" aria-hidden="true">SHIP</span><span style="--i:8" aria-hidden="true">SHIP</span><span style="--i:7" aria-hidden="true">SHIP</span><span style="--i:6" aria-hidden="true">SHIP</span><span style="--i:5" aria-hidden="true">SHIP</span><span style="--i:4" aria-hidden="true">SHIP</span><span style="--i:3" aria-hidden="true">SHIP</span><span style="--i:2" aria-hidden="true">SHIP</span><span style="--i:1" aria-hidden="true">SHIP</span><span class="fr">SHIP</span></div></div>
<style>
html,body{margin:0;height:100%;overflow:hidden}
body{background:#06060b;color:#ededf2;font-family:-apple-system,BlinkMacSystemFont,'Segoe UI',system-ui,sans-serif;-webkit-font-smoothing:antialiased}.sc{position:fixed;inset:0;display:grid;place-items:center;perspective:900px}.wd{position:relative;display:grid;transform-style:preserve-3d;animation:sw 7s ease-in-out infinite}.wd span{grid-area:1/1;font:900 clamp(60px,24vmin,220px)/1 -apple-system,BlinkMacSystemFont,'Segoe UI',system-ui,sans-serif;letter-spacing:-.06em}.wd span[aria-hidden]{transform:translateZ(calc(var(--i)*-2.2px));color:hsl(calc(245 - var(--i)*1.5),70%,calc(42% - var(--i)*1.1%))}.fr{background:linear-gradient(170deg,#fff 10%,#c7d2fe 40%,#818cf8 70%,#22d3ee);-webkit-background-clip:text;background-clip:text;color:transparent;position:relative}.fr::after{content:'SHIP';position:absolute;inset:0;background:linear-gradient(110deg,transparent 40%,#ffffffcc 50%,transparent 60%) -150% 0/250% 100% no-repeat;-webkit-background-clip:text;background-clip:text;color:transparent;animation:gl 4s ease-in-out infinite}@keyframes sw{0%,100%{transform:rotateY(-28deg) rotateX(12deg)}50%{transform:rotateY(28deg) rotateX(-6deg)}}@keyframes gl{0%,30%{background-position:-150% 0}70%,100%{background-position:250% 0}}
@media (prefers-reduced-motion:reduce){*{animation:none!important}}
</style>
```
