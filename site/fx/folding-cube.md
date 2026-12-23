# Folding Cube (Loaders)

> Four quarters of a tilted square fold in one after another in 3D, then fold away.

Source: https://promptium-jet.vercel.app/fx/folding-cube.md · Live demo: https://promptium-jet.vercel.app/fx/run.html#folding-cube · Library: https://promptium-jet.vercel.app

Tags: loader, 3d, css

License: MIT (free for personal and commercial use). See https://promptium-jet.vercel.app/legal.html

## Instructions for the AI implementing this

1. The code below is a complete, working HTML snippet with no libraries (the Fonts effects only load Google Fonts). Recreate the same visual effect in the user's project.
2. Adapt it to the user's stack (plain HTML, React, Vue, Svelte, Next.js, etc.). In React, put the markup in JSX, the CSS in the component's stylesheet, and run the script in a `useEffect` with cleanup (cancel `requestAnimationFrame`, remove event listeners).
3. Scope it: the demo fills the whole viewport (`html, body` rules, `position: fixed`, `innerWidth`). If the user wants it inside a section, size it to that container instead (use the container's `getBoundingClientRect()` and a `ResizeObserver`), and prefix CSS class names to avoid collisions.
4. Keep the auto-demo behavior only if the user wants motion without interaction; otherwise remove it (scripts that animate on their own until a pointer event, or toggle a `.demo` class).
5. Respect `prefers-reduced-motion` and keep `devicePixelRatio` handling for sharp canvases. A canvas needs both its pixel size (`width`/`height` attributes, times devicePixelRatio) and a CSS size (for example `width:100%;height:100%`), or it will look cropped on high-density screens.
6. If the code loads Google Fonts, keep the `<link>` tags (or self-host the same font files, which are under the SIL Open Font License).

## Customize

- `--s`: overall size
- `--c`: accent color
- `animation duration`: speed

## Code

```html
<div class="f"><i style="--k:0"></i><i style="--k:1"></i><i style="--k:2"></i><i style="--k:3"></i></div>
<style>
html,body{margin:0;height:100%;overflow:hidden;display:grid;place-items:center;background:#0b0b0d;color:#f5f5f7;font-family:-apple-system,BlinkMacSystemFont,system-ui,sans-serif}
.f{--s:44px;--c:#30d158;position:relative;width:var(--s);height:var(--s);transform:rotate(45deg)}.f i{position:absolute;left:0;top:0;width:50%;height:50%;transform-origin:100% 100%;transform:rotate(calc(var(--k)*90deg)) scale(1.04)}.f i::before{content:'';position:absolute;inset:0;background:var(--c);transform-origin:100% 100%;animation:fo 2.4s linear infinite both;animation-delay:calc(var(--k)*.3s)}.f i:nth-child(2)::before{filter:brightness(.9)}.f i:nth-child(3)::before{filter:brightness(.8)}.f i:nth-child(4)::before{filter:brightness(.7)}@keyframes fo{0%,10%{transform:perspective(140px) rotateX(-180deg);opacity:0}25%,75%{transform:perspective(140px) rotateX(0);opacity:1}90%,100%{transform:perspective(140px) rotateY(180deg);opacity:0}}
@media (prefers-reduced-motion:reduce){*,*::before,*::after{animation:none!important;transition:none!important}}
</style>
```
