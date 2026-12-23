# Wheat Sway Loader (Loaders)

> Five ears of wheat sway one after another in a soft breeze, a gentle wave travelling across the little field while you wait.

Source: https://promptium-jet.vercel.app/fx/wheat-sway-loader.md · Live demo: https://promptium-jet.vercel.app/fx/run.html#wheat-sway-loader · Library: https://promptium-jet.vercel.app

Tags: loader, css, wheat, wind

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
- `.14s`: wave delay between stalks
- `rotate(±10deg)`: sway amplitude

## Code

```html
<div class="l"><i style="--i:0"><b></b></i><i style="--i:1"><b></b></i><i style="--i:2"><b></b></i><i style="--i:3"><b></b></i><i style="--i:4"><b></b></i></div>
<style>
html,body{margin:0;height:100%;overflow:hidden;display:grid;place-items:center;background:#2e2416;color:#f5f5f7;font-family:-apple-system,BlinkMacSystemFont,system-ui,sans-serif}
.l{--s:110px;display:flex;gap:calc(var(--s)*.1);align-items:flex-end;height:var(--s)}.l i{position:relative;width:2px;height:70%;background:#c9a24e;transform-origin:50% 100%;animation:sw 1.8s ease-in-out infinite;animation-delay:calc(var(--i)*.14s)}.l i:nth-child(odd){height:82%}.l b{position:absolute;left:50%;top:-30%;width:9px;height:34%;margin-left:-4.5px;border-radius:50%;background:radial-gradient(ellipse 30% 14% at 30% 20%,#f1d58a 90%,#0000),radial-gradient(ellipse 30% 14% at 70% 35%,#f1d58a 90%,#0000),radial-gradient(ellipse 30% 14% at 30% 50%,#e8c46a 90%,#0000),radial-gradient(ellipse 30% 14% at 70% 65%,#e8c46a 90%,#0000),radial-gradient(ellipse 30% 14% at 30% 80%,#d9ae4f 90%,#0000),linear-gradient(#c9a24e,#c9a24e) 50% 0/1.5px 100% no-repeat}.l b::before{content:'';position:absolute;left:50%;top:-40%;width:1px;height:50%;background:#e8c46a;transform:rotate(-12deg)}@keyframes sw{0%,100%{transform:rotate(-10deg)}50%{transform:rotate(10deg)}}
@media (prefers-reduced-motion:reduce){*,*::before,*::after{animation:none!important;transition:none!important}}
</style>
```
