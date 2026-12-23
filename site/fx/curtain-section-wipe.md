# Curtain Section Wipe (Scroll)

> A pinned stage where velvet curtains with a gilt hem draw closed over the first chapter and part again on the second as you scroll.

Source: https://promptium-jet.vercel.app/fx/curtain-section-wipe.md · Live demo: https://promptium-jet.vercel.app/fx/run.html#curtain-section-wipe · Library: https://promptium-jet.vercel.app

Tags: scroll, sticky, transition, curtain

License: MIT (free for personal and commercial use). See https://promptium-jet.vercel.app/legal.html

## Instructions for the AI implementing this

1. The code below is a complete, working HTML snippet with no libraries (the Fonts effects only load Google Fonts). Recreate the same visual effect in the user's project.
2. Adapt it to the user's stack (plain HTML, React, Vue, Svelte, Next.js, etc.). In React, put the markup in JSX, the CSS in the component's stylesheet, and run the script in a `useEffect` with cleanup (cancel `requestAnimationFrame`, remove event listeners).
3. Scope it: the demo fills the whole viewport (`html, body` rules, `position: fixed`, `innerWidth`). If the user wants it inside a section, size it to that container instead (use the container's `getBoundingClientRect()` and a `ResizeObserver`), and prefix CSS class names to avoid collisions.
4. Keep the auto-demo behavior only if the user wants motion without interaction; otherwise remove it (scripts that animate on their own until a pointer event, or toggle a `.demo` class).
5. Respect `prefers-reduced-motion` and keep `devicePixelRatio` handling for sharp canvases. A canvas needs both its pixel size (`width`/`height` attributes, times devicePixelRatio) and a CSS size (for example `width:100%;height:100%`), or it will look cropped on high-density screens.
6. If the code loads Google Fonts, keep the `<link>` tags (or self-host the same font files, which are under the SIL Open Font License).

## Customize

- `.42`: share of the scroll spent closing (and opening) the curtains
- `curtain gradient`: velvet folds and color
- `320vh`: length of the pinned section

## Code

```html
<header class="hd"><small>Two chapters</small><h1>Draw the curtain</h1><span>Scroll</span></header><div class="w" id="w"><div class="pin"><section class="pa" id="pa"><small>Chapter I</small><h2>The Workshop</h2></section><section class="pb" id="pb"><small>Chapter II</small><h2>The Salon</h2></section><i class="cu l" id="cL"></i><i class="cu r" id="cR"></i></div></div><footer class="ft">Curtain down, curtain up.</footer>
<style>
html,body{margin:0;height:100%;overflow:hidden}
html,body{overflow:auto!important;height:auto}body{margin:0;font-family:-apple-system,BlinkMacSystemFont,system-ui,sans-serif;-webkit-font-smoothing:antialiased}body{background:#0a0a0b;color:#f3eee4}.hd{min-height:72vh;display:grid;place-content:center;justify-items:center;gap:2vmin;text-align:center;padding:0 6vw}.hd small,.kk{font-size:11px;letter-spacing:.4em;text-transform:uppercase;opacity:.6}.hd h1{margin:0;font:400 9vmin/1 Georgia,Times New Roman,serif;letter-spacing:-.02em}.hd span{font-size:10px;letter-spacing:.35em;text-transform:uppercase;opacity:.45}.ft{min-height:60vh;display:grid;place-items:center;font:italic 400 3.2vmin Georgia,Times New Roman,serif;opacity:.6;text-align:center;padding:0 8vw}.w{height:320vh}.pin{position:sticky;top:0;height:100vh;overflow:hidden}.pin section{position:absolute;inset:0;display:grid;place-content:center;justify-items:center;gap:2vmin}.pa{background:#f3eee4;color:#1b1814}.pb{background:#0c1424;color:#e7d3a8;opacity:0}.pin h2{margin:0;font:400 12vmin/1 Georgia,Times New Roman,serif;will-change:transform}.pin small{letter-spacing:.4em;text-transform:uppercase;font-size:11px;opacity:.7}.cu{position:absolute;top:0;bottom:0;width:51%;background:repeating-linear-gradient(90deg,#3e0c13 0,#6d1a22 2.2vw,#4a0f16 4.4vw);box-shadow:0 0 60px #000a;will-change:transform}.cu::after{content:'';position:absolute;left:0;right:0;bottom:0;height:2.6vh;background:linear-gradient(#e2c58f,#8a6a32)}.l{left:0;transform:translateX(-101%)}.r{right:0;transform:translateX(101%)}
@media (prefers-reduced-motion:reduce){*{animation:none!important}}
</style>
<script>
const cl=(v,a=0,b=1)=>Math.max(a,Math.min(b,v));const ez=v=>v<.5?4*v*v*v:1-Math.pow(-2*v+2,3)/2;const prog=w=>cl((scrollY-w.offsetTop)/Math.max(1,w.offsetHeight-innerHeight));const w=document.getElementById('w'),cL=document.getElementById('cL'),cR=document.getElementById('cR'),pa=document.getElementById('pa'),pb=document.getElementById('pb');
function u(){const k=prog(w),c=k<.5?ez(cl(k/.42)):ez(cl((1-k)/.42)),o=(1-c)*101;cL.style.transform=`translateX(${-o}%) skewX(${((1-c)*3).toFixed(2)}deg)`;cR.style.transform=`translateX(${o}%) skewX(${(-(1-c)*3).toFixed(2)}deg)`;
 pa.style.opacity=k<.5?1:0;pb.style.opacity=k<.5?0:1;const h=(k<.5?pa:pb).querySelector('h2');h.style.transform=`scale(${(1-c*.06).toFixed(3)})`}addEventListener('scroll',u,{passive:true});addEventListener('resize',u);u();let au=true;addEventListener('wheel',()=>au=false,{once:true});addEventListener('touchstart',()=>au=false,{once:true});let dir=1;(function as(){if(!au)return;scrollBy(0,dir*1.5);if(innerHeight+scrollY>=document.body.scrollHeight-2)dir=-1;if(scrollY<=0)dir=1;requestAnimationFrame(as)})();if(matchMedia('(prefers-reduced-motion: reduce)').matches)au=false;
</script>
```
