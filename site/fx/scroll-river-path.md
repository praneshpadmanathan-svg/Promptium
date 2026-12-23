# River Path Scroll (Scroll)

> A winding river is drawn down the page as you scroll, with a little leaf boat riding its leading edge and stops along the bank appearing as the water reaches them.

Source: https://promptium-jet.vercel.app/fx/scroll-river-path.md · Live demo: https://promptium-jet.vercel.app/fx/run.html#scroll-river-path · Library: https://promptium-jet.vercel.app

Tags: scroll, svg, path, map, storytelling

License: MIT (free for personal and commercial use). See https://promptium-jet.vercel.app/legal.html

## Instructions for the AI implementing this

1. The code below is a complete, working HTML snippet with no libraries (the Fonts effects only load Google Fonts). Recreate the same visual effect in the user's project.
2. Adapt it to the user's stack (plain HTML, React, Vue, Svelte, Next.js, etc.). In React, put the markup in JSX, the CSS in the component's stylesheet, and run the script in a `useEffect` with cleanup (cancel `requestAnimationFrame`, remove event listeners).
3. Scope it: the demo fills the whole viewport (`html, body` rules, `position: fixed`, `innerWidth`). If the user wants it inside a section, size it to that container instead (use the container's `getBoundingClientRect()` and a `ResizeObserver`), and prefix CSS class names to avoid collisions.
4. Keep the auto-demo behavior only if the user wants motion without interaction; otherwise remove it (scripts that animate on their own until a pointer event, or toggle a `.demo` class).
5. Respect `prefers-reduced-motion` and keep `devicePixelRatio` handling for sharp canvases. A canvas needs both its pixel size (`width`/`height` attributes, times devicePixelRatio) and a CSS size (for example `width:100%;height:100%`), or it will look cropped on high-density screens.
6. If the code loads Google Fonts, keep the `<link>` tags (or self-host the same font files, which are under the SIL Open Font License).

## Customize

- `section heights`: scroll distance for each stage
- `progress()`: 0..1 progress through the pinned section
- `auto-scroll`: demo only; it stops on wheel, touch or key and can be deleted
- `RIVER`: the river path in a 100 x 1000 box
- `STOPS`: names and notes along the way
- `stroke-width`: river width

## Code

```html
<div class="w" id="w"><p class="hd">Down the river</p><svg class="rv" viewBox="0 0 100 1000" preserveAspectRatio="none" aria-hidden="true"><path class="bank" d="M50 0 C 50 60, 80 90, 78 160 S 20 240, 24 320 S 82 420, 76 500 S 18 590, 26 680 S 78 780, 72 860 S 40 960, 50 1000" vector-effect="non-scaling-stroke"/><path class="wt" id="rp" d="M50 0 C 50 60, 80 90, 78 160 S 20 240, 24 320 S 82 420, 76 500 S 18 590, 26 680 S 78 780, 72 860 S 40 960, 50 1000" vector-effect="non-scaling-stroke"/><path class="gl" id="gp" d="M50 0 C 50 60, 80 90, 78 160 S 20 240, 24 320 S 82 420, 76 500 S 18 590, 26 680 S 78 780, 72 860 S 40 960, 50 1000" vector-effect="non-scaling-stroke"/></svg><div class="stop L" style="top:14%" data-at="0.14"><h3>The Spring</h3>Where the water first comes up through moss and stone.</div><div class="stop R" style="top:31%" data-at="0.31"><h3>Mill Bridge</h3>Three stone arches and a heron who never moves.</div><div class="stop L" style="top:48%" data-at="0.48"><h3>Willow Bend</h3>The river slows and the banks go soft and green.</div><div class="stop R" style="top:65%" data-at="0.65"><h3>Old Ferry</h3>A rope, a raft and a bell to call across.</div><div class="stop L" style="top:82%" data-at="0.82"><h3>The Estuary</h3>Salt on the air; the river opens into the sea.</div><i class="boat" id="bt"></i></div>
<style>
html,body{margin:0;height:100%;overflow:hidden}
html,body{overflow:auto!important;height:auto!important}body{margin:0}.w{position:relative;height:520vh;background:#efe8d6}.w::before{content:'';position:absolute;inset:0;background:url("data:image/svg+xml,%3Csvg%20xmlns%3D%27http%3A//www.w3.org/2000/svg%27%20width%3D%27240%27%20height%3D%27240%27%3E%3Cfilter%20id%3D%27n%27%3E%3CfeTurbulence%20type%3D%27fractalNoise%27%20baseFrequency%3D%27.8%27%20numOctaves%3D%273%27%20stitchTiles%3D%27stitch%27/%3E%3CfeColorMatrix%20type%3D%27saturate%27%20values%3D%270%27/%3E%3C/filter%3E%3Crect%20width%3D%27100%25%27%20height%3D%27100%25%27%20filter%3D%27url%28%23n%29%27/%3E%3C/svg%3E");opacity:.25;mix-blend-mode:multiply}svg.rv{position:absolute;left:0;top:0;width:100%;height:100%}.rv .bank{fill:none;stroke:#cfd9b8;stroke-width:46;stroke-linecap:round}.rv .wt{fill:none;stroke:#5f9fb4;stroke-width:16;stroke-linecap:round}.rv .gl{fill:none;stroke:#bfe3ea;stroke-width:3;stroke-dasharray:6 18;stroke-linecap:round;opacity:.8}.boat{position:fixed;left:0;top:0;width:28px;height:16px;margin:-8px -14px;border-radius:0 100% 0 100%;background:#c9762e;box-shadow:0 2px 4px #0003;transform:translate(var(--bx,-99px),var(--by,-99px)) rotate(var(--ba,0deg));pointer-events:none}.stop{position:absolute;width:min(38vw,320px);font:400 2.2vmin/1.5 Georgia,serif;color:#3b3a2c;opacity:0;transform:translateY(16px);transition:opacity .7s,transform .7s}.stop.on{opacity:1;transform:none}.stop h3{margin:0 0 .6vmin;font:italic 400 3.8vmin Georgia,serif;color:#2f5c6e}.stop::before{content:'';position:absolute;top:1.6vmin;width:10px;height:10px;border-radius:50%;background:#2f5c6e}.stop.L{left:6vw;text-align:right}.stop.L::before{right:-18px}.stop.R{right:6vw}.stop.R::before{left:-18px}.hd{position:absolute;top:4vh;left:0;right:0;text-align:center;font:italic 400 6vmin Georgia,serif;color:#2f5c6e}
@media (prefers-reduced-motion:reduce){*{animation:none!important}}
</style>
<script>
const RM=matchMedia('(prefers-reduced-motion: reduce)').matches;
const cl=(v,a,b)=>v<a?a:v>b?b:v;function progress(el){const r=el.getBoundingClientRect();return cl(-r.top/Math.max(1,r.height-innerHeight),0,1)}
const W=document.getElementById('w'),rp=document.getElementById('rp'),gp=document.getElementById('gp'),bt=document.getElementById('bt'),SP=[...document.querySelectorAll('.stop')],L=rp.getTotalLength();
rp.style.strokeDasharray=L+' '+L;gp.style.opacity=0;
function upd(){const r=W.getBoundingClientRect(),p=cl((innerHeight*.6-r.top)/r.height,0,1);rp.style.strokeDashoffset=(L*(1-p)).toFixed(1);gp.style.opacity=p>.02?.8:0;gp.style.strokeDasharray=`6 18`;gp.style.clipPath=`inset(0 0 ${(100-p*100).toFixed(1)}% 0)`;
 const pt=rp.getPointAtLength(L*p),p2=rp.getPointAtLength(Math.min(L,L*p+2)),sx=r.width/100,sy=r.height/1000;bt.style.setProperty('--bx',(r.left+pt.x*sx)+'px');bt.style.setProperty('--by',(r.top+pt.y*sy)+'px');bt.style.setProperty('--ba',(Math.atan2((p2.y-pt.y)*sy,(p2.x-pt.x)*sx)*57.3)+'deg');
 SP.forEach(s=>s.classList.toggle('on',p>=+s.dataset.at))}
addEventListener('scroll',upd);addEventListener('resize',upd);upd();
let au=!RM;['wheel','touchstart','keydown','pointerdown'].forEach(e=>addEventListener(e,()=>au=false,{once:true}));let dir=1;(function as(){if(!au)return;scrollBy(0,dir*2);if(innerHeight+scrollY>=document.documentElement.scrollHeight-2)dir=-1;if(scrollY<=0)dir=1;requestAnimationFrame(as)})();
</script>
```
