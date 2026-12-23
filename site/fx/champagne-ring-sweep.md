# Champagne Ring Sweep (Loaders)

> A hairline ring with a champagne-gold sweep whose bright head carries a soft glint, easing faster and slower as it laps.

Source: https://promptium-jet.vercel.app/fx/champagne-ring-sweep.md · Live demo: https://promptium-jet.vercel.app/fx/run.html#champagne-ring-sweep · Library: https://promptium-jet.vercel.app

Tags: loader, css, ring, gold

License: MIT (free for personal and commercial use). See https://promptium-jet.vercel.app/legal.html

## Instructions for the AI implementing this

1. The code below is a complete, working HTML snippet with no libraries (the Fonts effects only load Google Fonts). Recreate the same visual effect in the user's project.
2. Adapt it to the user's stack (plain HTML, React, Vue, Svelte, Next.js, etc.). In React, put the markup in JSX, the CSS in the component's stylesheet, and run the script in a `useEffect` with cleanup (cancel `requestAnimationFrame`, remove event listeners).
3. Scope it: the demo fills the whole viewport (`html, body` rules, `position: fixed`, `innerWidth`). If the user wants it inside a section, size it to that container instead (use the container's `getBoundingClientRect()` and a `ResizeObserver`), and prefix CSS class names to avoid collisions.
4. Keep the auto-demo behavior only if the user wants motion without interaction; otherwise remove it (scripts that animate on their own until a pointer event, or toggle a `.demo` class).
5. Respect `prefers-reduced-motion` and keep `devicePixelRatio` handling for sharp canvases. A canvas needs both its pixel size (`width`/`height` attributes, times devicePixelRatio) and a CSS size (for example `width:100%;height:100%`), or it will look cropped on high-density screens.
6. If the code loads Google Fonts, keep the `<link>` tags (or self-host the same font files, which are under the SIL Open Font License).

## Customize

- `--s`: ring size
- `1.9s / cubic-bezier`: lap time and the surge
- `62% / 92%`: where the tail fades in and peaks

## Code

```html
<div class="l"><i class="g"></i><b>Loading</b></div>
<style>
html,body{margin:0;height:100%;overflow:hidden;display:grid;place-items:center;background:#0b0b0d;color:#f5f5f7;font-family:-apple-system,BlinkMacSystemFont,system-ui,sans-serif}
@property --a{syntax:'<angle>';inherits:true;initial-value:0deg}.l{--s:130px;position:relative;width:var(--s);height:var(--s);display:grid;place-items:center;animation:a 1.9s cubic-bezier(.6,.1,.4,.9) infinite}.l::before{content:'';position:absolute;inset:0;border-radius:50%;border:1px solid #c9a96e2e}.l::after{content:'';position:absolute;inset:0;border-radius:50%;background:conic-gradient(from var(--a),#0000 0 62%,#c9a96e 92%,#fff3d6 100%);-webkit-mask:radial-gradient(farthest-side,#0000 calc(100% - 2px),#000 calc(100% - 1.5px));mask:radial-gradient(farthest-side,#0000 calc(100% - 2px),#000 calc(100% - 1.5px))}.g{position:absolute;inset:0;transform:rotate(var(--a))}.g::after{content:'';position:absolute;left:50%;top:-4px;width:8px;height:8px;margin-left:-4px;border-radius:50%;background:#fff6dc;box-shadow:0 0 10px 3px #e9cf9a,0 0 24px 6px #c9a96e66}.l b{font:500 10px/1 system-ui;letter-spacing:.42em;text-indent:.42em;text-transform:uppercase;color:#c9a96e}@keyframes a{to{--a:360deg}}
@media (prefers-reduced-motion:reduce){*,*::before,*::after{animation:none!important;transition:none!important}}
</style>
```
