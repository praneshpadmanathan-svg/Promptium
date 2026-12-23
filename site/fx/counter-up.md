# Count Up (Text)

> A big number that counts up with an easing curve, for stats sections.

Source: https://promptium-jet.vercel.app/fx/counter-up.md · Live demo: https://promptium-jet.vercel.app/fx/run.html#counter-up · Library: https://promptium-jet.vercel.app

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
<div class="s"><b id="n">0</b><span>happy customers</span></div>
<style>
html,body{margin:0;height:100%;overflow:hidden;display:grid;place-items:center;background:#0b0b0d;color:#f5f5f7;font-family:-apple-system,BlinkMacSystemFont,system-ui,sans-serif}
.s{text-align:center}b{display:block;font-size:18vmin;letter-spacing:-.05em;font-variant-numeric:tabular-nums;background:linear-gradient(#fff,#8e8e93);-webkit-background-clip:text;background-clip:text;color:transparent}span{opacity:.6;font-size:3.5vmin}
@media (prefers-reduced-motion:reduce){*,*::before,*::after{animation:none!important;transition:none!important}}
</style>
<script>const n=document.getElementById('n'),TO=12480,D=1800;function run(){const t0=performance.now();(function s(t){const k=Math.min(1,(t-t0)/D),e=1-Math.pow(1-k,4);n.textContent=Math.round(TO*e).toLocaleString();if(k<1)requestAnimationFrame(s)})(t0)}run();setInterval(run,3500)</script>
```
