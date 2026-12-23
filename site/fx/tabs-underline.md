# Sliding Tabs (Buttons & Hover)

> Tabs with an underline that glides to the selected one.

Source: https://promptium-jet.vercel.app/fx/tabs-underline.md · Live demo: https://promptium-jet.vercel.app/fx/run.html#tabs-underline · Library: https://promptium-jet.vercel.app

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
<div class="fx tb"><button>Overview</button><button>Specs</button><button>Reviews</button><i></i></div>
<style>
html,body{margin:0;height:100%;overflow:hidden;display:grid;place-items:center;background:#f5f5f7;color:#1d1d1f;font-family:-apple-system,BlinkMacSystemFont,system-ui,sans-serif}
.fx{font:600 17px/1 -apple-system,BlinkMacSystemFont,system-ui,sans-serif;padding:16px 30px;border-radius:980px;border:0;cursor:pointer;position:relative}.tb{padding:0;background:none;display:flex;gap:28px;position:relative;border-bottom:1px solid #d2d2d7}.tb button{border:0;background:none;font:inherit;padding:12px 0;color:#86868b;cursor:pointer;transition:color .3s}.tb button.on{color:#1d1d1f}.tb i{position:absolute;bottom:-1px;height:2px;background:#1d1d1f;transition:left .4s cubic-bezier(.3,1.2,.5,1),width .4s}
@media (prefers-reduced-motion:reduce){*,*::before,*::after{animation:none!important;transition:none!important}}
</style>
<script>const bs=[...document.querySelectorAll('.tb button')],u=document.querySelector('.tb i');let k=0;function sel(i){k=i;bs.forEach((b,j)=>b.classList.toggle('on',j===i));u.style.left=bs[i].offsetLeft+'px';u.style.width=bs[i].offsetWidth+'px'}bs.forEach((b,i)=>b.onclick=()=>{clearInterval(it);sel(i)});sel(0);const it=setInterval(()=>sel((k+1)%3),1300);</script>
<script>(()=>{const els=document.querySelectorAll('.fx');let on=false;const id=setInterval(()=>{on=!on;els.forEach(e=>e.classList.toggle('demo',on))},1400);addEventListener('pointermove',()=>{clearInterval(id);els.forEach(e=>e.classList.remove('demo'))},{once:true})})()</script>
```
