# Pinned Showcase (Scroll)

> A stage pins in place while three feature steps scroll by, the visual card changing color and shape for each step.

Source: https://promptium-jet.vercel.app/fx/pinned-showcase.md · Live demo: https://promptium-jet.vercel.app/fx/run.html#pinned-showcase · Library: https://promptium-jet.vercel.app

Tags: scroll, sticky, features, js

License: MIT (free for personal and commercial use). See https://promptium-jet.vercel.app/legal.html

## Instructions for the AI implementing this

1. The code below is a complete, working HTML snippet with no libraries (the Fonts effects only load Google Fonts). Recreate the same visual effect in the user's project.
2. Adapt it to the user's stack (plain HTML, React, Vue, Svelte, Next.js, etc.). In React, put the markup in JSX, the CSS in the component's stylesheet, and run the script in a `useEffect` with cleanup (cancel `requestAnimationFrame`, remove event listeners).
3. Scope it: the demo fills the whole viewport (`html, body` rules, `position: fixed`, `innerWidth`). If the user wants it inside a section, size it to that container instead (use the container's `getBoundingClientRect()` and a `ResizeObserver`), and prefix CSS class names to avoid collisions.
4. Keep the auto-demo behavior only if the user wants motion without interaction; otherwise remove it (scripts that animate on their own until a pointer event, or toggle a `.demo` class).
5. Respect `prefers-reduced-motion` and keep `devicePixelRatio` handling for sharp canvases. A canvas needs both its pixel size (`width`/`height` attributes, times devicePixelRatio) and a CSS size (for example `width:100%;height:100%`), or it will look cropped on high-density screens.
6. If the code loads Google Fonts, keep the `<link>` tags (or self-host the same font files, which are under the SIL Open Font License).

## Customize

- `threshold`: how much of an element must be visible
- `transition`: reveal timing
- `auto-scroll script`: demo only; delete it in production

## Code

```html
<div class="w" id="w"><div class="pin"><div class="vis"><div class="card s0" id="cd"><b id="num">01</b></div></div><div class="txt"><article class=on><small>01</small><h2>Capture</h2><p>Collect ideas the moment they arrive.</p></article><article><small>02</small><h2>Shape</h2><p>Sort, trim and connect what matters.</p></article><article><small>03</small><h2>Share</h2><p>Hand it off when it is ready.</p></article></div></div></div><section class="end"><p>Three steps, one pinned stage.</p></section>
<style>
html,body{margin:0;height:100%;overflow:hidden}
html,body{overflow:auto!important;height:auto}body{margin:0;font-family:-apple-system,BlinkMacSystemFont,system-ui,sans-serif;-webkit-font-smoothing:antialiased}body{background:#f5f5f7;color:#1d1d1f}.w{height:400vh}.pin{position:sticky;top:0;height:100vh;display:grid;grid-template-columns:1fr 1fr;align-items:center;gap:6vw;padding:0 8vw;box-sizing:border-box}.vis{display:grid;place-items:center}.card{width:min(34vw,52vh);aspect-ratio:1;display:grid;place-items:center;background-image:radial-gradient(circle at 30% 25%,#ffffff66,transparent 50%);box-shadow:0 30px 60px #0002;transform:rotate(calc(var(--k,0)*30deg - 15deg));transition:background-color .8s cubic-bezier(.22,1,.36,1),border-radius .8s cubic-bezier(.22,1,.36,1)}.card b{font-size:9vmin;color:#fff;letter-spacing:-.04em}.s0{background-color:#5e5ce6;border-radius:12%}.s1{background-color:#ff9f0a;border-radius:50%}.s2{background-color:#30d158;border-radius:50% 8%}.txt{display:grid}.txt article{grid-area:1/1;opacity:0;transform:translateY(24px);transition:opacity .6s,transform .8s cubic-bezier(.22,1,.36,1)}.txt article.on{opacity:1;transform:none}small{color:#86868b;font-weight:600}h2{margin:.4vmin 0;font-size:7vmin;letter-spacing:-.04em}article p{margin:0;color:#6e6e73;font-size:2.8vmin}.end{height:60vh;display:grid;place-items:center;color:#86868b}@media (max-width:600px){.pin{grid-template-columns:1fr;align-content:center}.card{width:46vw}}
@media (prefers-reduced-motion:reduce){*{animation:none!important}}
</style>
<script>
const cl=(v,a=0,b=1)=>Math.max(a,Math.min(b,v));const w=document.getElementById('w'),cd=document.getElementById('cd'),num=document.getElementById('num'),A=[...document.querySelectorAll('article')];let cur=0;function u(){const k=cl((scrollY-w.offsetTop)/(w.offsetHeight-innerHeight),0,.999),s=Math.floor(k*3);cd.style.setProperty('--k',k.toFixed(3));if(s!==cur){cur=s;cd.className='card s'+s;num.textContent='0'+(s+1);A.forEach((a,i)=>a.classList.toggle('on',i===s))}}addEventListener('scroll',u,{passive:true});addEventListener('resize',u);u();let au=true;addEventListener('wheel',()=>au=false,{once:true});addEventListener('touchstart',()=>au=false,{once:true});let dir=1;(function as(){if(!au)return;scrollBy(0,dir*1.5);if(innerHeight+scrollY>=document.body.scrollHeight-2)dir=-1;if(scrollY<=0)dir=1;requestAnimationFrame(as)})();if(matchMedia('(prefers-reduced-motion: reduce)').matches)au=false;
</script>
```
