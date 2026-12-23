# Mirror Reflection (Text)

> A softly floating headline with a blurred reflection that fades into a glossy floor line.

Source: https://promptium-jet.vercel.app/fx/mirror-text.md · Live demo: https://promptium-jet.vercel.app/fx/run.html#mirror-text · Library: https://promptium-jet.vercel.app

Tags: text, reflection, css-only

License: MIT (free for personal and commercial use). See https://promptium-jet.vercel.app/legal.html

## Instructions for the AI implementing this

1. The code below is a complete, working HTML snippet with no libraries (the Fonts effects only load Google Fonts). Recreate the same visual effect in the user's project.
2. Adapt it to the user's stack (plain HTML, React, Vue, Svelte, Next.js, etc.). In React, put the markup in JSX, the CSS in the component's stylesheet, and run the script in a `useEffect` with cleanup (cancel `requestAnimationFrame`, remove event listeners).
3. Scope it: the demo fills the whole viewport (`html, body` rules, `position: fixed`, `innerWidth`). If the user wants it inside a section, size it to that container instead (use the container's `getBoundingClientRect()` and a `ResizeObserver`), and prefix CSS class names to avoid collisions.
4. Keep the auto-demo behavior only if the user wants motion without interaction; otherwise remove it (scripts that animate on their own until a pointer event, or toggle a `.demo` class).
5. Respect `prefers-reduced-motion` and keep `devicePixelRatio` handling for sharp canvases. A canvas needs both its pixel size (`width`/`height` attributes, times devicePixelRatio) and a CSS size (for example `width:100%;height:100%`), or it will look cropped on high-density screens.
6. If the code loads Google Fonts, keep the `<link>` tags (or self-host the same font files, which are under the SIL Open Font License).

## Customize

- `opacity`: reflection strength
- `mask stop`: how fast it fades
- `float distance`: -.06em in keyframes

## Code

```html
<div class="m"><h1>Reflect</h1><h1 class="ref" aria-hidden="true">Reflect</h1></div>
<style>
html,body{margin:0;height:100%;overflow:hidden;display:grid;place-items:center;background:radial-gradient(ellipse at 50% 40%,#23252e,#08090c 70%);color:#f5f5f7;font-family:-apple-system,BlinkMacSystemFont,system-ui,sans-serif}
.m{display:grid;justify-items:center}h1{margin:0;font-size:12vmin;letter-spacing:-.045em;font-weight:700;text-align:center}.m h1{grid-column:1;font-size:17vmin;font-weight:700;line-height:1;background:linear-gradient(180deg,#fff 30%,#9aa0ad);-webkit-background-clip:text;background-clip:text;color:transparent;animation:fl 6s cubic-bezier(.45,0,.55,1) infinite}.m .ref{opacity:.28;-webkit-mask:linear-gradient(to top,#000,transparent 70%);mask:linear-gradient(to top,#000,transparent 70%);filter:blur(1.5px);margin-top:.04em;animation-name:fr}.m::after{content:'';grid-row:2;grid-column:1;align-self:start;width:70vmin;height:1px;background:linear-gradient(90deg,transparent,#ffffff40,transparent)}@keyframes fl{0%,100%{transform:translateY(0)}50%{transform:translateY(-.06em)}}@keyframes fr{0%,100%{transform:scaleY(-1) translateY(0)}50%{transform:scaleY(-1) translateY(-.06em)}}
@media (prefers-reduced-motion:reduce){*,*::before,*::after{animation:none!important;transition:none!important}}
</style>
```
