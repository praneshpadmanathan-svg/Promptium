# Sunset Bands (Backgrounds)

> Horizontal bands of blurred sunset color that slowly breathe and shift.

Source: https://promptium-jet.vercel.app/fx/sunset-bands.md · Live demo: https://promptium-jet.vercel.app/fx/run.html#sunset-bands · Library: https://promptium-jet.vercel.app

Tags: css, background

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
<i class="b" style="background:#2d1b4e;animation-delay:-0.0s"></i><i class="b" style="background:#5b2a6e;animation-delay:-1.7s"></i><i class="b" style="background:#a8436e;animation-delay:-3.4s"></i><i class="b" style="background:#e2665f;animation-delay:-5.1s"></i><i class="b" style="background:#f59b6a;animation-delay:-6.8s"></i><i class="b" style="background:#fbc98a;animation-delay:-8.5s"></i><i class="b" style="background:#fde3b4;animation-delay:-10.2s"></i>
<style>
html,body{margin:0;height:100%;overflow:hidden}
body{background:#2a1838;display:flex;flex-direction:column}.b{flex:1;filter:blur(30px);transform:scaleX(1.3);animation:br 12s ease-in-out infinite alternate}@keyframes br{from{transform:scaleX(1.3) translateY(-3vh)}to{transform:scaleX(1.3) translateY(3vh);filter:blur(30px) hue-rotate(-12deg)}}
@media (prefers-reduced-motion:reduce){*{animation:none!important}}
</style>
```
