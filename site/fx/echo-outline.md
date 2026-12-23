# Echo Outline (Text)

> Outlined copies of a solid word fan out diagonally behind it in a soft breathing rhythm.

Source: https://promptium-jet.vercel.app/fx/echo-outline.md · Live demo: https://promptium-jet.vercel.app/fx/run.html#echo-outline · Library: https://promptium-jet.vercel.app

Tags: text, outline, css-only, poster

License: MIT (free for personal and commercial use). See https://promptium-jet.vercel.app/legal.html

## Instructions for the AI implementing this

1. The code below is a complete, working HTML snippet with no libraries (the Fonts effects only load Google Fonts). Recreate the same visual effect in the user's project.
2. Adapt it to the user's stack (plain HTML, React, Vue, Svelte, Next.js, etc.). In React, put the markup in JSX, the CSS in the component's stylesheet, and run the script in a `useEffect` with cleanup (cancel `requestAnimationFrame`, remove event listeners).
3. Scope it: the demo fills the whole viewport (`html, body` rules, `position: fixed`, `innerWidth`). If the user wants it inside a section, size it to that container instead (use the container's `getBoundingClientRect()` and a `ResizeObserver`), and prefix CSS class names to avoid collisions.
4. Keep the auto-demo behavior only if the user wants motion without interaction; otherwise remove it (scripts that animate on their own until a pointer event, or toggle a `.demo` class).
5. Respect `prefers-reduced-motion` and keep `devicePixelRatio` handling for sharp canvases. A canvas needs both its pixel size (`width`/`height` attributes, times devicePixelRatio) and a CSS size (for example `width:100%;height:100%`), or it will look cropped on high-density screens.
6. If the code loads Google Fonts, keep the `<link>` tags (or self-host the same font files, which are under the SIL Open Font License).

## Customize

- `copies`: number of outline spans
- `offset`: .07em per copy
- `color`: #ff9f0a stroke and fill

## Code

```html
<div class="e"><span style="--i:5" aria-hidden="true">ECHO</span><span style="--i:4" aria-hidden="true">ECHO</span><span style="--i:3" aria-hidden="true">ECHO</span><span style="--i:2" aria-hidden="true">ECHO</span><span style="--i:1" aria-hidden="true">ECHO</span><span class="f">ECHO</span></div>
<style>
html,body{margin:0;height:100%;overflow:hidden;display:grid;place-items:center;background:#120c07;color:#f5f5f7;font-family:-apple-system,BlinkMacSystemFont,system-ui,sans-serif}
.e{display:grid;font-size:20vmin;font-weight:900;letter-spacing:-.02em;line-height:1}.e span{grid-area:1/1;color:transparent;-webkit-text-stroke:1.5px #ff9f0a;opacity:calc(1 - var(--i)*.17);animation:e 3.6s cubic-bezier(.45,0,.55,1) infinite;animation-delay:calc(var(--i)*.08s)}.e .f{color:#ff9f0a;-webkit-text-stroke:0;opacity:1;animation:none}@keyframes e{0%,100%{transform:none}50%{transform:translate(calc(var(--i)*.07em),calc(var(--i)*.07em))}}
@media (prefers-reduced-motion:reduce){*,*::before,*::after{animation:none!important;transition:none!important}}
</style>
```
