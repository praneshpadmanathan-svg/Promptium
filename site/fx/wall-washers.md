# Wall Washers (Backgrounds)

> Five ceiling downlights throw soft scallops of light down a dark wall, each one slowly swelling and dimming in turn.

Source: https://promptium-jet.vercel.app/fx/wall-washers.md · Live demo: https://promptium-jet.vercel.app/fx/run.html#wall-washers · Library: https://promptium-jet.vercel.app

Tags: css, background, light, architecture, warm

License: MIT (free for personal and commercial use). See https://promptium-jet.vercel.app/legal.html

## Instructions for the AI implementing this

1. The code below is a complete, working HTML snippet with no libraries (the Fonts effects only load Google Fonts). Recreate the same visual effect in the user's project.
2. Adapt it to the user's stack (plain HTML, React, Vue, Svelte, Next.js, etc.). In React, put the markup in JSX, the CSS in the component's stylesheet, and run the script in a `useEffect` with cleanup (cancel `requestAnimationFrame`, remove event listeners).
3. Scope it: the demo fills the whole viewport (`html, body` rules, `position: fixed`, `innerWidth`). If the user wants it inside a section, size it to that container instead (use the container's `getBoundingClientRect()` and a `ResizeObserver`), and prefix CSS class names to avoid collisions.
4. Keep the auto-demo behavior only if the user wants motion without interaction; otherwise remove it (scripts that animate on their own until a pointer event, or toggle a `.demo` class).
5. Respect `prefers-reduced-motion` and keep `devicePixelRatio` handling for sharp canvases. A canvas needs both its pixel size (`width`/`height` attributes, times devicePixelRatio) and a CSS size (for example `width:100%;height:100%`), or it will look cropped on high-density screens.
6. If the code loads Google Fonts, keep the `<link>` tags (or self-host the same font files, which are under the SIL Open Font License).

## Customize

- `left positions`: light spacing
- `b duration`: dimming cycle
- `#f5dfba`: light colour

## Code

```html
<i class="w" style="left:10vw;animation-delay:-0s"></i><i class="w" style="left:30vw;animation-delay:-2s"></i><i class="w" style="left:50vw;animation-delay:-4s"></i><i class="w" style="left:70vw;animation-delay:-6s"></i><i class="w" style="left:90vw;animation-delay:-8s"></i>
<style>
html,body{margin:0;height:100%;overflow:hidden}
body{background:linear-gradient(#15120f,#0c0b0a 80%,#1b1713 80.3%,#0a0908)}.w{position:fixed;top:0;height:82vh;width:26vw;margin-left:-13vw;background:radial-gradient(38% 26% at 50% 18%,#fff3dc88,#0000),radial-gradient(60% 95% at 50% 0,#f5dfba 0,#e6c48f99 18%,#b48c5a33 45%,#0000 70%);opacity:.6;animation:b 10s ease-in-out infinite alternate}.w::before{content:'';position:absolute;left:50%;top:0;width:3vmin;height:3vmin;margin:-1.5vmin 0 0 -1.5vmin;border-radius:50%;background:#fff6e6;box-shadow:0 0 3vmin 1vmin #ffe9c4}@keyframes b{from{opacity:.38}to{opacity:1}}
@media (prefers-reduced-motion:reduce){*{animation:none!important}}
</style>
```
