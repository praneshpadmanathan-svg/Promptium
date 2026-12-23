# Neon Sign (Text)

> A neon sign that hums with glow and stutters now and then.

Source: https://promptium-jet.vercel.app/fx/neon-flicker.md · Live demo: https://promptium-jet.vercel.app/fx/run.html#neon-flicker · Library: https://promptium-jet.vercel.app

Tags: text, typography, css

License: MIT (free for personal and commercial use). See https://promptium-jet.vercel.app/legal.html

## Instructions for the AI implementing this

1. The code below is a complete, working HTML snippet with no libraries (the Fonts effects only load Google Fonts). Recreate the same visual effect in the user's project.
2. Adapt it to the user's stack (plain HTML, React, Vue, Svelte, Next.js, etc.). In React, put the markup in JSX, the CSS in the component's stylesheet, and run the script in a `useEffect` with cleanup (cancel `requestAnimationFrame`, remove event listeners).
3. Scope it: the demo fills the whole viewport (`html, body` rules, `position: fixed`, `innerWidth`). If the user wants it inside a section, size it to that container instead (use the container's `getBoundingClientRect()` and a `ResizeObserver`), and prefix CSS class names to avoid collisions.
4. Keep the auto-demo behavior only if the user wants motion without interaction; otherwise remove it (scripts that animate on their own until a pointer event, or toggle a `.demo` class).
5. Respect `prefers-reduced-motion` and keep `devicePixelRatio` handling for sharp canvases. A canvas needs both its pixel size (`width`/`height` attributes, times devicePixelRatio) and a CSS size (for example `width:100%;height:100%`), or it will look cropped on high-density screens.
6. If the code loads Google Fonts, keep the `<link>` tags (or self-host the same font files, which are under the SIL Open Font License).

## Customize

- `text`: edit the words in the HTML
- `font-size`: headline size
- `colors`: hex values in the CSS

## Code

```html
<h1>Open late</h1>
<style>
html,body{margin:0;height:100%;overflow:hidden;display:grid;place-items:center;background:#0b0b0d;color:#f5f5f7;font-family:-apple-system,BlinkMacSystemFont,system-ui,sans-serif}
h1{margin:0;font-size:12vmin;letter-spacing:-.045em;font-weight:700;text-align:center}body{background:#08040c}h1{color:#ffe9fb;text-shadow:0 0 4px #fff,0 0 12px #ff4fd8,0 0 28px #ff4fd8,0 0 60px #ff1fb8;animation:f 4s infinite}@keyframes f{0%,18%,22%,25%,53%,57%,100%{opacity:1}20%,24%,55%{opacity:.35;text-shadow:none}}
@media (prefers-reduced-motion:reduce){*,*::before,*::after{animation:none!important;transition:none!important}}
</style>
```
