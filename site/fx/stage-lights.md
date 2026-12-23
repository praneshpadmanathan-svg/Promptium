# Stage Lights (Backgrounds)

> Two warm and cool spotlights sweeping across a dark stage, crossing in the middle.

Source: https://promptium-jet.vercel.app/fx/stage-lights.md · Live demo: https://promptium-jet.vercel.app/fx/run.html#stage-lights · Library: https://promptium-jet.vercel.app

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
<i class="b l"></i><i class="b r"></i><i class="f"></i>
<style>
html,body{margin:0;height:100%;overflow:hidden}
body{background:#07060a}.b{position:fixed;bottom:0;width:40vmax;height:130vh;margin-left:-20vmax;clip-path:polygon(50% 100%,0 0,100% 0);transform-origin:50% 100%;filter:blur(6px);mix-blend-mode:screen;animation:sw 9s ease-in-out infinite alternate}.l{left:20%;--a:-28deg;--b:30deg;background:linear-gradient(to top,#fff6dccc,#ffe6b000 85%)}.r{left:80%;--a:28deg;--b:-30deg;animation-delay:-4.5s;background:linear-gradient(to top,#dce8ffcc,#b0c8ff00 85%)}.f{position:fixed;inset:auto 0 0;height:30vh;background:radial-gradient(ellipse at 50% 100%,#ffffff1c,transparent 70%)}@keyframes sw{from{transform:rotate(var(--a))}to{transform:rotate(var(--b))}}
@media (prefers-reduced-motion:reduce){*{animation:none!important}}
</style>
```
