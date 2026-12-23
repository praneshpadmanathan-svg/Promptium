# Domino Letters (Text)

> Letters swing down into place one after another like falling tiles, then tip away backward.

Source: https://promptium-jet.vercel.app/fx/domino-letters.md · Live demo: https://promptium-jet.vercel.app/fx/run.html#domino-letters · Library: https://promptium-jet.vercel.app

Tags: text, 3d, letters, css-only

License: MIT (free for personal and commercial use). See https://promptium-jet.vercel.app/legal.html

## Instructions for the AI implementing this

1. The code below is a complete, working HTML snippet with no libraries (the Fonts effects only load Google Fonts). Recreate the same visual effect in the user's project.
2. Adapt it to the user's stack (plain HTML, React, Vue, Svelte, Next.js, etc.). In React, put the markup in JSX, the CSS in the component's stylesheet, and run the script in a `useEffect` with cleanup (cancel `requestAnimationFrame`, remove event listeners).
3. Scope it: the demo fills the whole viewport (`html, body` rules, `position: fixed`, `innerWidth`). If the user wants it inside a section, size it to that container instead (use the container's `getBoundingClientRect()` and a `ResizeObserver`), and prefix CSS class names to avoid collisions.
4. Keep the auto-demo behavior only if the user wants motion without interaction; otherwise remove it (scripts that animate on their own until a pointer event, or toggle a `.demo` class).
5. Respect `prefers-reduced-motion` and keep `devicePixelRatio` handling for sharp canvases. A canvas needs both its pixel size (`width`/`height` attributes, times devicePixelRatio) and a CSS size (for example `width:100%;height:100%`), or it will look cropped on high-density screens.
6. If the code loads Google Fonts, keep the `<link>` tags (or self-host the same font files, which are under the SIL Open Font License).

## Customize

- `perspective`: depth of the swing
- `delay step`: .06s between letters
- `hue step`: color shift per letter

## Code

```html
<div class="p"><h1><span class="l" style="--i:0">S</span><span class="l" style="--i:1">e</span><span class="l" style="--i:2">q</span><span class="l" style="--i:3">u</span><span class="l" style="--i:4">e</span><span class="l" style="--i:5">n</span><span class="l" style="--i:6">c</span><span class="l" style="--i:7">e</span></h1></div>
<style>
html,body{margin:0;height:100%;overflow:hidden;display:grid;place-items:center;background:#0b0b0d;color:#f5f5f7;font-family:-apple-system,BlinkMacSystemFont,system-ui,sans-serif}
.p{perspective:700px}h1{margin:0;font-size:12vmin;letter-spacing:-.045em;font-weight:700;text-align:center}h1{font-size:16vmin;font-weight:800}.l{display:inline-block;transform-origin:50% 0;color:hsl(calc(200 + var(--i)*12),90%,66%);animation:d 5s infinite backwards;animation-delay:calc(var(--i)*.06s);backface-visibility:hidden}@keyframes d{0%{transform:rotateX(-95deg);opacity:0;animation-timing-function:cubic-bezier(.34,1.4,.64,1)}18%,74%{transform:none;opacity:1;animation-timing-function:cubic-bezier(.55,0,.75,0)}90%,100%{transform:rotateX(95deg);opacity:0}}
@media (prefers-reduced-motion:reduce){*,*::before,*::after{animation:none!important;transition:none!important}}
</style>
```
