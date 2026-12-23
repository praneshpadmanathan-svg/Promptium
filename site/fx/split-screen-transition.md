# Split Screen Transition (Buttons & Hover)

> Two half-screen panels slide in from opposite ends, one from above and one from below, meet in the middle with the house name split across them, then carry on out.

Source: https://promptium-jet.vercel.app/fx/split-screen-transition.md · Live demo: https://promptium-jet.vercel.app/fx/run.html#split-screen-transition · Library: https://promptium-jet.vercel.app

Tags: page-transition, waapi, split, navigation

License: MIT (free for personal and commercial use). See https://promptium-jet.vercel.app/legal.html

## Instructions for the AI implementing this

1. The code below is a complete, working HTML snippet with no libraries (the Fonts effects only load Google Fonts). Recreate the same visual effect in the user's project.
2. Adapt it to the user's stack (plain HTML, React, Vue, Svelte, Next.js, etc.). In React, put the markup in JSX, the CSS in the component's stylesheet, and run the script in a `useEffect` with cleanup (cancel `requestAnimationFrame`, remove event listeners).
3. Scope it: the demo fills the whole viewport (`html, body` rules, `position: fixed`, `innerWidth`). If the user wants it inside a section, size it to that container instead (use the container's `getBoundingClientRect()` and a `ResizeObserver`), and prefix CSS class names to avoid collisions.
4. Keep the auto-demo behavior only if the user wants motion without interaction; otherwise remove it (scripts that animate on their own until a pointer event, or toggle a `.demo` class).
5. Respect `prefers-reduced-motion` and keep `devicePixelRatio` handling for sharp canvases. A canvas needs both its pixel size (`width`/`height` attributes, times devicePixelRatio) and a CSS size (for example `width:100%;height:100%`), or it will look cropped on high-density screens.
6. If the code loads Google Fonts, keep the `<link>` tags (or self-host the same font files, which are under the SIL Open Font License).

## Customize

- `1700 (ms)`: transition length
- `.4 / .6`: how long the panels meet
- `Mai / son`: the word split across the seam

## Code

```html
<section class="pg on" style="--b:#f3eee4;--f:#1b1814"><small>Chapter I</small><h1>The Atelier</h1><button class="go">Enter the salon →</button></section><section class="pg" style="--b:#0c1424;--f:#e7d3a8"><small>Chapter II</small><h1>The Salon</h1><button class="go">Return to the atelier ←</button></section><div class="sp l"><span>Mai</span></div><div class="sp r"><span>son</span></div>
<style>
html,body{margin:0;height:100%;overflow:hidden;display:grid;place-items:center;background:#0b0b0d;color:#f5f5f7;font-family:-apple-system,BlinkMacSystemFont,system-ui,sans-serif}
.pg{position:fixed;inset:0;display:grid;place-content:center;justify-items:center;gap:3vmin;background:var(--b);color:var(--f);visibility:hidden;text-align:center}.pg.on{visibility:visible}.pg small{font-size:11px;letter-spacing:.4em;text-transform:uppercase;opacity:.7}.pg h1{margin:0;font:400 12vmin/1 Georgia,serif}.pg.on h1{animation:pin 1.1s cubic-bezier(.2,.8,.2,1) .15s both}@keyframes pin{from{opacity:0;transform:translateY(24px)}}.go{margin-top:2vmin;background:none;border:0;border-bottom:1px solid currentColor;color:inherit;font:500 11px system-ui;letter-spacing:.3em;text-transform:uppercase;padding:8px 0;cursor:pointer}.sp{position:fixed;top:0;bottom:0;width:50%;z-index:5;display:flex;align-items:center;overflow:hidden;will-change:transform}.sp.l{left:0;background:#1b1814;transform:translateY(-100%);justify-content:flex-end}.sp.r{right:0;background:#c9a96e;transform:translateY(100%);justify-content:flex-start}.sp span{font:400 7vmin Georgia,serif;letter-spacing:.2em;text-transform:uppercase}.sp.l span{color:#c9a96e;padding-right:.1em}.sp.r span{color:#1b1814}
@media (prefers-reduced-motion:reduce){*,*::before,*::after{animation:none!important;transition:none!important}}
</style>
<script>
const RM=matchMedia('(prefers-reduced-motion: reduce)').matches;
const pg=[...document.querySelectorAll('.pg')];let cur=0,busy=false;function swap(){pg[cur].classList.remove('on');cur=1-cur;pg[cur].classList.add('on')}
const L2=document.querySelector('.sp.l'),R2=document.querySelector('.sp.r');
function go(){if(busy)return;busy=true;if(RM){swap();busy=false;return}[[L2,-1],[R2,1]].forEach(([e,s])=>{e.getAnimations().forEach(a=>a.cancel());e.animate([{transform:`translateY(${s*100}%)`},{transform:'translateY(0)',offset:.4},{transform:'translateY(0)',offset:.6},{transform:`translateY(${-s*100}%)`}],{duration:1700,easing:'cubic-bezier(.77,0,.18,1)',fill:'both'})});setTimeout(swap,850);setTimeout(()=>busy=false,1800)}
const it=setInterval(()=>go(),3400);document.querySelectorAll('.go').forEach(b=>b.addEventListener('click',e=>{e.stopPropagation();clearInterval(it);go()}));addEventListener('pointermove',()=>clearInterval(it),{once:true});
</script>
```
