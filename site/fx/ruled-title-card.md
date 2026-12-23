# Ruled Title Card (Text)

> A centered title card where gold hairlines grow outward from small diamonds above and below a Garamond title with an italic accent.

Source: https://promptium-jet.vercel.app/fx/ruled-title-card.md · Live demo: https://promptium-jet.vercel.app/fx/run.html#ruled-title-card · Library: https://promptium-jet.vercel.app

Tags: text, title, rules, editorial, css-only

License: MIT (free for personal and commercial use). See https://promptium-jet.vercel.app/legal.html

## Instructions for the AI implementing this

1. The code below is a complete, working HTML snippet with no libraries (the Fonts effects only load Google Fonts). Recreate the same visual effect in the user's project.
2. Adapt it to the user's stack (plain HTML, React, Vue, Svelte, Next.js, etc.). In React, put the markup in JSX, the CSS in the component's stylesheet, and run the script in a `useEffect` with cleanup (cancel `requestAnimationFrame`, remove event listeners).
3. Scope it: the demo fills the whole viewport (`html, body` rules, `position: fixed`, `innerWidth`). If the user wants it inside a section, size it to that container instead (use the container's `getBoundingClientRect()` and a `ResizeObserver`), and prefix CSS class names to avoid collisions.
4. Keep the auto-demo behavior only if the user wants motion without interaction; otherwise remove it (scripts that animate on their own until a pointer event, or toggle a `.demo` class).
5. Respect `prefers-reduced-motion` and keep `devicePixelRatio` handling for sharp canvases. A canvas needs both its pixel size (`width`/`height` attributes, times devicePixelRatio) and a CSS size (for example `width:100%;height:100%`), or it will look cropped on high-density screens.
6. If the code loads Google Fonts, keep the `<link>` tags (or self-host the same font files, which are under the SIL Open Font License).

## Customize

- `title`: text of the <h1>; <em> for the accent
- `#9c7a3c`: rule and diamond color
- `7s`: cycle length

## Code

```html
<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin><link href="https://fonts.googleapis.com/css2?family=Cormorant+Garamond:ital,wght@0,300;1,300&family=Jost:wght@400&display=swap" rel="stylesheet">

<div class="c"><small class="n">N&deg; 07</small><div class="r"><i></i><b></b><i></i></div><h1>The <em>Quiet</em> Hour</h1><div class="r"><i></i><b></b><i></i></div><p>An evening edition &middot; Autumn</p></div>
<style>
html,body{margin:0;height:100%;overflow:hidden;display:grid;place-items:center;background:#f4efe6;color:#1d1913;font-family:-apple-system,BlinkMacSystemFont,system-ui,sans-serif}
.c{display:grid;justify-items:center;gap:3vmin;text-align:center}
.n{font:400 1.7vmin 'Jost',sans-serif;letter-spacing:.4em;padding-left:.4em;color:#9c7a3c;animation:fd 7s ease infinite backwards}
.r{display:flex;align-items:center;gap:1.6vmin;width:min(64vmin,80vw)}
.r i{flex:1;height:1px;background:#9c7a3c;transform-origin:right;animation:ln 7s cubic-bezier(.77,0,.18,1) infinite backwards}
.r i+b+i{transform-origin:left}
.r b{width:1.1vmin;height:1.1vmin;background:#9c7a3c;transform:rotate(45deg);animation:dm 7s cubic-bezier(.34,1.56,.64,1) infinite backwards}
h1{margin:0;font:300 10vmin/1 'Cormorant Garamond',serif;letter-spacing:.01em;animation:tt 7s cubic-bezier(.16,1,.3,1) infinite backwards .2s}
h1 em{color:#7a2e2e}
p{margin:0;font:400 1.7vmin 'Jost',sans-serif;letter-spacing:.42em;padding-left:.42em;text-transform:uppercase;color:#7d7466;animation:fd 7s ease infinite backwards .5s}
@keyframes ln{0%,6%{transform:scaleX(0)}30%,82%{transform:scaleX(1)}96%,100%{transform:scaleX(0)}}
@keyframes dm{0%{transform:rotate(-45deg) scale(0)}10%,84%{transform:rotate(45deg) scale(1)}96%,100%{transform:rotate(135deg) scale(0)}}
@keyframes tt{0%,8%{opacity:0;letter-spacing:.14em;filter:blur(6px)}34%,82%{opacity:1;letter-spacing:.01em;filter:blur(0)}96%,100%{opacity:0}}
@keyframes fd{0%,12%{opacity:0}34%,82%{opacity:1}96%,100%{opacity:0}}
@media (prefers-reduced-motion:reduce){*,*::before,*::after{animation:none!important;transition:none!important}}
</style>
```
