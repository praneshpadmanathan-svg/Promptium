# Glass Cube (3D)

> A large translucent cube slowly rotating, built with CSS 3D transforms.

Source: https://promptium-jet.vercel.app/fx/cube-3d.md · Live demo: https://promptium-jet.vercel.app/fx/run.html#cube-3d · Library: https://promptium-jet.vercel.app

Tags: 3d, css, canvas

License: MIT (free for personal and commercial use). See https://promptium-jet.vercel.app/legal.html

## Instructions for the AI implementing this

1. The code below is a complete, working HTML snippet with no libraries (the Fonts effects only load Google Fonts). Recreate the same visual effect in the user's project.
2. Adapt it to the user's stack (plain HTML, React, Vue, Svelte, Next.js, etc.). In React, put the markup in JSX, the CSS in the component's stylesheet, and run the script in a `useEffect` with cleanup (cancel `requestAnimationFrame`, remove event listeners).
3. Scope it: the demo fills the whole viewport (`html, body` rules, `position: fixed`, `innerWidth`). If the user wants it inside a section, size it to that container instead (use the container's `getBoundingClientRect()` and a `ResizeObserver`), and prefix CSS class names to avoid collisions.
4. Keep the auto-demo behavior only if the user wants motion without interaction; otherwise remove it (scripts that animate on their own until a pointer event, or toggle a `.demo` class).
5. Respect `prefers-reduced-motion` and keep `devicePixelRatio` handling for sharp canvases. A canvas needs both its pixel size (`width`/`height` attributes, times devicePixelRatio) and a CSS size (for example `width:100%;height:100%`), or it will look cropped on high-density screens.
6. If the code loads Google Fonts, keep the `<link>` tags (or self-host the same font files, which are under the SIL Open Font License).

## Customize

- `perspective`: depth of the 3D camera
- `rotation speed`: animation duration
- `colors`: hex values

## Code

```html
<div class="s"><div class="cube"><i></i><i></i><i></i><i></i><i></i><i></i></div></div>
<style>
html,body{margin:0;height:100%;overflow:hidden}
body{background:#0b0b10;display:grid;place-items:center}.s{perspective:900px}.cube{--z:min(18vmin,90px);width:calc(var(--z)*2);height:calc(var(--z)*2);position:relative;transform-style:preserve-3d;animation:r 10s linear infinite}.cube i{position:absolute;inset:0;border:1px solid #ffffff55;background:linear-gradient(135deg,#64d2ff22,#bf5af222);backdrop-filter:blur(2px)}.cube i:nth-child(1){transform:translateZ(var(--z))}.cube i:nth-child(2){transform:rotateY(180deg) translateZ(var(--z))}.cube i:nth-child(3){transform:rotateY(90deg) translateZ(var(--z))}.cube i:nth-child(4){transform:rotateY(-90deg) translateZ(var(--z))}.cube i:nth-child(5){transform:rotateX(90deg) translateZ(var(--z))}.cube i:nth-child(6){transform:rotateX(-90deg) translateZ(var(--z))}@keyframes r{to{transform:rotateX(-20deg) rotateY(1turn)}}
@media (prefers-reduced-motion:reduce){*{animation:none!important}}
</style>
```
