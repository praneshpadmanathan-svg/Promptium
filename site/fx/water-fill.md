# Water Fill (Loaders)

> A round gauge slowly fills and drains with water whose two wave layers roll at different speeds.

Source: https://promptium-jet.vercel.app/fx/water-fill.md · Live demo: https://promptium-jet.vercel.app/fx/run.html#water-fill · Library: https://promptium-jet.vercel.app

Tags: loader, svg, progress, css

License: MIT (free for personal and commercial use). See https://promptium-jet.vercel.app/legal.html

## Instructions for the AI implementing this

1. The code below is a complete, working HTML snippet with no libraries (the Fonts effects only load Google Fonts). Recreate the same visual effect in the user's project.
2. Adapt it to the user's stack (plain HTML, React, Vue, Svelte, Next.js, etc.). In React, put the markup in JSX, the CSS in the component's stylesheet, and run the script in a `useEffect` with cleanup (cancel `requestAnimationFrame`, remove event listeners).
3. Scope it: the demo fills the whole viewport (`html, body` rules, `position: fixed`, `innerWidth`). If the user wants it inside a section, size it to that container instead (use the container's `getBoundingClientRect()` and a `ResizeObserver`), and prefix CSS class names to avoid collisions.
4. Keep the auto-demo behavior only if the user wants motion without interaction; otherwise remove it (scripts that animate on their own until a pointer event, or toggle a `.demo` class).
5. Respect `prefers-reduced-motion` and keep `devicePixelRatio` handling for sharp canvases. A canvas needs both its pixel size (`width`/`height` attributes, times devicePixelRatio) and a CSS size (for example `width:100%;height:100%`), or it will look cropped on high-density screens.
6. If the code loads Google Fonts, keep the `<link>` tags (or self-host the same font files, which are under the SIL Open Font License).

## Customize

- `--s`: gauge size
- `--c`: water color
- `height in keyframes lv`: fill range

## Code

```html
<div class="w"><div class="lv"><svg class="b" viewBox="0 0 240 20" preserveAspectRatio="none"><path d="M0 10 Q 30 0 60 10 T 120 10 T 180 10 T 240 10 V20 H0Z"/></svg><svg class="a" viewBox="0 0 240 20" preserveAspectRatio="none"><path d="M0 10 Q 30 0 60 10 T 120 10 T 180 10 T 240 10 V20 H0Z"/></svg></div></div>
<style>
html,body{margin:0;height:100%;overflow:hidden;display:grid;place-items:center;background:#0b0b0d;color:#f5f5f7;font-family:-apple-system,BlinkMacSystemFont,system-ui,sans-serif}
.w{--s:110px;--c:#0a84ff;position:relative;width:var(--s);height:var(--s);border-radius:50%;box-shadow:inset 0 0 0 2px #ffffff26;overflow:hidden;isolation:isolate;background:#ffffff06}.w::after{content:'';position:absolute;inset:0;border-radius:50%;background:radial-gradient(circle at 32% 26%,#ffffff40,transparent 32%)}.lv{position:absolute;left:0;right:0;bottom:0;height:18%;background:var(--c);animation:lv 6s cubic-bezier(.45,0,.55,1) infinite alternate}.lv svg{position:absolute;left:0;bottom:calc(100% - 1px);width:200%;height:12px;fill:var(--c)}.lv .a{animation:wv 1.8s linear infinite}.lv .b{opacity:.45;bottom:calc(100% + 2px);animation:wv 2.6s linear infinite reverse}@keyframes wv{to{transform:translateX(-50%)}}@keyframes lv{to{height:82%}}
@media (prefers-reduced-motion:reduce){*,*::before,*::after{animation:none!important;transition:none!important}}
</style>
```
