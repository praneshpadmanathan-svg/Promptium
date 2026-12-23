# Leaf Spinner (Loaders)

> Eight leaves arranged in a wreath brighten and fade in turn like a classic activity spinner, shading from spring green to deep fern as they go round.

Source: https://promptium-jet.vercel.app/fx/leaf-spinner.md · Live demo: https://promptium-jet.vercel.app/fx/run.html#leaf-spinner · Library: https://promptium-jet.vercel.app

Tags: loader, css, spinner, leaves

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
- `8 leaves`: wreath count (change the 45deg step to match)
- `1.2s`: one revolution

## Code

```html
<div class="l"><i style="--i:0"></i><i style="--i:1"></i><i style="--i:2"></i><i style="--i:3"></i><i style="--i:4"></i><i style="--i:5"></i><i style="--i:6"></i><i style="--i:7"></i></div>
<style>
html,body{margin:0;height:100%;overflow:hidden;display:grid;place-items:center;background:#10180e;color:#f5f5f7;font-family:-apple-system,BlinkMacSystemFont,system-ui,sans-serif}
.l{--s:72px;position:relative;width:var(--s);height:var(--s)}.l i{position:absolute;left:50%;top:0;width:24%;height:36%;margin-left:-12%;border-radius:0 100% 0 100%;background:linear-gradient(135deg,#a6d36b,#3f6b33);transform-origin:50% 139%;transform:rotate(calc(var(--i)*45deg)) rotate(45deg);animation:f 1.2s linear infinite;animation-delay:calc(var(--i)*.15s - 1.2s)}@keyframes f{0%{opacity:1;filter:brightness(1.15)}100%{opacity:.18;filter:brightness(.8)}}
@media (prefers-reduced-motion:reduce){*,*::before,*::after{animation:none!important;transition:none!important}}
</style>
```
