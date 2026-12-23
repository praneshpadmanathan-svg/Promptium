# Damask Sheen (Backgrounds)

> Tone-on-tone plum damask, the woven motif appearing only where a slow band of light rolls over the silk.

Source: https://promptium-jet.vercel.app/fx/damask-sheen.md · Live demo: https://promptium-jet.vercel.app/fx/run.html#damask-sheen · Library: https://promptium-jet.vercel.app

Tags: css, background, fabric, pattern, luxury

License: MIT (free for personal and commercial use). See https://promptium-jet.vercel.app/legal.html

## Instructions for the AI implementing this

1. The code below is a complete, working HTML snippet with no libraries (the Fonts effects only load Google Fonts). Recreate the same visual effect in the user's project.
2. Adapt it to the user's stack (plain HTML, React, Vue, Svelte, Next.js, etc.). In React, put the markup in JSX, the CSS in the component's stylesheet, and run the script in a `useEffect` with cleanup (cancel `requestAnimationFrame`, remove event listeners).
3. Scope it: the demo fills the whole viewport (`html, body` rules, `position: fixed`, `innerWidth`). If the user wants it inside a section, size it to that container instead (use the container's `getBoundingClientRect()` and a `ResizeObserver`), and prefix CSS class names to avoid collisions.
4. Keep the auto-demo behavior only if the user wants motion without interaction; otherwise remove it (scripts that animate on their own until a pointer event, or toggle a `.demo` class).
5. Respect `prefers-reduced-motion` and keep `devicePixelRatio` handling for sharp canvases. A canvas needs both its pixel size (`width`/`height` attributes, times devicePixelRatio) and a CSS size (for example `width:100%;height:100%`), or it will look cropped on high-density screens.
6. If the code loads Google Fonts, keep the `<link>` tags (or self-host the same font files, which are under the SIL Open Font License).

## Customize

- `#1b1426 / #2c2140`: ground and motif colours
- `120px 160px`: motif repeat
- `s duration`: sheen speed

## Code

```html
<style>
html,body{margin:0;height:100%;overflow:hidden}
body{background:url("data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' width='120' height='160' viewBox='0 0 120 160'%3E%3Cg fill='%232c2140'%3E%3Cg transform='rotate(0 60 80)'%3E%3Cpath d='M60 38C76 58 76 68 60 80C44 68 44 58 60 38Z'/%3E%3C/g%3E%3Cg transform='rotate(90 60 80)'%3E%3Cpath d='M60 38C76 58 76 68 60 80C44 68 44 58 60 38Z'/%3E%3C/g%3E%3Cg transform='rotate(180 60 80)'%3E%3Cpath d='M60 38C76 58 76 68 60 80C44 68 44 58 60 38Z'/%3E%3C/g%3E%3Cg transform='rotate(270 60 80)'%3E%3Cpath d='M60 38C76 58 76 68 60 80C44 68 44 58 60 38Z'/%3E%3C/g%3E%3Ccircle cx='60' cy='80' r='5'/%3E%3Ccircle cx='0' cy='0' r='11'/%3E%3Ccircle cx='120' cy='0' r='11'/%3E%3Ccircle cx='0' cy='160' r='11'/%3E%3Ccircle cx='120' cy='160' r='11'/%3E%3C/g%3E%3Cg fill='none' stroke='%232c2140' stroke-width='2'%3E%3Cpath d='M60 6L114 80L60 154L6 80Z'/%3E%3Ccircle cx='60' cy='80' r='30'/%3E%3C/g%3E%3C/svg%3E") 0 0/120px 160px,#1b1426}body::before{content:'';position:fixed;inset:-50%;background:linear-gradient(120deg,#0000 35%,#d9b8ff1c 47%,#f4e6ff38 50%,#d9b8ff1c 53%,#0000 65%);animation:s 13s ease-in-out infinite alternate}body::after{content:'';position:fixed;inset:0;background:radial-gradient(ellipse at center,#0000 40%,#07040cbb)}@keyframes s{from{transform:translate(-25%,-10%)}to{transform:translate(25%,10%)}}
@media (prefers-reduced-motion:reduce){*{animation:none!important}}
</style>
```
