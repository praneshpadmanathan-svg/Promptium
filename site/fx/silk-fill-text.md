# Silk Fill (Text)

> A deep italic Bodoni word filled with slowly rippling silk: rose, burgundy and champagne folds drift through the letters like fabric catching light.

Source: https://promptium-jet.vercel.app/fx/silk-fill-text.md · Live demo: https://promptium-jet.vercel.app/fx/run.html#silk-fill-text · Library: https://promptium-jet.vercel.app

Tags: text, gradient, fabric, css-only, fashion

License: MIT (free for personal and commercial use). See https://promptium-jet.vercel.app/legal.html

## Instructions for the AI implementing this

1. The code below is a complete, working HTML snippet with no libraries (the Fonts effects only load Google Fonts). Recreate the same visual effect in the user's project.
2. Adapt it to the user's stack (plain HTML, React, Vue, Svelte, Next.js, etc.). In React, put the markup in JSX, the CSS in the component's stylesheet, and run the script in a `useEffect` with cleanup (cancel `requestAnimationFrame`, remove event listeners).
3. Scope it: the demo fills the whole viewport (`html, body` rules, `position: fixed`, `innerWidth`). If the user wants it inside a section, size it to that container instead (use the container's `getBoundingClientRect()` and a `ResizeObserver`), and prefix CSS class names to avoid collisions.
4. Keep the auto-demo behavior only if the user wants motion without interaction; otherwise remove it (scripts that animate on their own until a pointer event, or toggle a `.demo` class).
5. Respect `prefers-reduced-motion` and keep `devicePixelRatio` handling for sharp canvases. A canvas needs both its pixel size (`width`/`height` attributes, times devicePixelRatio) and a CSS size (for example `width:100%;height:100%`), or it will look cropped on high-density screens.
6. If the code loads Google Fonts, keep the `<link>` tags (or self-host the same font files, which are under the SIL Open Font License).

## Customize

- `radial gradients`: the light folds; change colors and sizes
- `14s alternate`: how slowly the silk moves
- `background-size`: scale of the folds

## Code

```html
<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin><link href="https://fonts.googleapis.com/css2?family=Bodoni+Moda:ital,wght@1,600&family=Jost:wght@400&display=swap" rel="stylesheet">

<div class="w"><h1>Soie</h1><p>Pure silk &middot; Woven slowly</p></div>
<style>
html,body{margin:0;height:100%;overflow:hidden;display:grid;place-items:center;background:#170709;color:#f2ede4;font-family:-apple-system,BlinkMacSystemFont,system-ui,sans-serif}
body{background:radial-gradient(60% 80% at 30% 30%,#3a1420,transparent),radial-gradient(60% 80% at 80% 80%,#2a0c14,transparent),#170709}
.w{text-align:center}
h1{margin:0;padding:0 .12em;font:italic 600 30vmin/1.05 'Bodoni Moda',serif;letter-spacing:-.02em;background:radial-gradient(30% 50% at 30% 40%,#f6dccb,transparent 70%),radial-gradient(35% 60% at 70% 60%,#e9cfa0,transparent 70%),radial-gradient(40% 70% at 50% 20%,#b5485e,transparent 70%),linear-gradient(120deg,#4a0f1c,#8c2a3f 30%,#c9667a 50%,#6e1a2c 70%,#3a0a15);background-size:220% 220%,240% 240%,260% 260%,100% 100%;-webkit-background-clip:text;background-clip:text;color:transparent;filter:drop-shadow(0 .04em .06em #0009);animation:s 14s ease-in-out infinite alternate}
p{margin:1vmin 0 0;font:400 1.8vmin 'Jost',sans-serif;letter-spacing:.45em;padding-left:.45em;text-transform:uppercase;color:#c99a8f}
@keyframes s{0%{background-position:0 0,100% 0,50% 100%,0 0}33%{background-position:80% 40%,20% 60%,0 30%,0 0}66%{background-position:30% 100%,90% 90%,100% 0,0 0}100%{background-position:100% 50%,0 100%,40% 60%,0 0}}
@media (prefers-reduced-motion:reduce){*,*::before,*::after{animation:none!important;transition:none!important}}
</style>
```
