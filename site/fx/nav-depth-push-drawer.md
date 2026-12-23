# Depth Push Drawer (Navigation & Menus)

> Opening the menu pushes the whole page back into depth: it slides aside, shrinks, rounds its corners and turns slightly in 3D while the drawer's links cascade in from the left.

Source: https://promptium-jet.vercel.app/fx/nav-depth-push-drawer.md · Live demo: https://promptium-jet.vercel.app/fx/run.html#nav-depth-push-drawer · Library: https://promptium-jet.vercel.app

Tags: navigation, drawer, 3d, off-canvas, layout

License: MIT (free for personal and commercial use). See https://promptium-jet.vercel.app/legal.html

## Instructions for the AI implementing this

1. The code below is a complete, working HTML snippet with no libraries (the Fonts effects only load Google Fonts). Recreate the same visual effect in the user's project.
2. Adapt it to the user's stack (plain HTML, React, Vue, Svelte, Next.js, etc.). In React, put the markup in JSX, the CSS in the component's stylesheet, and run the script in a `useEffect` with cleanup (cancel `requestAnimationFrame`, remove event listeners).
3. Scope it: the demo fills the whole viewport (`html, body` rules, `position: fixed`, `innerWidth`). If the user wants it inside a section, size it to that container instead (use the container's `getBoundingClientRect()` and a `ResizeObserver`), and prefix CSS class names to avoid collisions.
4. Keep the auto-demo behavior only if the user wants motion without interaction; otherwise remove it (scripts that animate on their own until a pointer event, or toggle a `.demo` class).
5. Respect `prefers-reduced-motion` and keep `devicePixelRatio` handling for sharp canvases. A canvas needs both its pixel size (`width`/`height` attributes, times devicePixelRatio) and a CSS size (for example `width:100%;height:100%`), or it will look cropped on high-density screens.
6. If the code loads Google Fonts, keep the `<link>` tags (or self-host the same font files, which are under the SIL Open Font License).

## Customize

- `translateX(58vw) scale(.82) rotateY(-14deg)`: where the page moves to
- `perspective 1400px`: depth strength
- `link delays`: --i stagger

## Code

```html
<div class="stg" id="stg"><nav class="dr" aria-label="Menu" id="dr"><a href="#" style="--i:0" tabindex="-1">Kitchen<small>24</small></a><a href="#" style="--i:1" tabindex="-1">Living<small>18</small></a><a href="#" style="--i:2" tabindex="-1">Outdoor<small>9</small></a><a href="#" style="--i:3" tabindex="-1">Lighting<small>31</small></a><a href="#" style="--i:4" tabindex="-1">Journal<small></small></a><p>Free delivery on orders over 80.</p></nav><div class="pg" id="pg"><header><button class="mb" id="mb" aria-label="Open menu" aria-expanded="false" aria-controls="dr"><svg width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" aria-hidden="true"><path d="M4 7h16M4 12h10M4 17h16"/></svg></button><b>Hearth & Co.</b></header><h1>Objects for<br>slow mornings.</h1><div class="gr"><i></i><i></i><i></i></div></div></div>
<style>
html,body{margin:0;height:100%;overflow:hidden}
*,*::before,*::after{box-sizing:border-box}button,input,select,textarea{font:inherit;color:inherit}button{cursor:pointer}:focus-visible{outline:2px solid var(--ring,#8ab4ff);outline-offset:3px}.sr{position:absolute;width:1px;height:1px;overflow:hidden;clip:rect(0 0 0 0);white-space:nowrap}body{background:linear-gradient(135deg,#7a2e17,#3b1409);color:#eef0f6;font-family:-apple-system,BlinkMacSystemFont,'Segoe UI',system-ui,sans-serif;-webkit-font-smoothing:antialiased;margin:0}.stg{position:fixed;inset:0;perspective:1400px;overflow:hidden}.dr{position:absolute;left:0;top:0;bottom:0;width:62vw;max-width:340px;padding:12vh 8vw 0 9vw;display:flex;flex-direction:column;gap:6px}.dr a{font:600 clamp(22px,4.4vmin,34px)/1.3 -apple-system,BlinkMacSystemFont,'Segoe UI',system-ui,sans-serif;letter-spacing:-.03em;color:#fdf2e6;text-decoration:none;opacity:0;transform:translateX(-30px);transition:opacity .4s,transform .6s cubic-bezier(.2,.8,.2,1)}.dr a small{font-size:12px;color:#ffcf9f;margin-left:8px;vertical-align:middle}.open .dr a{opacity:1;transform:none;transition-delay:calc(.12s + var(--i)*.06s)}.dr a:hover,.dr a:focus-visible{color:#ffcf9f}.dr p{margin-top:auto;margin-bottom:8vh;font-size:12.5px;color:#f2c9a4;opacity:.7}.pg{position:absolute;inset:0;background:#fffaf4;color:#2b1d12;transform-origin:0 50%;transition:transform .7s cubic-bezier(.7,0,.2,1),border-radius .7s;overflow:hidden;box-shadow:0 40px 80px -20px #0008}.open .pg{transform:translateX(58vw) scale(.82) rotateY(-14deg);border-radius:28px;cursor:pointer}.pg header{display:flex;align-items:center;gap:14px;padding:20px 24px}.mb{width:44px;height:44px;border-radius:12px;border:1px solid #2b1d1222;background:#fff;display:grid;place-items:center}.pg h1{margin:0;padding:3vh 24px 1vh;font:700 9vmin/.95 -apple-system,BlinkMacSystemFont,'Segoe UI',system-ui,sans-serif;letter-spacing:-.05em}.pg .gr{display:grid;grid-template-columns:repeat(3,1fr);gap:12px;padding:18px 24px}.gr i{height:22vh;border-radius:18px;background:linear-gradient(160deg,#ffd9b3,#ffb38a)}.gr i:nth-child(2){background:linear-gradient(160deg,#e9d6ff,#c6a8ff)}.gr i:nth-child(3){background:linear-gradient(160deg,#c9f0e1,#8fdcc0)}
@media (prefers-reduced-motion:reduce){*{animation:none!important}}
</style>
<script>
const RM=matchMedia('(prefers-reduced-motion: reduce)').matches;let LIVE=true;const _stop=[];
function stopDemo(){if(!LIVE)return;LIVE=false;_stop.forEach(f=>f())}
['pointerdown','pointermove','keydown','wheel','touchstart'].forEach(t=>addEventListener(t,stopDemo,{once:true,passive:true,capture:true}));
function demo(fn,ms){const id=setInterval(()=>{if(LIVE)fn()},ms);_stop.push(()=>clearInterval(id));return id}
function later(fn,ms){const id=setTimeout(()=>{if(LIVE)fn()},ms);_stop.push(()=>clearTimeout(id));return id}
const clamp=(v,a,b)=>v<a?a:v>b?b:v,lerp=(a,b,k)=>a+(b-a)*k,$=(s,r=document)=>r.querySelector(s),$$=(s,r=document)=>[...r.querySelectorAll(s)];
const stg=$('#stg'),pg=$('#pg'),mb=$('#mb'),L=$$('#dr a');let o=false;
function set(v){o=v;stg.classList.toggle('open',v);mb.setAttribute('aria-expanded',v);L.forEach(a=>a.tabIndex=v?0:-1);if(v)later(()=>{},0)}
if(RM)pg.style.transition='none';mb.addEventListener('click',e=>{e.stopPropagation();set(!o)});pg.addEventListener('click',()=>{if(o)set(false)});addEventListener('keydown',e=>{if(e.key==='Escape')set(false)});
demo(()=>set(!o),2400);later(()=>set(true),600);
</script>
```
