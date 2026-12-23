# Hourglass (Loaders)

> A small hourglass that flips once the sand runs out.

Source: https://promptium-jet.vercel.app/fx/hourglass.md · Live demo: https://promptium-jet.vercel.app/fx/run.html#hourglass · Library: https://promptium-jet.vercel.app

Tags: css, loader, ui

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
<div class="l"></div>
<style>
html,body{margin:0;height:100%;overflow:hidden;display:grid;place-items:center;background:#0b0b0d;color:#f5f5f7;font-family:-apple-system,BlinkMacSystemFont,system-ui,sans-serif}
.l{width:40px;height:56px;border:3px solid #f5f5f7;border-left:0;border-right:0;position:relative;animation:f 2s ease-in-out infinite}.l::before,.l::after{content:'';position:absolute;left:4px;right:4px;height:22px;background:#ffd60a}.l::before{top:3px;clip-path:polygon(0 0,100% 0,50% 100%);animation:t 2s linear infinite}.l::after{bottom:3px;clip-path:polygon(50% 0,100% 100%,0 100%);animation:b 2s linear infinite}@keyframes t{from{transform:scaleY(1);transform-origin:bottom}80%,to{transform:scaleY(0);transform-origin:bottom}}@keyframes b{from{transform:scaleY(0);transform-origin:bottom}80%,to{transform:scaleY(1);transform-origin:bottom}}@keyframes f{0%,80%{transform:rotate(0)}100%{transform:rotate(180deg)}}
@media (prefers-reduced-motion:reduce){*,*::before,*::after{animation:none!important;transition:none!important}}
</style>
```
