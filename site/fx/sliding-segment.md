# Sliding Segment (Loaders)

> An indeterminate track where two colored segments race across, stretching and shrinking as they go.

Source: https://promptium-jet.vercel.app/fx/sliding-segment.md · Live demo: https://promptium-jet.vercel.app/fx/run.html#sliding-segment · Library: https://promptium-jet.vercel.app

Tags: loader, progress, indeterminate, css

License: MIT (free for personal and commercial use). See https://promptium-jet.vercel.app/legal.html

## Instructions for the AI implementing this

1. The code below is a complete, working HTML snippet with no libraries (the Fonts effects only load Google Fonts). Recreate the same visual effect in the user's project.
2. Adapt it to the user's stack (plain HTML, React, Vue, Svelte, Next.js, etc.). In React, put the markup in JSX, the CSS in the component's stylesheet, and run the script in a `useEffect` with cleanup (cancel `requestAnimationFrame`, remove event listeners).
3. Scope it: the demo fills the whole viewport (`html, body` rules, `position: fixed`, `innerWidth`). If the user wants it inside a section, size it to that container instead (use the container's `getBoundingClientRect()` and a `ResizeObserver`), and prefix CSS class names to avoid collisions.
4. Keep the auto-demo behavior only if the user wants motion without interaction; otherwise remove it (scripts that animate on their own until a pointer event, or toggle a `.demo` class).
5. Respect `prefers-reduced-motion` and keep `devicePixelRatio` handling for sharp canvases. A canvas needs both its pixel size (`width`/`height` attributes, times devicePixelRatio) and a CSS size (for example `width:100%;height:100%`), or it will look cropped on high-density screens.
6. If the code loads Google Fonts, keep the `<link>` tags (or self-host the same font files, which are under the SIL Open Font License).

## Customize

- `--c`: segment color
- `width/height`: track size
- `animation duration`: speed of the sweep

## Code

```html
<div class="l"></div>
<style>
html,body{margin:0;height:100%;overflow:hidden;display:grid;place-items:center;background:#0b0b0d;color:#f5f5f7;font-family:-apple-system,BlinkMacSystemFont,system-ui,sans-serif}
.l{--c:#0a84ff;position:relative;width:min(60vw,260px);height:4px;border-radius:4px;background:#ffffff14;overflow:hidden}.l::before,.l::after{content:'';position:absolute;top:0;bottom:0;border-radius:inherit;background:var(--c)}.l::before{animation:a 2.1s cubic-bezier(.65,.8,.74,.4) infinite}.l::after{left:-180%;right:100%;animation:b 2.1s cubic-bezier(.17,.84,.44,1) 1.1s infinite}@keyframes a{0%{left:-40%;right:100%}62%,100%{left:105%;right:-80%}}@keyframes b{0%{left:-180%;right:100%}62%,100%{left:105%;right:-10%}}
@media (prefers-reduced-motion:reduce){*,*::before,*::after{animation:none!important;transition:none!important}}
</style>
```
