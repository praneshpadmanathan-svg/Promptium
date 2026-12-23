# Letterpress Impression (Text)

> An invitation card is struck by an unseen press: the card dips, navy ink bites into the paper with a crisp debossed edge, and the details settle.

Source: https://promptium-jet.vercel.app/fx/letterpress-impression.md · Live demo: https://promptium-jet.vercel.app/fx/run.html#letterpress-impression · Library: https://promptium-jet.vercel.app

Tags: text, paper, print, css-only, invitation

License: MIT (free for personal and commercial use). See https://promptium-jet.vercel.app/legal.html

## Instructions for the AI implementing this

1. The code below is a complete, working HTML snippet with no libraries (the Fonts effects only load Google Fonts). Recreate the same visual effect in the user's project.
2. Adapt it to the user's stack (plain HTML, React, Vue, Svelte, Next.js, etc.). In React, put the markup in JSX, the CSS in the component's stylesheet, and run the script in a `useEffect` with cleanup (cancel `requestAnimationFrame`, remove event listeners).
3. Scope it: the demo fills the whole viewport (`html, body` rules, `position: fixed`, `innerWidth`). If the user wants it inside a section, size it to that container instead (use the container's `getBoundingClientRect()` and a `ResizeObserver`), and prefix CSS class names to avoid collisions.
4. Keep the auto-demo behavior only if the user wants motion without interaction; otherwise remove it (scripts that animate on their own until a pointer event, or toggle a `.demo` class).
5. Respect `prefers-reduced-motion` and keep `devicePixelRatio` handling for sharp canvases. A canvas needs both its pixel size (`width`/`height` attributes, times devicePixelRatio) and a CSS size (for example `width:100%;height:100%`), or it will look cropped on high-density screens.
6. If the code loads Google Fonts, keep the `<link>` tags (or self-host the same font files, which are under the SIL Open Font License).

## Customize

- `ink color`: #1d2a44
- `18% keyframe`: moment of impact
- `text-shadow`: depth of the deboss

## Code

```html
<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin><link href="https://fonts.googleapis.com/css2?family=Libre+Caslon+Display&family=Jost:wght@400&display=swap" rel="stylesheet">

<div class="card"><svg aria-hidden="true"><filter id="pf"><feTurbulence type="fractalNoise" baseFrequency=".9" numOctaves="2"/><feColorMatrix values="0 0 0 0 .4 0 0 0 0 .36 0 0 0 0 .3 0 0 0 .08 0"/></filter><rect width="100%" height="100%" filter="url(#pf)"/></svg><small>With compliments</small><h1>Evening at Eight</h1><p>Cocktails &middot; The Orangery &middot; Black tie</p></div>
<style>
html,body{margin:0;height:100%;overflow:hidden;display:grid;place-items:center;background:#d9cfbf;color:#1d2a44;font-family:-apple-system,BlinkMacSystemFont,system-ui,sans-serif}
.card{position:relative;width:min(80vw,86vmin);padding:8vmin 5vmin;box-sizing:border-box;text-align:center;background:#f6f1e7;border-radius:.6vmin;box-shadow:0 1px 0 #fff inset,0 20px 40px #3b2f1f40,0 2px 6px #3b2f1f30;animation:c 5s cubic-bezier(.2,.8,.2,1) infinite}
.card svg{position:absolute;inset:0;width:100%;height:100%;border-radius:inherit;pointer-events:none}
small,p{display:block;font:400 1.7vmin 'Jost',sans-serif;letter-spacing:.4em;padding-left:.4em;text-transform:uppercase;color:#6b7184}
h1{margin:2.6vmin 0;font:400 10vmin/1 'Libre Caslon Display',serif;color:#1d2a44;text-shadow:0 1px 0 #ffffffd0,0 -1px 0 #00000026;animation:i 5s cubic-bezier(.2,.8,.2,1) infinite}
p{margin:0;animation:d 5s ease infinite}
small{animation:d 5s ease infinite}
@keyframes c{0%,14%{transform:none;box-shadow:0 1px 0 #fff inset,0 20px 40px #3b2f1f40,0 2px 6px #3b2f1f30}18%{transform:translateY(.4vmin) scale(.996);box-shadow:0 1px 0 #fff inset,0 8px 16px #3b2f1f40,0 1px 2px #3b2f1f30}30%,100%{transform:none;box-shadow:0 1px 0 #fff inset,0 20px 40px #3b2f1f40,0 2px 6px #3b2f1f30}}
@keyframes i{0%,12%{opacity:0;transform:scale(1.07);filter:blur(3px);text-shadow:none}18%{opacity:1;transform:scale(.995);filter:blur(0)}26%,86%{opacity:1;transform:none;text-shadow:0 1px 0 #ffffffd0,0 -1px 0 #00000026}100%{opacity:0}}
@keyframes d{0%,18%{opacity:0;transform:translateY(4px)}34%,86%{opacity:1;transform:none}100%{opacity:0}}
@media (prefers-reduced-motion:reduce){*,*::before,*::after{animation:none!important;transition:none!important}}
</style>
```
