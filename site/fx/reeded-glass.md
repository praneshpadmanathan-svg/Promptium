# Reeded Glass (Backgrounds)

> Soft colour moving behind a pane of fluted, reeded glass that breaks it into gentle vertical bands.

Source: https://promptium-jet.vercel.app/fx/reeded-glass.md · Live demo: https://promptium-jet.vercel.app/fx/run.html#reeded-glass · Library: https://promptium-jet.vercel.app

Tags: css, background, glass, gradient, interior

License: MIT (free for personal and commercial use). See https://promptium-jet.vercel.app/legal.html

## Instructions for the AI implementing this

1. The code below is a complete, working HTML snippet with no libraries (the Fonts effects only load Google Fonts). Recreate the same visual effect in the user's project.
2. Adapt it to the user's stack (plain HTML, React, Vue, Svelte, Next.js, etc.). In React, put the markup in JSX, the CSS in the component's stylesheet, and run the script in a `useEffect` with cleanup (cancel `requestAnimationFrame`, remove event listeners).
3. Scope it: the demo fills the whole viewport (`html, body` rules, `position: fixed`, `innerWidth`). If the user wants it inside a section, size it to that container instead (use the container's `getBoundingClientRect()` and a `ResizeObserver`), and prefix CSS class names to avoid collisions.
4. Keep the auto-demo behavior only if the user wants motion without interaction; otherwise remove it (scripts that animate on their own until a pointer event, or toggle a `.demo` class).
5. Respect `prefers-reduced-motion` and keep `devicePixelRatio` handling for sharp canvases. A canvas needs both its pixel size (`width`/`height` attributes, times devicePixelRatio) and a CSS size (for example `width:100%;height:100%`), or it will look cropped on high-density screens.
6. If the code loads Google Fonts, keep the `<link>` tags (or self-host the same font files, which are under the SIL Open Font License).

## Customize

- `22px`: flute width
- `blob colours`: light behind the glass
- `backdrop-filter blur`: frosting amount

## Code

```html
<div class="b"><i style="left:5vw;top:10vh;width:30vmax;height:39vmax;background:#ff8a6b;--t:14s;--x:30vw;--y:20vh;animation-delay:-2s"></i><i style="left:55vw;top:5vh;width:26vmax;height:34vmax;background:#8fb3ff;--t:17s;--x:-25vw;--y:30vh;animation-delay:-5s"></i><i style="left:30vw;top:50vh;width:28vmax;height:36vmax;background:#9cc5a1;--t:19s;--x:20vw;--y:-25vh;animation-delay:-8s"></i><i style="left:70vw;top:55vh;width:22vmax;height:29vmax;background:#ffd27a;--t:13s;--x:-30vw;--y:-20vh;animation-delay:-1s"></i></div><div class="g"></div>
<style>
html,body{margin:0;height:100%;overflow:hidden}
body{background:#ece7df}.b{position:fixed;inset:0;filter:blur(34px)}.b i{position:absolute;border-radius:50%;opacity:.85;animation:d var(--t) ease-in-out infinite alternate}@keyframes d{to{transform:translate(var(--x),var(--y))}}.g{position:fixed;inset:0;background:repeating-linear-gradient(90deg,#ffffff40 0,#ffffff00 5px,#00000016 13px,#ffffff26 19px,#ffffff40 22px);backdrop-filter:blur(7px);-webkit-backdrop-filter:blur(7px)}
@media (prefers-reduced-motion:reduce){*{animation:none!important}}
</style>
```
