# Goo Field (Backgrounds)

> Soft violet blobs that stretch and merge with a gooey liquid edge.

Source: https://promptium-jet.vercel.app/fx/goo-field.md · Live demo: https://promptium-jet.vercel.app/fx/run.html#goo-field · Library: https://promptium-jet.vercel.app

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
<svg width="0" height="0" style="position:absolute"><filter id="goo"><feGaussianBlur in="SourceGraphic" stdDeviation="18"/><feColorMatrix values="1 0 0 0 0  0 1 0 0 0  0 0 1 0 0  0 0 0 30 -12"/></filter></svg><div class="g"><i style="left:27vw;top:51vh;width:26vmin;height:26vmin;background:#7b6cf6;--x:9vmin;--y:17vmin;--t:8.1s;animation-delay:-2.3s"></i><i style="left:20vw;top:24vh;width:20vmin;height:20vmin;background:#9d8df8;--x:12vmin;--y:-18vmin;--t:10.2s;animation-delay:-2.1s"></i><i style="left:29vw;top:36vh;width:24vmin;height:24vmin;background:#6a5ae0;--x:17vmin;--y:5vmin;--t:7.1s;animation-delay:-2.8s"></i><i style="left:20vw;top:62vh;width:16vmin;height:16vmin;background:#b3a6ff;--x:15vmin;--y:15vmin;--t:12.0s;animation-delay:-7.4s"></i><i style="left:72vw;top:58vh;width:18vmin;height:18vmin;background:#8573f2;--x:-12vmin;--y:17vmin;--t:9.9s;animation-delay:-7.6s"></i><i style="left:47vw;top:36vh;width:22vmin;height:22vmin;background:#7b6cf6;--x:-7vmin;--y:-4vmin;--t:8.9s;animation-delay:-1.2s"></i><i style="left:63vw;top:58vh;width:14vmin;height:14vmin;background:#a596ff;--x:24vmin;--y:10vmin;--t:10.3s;animation-delay:-7.5s"></i><i style="left:19vw;top:51vh;width:19vmin;height:19vmin;background:#6f60ea;--x:-3vmin;--y:-16vmin;--t:8.2s;animation-delay:-5.2s"></i><i style="left:26vw;top:38vh;width:17vmin;height:17vmin;background:#9182f6;--x:5vmin;--y:-5vmin;--t:7.8s;animation-delay:-4.9s"></i></div>
<style>
html,body{margin:0;height:100%;overflow:hidden}
body{background:#f5f2ff}.g{position:fixed;inset:0;filter:url(#goo)}.g i{position:absolute;border-radius:50%;animation:mv var(--t) ease-in-out infinite alternate}@keyframes mv{to{transform:translate(var(--x),var(--y))}}
@media (prefers-reduced-motion:reduce){*{animation:none!important}}
</style>
```
