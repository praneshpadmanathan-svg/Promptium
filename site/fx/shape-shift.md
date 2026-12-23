# Shape Shift (Loaders)

> A single shape morphs from square to triangle to diamond to a smaller square, turning and changing color.

Source: https://promptium-jet.vercel.app/fx/shape-shift.md · Live demo: https://promptium-jet.vercel.app/fx/run.html#shape-shift · Library: https://promptium-jet.vercel.app

Tags: loader, morph, clip-path, css

License: MIT (free for personal and commercial use). See https://promptium-jet.vercel.app/legal.html

## Instructions for the AI implementing this

1. The code below is a complete, working HTML snippet with no libraries (the Fonts effects only load Google Fonts). Recreate the same visual effect in the user's project.
2. Adapt it to the user's stack (plain HTML, React, Vue, Svelte, Next.js, etc.). In React, put the markup in JSX, the CSS in the component's stylesheet, and run the script in a `useEffect` with cleanup (cancel `requestAnimationFrame`, remove event listeners).
3. Scope it: the demo fills the whole viewport (`html, body` rules, `position: fixed`, `innerWidth`). If the user wants it inside a section, size it to that container instead (use the container's `getBoundingClientRect()` and a `ResizeObserver`), and prefix CSS class names to avoid collisions.
4. Keep the auto-demo behavior only if the user wants motion without interaction; otherwise remove it (scripts that animate on their own until a pointer event, or toggle a `.demo` class).
5. Respect `prefers-reduced-motion` and keep `devicePixelRatio` handling for sharp canvases. A canvas needs both its pixel size (`width`/`height` attributes, times devicePixelRatio) and a CSS size (for example `width:100%;height:100%`), or it will look cropped on high-density screens.
6. If the code loads Google Fonts, keep the `<link>` tags (or self-host the same font files, which are under the SIL Open Font License).

## Customize

- `--s`: shape size
- `keyframe colors`: one color per shape
- `polygons`: edit clip-path points; keep four per shape

## Code

```html
<div class="s"></div>
<style>
html,body{margin:0;height:100%;overflow:hidden;display:grid;place-items:center;background:#0b0b0d;color:#f5f5f7;font-family:-apple-system,BlinkMacSystemFont,system-ui,sans-serif}
.s{--s:56px;width:var(--s);height:var(--s);background:#ff375f;clip-path:polygon(0 0,100% 0,100% 100%,0 100%);animation:sh 4.8s cubic-bezier(.65,0,.35,1) infinite}@keyframes sh{0%,16%{clip-path:polygon(0 0,100% 0,100% 100%,0 100%);transform:rotate(0);background:#ff375f}25%,41%{clip-path:polygon(50% 0,50% 0,100% 100%,0 100%);transform:rotate(90deg);background:#ff9f0a}50%,66%{clip-path:polygon(50% 0,100% 50%,50% 100%,0 50%);transform:rotate(180deg);background:#30d158}75%,91%{clip-path:polygon(18% 18%,82% 18%,82% 82%,18% 82%);transform:rotate(270deg);background:#0a84ff}100%{clip-path:polygon(0 0,100% 0,100% 100%,0 100%);transform:rotate(360deg);background:#ff375f}}
@media (prefers-reduced-motion:reduce){*,*::before,*::after{animation:none!important;transition:none!important}}
</style>
```
