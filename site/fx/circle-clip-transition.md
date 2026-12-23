# Circle Clip Transition (Buttons & Hover)

> The next page grows out of the exact point you click as an expanding circle, with a thin gold ring rippling out ahead of it.

Source: https://promptium-jet.vercel.app/fx/circle-clip-transition.md · Live demo: https://promptium-jet.vercel.app/fx/run.html#circle-clip-transition · Library: https://promptium-jet.vercel.app

Tags: page-transition, clip-path, waapi, click

License: MIT (free for personal and commercial use). See https://promptium-jet.vercel.app/legal.html

## Instructions for the AI implementing this

1. The code below is a complete, working HTML snippet with no libraries (the Fonts effects only load Google Fonts). Recreate the same visual effect in the user's project.
2. Adapt it to the user's stack (plain HTML, React, Vue, Svelte, Next.js, etc.). In React, put the markup in JSX, the CSS in the component's stylesheet, and run the script in a `useEffect` with cleanup (cancel `requestAnimationFrame`, remove event listeners).
3. Scope it: the demo fills the whole viewport (`html, body` rules, `position: fixed`, `innerWidth`). If the user wants it inside a section, size it to that container instead (use the container's `getBoundingClientRect()` and a `ResizeObserver`), and prefix CSS class names to avoid collisions.
4. Keep the auto-demo behavior only if the user wants motion without interaction; otherwise remove it (scripts that animate on their own until a pointer event, or toggle a `.demo` class).
5. Respect `prefers-reduced-motion` and keep `devicePixelRatio` handling for sharp canvases. A canvas needs both its pixel size (`width`/`height` attributes, times devicePixelRatio) and a CSS size (for example `width:100%;height:100%`), or it will look cropped on high-density screens.
6. If the code loads Google Fonts, keep the `<link>` tags (or self-host the same font files, which are under the SIL Open Font License).

## Customize

- `1100 (ms)`: reveal duration
- `cubic-bezier(.7,0,.2,1)`: reveal easing
- `ring`: the gold ripple ahead of the circle

## Code

```html
<section class="pg on" style="--b:#f3eee4;--f:#1b1814"><small>Chapter I</small><h1>The Atelier</h1><button class="go">Enter the salon →</button></section><section class="pg" style="--b:#0c1424;--f:#e7d3a8"><small>Chapter II</small><h1>The Salon</h1><button class="go">Return to the atelier ←</button></section><i class="rg" id="rg"></i>
<style>
html,body{margin:0;height:100%;overflow:hidden;display:grid;place-items:center;background:#0b0b0d;color:#f5f5f7;font-family:-apple-system,BlinkMacSystemFont,system-ui,sans-serif}
.pg{position:fixed;inset:0;display:grid;place-content:center;justify-items:center;gap:3vmin;background:var(--b);color:var(--f);visibility:hidden;text-align:center}.pg.on{visibility:visible}.pg small{font-size:11px;letter-spacing:.4em;text-transform:uppercase;opacity:.7}.pg h1{margin:0;font:400 12vmin/1 Georgia,serif}.pg.on h1{animation:pin 1.1s cubic-bezier(.2,.8,.2,1) .15s both}@keyframes pin{from{opacity:0;transform:translateY(24px)}}.go{margin-top:2vmin;background:none;border:0;border-bottom:1px solid currentColor;color:inherit;font:500 11px system-ui;letter-spacing:.3em;text-transform:uppercase;padding:8px 0;cursor:pointer}.rg{position:fixed;left:0;top:0;width:220px;height:220px;border-radius:50%;border:1px solid #c9a96e;transform:translate(-50%,-50%) scale(0);pointer-events:none;z-index:4}
@media (prefers-reduced-motion:reduce){*,*::before,*::after{animation:none!important;transition:none!important}}
</style>
<script>
const RM=matchMedia('(prefers-reduced-motion: reduce)').matches;
const pg=[...document.querySelectorAll('.pg')];let cur=0,busy=false;const rg=document.getElementById('rg');function swap(){pg[cur].classList.remove('on');cur=1-cur;pg[cur].classList.add('on')}
function go(px=innerWidth/2,py=innerHeight/2){if(busy)return;busy=true;const a=pg[cur],b=pg[1-cur],r=Math.hypot(Math.max(px,innerWidth-px),Math.max(py,innerHeight-py));b.style.zIndex=2;a.style.zIndex=1;b.classList.add('on');
 rg.style.left=px+'px';rg.style.top=py+'px';rg.animate([{transform:'translate(-50%,-50%) scale(0)',opacity:1},{transform:'translate(-50%,-50%) scale(1.4)',opacity:0}],{duration:900,easing:'cubic-bezier(.2,.8,.2,1)'});
 const an=b.animate([{clipPath:`circle(0px at ${px}px ${py}px)`},{clipPath:`circle(${r}px at ${px}px ${py}px)`}],{duration:RM?1:1100,easing:'cubic-bezier(.7,0,.2,1)'});an.onfinish=()=>{a.classList.remove('on');cur=1-cur;busy=false}}
addEventListener('click',e=>{clearInterval(it);go(e.clientX,e.clientY)});const it=setInterval(()=>go(innerWidth*(.2+Math.random()*.6),innerHeight*(.25+Math.random()*.5)),3000);addEventListener('pointermove',()=>clearInterval(it),{once:true});
</script>
```
