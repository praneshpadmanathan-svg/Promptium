# Spaced Capitals Settle (Text)

> Wide-tracked Roman capitals drift in blurred and far apart, then tighten into a perfectly centered title over a gold hairline.

Source: https://promptium-jet.vercel.app/fx/spaced-caps-settle.md · Live demo: https://promptium-jet.vercel.app/fx/run.html#spaced-caps-settle · Library: https://promptium-jet.vercel.app

Tags: text, tracking, serif, css-only, luxury

License: MIT (free for personal and commercial use). See https://promptium-jet.vercel.app/legal.html

## Instructions for the AI implementing this

1. The code below is a complete, working HTML snippet with no libraries (the Fonts effects only load Google Fonts). Recreate the same visual effect in the user's project.
2. Adapt it to the user's stack (plain HTML, React, Vue, Svelte, Next.js, etc.). In React, put the markup in JSX, the CSS in the component's stylesheet, and run the script in a `useEffect` with cleanup (cancel `requestAnimationFrame`, remove event listeners).
3. Scope it: the demo fills the whole viewport (`html, body` rules, `position: fixed`, `innerWidth`). If the user wants it inside a section, size it to that container instead (use the container's `getBoundingClientRect()` and a `ResizeObserver`), and prefix CSS class names to avoid collisions.
4. Keep the auto-demo behavior only if the user wants motion without interaction; otherwise remove it (scripts that animate on their own until a pointer event, or toggle a `.demo` class).
5. Respect `prefers-reduced-motion` and keep `devicePixelRatio` handling for sharp canvases. A canvas needs both its pixel size (`width`/`height` attributes, times devicePixelRatio) and a CSS size (for example `width:100%;height:100%`), or it will look cropped on high-density screens.
6. If the code loads Google Fonts, keep the `<link>` tags (or self-host the same font files, which are under the SIL Open Font License).

## Customize

- `--t`: final letter-spacing (.22em)
- `0% --t`: how wide the letters start (.9em)
- `padding-left`: keeps tracked text optically centered

## Code

```html
<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin><link href="https://fonts.googleapis.com/css2?family=Cinzel:wght@500&family=Jost:wght@400&display=swap" rel="stylesheet">

<div class="w"><h1>Atelier du Soir</h1><i class="rl"></i><p>Fine timepieces &middot; Since the first hour</p></div>
<style>
html,body{margin:0;height:100%;overflow:hidden;display:grid;place-items:center;background:#0a0a0b;color:#f2ede4;font-family:-apple-system,BlinkMacSystemFont,system-ui,sans-serif}
@property --t{syntax:'<length>';inherits:false;initial-value:0px}
.w{text-align:center}
h1{margin:0;white-space:nowrap;font:500 7vmin/1 'Cinzel',serif;text-transform:uppercase;--t:.22em;letter-spacing:var(--t);padding-left:var(--t);animation:s 7s cubic-bezier(.16,1,.3,1) infinite backwards}
.rl{display:block;height:1px;width:42vmin;margin:4vmin auto;background:linear-gradient(90deg,transparent,#c9a96e,transparent);animation:r 7s cubic-bezier(.16,1,.3,1) infinite backwards .15s}
p{margin:0;font:400 1.8vmin 'Jost',sans-serif;letter-spacing:.5em;padding-left:.5em;text-transform:uppercase;color:#a89a80;animation:f 7s ease infinite backwards .4s}
@keyframes s{0%{--t:.9em;opacity:0;filter:blur(8px)}30%,80%{--t:.22em;opacity:1;filter:blur(0)}95%,100%{--t:.3em;opacity:0;filter:blur(4px)}}
@keyframes r{0%{transform:scaleX(0)}30%,80%{transform:scaleX(1)}95%,100%{transform:scaleX(0)}}
@keyframes f{0%,15%{opacity:0;transform:translateY(6px)}35%,80%{opacity:1;transform:none}95%,100%{opacity:0}}
@media (prefers-reduced-motion:reduce){*,*::before,*::after{animation:none!important;transition:none!important}}
</style>
```
