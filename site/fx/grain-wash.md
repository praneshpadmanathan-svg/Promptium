# Grain Wash (Backgrounds)

> Soft pastel color pools under a fine film grain, drifting like a printed poster.

Source: https://promptium-jet.vercel.app/fx/grain-wash.md · Live demo: https://promptium-jet.vercel.app/fx/run.html#grain-wash · Library: https://promptium-jet.vercel.app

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
body{background:radial-gradient(at 15% 20%,#ff9a8b 0,transparent 55%),radial-gradient(at 85% 30%,#8bb6ff 0,transparent 55%),radial-gradient(at 50% 90%,#c9a7ff 0,transparent 60%),#f6efe9;background-size:160% 160%;animation:mv 18s ease-in-out infinite alternate}body::after{content:'';position:fixed;inset:-50%;background:url("data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' width='220' height='220'%3E%3Cfilter id='n'%3E%3CfeTurbulence type='fractalNoise' baseFrequency='.85' numOctaves='3' stitchTiles='stitch'/%3E%3C/filter%3E%3Crect width='100%25' height='100%25' filter='url(%23n)'/%3E%3C/svg%3E");opacity:.32;mix-blend-mode:multiply;animation:gr 1.2s steps(3) infinite}@keyframes mv{to{background-position:100% 100%}}@keyframes gr{33%{transform:translate(-3%,2%)}66%{transform:translate(2%,-3%)}}
@media (prefers-reduced-motion:reduce){*{animation:none!important}}
</style>
```
