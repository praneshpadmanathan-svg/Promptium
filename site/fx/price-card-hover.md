# Pricing Card (Buttons & Hover)

> A pricing card that scales up with a glowing ring when you hover, like the plan you should pick.

Source: https://promptium-jet.vercel.app/fx/price-card-hover.md · Live demo: https://promptium-jet.vercel.app/fx/run.html#price-card-hover · Library: https://promptium-jet.vercel.app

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
<div class="fx pc"><small>Pro</small><b>$12<span>/mo</span></b><ul><li>Unlimited projects</li><li>Priority support</li><li>Custom domains</li></ul><a>Choose Pro</a></div>
<style>
html,body{margin:0;height:100%;overflow:hidden;display:grid;place-items:center;background:#0b0b0d;color:#f5f5f7;font-family:-apple-system,BlinkMacSystemFont,system-ui,sans-serif}
.fx{font:600 17px/1 -apple-system,BlinkMacSystemFont,system-ui,sans-serif;padding:16px 30px;border-radius:980px;border:0;cursor:pointer;position:relative}.pc{width:min(72vw,260px);padding:26px;border-radius:24px;background:#141416;display:grid;gap:10px;cursor:default;transition:transform .4s cubic-bezier(.2,.8,.2,1),box-shadow .4s;box-shadow:0 0 0 1px #ffffff14}.pc small{color:#bf5af2;font-weight:600}.pc b{font-size:40px;letter-spacing:-.03em}.pc b span{font-size:15px;color:#8e8e93;font-weight:400}.pc ul{margin:0;padding:0;list-style:none;display:grid;gap:6px;font-weight:400;font-size:14px;color:#c7c7cc}.pc li::before{content:'\2713  ';color:#30d158}.pc a{margin-top:8px;text-align:center;padding:12px;border-radius:99px;background:#bf5af2;font-size:15px}.pc:hover,.pc.demo{transform:scale(1.04);box-shadow:0 0 0 2px #bf5af2,0 30px 60px #bf5af233}
@media (prefers-reduced-motion:reduce){*,*::before,*::after{animation:none!important;transition:none!important}}
</style>
<script>(()=>{const els=document.querySelectorAll('.fx');let on=false;const id=setInterval(()=>{on=!on;els.forEach(e=>e.classList.toggle('demo',on))},1400);addEventListener('pointermove',()=>{clearInterval(id);els.forEach(e=>e.classList.remove('demo'))},{once:true})})()</script>
```
