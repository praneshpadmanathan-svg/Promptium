# Shuffle Squares (Loaders)

> Three rounded squares glide around a two-by-two grid together, always leaving one slot empty.

Source: https://promptium-jet.vercel.app/fx/shuffle-squares.md · Live demo: https://promptium-jet.vercel.app/fx/run.html#shuffle-squares · Library: https://promptium-jet.vercel.app

Tags: loader, css, spinner

License: MIT (free for personal and commercial use). See https://promptium-jet.vercel.app/legal.html

## Instructions for the AI implementing this

1. The code below is a complete, working HTML snippet with no libraries (the Fonts effects only load Google Fonts). Recreate the same visual effect in the user's project.
2. Adapt it to the user's stack (plain HTML, React, Vue, Svelte, Next.js, etc.). In React, put the markup in JSX, the CSS in the component's stylesheet, and run the script in a `useEffect` with cleanup (cancel `requestAnimationFrame`, remove event listeners).
3. Scope it: the demo fills the whole viewport (`html, body` rules, `position: fixed`, `innerWidth`). If the user wants it inside a section, size it to that container instead (use the container's `getBoundingClientRect()` and a `ResizeObserver`), and prefix CSS class names to avoid collisions.
4. Keep the auto-demo behavior only if the user wants motion without interaction; otherwise remove it (scripts that animate on their own until a pointer event, or toggle a `.demo` class).
5. Respect `prefers-reduced-motion` and keep `devicePixelRatio` handling for sharp canvases. A canvas needs both its pixel size (`width`/`height` attributes, times devicePixelRatio) and a CSS size (for example `width:100%;height:100%`), or it will look cropped on high-density screens.
6. If the code loads Google Fonts, keep the `<link>` tags (or self-host the same font files, which are under the SIL Open Font License).

## Customize

- `--s`: square size
- `--g`: gap
- `colors`: one per square

## Code

```html
<div class="l"><i style="--k:0"></i><i style="--k:1"></i><i style="--k:2"></i></div>
<style>
html,body{margin:0;height:100%;overflow:hidden;display:grid;place-items:center;background:#0b0b0d;color:#f5f5f7;font-family:-apple-system,BlinkMacSystemFont,system-ui,sans-serif}
.l{--s:26px;--g:6px;--c:#bf5af2;position:relative;width:calc(var(--s)*2 + var(--g));height:calc(var(--s)*2 + var(--g))}.l i{position:absolute;left:0;top:0;width:var(--s);height:var(--s);border-radius:28%;background:var(--c);animation:m 2.4s cubic-bezier(.7,0,.3,1) infinite;animation-delay:calc(var(--k)*-.6s)}.l i:nth-child(2){background:#5e5ce6}.l i:nth-child(3){background:#64d2ff}@keyframes m{0%,18%{transform:translate(0,0)}25%,43%{transform:translate(calc(var(--s) + var(--g)),0)}50%,68%{transform:translate(calc(var(--s) + var(--g)),calc(var(--s) + var(--g)))}75%,93%{transform:translate(0,calc(var(--s) + var(--g)))}100%{transform:translate(0,0)}}
@media (prefers-reduced-motion:reduce){*,*::before,*::after{animation:none!important;transition:none!important}}
</style>
```
