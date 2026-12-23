# Gilded Fill (Text)

> A hairline gold outline of a Bodoni word fills with molten gold from the bottom up, a bright meniscus riding the surface, then drains away.

Source: https://promptium-jet.vercel.app/fx/gilded-fill.md · Live demo: https://promptium-jet.vercel.app/fx/run.html#gilded-fill · Library: https://promptium-jet.vercel.app

Tags: text, gold, outline, fill, css-only

License: MIT (free for personal and commercial use). See https://promptium-jet.vercel.app/legal.html

## Instructions for the AI implementing this

1. The code below is a complete, working HTML snippet with no libraries (the Fonts effects only load Google Fonts). Recreate the same visual effect in the user's project.
2. Adapt it to the user's stack (plain HTML, React, Vue, Svelte, Next.js, etc.). In React, put the markup in JSX, the CSS in the component's stylesheet, and run the script in a `useEffect` with cleanup (cancel `requestAnimationFrame`, remove event listeners).
3. Scope it: the demo fills the whole viewport (`html, body` rules, `position: fixed`, `innerWidth`). If the user wants it inside a section, size it to that container instead (use the container's `getBoundingClientRect()` and a `ResizeObserver`), and prefix CSS class names to avoid collisions.
4. Keep the auto-demo behavior only if the user wants motion without interaction; otherwise remove it (scripts that animate on their own until a pointer event, or toggle a `.demo` class).
5. Respect `prefers-reduced-motion` and keep `devicePixelRatio` handling for sharp canvases. A canvas needs both its pixel size (`width`/`height` attributes, times devicePixelRatio) and a CSS size (for example `width:100%;height:100%`), or it will look cropped on high-density screens.
6. If the code loads Google Fonts, keep the `<link>` tags (or self-host the same font files, which are under the SIL Open Font License).

## Customize

- `--h keyframes`: fill level over time
- `-webkit-text-stroke`: outline width and color
- `gradient stops`: gold tones of the fill

## Code

```html
<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin><link href="https://fonts.googleapis.com/css2?family=Bodoni+Moda:wght@800&family=Jost:wght@400&display=swap" rel="stylesheet">

<div class="w"><h1>Aurum</h1><p><span>N&deg; 01 / 50</span><span>Gilt edition</span></p></div>
<style>
html,body{margin:0;height:100%;overflow:hidden;display:grid;place-items:center;background:#0b0a09;color:#f2ede4;font-family:-apple-system,BlinkMacSystemFont,system-ui,sans-serif}
@property --h{syntax:'<percentage>';inherits:false;initial-value:100%}
.w{text-align:center}
h1{margin:0;padding:0 .04em;font:800 23vmin/1.05 'Bodoni Moda',serif;letter-spacing:-.01em;-webkit-text-stroke:1.2px #c9a96e;color:transparent;--h:100%;background:linear-gradient(to top,#7d5c26,#c9a35e calc(var(--h)*.5),#f6e5bb var(--h),#fffaf0 var(--h),#fffaf0 calc(var(--h) + .8%),transparent calc(var(--h) + .8%));-webkit-background-clip:text;background-clip:text;animation:f 6.5s cubic-bezier(.65,0,.35,1) infinite}
p{display:flex;justify-content:space-between;width:60vmin;margin:2.6vmin auto 0;padding-top:1.6vmin;border-top:1px solid #c9a96e40;font:400 1.6vmin 'Jost',sans-serif;letter-spacing:.38em;text-transform:uppercase;color:#a8946c}
@keyframes f{0%{--h:0%}45%,80%{--h:102%}100%{--h:0%}}
@media (prefers-reduced-motion:reduce){*,*::before,*::after{animation:none!important;transition:none!important}}
</style>
```
