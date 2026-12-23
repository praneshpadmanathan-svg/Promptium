# Hero Light Rays (Backgrounds)

> Soft volumetric rays fan down from a bright point above the headline, shimmering as two striped light layers turn against each other.

Source: https://promptium-jet.vercel.app/fx/hero-light-rays.md · Live demo: https://promptium-jet.vercel.app/fx/run.html#hero-light-rays · Library: https://promptium-jet.vercel.app

Tags: css, light, rays, hero, dark

License: MIT (free for personal and commercial use). See https://promptium-jet.vercel.app/legal.html

## Instructions for the AI implementing this

1. The code below is a complete, working HTML snippet with no libraries (the Fonts effects only load Google Fonts). Recreate the same visual effect in the user's project.
2. Adapt it to the user's stack (plain HTML, React, Vue, Svelte, Next.js, etc.). In React, put the markup in JSX, the CSS in the component's stylesheet, and run the script in a `useEffect` with cleanup (cancel `requestAnimationFrame`, remove event listeners).
3. Scope it: the demo fills the whole viewport (`html, body` rules, `position: fixed`, `innerWidth`). If the user wants it inside a section, size it to that container instead (use the container's `getBoundingClientRect()` and a `ResizeObserver`), and prefix CSS class names to avoid collisions.
4. Keep the auto-demo behavior only if the user wants motion without interaction; otherwise remove it (scripts that animate on their own until a pointer event, or toggle a `.demo` class).
5. Respect `prefers-reduced-motion` and keep `devicePixelRatio` handling for sharp canvases. A canvas needs both its pixel size (`width`/`height` attributes, times devicePixelRatio) and a CSS size (for example `width:100%;height:100%`), or it will look cropped on high-density screens.
6. If the code loads Google Fonts, keep the `<link>` tags (or self-host the same font files, which are under the SIL Open Font License).

## Customize

- `repeating-conic-gradient`: ray width and spacing
- `--a keyframes`: how far the rays sway
- `.src`: the bright light source

## Code

```html
<div class="ry"></div><div class="ry b"></div><div class="src"></div><div class="hc"><h1>Light the way<br>to production.</h1><p>Previews, checks and rollbacks in one place.</p></div>
<style>
html,body{margin:0;height:100%;overflow:hidden}
@property --a{syntax:'<angle>';inherits:false;initial-value:0deg}body{background:#030308;font-family:-apple-system,BlinkMacSystemFont,'Segoe UI',system-ui,sans-serif;color:#fff}.ry{position:fixed;left:50%;top:-8vh;width:180vmax;height:120vh;margin-left:-90vmax;background:repeating-conic-gradient(from calc(170deg + var(--a)) at 50% 0,#a5b4fc00 0deg,#a5b4fc40 1.6deg,#a5b4fc00 4.2deg);-webkit-mask:radial-gradient(ellipse 45% 80% at 50% 0,#000 10%,transparent 75%);mask:radial-gradient(ellipse 45% 80% at 50% 0,#000 10%,transparent 75%);filter:blur(5px);animation:sw 9s ease-in-out infinite alternate}.ry.b{background:repeating-conic-gradient(from calc(172deg - var(--a)) at 50% 0,#67e8f900 0deg,#67e8f92e 2.4deg,#67e8f900 6.1deg);animation-duration:13s;mix-blend-mode:screen}.src{position:fixed;left:50%;top:-6vh;width:70vmin;height:16vh;margin-left:-35vmin;border-radius:50%;background:radial-gradient(closest-side,#fff,#c7d2fe88 40%,transparent);filter:blur(8px);animation:br 5s ease-in-out infinite alternate}.hc{position:fixed;inset:0;display:grid;place-content:center;justify-items:center;gap:16px;text-align:center;padding-top:10vh}.hc h1{margin:0;font-size:clamp(30px,8vmin,76px);line-height:1;letter-spacing:-.05em;font-weight:650;background:linear-gradient(#fff 30%,#8a8aa3);-webkit-background-clip:text;background-clip:text;color:transparent}.hc p{margin:0;color:#9b9bb0;font-size:clamp(13px,2.2vmin,17px)}@keyframes sw{from{--a:-4deg}to{--a:4deg}}@keyframes br{to{opacity:.7;transform:scaleX(.85)}}
@media (prefers-reduced-motion:reduce){*{animation:none!important}}
</style>
```
