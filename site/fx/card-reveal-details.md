# Reveal Card (Buttons & Hover)

> A product card that slides up a details panel with a button on hover.

Source: https://promptium-jet.vercel.app/fx/card-reveal-details.md · Live demo: https://promptium-jet.vercel.app/fx/run.html#card-reveal-details · Library: https://promptium-jet.vercel.app

Tags: css, hover, ui, button

License: MIT (free for personal and commercial use). See https://promptium-jet.vercel.app/legal.html

## Instructions for the AI implementing this

1. The code below is a complete, working HTML snippet with no libraries (the Fonts effects only load Google Fonts). Recreate the same visual effect in the user's project.
2. Adapt it to the user's stack (plain HTML, React, Vue, Svelte, Next.js, etc.). In React, put the markup in JSX, the CSS in the component's stylesheet, and run the script in a `useEffect` with cleanup (cancel `requestAnimationFrame`, remove event listeners).
3. Scope it: the demo fills the whole viewport (`html, body` rules, `position: fixed`, `innerWidth`). If the user wants it inside a section, size it to that container instead (use the container's `getBoundingClientRect()` and a `ResizeObserver`), and prefix CSS class names to avoid collisions.
4. Keep the auto-demo behavior only if the user wants motion without interaction; otherwise remove it (scripts that animate on their own until a pointer event, or toggle a `.demo` class).
5. Respect `prefers-reduced-motion` and keep `devicePixelRatio` handling for sharp canvases. A canvas needs both its pixel size (`width`/`height` attributes, times devicePixelRatio) and a CSS size (for example `width:100%;height:100%`), or it will look cropped on high-density screens.
6. If the code loads Google Fonts, keep the `<link>` tags (or self-host the same font files, which are under the SIL Open Font License).

## Customize

- `colors`: edit the hex values in the CSS
- `:hover,.demo`: the hover state; remove the demo script in production
- `transition`: timing and easing

## Code

```html
<div class="fx rc"><div class="top"></div><div class="pn"><b>Display 27</b><small>From $1,599</small><span>Learn more</span></div></div>
<style>
html,body{margin:0;height:100%;overflow:hidden;display:grid;place-items:center;background:#f5f5f7;color:#1d1d1f;font-family:-apple-system,BlinkMacSystemFont,system-ui,sans-serif}
.fx{font:600 17px/1 -apple-system,BlinkMacSystemFont,system-ui,sans-serif;padding:16px 30px;border-radius:980px;border:0;cursor:pointer;position:relative}.rc{width:min(70vw,260px);height:min(64vh,220px);padding:0;border-radius:22px;background:#fff;overflow:hidden;box-shadow:0 10px 30px #0002;color:#1d1d1f}.top{position:absolute;inset:0;background:radial-gradient(circle at 50% 40%,#e8e8ed,#c7c7cc)}.top::after{content:'';position:absolute;left:30%;right:30%;top:22%;bottom:38%;border-radius:6px;background:linear-gradient(135deg,#5e5ce6,#ff375f);box-shadow:0 0 0 4px #1d1d1f}.pn{position:absolute;left:0;right:0;bottom:0;padding:16px 18px;background:#ffffffee;backdrop-filter:blur(10px);display:grid;gap:4px;transform:translateY(40px);transition:transform .45s cubic-bezier(.2,.8,.2,1)}.pn small{color:#86868b;font-weight:400}.pn span{color:#0071e3;font-weight:500;opacity:0;transition:opacity .3s}.rc:hover .pn,.rc.demo .pn{transform:none}.rc:hover span,.rc.demo span{opacity:1}
@media (prefers-reduced-motion:reduce){*,*::before,*::after{animation:none!important;transition:none!important}}
</style>
<script>(()=>{const els=document.querySelectorAll('.fx');let on=false;const id=setInterval(()=>{on=!on;els.forEach(e=>e.classList.toggle('demo',on))},1400);addEventListener('pointermove',()=>{clearInterval(id);els.forEach(e=>e.classList.remove('demo'))},{once:true})})()</script>
```
