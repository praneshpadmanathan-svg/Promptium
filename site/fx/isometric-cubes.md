# Isometric Cubes (Backgrounds)

> A tiled pattern of isometric cubes made from pure CSS gradients.

Source: https://promptium-jet.vercel.app/fx/isometric-cubes.md · Live demo: https://promptium-jet.vercel.app/fx/run.html#isometric-cubes · Library: https://promptium-jet.vercel.app

Tags: css, pattern, background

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
<style>
html,body{margin:0;height:100%;overflow:hidden}
body{--s:60px;background:conic-gradient(from -60deg at 50% calc(100%/3),#5e5ce6 0 120deg,#0000 0),conic-gradient(from 120deg at 50% calc(200%/3),#5e5ce6 0 120deg,#0000 0),conic-gradient(from 60deg at calc(200%/3),#bf5af2 60deg,#30287a 0 120deg,#0000 0),conic-gradient(from 180deg at calc(100%/3),#7d7aff 60deg,#bf5af2 0 120deg,#0000 0),linear-gradient(90deg,#7d7aff calc(100%/6),#30287a 0 50%,#7d7aff 0 calc(500%/6),#30287a 0);background-size:calc(1.732*var(--s)) var(--s);animation:i 10s linear infinite}@keyframes i{to{background-position:calc(1.732*var(--s)) calc(var(--s)*2)}}
@media (prefers-reduced-motion:reduce){*{animation:none!important}}
</style>
```
