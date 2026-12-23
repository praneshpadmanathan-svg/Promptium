# Newton's Cradle (Loaders)

> Five hanging balls where the outer two swing in turn, with natural pendulum easing.

Source: https://promptium-jet.vercel.app/fx/newton-cradle.md · Live demo: https://promptium-jet.vercel.app/fx/run.html#newton-cradle · Library: https://promptium-jet.vercel.app

Tags: loader, css, physics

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
<div class="l"><i></i><i></i><i></i><i></i><i></i></div>
<style>
html,body{margin:0;height:100%;overflow:hidden;display:grid;place-items:center;background:#0b0b0d;color:#f5f5f7;font-family:-apple-system,BlinkMacSystemFont,system-ui,sans-serif}
.l{--s:18px;--c:#f5f5f7;position:relative;display:flex}.l::before{content:'';position:absolute;top:0;left:-12px;right:-12px;height:2px;border-radius:2px;background:#ffffff30}.l i{position:relative;width:var(--s);height:calc(var(--s)*4);transform-origin:50% 0}.l i::before{content:'';position:absolute;left:50%;top:0;width:1px;height:calc(100% - var(--s));background:#ffffff40}.l i::after{content:'';position:absolute;left:0;bottom:0;width:var(--s);height:var(--s);border-radius:50%;background:radial-gradient(circle at 35% 30%,#fff,var(--c) 40%,#8e8e93)}.l i:first-child{animation:a 1.3s infinite}.l i:last-child{animation:b 1.3s infinite}@keyframes a{0%{transform:rotate(0);animation-timing-function:cubic-bezier(.2,.6,.35,1)}25%{transform:rotate(32deg);animation-timing-function:cubic-bezier(.65,0,.8,.4)}50%,100%{transform:rotate(0)}}@keyframes b{0%,50%{transform:rotate(0);animation-timing-function:cubic-bezier(.2,.6,.35,1)}75%{transform:rotate(-32deg);animation-timing-function:cubic-bezier(.65,0,.8,.4)}100%{transform:rotate(0)}}
@media (prefers-reduced-motion:reduce){*,*::before,*::after{animation:none!important;transition:none!important}}
</style>
```
