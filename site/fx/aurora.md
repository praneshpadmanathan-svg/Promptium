# Aurora (Backgrounds)

> Soft, slow-moving blurred color fields, like northern lights behind glass.

Source: https://promptium-jet.vercel.app/fx/aurora.md · Live demo: https://promptium-jet.vercel.app/fx/run.html#aurora · Library: https://promptium-jet.vercel.app

Tags: gradient, ambient, css-only, hero

License: MIT (free for personal and commercial use). See https://promptium-jet.vercel.app/legal.html

## Instructions for the AI implementing this

1. The code below is a complete, working HTML snippet with no libraries (the Fonts effects only load Google Fonts). Recreate the same visual effect in the user's project.
2. Adapt it to the user's stack (plain HTML, React, Vue, Svelte, Next.js, etc.). In React, put the markup in JSX, the CSS in the component's stylesheet, and run the script in a `useEffect` with cleanup (cancel `requestAnimationFrame`, remove event listeners).
3. Scope it: the demo fills the whole viewport (`html, body` rules, `position: fixed`, `innerWidth`). If the user wants it inside a section, size it to that container instead (use the container's `getBoundingClientRect()` and a `ResizeObserver`), and prefix CSS class names to avoid collisions.
4. Keep the auto-demo behavior only if the user wants motion without interaction; otherwise remove it (scripts that animate on their own until a pointer event, or toggle a `.demo` class).
5. Respect `prefers-reduced-motion` and keep `devicePixelRatio` handling for sharp canvases. A canvas needs both its pixel size (`width`/`height` attributes, times devicePixelRatio) and a CSS size (for example `width:100%;height:100%`), or it will look cropped on high-density screens.
6. If the code loads Google Fonts, keep the `<link>` tags (or self-host the same font files, which are under the SIL Open Font License).

## Customize

- `--c1/--c2/--c3`: blob colors
- `animation duration`: drift speed (default 18s)
- `filter: blur()`: softness

## Code

```html
<div class="aurora"><span></span><span></span><span></span></div>
<style>
html,body{margin:0;height:100%;overflow:hidden;background:#05060a}
.aurora{position:fixed;inset:0;filter:blur(60px) saturate(140%);--c1:#2e7bff;--c2:#00e0b8;--c3:#a24bff}
.aurora span{position:absolute;width:60vmax;height:60vmax;border-radius:50%;opacity:.55;mix-blend-mode:screen;animation:drift 18s ease-in-out infinite alternate}
.aurora span:nth-child(1){background:var(--c1);left:-20%;top:-30%}
.aurora span:nth-child(2){background:var(--c2);right:-25%;top:-10%;animation-duration:22s;animation-delay:-6s}
.aurora span:nth-child(3){background:var(--c3);left:10%;bottom:-40%;animation-duration:26s;animation-delay:-12s}
@keyframes drift{0%{transform:translate(0,0) scale(1)}50%{transform:translate(12vw,8vh) scale(1.15)}100%{transform:translate(-8vw,14vh) scale(.9)}}
@media (prefers-reduced-motion:reduce){.aurora span{animation:none}}
</style>
```
