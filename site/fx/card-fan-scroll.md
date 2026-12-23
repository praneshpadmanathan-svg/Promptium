# Scroll Card Fan (Scroll)

> A pinned stack of cards fans out into an arc as you scroll down and gathers back together as you scroll up.

Source: https://promptium-jet.vercel.app/fx/card-fan-scroll.md · Live demo: https://promptium-jet.vercel.app/fx/run.html#card-fan-scroll · Library: https://promptium-jet.vercel.app

Tags: scroll, cards, sticky, js

License: MIT (free for personal and commercial use). See https://promptium-jet.vercel.app/legal.html

## Instructions for the AI implementing this

1. The code below is a complete, working HTML snippet with no libraries (the Fonts effects only load Google Fonts). Recreate the same visual effect in the user's project.
2. Adapt it to the user's stack (plain HTML, React, Vue, Svelte, Next.js, etc.). In React, put the markup in JSX, the CSS in the component's stylesheet, and run the script in a `useEffect` with cleanup (cancel `requestAnimationFrame`, remove event listeners).
3. Scope it: the demo fills the whole viewport (`html, body` rules, `position: fixed`, `innerWidth`). If the user wants it inside a section, size it to that container instead (use the container's `getBoundingClientRect()` and a `ResizeObserver`), and prefix CSS class names to avoid collisions.
4. Keep the auto-demo behavior only if the user wants motion without interaction; otherwise remove it (scripts that animate on their own until a pointer event, or toggle a `.demo` class).
5. Respect `prefers-reduced-motion` and keep `devicePixelRatio` handling for sharp canvases. A canvas needs both its pixel size (`width`/`height` attributes, times devicePixelRatio) and a CSS size (for example `width:100%;height:100%`), or it will look cropped on high-density screens.
6. If the code loads Google Fonts, keep the `<link>` tags (or self-host the same font files, which are under the SIL Open Font License).

## Customize

- `14deg`: angle between cards when fully open
- `transform-origin`: pivot point below the deck
- `auto-scroll script`: demo only; delete it in production

## Code

```html
<div class="w" id="w"><div class="pin"><h2 id="cap">Spread the deck</h2><div class="deck" id="dk"><div class="card" style="--i:-2;--h:200"><span>01</span></div><div class="card" style="--i:-1;--h:232"><span>02</span></div><div class="card" style="--i:0;--h:264"><span>03</span></div><div class="card" style="--i:1;--h:296"><span>04</span></div><div class="card" style="--i:2;--h:328"><span>05</span></div></div></div></div><section class="end"><p>Five cards, one gesture.</p></section>
<style>
html,body{margin:0;height:100%;overflow:hidden}
html,body{overflow:auto!important;height:auto}body{margin:0;font-family:-apple-system,BlinkMacSystemFont,system-ui,sans-serif;-webkit-font-smoothing:antialiased}.w{height:300vh}.pin{position:sticky;top:0;height:100vh;display:grid;place-items:center;align-content:center;gap:6vh;background:#101014;color:#f5f5f7;overflow:hidden}.pin h2{margin:0;font-size:6vmin;letter-spacing:-.04em}.deck{position:relative;width:min(22vw,34vh);aspect-ratio:3/4}.card{position:absolute;inset:0;border-radius:18px;background:linear-gradient(160deg,hsl(var(--h),80%,64%),hsl(calc(var(--h) + 40),70%,40%));box-shadow:0 20px 50px #0009,inset 0 0 0 1px #ffffff26;transform-origin:50% 130%;display:flex;align-items:flex-end;padding:14px;box-sizing:border-box;color:#fff;font-weight:700}.end{min-height:60vh;display:grid;place-items:center;background:#101014;color:#86868b}
@media (prefers-reduced-motion:reduce){*{animation:none!important}}
</style>
<script>
const cl=(v,a=0,b=1)=>Math.max(a,Math.min(b,v));const w=document.getElementById('w'),C=[...document.querySelectorAll('.card')],cap=document.getElementById('cap');function u(){const k=cl((scrollY-w.offsetTop)/(w.offsetHeight-innerHeight)),e=1-Math.pow(1-k,3);C.forEach(c=>{const i=+c.style.getPropertyValue('--i');c.style.transform=`translateX(${(i*e*innerWidth*.05).toFixed(1)}px) rotate(${(i*e*14).toFixed(2)}deg)`});cap.style.opacity=1-cl(k*3)*.6}addEventListener('scroll',u,{passive:true});addEventListener('resize',u);u();let au=true;addEventListener('wheel',()=>au=false,{once:true});addEventListener('touchstart',()=>au=false,{once:true});let dir=1;(function as(){if(!au)return;scrollBy(0,dir*1.5);if(innerHeight+scrollY>=document.body.scrollHeight-2)dir=-1;if(scrollY<=0)dir=1;requestAnimationFrame(as)})();if(matchMedia('(prefers-reduced-motion: reduce)').matches)au=false;
</script>
```
