# Wave Letters (Text)

> Each letter bobs up and down in turn, forming a gentle wave.

Source: https://promptium-jet.vercel.app/fx/wave-letters.md · Live demo: https://promptium-jet.vercel.app/fx/run.html#wave-letters · Library: https://promptium-jet.vercel.app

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
<h1><span class="l" style="--i:0">W</span><span class="l" style="--i:1">a</span><span class="l" style="--i:2">v</span><span class="l" style="--i:3">e</span><span class="l" style="--i:4">l</span><span class="l" style="--i:5">e</span><span class="l" style="--i:6">n</span><span class="l" style="--i:7">g</span><span class="l" style="--i:8">t</span><span class="l" style="--i:9">h</span></h1>
<style>
html,body{margin:0;height:100%;overflow:hidden;display:grid;place-items:center;background:#0b0b0d;color:#f5f5f7;font-family:-apple-system,BlinkMacSystemFont,system-ui,sans-serif}
h1{margin:0;font-size:12vmin;letter-spacing:-.045em;font-weight:700;text-align:center}.l{display:inline-block;animation:w 2s ease-in-out infinite;animation-delay:calc(var(--i)*.08s)}@keyframes w{0%,100%{transform:none}50%{transform:translateY(-.15em)}}
@media (prefers-reduced-motion:reduce){*,*::before,*::after{animation:none!important;transition:none!important}}
</style>
```
