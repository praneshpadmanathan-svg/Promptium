# Blooming Petal Loader (Loaders)

> Six blush petals open around a golden centre like a flower greeting the morning, close again and turn a little further each time.

Source: https://promptium-jet.vercel.app/fx/blooming-petal-loader.md · Live demo: https://promptium-jet.vercel.app/fx/run.html#blooming-petal-loader · Library: https://promptium-jet.vercel.app

Tags: loader, css, flower, bloom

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
- `6 petals`: petal count (60deg step)
- `2s`: open and close time

## Code

```html
<div class="l"><i style="--i:0"></i><i style="--i:1"></i><i style="--i:2"></i><i style="--i:3"></i><i style="--i:4"></i><i style="--i:5"></i><b></b></div>
<style>
html,body{margin:0;height:100%;overflow:hidden;display:grid;place-items:center;background:#2a1a22;color:#f5f5f7;font-family:-apple-system,BlinkMacSystemFont,system-ui,sans-serif}
.l{--s:96px;position:relative;width:var(--s);height:var(--s);animation:rt 6s linear infinite}.l i{position:absolute;left:50%;top:50%;width:30%;height:46%;margin-left:-15%;border-radius:50% 50% 50% 50%/70% 70% 30% 30%;background:linear-gradient(#f7c2cf,#e07a96);transform-origin:50% 0;transform:rotate(calc(var(--i)*60deg)) translateY(0) scaleY(.2);animation:op 2s cubic-bezier(.4,0,.2,1) infinite alternate;opacity:.92}.l b{position:absolute;left:50%;top:50%;width:22%;height:22%;margin:-11%;border-radius:50%;background:radial-gradient(circle at 35% 35%,#fbe08a,#e0a72e);box-shadow:0 0 0 3px #f3c03a44}@keyframes op{from{transform:rotate(calc(var(--i)*60deg + 180deg)) scaleY(.25) scaleX(.6)}to{transform:rotate(calc(var(--i)*60deg + 180deg)) scaleY(1) scaleX(1)}}@keyframes rt{to{transform:rotate(1turn)}}
@media (prefers-reduced-motion:reduce){*,*::before,*::after{animation:none!important;transition:none!important}}
</style>
```
