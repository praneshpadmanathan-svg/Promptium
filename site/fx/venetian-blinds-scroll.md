# Venetian Blinds Transition (Scroll)

> Horizontal slats tilt shut one after another as you scroll, assembling the next scene like closing blinds, then its title settles in.

Source: https://promptium-jet.vercel.app/fx/venetian-blinds-scroll.md · Live demo: https://promptium-jet.vercel.app/fx/run.html#venetian-blinds-scroll · Library: https://promptium-jet.vercel.app

Tags: scroll, sticky, 3d, transition

License: MIT (free for personal and commercial use). See https://promptium-jet.vercel.app/legal.html

## Instructions for the AI implementing this

1. The code below is a complete, working HTML snippet with no libraries (the Fonts effects only load Google Fonts). Recreate the same visual effect in the user's project.
2. Adapt it to the user's stack (plain HTML, React, Vue, Svelte, Next.js, etc.). In React, put the markup in JSX, the CSS in the component's stylesheet, and run the script in a `useEffect` with cleanup (cancel `requestAnimationFrame`, remove event listeners).
3. Scope it: the demo fills the whole viewport (`html, body` rules, `position: fixed`, `innerWidth`). If the user wants it inside a section, size it to that container instead (use the container's `getBoundingClientRect()` and a `ResizeObserver`), and prefix CSS class names to avoid collisions.
4. Keep the auto-demo behavior only if the user wants motion without interaction; otherwise remove it (scripts that animate on their own until a pointer event, or toggle a `.demo` class).
5. Respect `prefers-reduced-motion` and keep `devicePixelRatio` handling for sharp canvases. A canvas needs both its pixel size (`width`/`height` attributes, times devicePixelRatio) and a CSS size (for example `width:100%;height:100%`), or it will look cropped on high-density screens.
6. If the code loads Google Fonts, keep the `<link>` tags (or self-host the same font files, which are under the SIL Open Font License).

## Customize

- `10 slats`: rows in .bl (update the -10vh step to match)
- `.07`: stagger between slats
- `slat background`: the scene they assemble

## Code

```html
<header class="hd"><small>Light and shade</small><h1>Close the blinds</h1><span>Scroll</span></header><div class="w" id="w"><div class="pin"><section class="sa"><small class="kk">Morning</small><h2>Light</h2></section><div class="bl" id="bl"><i style="--i:0"></i><i style="--i:1"></i><i style="--i:2"></i><i style="--i:3"></i><i style="--i:4"></i><i style="--i:5"></i><i style="--i:6"></i><i style="--i:7"></i><i style="--i:8"></i><i style="--i:9"></i></div><section class="sb" id="sb"><small class="kk">Evening</small><h2>Shade</h2></section></div></div><footer class="ft">Ten slats, one scene.</footer>
<style>
html,body{margin:0;height:100%;overflow:hidden}
html,body{overflow:auto!important;height:auto}body{margin:0;font-family:-apple-system,BlinkMacSystemFont,system-ui,sans-serif;-webkit-font-smoothing:antialiased}body{background:#0a0a0b;color:#f3eee4}.hd{min-height:72vh;display:grid;place-content:center;justify-items:center;gap:2vmin;text-align:center;padding:0 6vw}.hd small,.kk{font-size:11px;letter-spacing:.4em;text-transform:uppercase;opacity:.6}.hd h1{margin:0;font:400 9vmin/1 Georgia,Times New Roman,serif;letter-spacing:-.02em}.hd span{font-size:10px;letter-spacing:.35em;text-transform:uppercase;opacity:.45}.ft{min-height:60vh;display:grid;place-items:center;font:italic 400 3.2vmin Georgia,Times New Roman,serif;opacity:.6;text-align:center;padding:0 8vw}.w{height:300vh}.pin{position:sticky;top:0;height:100vh;overflow:hidden;perspective:1400px}.pin section{position:absolute;inset:0;display:grid;place-content:center;justify-items:center;gap:2vmin}.pin h2{margin:0;font:400 14vmin/1 Georgia,Times New Roman,serif}.sa{background:linear-gradient(#f6efe2,#eadcc2);color:#2a2016}.sb{color:#e7d3a8;opacity:0;pointer-events:none}.bl{position:absolute;inset:0;display:grid;grid-template-rows:repeat(10,1fr);transform-style:preserve-3d}.bl i{background:radial-gradient(circle at 70% 30%,#f2d8a8 0 5vmin,#0000 5.3vmin),linear-gradient(160deg,#0c1424,#1b2a44 55%,#33415f);background-size:100% 100vh;background-position:0 calc(var(--i) * -10vh);transform:rotateX(90deg);transform-origin:50% 0;will-change:transform;box-shadow:0 1px 0 #0003}
@media (prefers-reduced-motion:reduce){*{animation:none!important}}
</style>
<script>
const cl=(v,a=0,b=1)=>Math.max(a,Math.min(b,v));const ez=v=>v<.5?4*v*v*v:1-Math.pow(-2*v+2,3)/2;const prog=w=>cl((scrollY-w.offsetTop)/Math.max(1,w.offsetHeight-innerHeight));const w=document.getElementById('w'),S2=[...document.querySelectorAll('.bl i')],sb=document.getElementById('sb');
function u(){const k=prog(w);S2.forEach((s,i)=>{const q=ez(cl(k*1.8-i*.07));s.style.transform=`rotateX(${((1-q)*90).toFixed(2)}deg)`});const o=cl((k-.78)/.15);sb.style.opacity=o.toFixed(3);sb.querySelector('h2').style.transform=`translateY(${((1-o)*30).toFixed(1)}px)`}addEventListener('scroll',u,{passive:true});addEventListener('resize',u);u();let au=true;addEventListener('wheel',()=>au=false,{once:true});addEventListener('touchstart',()=>au=false,{once:true});let dir=1;(function as(){if(!au)return;scrollBy(0,dir*1.5);if(innerHeight+scrollY>=document.body.scrollHeight-2)dir=-1;if(scrollY<=0)dir=1;requestAnimationFrame(as)})();if(matchMedia('(prefers-reduced-motion: reduce)').matches)au=false;
</script>
```
