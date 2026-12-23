# Serif Procession (Text)

> Two slow bands of type glide past in opposite directions: large Garamond words alternating roman and italic, and a fine tracked caption line.

Source: https://promptium-jet.vercel.app/fx/serif-procession.md · Live demo: https://promptium-jet.vercel.app/fx/run.html#serif-procession · Library: https://promptium-jet.vercel.app

Tags: text, marquee, serif, css-only, editorial

License: MIT (free for personal and commercial use). See https://promptium-jet.vercel.app/legal.html

## Instructions for the AI implementing this

1. The code below is a complete, working HTML snippet with no libraries (the Fonts effects only load Google Fonts). Recreate the same visual effect in the user's project.
2. Adapt it to the user's stack (plain HTML, React, Vue, Svelte, Next.js, etc.). In React, put the markup in JSX, the CSS in the component's stylesheet, and run the script in a `useEffect` with cleanup (cancel `requestAnimationFrame`, remove event listeners).
3. Scope it: the demo fills the whole viewport (`html, body` rules, `position: fixed`, `innerWidth`). If the user wants it inside a section, size it to that container instead (use the container's `getBoundingClientRect()` and a `ResizeObserver`), and prefix CSS class names to avoid collisions.
4. Keep the auto-demo behavior only if the user wants motion without interaction; otherwise remove it (scripts that animate on their own until a pointer event, or toggle a `.demo` class).
5. Respect `prefers-reduced-motion` and keep `devicePixelRatio` handling for sharp canvases. A canvas needs both its pixel size (`width`/`height` attributes, times devicePixelRatio) and a CSS size (for example `width:100%;height:100%`), or it will look cropped on high-density screens.
6. If the code loads Google Fonts, keep the `<link>` tags (or self-host the same font files, which are under the SIL Open Font License).

## Customize

- `R1 / R2`: word lists; each row repeats its list so it loops seamlessly
- `70s / 50s`: row speeds
- `mask`: edge fade width

## Code

```html
<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin><link href="https://fonts.googleapis.com/css2?family=Cormorant+Garamond:ital,wght@0,300;1,300&family=Jost:wght@300&display=swap" rel="stylesheet">

<div class="wrap"><div class="row r1"><div class="tr"><span>Lumi&egrave;re</span><i>&#10022;</i><em>Velours</em><i>&#10022;</i><span>Ambre</span><i>&#10022;</i><em>Silence</em><i>&#10022;</i><span>Rivi&egrave;re</span><i>&#10022;</i><em>Opaline</em><i>&#10022;</i><span>Lumi&egrave;re</span><i>&#10022;</i><em>Velours</em><i>&#10022;</i><span>Ambre</span><i>&#10022;</i><em>Silence</em><i>&#10022;</i><span>Rivi&egrave;re</span><i>&#10022;</i><em>Opaline</em><i>&#10022;</i></div></div><div class="row r2"><div class="tr"><span>Made by hand</span><i>&mdash;</i><span>Since the first light</span><i>&mdash;</i><span>By appointment only</span><i>&mdash;</i><span>Paris &middot; Kyoto &middot; Geneva</span><i>&mdash;</i><span>Made by hand</span><i>&mdash;</i><span>Since the first light</span><i>&mdash;</i><span>By appointment only</span><i>&mdash;</i><span>Paris &middot; Kyoto &middot; Geneva</span><i>&mdash;</i><span>Made by hand</span><i>&mdash;</i><span>Since the first light</span><i>&mdash;</i><span>By appointment only</span><i>&mdash;</i><span>Paris &middot; Kyoto &middot; Geneva</span><i>&mdash;</i></div></div></div>
<style>
html,body{margin:0;height:100%;overflow:hidden;display:grid;place-items:center;background:#0c0b0a;color:#f2ede4;font-family:-apple-system,BlinkMacSystemFont,system-ui,sans-serif}
.wrap{width:100%;display:grid;-webkit-mask:linear-gradient(90deg,#0000,#000 16%,#000 84%,#0000);mask:linear-gradient(90deg,#0000,#000 16%,#000 84%,#0000)}
.row{overflow:hidden;border-top:1px solid #c9a96e33;padding:2.4vmin 0}
.row:last-child{border-bottom:1px solid #c9a96e33}
.tr{display:flex;width:max-content;align-items:center;gap:5vmin;animation:m 70s linear infinite}
.r1 .tr{font:300 12vmin/1.05 'Cormorant Garamond',serif;color:#efe6d6}
.r1 em{font-style:italic;color:#d6b98c}
.r1 i{font-style:normal;font-size:.3em;color:#c9a96e}
.r2 .tr{gap:3vmin;font:300 2.2vmin 'Jost',sans-serif;letter-spacing:.5em;text-transform:uppercase;color:#a89a80;animation-direction:reverse;animation-duration:50s}
.r2 i{font-style:normal;color:#c9a96e66}
@keyframes m{to{transform:translateX(-50%)}}
@media (prefers-reduced-motion:reduce){*,*::before,*::after{animation:none!important;transition:none!important}}
</style>
```
