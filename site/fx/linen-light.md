# Linen Light (Backgrounds)

> A woven linen texture with a soft band of light sliding across it.

Source: https://promptium-jet.vercel.app/fx/linen-light.md · Live demo: https://promptium-jet.vercel.app/fx/run.html#linen-light · Library: https://promptium-jet.vercel.app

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
<style>
html,body{margin:0;height:100%;overflow:hidden}
body{background-color:#f3efe8;background-image:repeating-linear-gradient(0deg,#0000000a 0 1px,transparent 1px 3px),repeating-linear-gradient(90deg,#0000000a 0 1px,transparent 1px 3px)}body::before{content:'';position:fixed;inset:0;background:radial-gradient(ellipse at center,transparent 40%,#8a7a6022)}body::after{content:'';position:fixed;inset:-50%;background:linear-gradient(105deg,transparent 42%,#ffffffaa 50%,transparent 58%);mix-blend-mode:soft-light;animation:sw 9s ease-in-out infinite alternate}@keyframes sw{from{transform:translateX(-35%)}to{transform:translateX(35%)}}
@media (prefers-reduced-motion:reduce){*{animation:none!important}}
</style>
```
