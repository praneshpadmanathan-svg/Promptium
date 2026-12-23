# Jelly Text (Text)

> Letters squash and stretch like jelly in a quick ripple, then rest before the next wobble.

Source: https://promptium-jet.vercel.app/fx/jelly-text.md · Live demo: https://promptium-jet.vercel.app/fx/run.html#jelly-text · Library: https://promptium-jet.vercel.app

Tags: text, playful, css-only, letters

License: MIT (free for personal and commercial use). See https://promptium-jet.vercel.app/legal.html

## Instructions for the AI implementing this

1. The code below is a complete, working HTML snippet with no libraries (the Fonts effects only load Google Fonts). Recreate the same visual effect in the user's project.
2. Adapt it to the user's stack (plain HTML, React, Vue, Svelte, Next.js, etc.). In React, put the markup in JSX, the CSS in the component's stylesheet, and run the script in a `useEffect` with cleanup (cancel `requestAnimationFrame`, remove event listeners).
3. Scope it: the demo fills the whole viewport (`html, body` rules, `position: fixed`, `innerWidth`). If the user wants it inside a section, size it to that container instead (use the container's `getBoundingClientRect()` and a `ResizeObserver`), and prefix CSS class names to avoid collisions.
4. Keep the auto-demo behavior only if the user wants motion without interaction; otherwise remove it (scripts that animate on their own until a pointer event, or toggle a `.demo` class).
5. Respect `prefers-reduced-motion` and keep `devicePixelRatio` handling for sharp canvases. A canvas needs both its pixel size (`width`/`height` attributes, times devicePixelRatio) and a CSS size (for example `width:100%;height:100%`), or it will look cropped on high-density screens.
6. If the code loads Google Fonts, keep the `<link>` tags (or self-host the same font files, which are under the SIL Open Font License).

## Customize

- `scale values`: strength of the squash
- `delay step`: .07s between letters
- `animation duration`: rest time between wobbles

## Code

```html
<h1><span class="l" style="--i:0">S</span><span class="l" style="--i:1">q</span><span class="l" style="--i:2">u</span><span class="l" style="--i:3">i</span><span class="l" style="--i:4">s</span><span class="l" style="--i:5">h</span><span class="l" style="--i:6">y</span></h1>
<style>
html,body{margin:0;height:100%;overflow:hidden;display:grid;place-items:center;background:#fff1f6;color:#ff5c8a;font-family:-apple-system,BlinkMacSystemFont,system-ui,sans-serif}
h1{margin:0;font-size:12vmin;letter-spacing:-.045em;font-weight:700;text-align:center}h1{font-size:18vmin;font-weight:800;color:#ff5c8a}.l{display:inline-block;transform-origin:50% 100%;animation:j 3.2s infinite;animation-delay:calc(var(--i)*.07s)}@keyframes j{0%,40%,100%{transform:none}8%{transform:scale(1.18,.82)}16%{transform:scale(.88,1.14) translateY(-.08em)}24%{transform:scale(1.06,.95)}32%{transform:scale(.98,1.02)}}
@media (prefers-reduced-motion:reduce){*,*::before,*::after{animation:none!important;transition:none!important}}
</style>
```
