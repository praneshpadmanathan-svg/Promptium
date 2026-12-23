# Kinetic Stack (Text)

> Three stacked uppercase words slide up from hidden lines in a stagger, hold, then exit upward.

Source: https://promptium-jet.vercel.app/fx/kinetic-stack.md · Live demo: https://promptium-jet.vercel.app/fx/run.html#kinetic-stack · Library: https://promptium-jet.vercel.app

Tags: text, kinetic, css-only, hero

License: MIT (free for personal and commercial use). See https://promptium-jet.vercel.app/legal.html

## Instructions for the AI implementing this

1. The code below is a complete, working HTML snippet with no libraries (the Fonts effects only load Google Fonts). Recreate the same visual effect in the user's project.
2. Adapt it to the user's stack (plain HTML, React, Vue, Svelte, Next.js, etc.). In React, put the markup in JSX, the CSS in the component's stylesheet, and run the script in a `useEffect` with cleanup (cancel `requestAnimationFrame`, remove event listeners).
3. Scope it: the demo fills the whole viewport (`html, body` rules, `position: fixed`, `innerWidth`). If the user wants it inside a section, size it to that container instead (use the container's `getBoundingClientRect()` and a `ResizeObserver`), and prefix CSS class names to avoid collisions.
4. Keep the auto-demo behavior only if the user wants motion without interaction; otherwise remove it (scripts that animate on their own until a pointer event, or toggle a `.demo` class).
5. Respect `prefers-reduced-motion` and keep `devicePixelRatio` handling for sharp canvases. A canvas needs both its pixel size (`width`/`height` attributes, times devicePixelRatio) and a CSS size (for example `width:100%;height:100%`), or it will look cropped on high-density screens.
6. If the code loads Google Fonts, keep the `<link>` tags (or self-host the same font files, which are under the SIL Open Font License).

## Customize

- `words`: one per .ln line
- `margin-left`: indent of each line
- `--i`: stagger order

## Code

```html
<div class="k"><span class="ln"><b style="--i:0">Move</b></span><span class="ln o"><b style="--i:1">with</b></span><span class="ln"><b style="--i:2">purpose</b></span></div>
<style>
html,body{margin:0;height:100%;overflow:hidden;display:grid;place-items:center;background:#0b0b0d;color:#f5f5f7;font-family:-apple-system,BlinkMacSystemFont,system-ui,sans-serif}
.k{display:grid;justify-items:start;font-weight:800;font-size:13vmin;line-height:.92;letter-spacing:-.05em;text-transform:uppercase}.ln{display:block;overflow:hidden;padding:0 .04em}.ln:nth-child(2){margin-left:1.2em}.ln:nth-child(3){margin-left:.4em}.ln b{display:block;font-weight:inherit;animation:k 5.2s cubic-bezier(.76,0,.24,1) infinite backwards;animation-delay:calc(var(--i)*.1s)}.o b{color:transparent;-webkit-text-stroke:.025em currentColor}.ln:nth-child(3) b{color:#ff9f0a}@keyframes k{0%{transform:translateY(105%)}20%,72%{transform:none}92%,100%{transform:translateY(-105%)}}
@media (prefers-reduced-motion:reduce){*,*::before,*::after{animation:none!important;transition:none!important}}
</style>
```
