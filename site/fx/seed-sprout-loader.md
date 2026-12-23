# Seed Sprout Loader (Loaders)

> A seed in a little mound of soil splits open, pushes up a stem and unfolds two leaves, then the shoot settles back and the cycle starts again.

Source: https://promptium-jet.vercel.app/fx/seed-sprout-loader.md · Live demo: https://promptium-jet.vercel.app/fx/run.html#seed-sprout-loader · Library: https://promptium-jet.vercel.app

Tags: loader, css, nature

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
- `colours`: hex values in the CSS
- `animation duration`: loop length
- `3.2s`: sprout cycle
- `lf delays`: when the leaves open

## Code

```html
<div class="l"><i class="stm"></i><i class="lf a"></i><i class="lf b"></i><i class="sd"></i><i class="so"></i></div><p>Germinating</p>
<style>
html,body{margin:0;height:100%;overflow:hidden;display:grid;place-items:center;background:#f3efe2;color:#2f4a2a;font-family:-apple-system,BlinkMacSystemFont,system-ui,sans-serif}
.l{--s:110px;position:relative;width:var(--s);height:var(--s)}.so{position:absolute;left:5%;right:5%;bottom:0;height:24%;border-radius:50% 50% 8px 8px/100% 100% 8px 8px;background:radial-gradient(circle at 30% 30%,#8a6a4a,#5e4330)}.sd{position:absolute;left:50%;bottom:17%;width:16%;height:11%;margin-left:-8%;border-radius:50%;background:#c9a46a;animation:sd 3.2s ease-in-out infinite}.stm{position:absolute;left:50%;bottom:20%;width:5%;height:46%;margin-left:-2.5%;border-radius:4px;background:#6b9a4a;transform-origin:50% 100%;animation:st 3.2s cubic-bezier(.3,.7,.3,1) infinite}.lf{position:absolute;left:50%;bottom:62%;width:26%;height:14%;background:#8bb562;transform-origin:0 100%;animation:lf 3.2s cubic-bezier(.3,1.5,.5,1) infinite}.lf.a{border-radius:0 100% 0 100%;--r:-30deg}.lf.b{border-radius:100% 0 100% 0;--r:-150deg;background:#6b9a4a}p{margin:22px 0 0;font:500 12px system-ui;letter-spacing:.3em;text-transform:uppercase;color:#6a7a58;text-align:center}@keyframes st{0%,10%{transform:scaleY(0)}40%,82%{transform:scaleY(1)}95%,100%{transform:scaleY(0)}}@keyframes lf{0%,32%{transform:rotate(var(--r)) scale(0)}52%,80%{transform:rotate(var(--r)) scale(1)}92%,100%{transform:rotate(var(--r)) scale(0)}}@keyframes sd{0%,8%{transform:none}14%{transform:scale(1.15,.85)}20%,100%{transform:scale(.9) translateY(2px)}}
@media (prefers-reduced-motion:reduce){*,*::before,*::after{animation:none!important;transition:none!important}}
</style>
```
