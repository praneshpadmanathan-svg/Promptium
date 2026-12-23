# Rolling Block (Loaders)

> A rounded square tips over its corner again and again, rolling along a line that fades at both ends.

Source: https://promptium-jet.vercel.app/fx/rolling-block.md · Live demo: https://promptium-jet.vercel.app/fx/run.html#rolling-block · Library: https://promptium-jet.vercel.app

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

- `--s`: block size
- `--c`: block color
- `durations`: keep mv = 5 x rl

## Code

```html
<div class="t"><div class="m"><i></i></div></div>
<style>
html,body{margin:0;height:100%;overflow:hidden;display:grid;place-items:center;background:#0b0b0d;color:#f5f5f7;font-family:-apple-system,BlinkMacSystemFont,system-ui,sans-serif}
.t{--s:24px;--c:#64d2ff;position:relative;width:calc(var(--s)*5);height:calc(var(--s)*1.8);border-bottom:2px solid #ffffff1f;-webkit-mask:linear-gradient(90deg,transparent,#000 22%,#000 78%,transparent);mask:linear-gradient(90deg,transparent,#000 22%,#000 78%,transparent)}.m{position:absolute;left:0;bottom:0;width:var(--s);height:var(--s);animation:mv 3s steps(5,end) infinite}.m i{display:block;width:100%;height:100%;border-radius:5px;background:var(--c);transform-origin:100% 100%;animation:rl .6s cubic-bezier(.65,0,.35,1) infinite}@keyframes mv{to{transform:translateX(calc(var(--s)*5))}}@keyframes rl{to{transform:rotate(90deg)}}
@media (prefers-reduced-motion:reduce){*,*::before,*::after{animation:none!important;transition:none!important}}
</style>
```
