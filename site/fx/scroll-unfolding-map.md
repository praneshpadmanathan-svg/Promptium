# Unfolding Trail Map (Scroll)

> A folded paper trail map opens panel by panel as you scroll, each crease swinging flat in 3D with shading in the folds until the whole route lies open.

Source: https://promptium-jet.vercel.app/fx/scroll-unfolding-map.md · Live demo: https://promptium-jet.vercel.app/fx/run.html#scroll-unfolding-map · Library: https://promptium-jet.vercel.app

Tags: scroll, 3d, paper, map, fold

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
- `6 panels`: number of folds
- `rotateX(±172deg)`: starting fold angle of each crease
- `MAPSVG`: the illustrated map drawn across the panels

## Code

```html
<div class="w" id="w"><div class="pin"><div class="mp" id="mp"></div><p class="cap" id="cap">Unfold the map</p></div></div>
<style>
html,body{margin:0;height:100%;overflow:hidden}
html,body{overflow:auto!important;height:auto!important}body{margin:0}.w{height:420vh;background:#2f3a2c}.pin{position:sticky;top:0;height:100vh;display:grid;place-items:center;perspective:1400px;overflow:hidden}.mp{width:min(64vh,82vw);transform-style:preserve-3d;transform:rotateX(18deg)}.pn{position:relative;height:calc(min(64vh,82vw)*1.5/6);transform-style:preserve-3d;transform-origin:50% 0;background:#efe4c8}.pn>.sl{position:absolute;inset:0;overflow:hidden;backface-visibility:hidden}.pn>.sl svg{position:absolute;left:0;width:100%;height:600%;top:calc(var(--i)*-100%)}.pn::after{content:'';position:absolute;inset:0;background:linear-gradient(#000,#0000);opacity:var(--sh,0);pointer-events:none}.cap{position:absolute;bottom:6vh;left:0;right:0;text-align:center;font:italic 400 3vmin Georgia,serif;color:#efe4c8}
@media (prefers-reduced-motion:reduce){*{animation:none!important}}
</style>
<script>
const RM=matchMedia('(prefers-reduced-motion: reduce)').matches;
const cl=(v,a,b)=>v<a?a:v>b?b:v;function progress(el){const r=el.getBoundingClientRect();return cl(-r.top/Math.max(1,r.height-innerHeight),0,1)}
const W=document.getElementById('w'),mp=document.getElementById('mp'),cap=document.getElementById('cap'),SV="<svg class=\"map\" viewBox=\"0 0 600 900\" preserveAspectRatio=\"none\" aria-hidden=\"true\"><rect width=\"600\" height=\"900\" fill=\"#efe4c8\"/><g fill=\"#cfdcb4\"><ellipse cx=\"507\" cy=\"417\" rx=\"44\" ry=\"29\"/><ellipse cx=\"81\" cy=\"514\" rx=\"44\" ry=\"45\"/><ellipse cx=\"574\" cy=\"407\" rx=\"67\" ry=\"52\"/><ellipse cx=\"143\" cy=\"427\" rx=\"78\" ry=\"33\"/><ellipse cx=\"142\" cy=\"233\" rx=\"49\" ry=\"29\"/><ellipse cx=\"374\" cy=\"96\" rx=\"44\" ry=\"39\"/><ellipse cx=\"476\" cy=\"869\" rx=\"58\" ry=\"43\"/><ellipse cx=\"194\" cy=\"325\" rx=\"64\" ry=\"38\"/><ellipse cx=\"136\" cy=\"470\" rx=\"57\" ry=\"39\"/><ellipse cx=\"278\" cy=\"163\" rx=\"58\" ry=\"30\"/><ellipse cx=\"343\" cy=\"609\" rx=\"46\" ry=\"24\"/><ellipse cx=\"271\" cy=\"815\" rx=\"36\" ry=\"59\"/><ellipse cx=\"285\" cy=\"148\" rx=\"88\" ry=\"34\"/><ellipse cx=\"155\" cy=\"862\" rx=\"52\" ry=\"41\"/></g><path d=\"M0 640 C 120 600, 200 700, 320 660 S 520 560, 600 600 V900 H0Z\" fill=\"#a9cbd2\"/><g fill=\"#6f8f5a\"><path d=\"M80 120 l-9 18 h18z\"/><path d=\"M100 140 l-9 18 h18z\"/><path d=\"M60 150 l-9 18 h18z\"/><path d=\"M470 300 l-9 18 h18z\"/><path d=\"M500 320 l-9 18 h18z\"/><path d=\"M450 330 l-9 18 h18z\"/><path d=\"M200 420 l-9 18 h18z\"/><path d=\"M230 440 l-9 18 h18z\"/></g><path d=\"M60 40 C 200 120, 120 260, 300 300 S 460 480, 320 560 S 160 720, 420 840\" fill=\"none\" stroke=\"#b8432a\" stroke-width=\"5\" stroke-dasharray=\"14 10\" stroke-linecap=\"round\"/><g font-family=\"Georgia,serif\" font-style=\"italic\" font-size=\"26\" fill=\"#4a3f2e\"><text x=\"80\" y=\"90\">Trailhead</text><text x=\"320\" y=\"290\">Hollow Oak</text><text x=\"350\" y=\"560\">Waterfall</text><text x=\"420\" y=\"830\">Lake Hut</text></g><g transform=\"translate(520 90)\" stroke=\"#4a3f2e\" stroke-width=\"2\" fill=\"none\"><circle r=\"34\"/><path d=\"M0 -40 L 8 0 L 0 40 L -8 0Z\" fill=\"#4a3f2e\"/></g></svg>";
mp.innerHTML='';let parent=mp;const P=[];for(let i=0;i<6;i++){const p=document.createElement('div');p.className='pn';p.style.setProperty('--i',i);p.innerHTML='<div class="sl">'+SV+'</div>';parent.appendChild(p);P.push(p);parent=p;if(i<5){const s=document.createElement('div');s.style.cssText='position:absolute;left:0;right:0;top:100%;transform-style:preserve-3d';p.appendChild(s);parent=s}}
function upd(){const p=progress(W);P.forEach((e,i)=>{if(!i){e.style.transform='none';return}const k=cl(p*5.4-(i-1)*.9,0,1),a=(i%2?-1:1)*172*(1-k*k*(3-2*k));e.style.transform=`rotateX(${a.toFixed(2)}deg)`;e.style.setProperty('--sh',(Math.min(1,Math.abs(a)/120)*.45).toFixed(3))});
 mp.style.transform=`rotateX(${(30-p*14).toFixed(2)}deg) translateY(${(-(1-p)*20).toFixed(1)}vh)`;cap.textContent=p<.95?'Unfold the map':'The whole route, at a glance'}
addEventListener('scroll',upd);upd();
let au=!RM;['wheel','touchstart','keydown','pointerdown'].forEach(e=>addEventListener(e,()=>au=false,{once:true}));let dir=1;(function as(){if(!au)return;scrollBy(0,dir*2);if(innerHeight+scrollY>=document.documentElement.scrollHeight-2)dir=-1;if(scrollY<=0)dir=1;requestAnimationFrame(as)})();
</script>
```
