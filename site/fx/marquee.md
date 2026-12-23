# Infinite Marquee (Text)

> A seamless band of words scrolling sideways forever.

Source: https://promptium-jet.vercel.app/fx/marquee.md · Live demo: https://promptium-jet.vercel.app/fx/run.html#marquee · Library: https://promptium-jet.vercel.app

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
<div class="m"><div class="tr"><span>Fast</span><i>✦</i><span>Private</span><i>✦</i><span>Beautiful</span><i>✦</i><span>Fast</span><i>✦</i><span>Private</span><i>✦</i><span>Beautiful</span><i>✦</i></div></div>
<style>
html,body{margin:0;height:100%;overflow:hidden;display:grid;place-items:center;background:#0b0b0d;color:#f5f5f7;font-family:-apple-system,BlinkMacSystemFont,system-ui,sans-serif}
.m{width:100%;overflow:hidden;-webkit-mask:linear-gradient(90deg,transparent,#000 15%,#000 85%,transparent);mask:linear-gradient(90deg,transparent,#000 15%,#000 85%,transparent)}.tr{display:flex;width:max-content;gap:4vmin;align-items:center;font-size:10vmin;font-weight:800;letter-spacing:-.04em;animation:mq 10s linear infinite}i{font-style:normal;color:#ff9f0a;font-size:.5em}@keyframes mq{to{transform:translateX(-50%)}}
@media (prefers-reduced-motion:reduce){*,*::before,*::after{animation:none!important;transition:none!important}}
</style>
```
