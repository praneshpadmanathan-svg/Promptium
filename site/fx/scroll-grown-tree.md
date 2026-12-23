# Scroll-grown Tree (Scroll)

> Scrolling grows a tree from a seed: the trunk rises, branches split and reach outward, leaves fill the crown and blossoms open at the very end, with each stage named alongside.

Source: https://promptium-jet.vercel.app/fx/scroll-grown-tree.md · Live demo: https://promptium-jet.vercel.app/fx/run.html#scroll-grown-tree · Library: https://promptium-jet.vercel.app

Tags: scroll, canvas, growth, botanical, generative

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
- `depth 9`: branching depth of the tree
- `leaf / bloom thresholds`: when foliage and flowers appear

## Code

```html
<div class="w" id="w"><div class="pin"><canvas id="c"></canvas><p class="lb" data-at="0" style="top:18vh"><small>Stage 1</small>Seed</p><p class="lb" data-at="0.22" style="top:32vh"><small>Stage 2</small>Sapling</p><p class="lb" data-at="0.5" style="top:46vh"><small>Stage 3</small>Branching</p><p class="lb" data-at="0.75" style="top:60vh"><small>Stage 4</small>Canopy</p><p class="lb" data-at="0.92" style="top:74vh"><small>Stage 5</small>In bloom</p></div></div><div class="ft">Planted with patience.</div>
<style>
html,body{margin:0;height:100%;overflow:hidden}
html,body{overflow:auto!important;height:auto!important}body{margin:0}.w{height:420vh;background:linear-gradient(#f4efe2,#e9e1cc)}.pin{position:sticky;top:0;height:100vh}canvas{display:block;width:100%;height:100%}.lb{position:absolute;left:6vw;font:400 italic 4.4vmin Georgia,serif;color:#3d4a32;opacity:0;transform:translateY(10px);transition:opacity .6s,transform .6s}.lb.on{opacity:1;transform:none}.lb small{display:block;font:500 1.4vmin system-ui;letter-spacing:.3em;text-transform:uppercase;font-style:normal;color:#8a8a70}.ft{height:60vh;display:grid;place-items:center;font:400 3vmin Georgia,serif;color:#3d4a32;background:#e9e1cc}
@media (prefers-reduced-motion:reduce){*{animation:none!important}}
</style>
<script>
const RM=matchMedia('(prefers-reduced-motion: reduce)').matches;
const cl=(v,a,b)=>v<a?a:v>b?b:v;function progress(el){const r=el.getBoundingClientRect();return cl(-r.top/Math.max(1,r.height-innerHeight),0,1)}
const c=document.getElementById('c'),x=c.getContext('2d'),W=document.getElementById('w'),LB=[...document.querySelectorAll('.lb')];let d=1,w=0,h=0,B=[],pend=false;
function hs(i,j){let n=(Math.imul(i,374761393)+Math.imul(j,668265263))|0;n=Math.imul(n^(n>>>13),1274126177);return((n^(n>>>16))>>>0)/4294967296}
function build(){B=[];let id=0;(function br(x0,y0,a,len,wd,dp,t0){const x1=x0+Math.cos(a)*len,y1=y0+Math.sin(a)*len,t1=t0+.09+dp*.004,me={x0,y0,x1,y1,wd,t0,t1,dp,leaf:dp<=2,id:id++};B.push(me);
 if(dp<=0)return;const n=dp>6?2:2+(hs(id,dp)<.35?1:0);for(let i=0;i<n;i++){const sp=(i/(n-1||1)-.5)*(dp>6?.7:1.1)+(hs(id,i)-.5)*.5;br(x1,y1,a+sp,len*(.7+hs(id+i,7)*.12),wd*.68,dp-1,t1-.02)}})(0,0,-Math.PI/2,1,1,9,.02)}
function size(){d=Math.min(devicePixelRatio||1,2);w=c.width=innerWidth*d;h=c.height=innerHeight*d;draw()}
function draw(){pend=false;const p=progress(W),S=Math.min(w,h)*.16,ox=w*.58,oy=h*.9;x.clearRect(0,0,w,h);
 x.fillStyle='#d8cfb4';x.beginPath();x.ellipse(ox,oy+8*d,w*.4,h*.05,0,0,6.3);x.fill();x.fillStyle='#8a6a48';x.beginPath();x.ellipse(ox,oy,Math.min(w,h)*.05,Math.min(w,h)*.012,0,0,6.3);x.fill();
 if(p<.03){x.fillStyle='#a8834e';x.beginPath();x.ellipse(ox,oy-3*d,6*d,4*d,0,0,6.3);x.fill()}
 x.lineCap='round';const tp=p*1.05;
 for(const b of B){const f=cl((tp-b.t0)/(b.t1-b.t0),0,1);if(f<=0)continue;const X1=b.x0+(b.x1-b.x0)*f,Y1=b.y0+(b.y1-b.y0)*f;x.strokeStyle=b.dp>3?'#5a4231':'#6e5a3a';x.lineWidth=Math.max(1,b.wd*S*.11*Math.min(1,tp*3));x.beginPath();x.moveTo(ox+b.x0*S,oy+b.y0*S);x.lineTo(ox+X1*S,oy+Y1*S);x.stroke()}
 const lf=cl((p-.62)/.25,0,1),bl=cl((p-.9)/.1,0,1);
 if(lf>0)for(const b of B){if(!b.leaf||tp<b.t1)continue;const k=hs(b.id,3);x.fillStyle=`hsla(${95+k*40},${40+k*20}%,${30+k*18}%,.85)`;const r=S*.05*lf*(.6+k*.8);x.beginPath();x.ellipse(ox+b.x1*S,oy+b.y1*S,r,r*.6,k*6,0,6.3);x.fill();
  if(bl>0&&k>.62){x.fillStyle=`rgba(244,176,192,${bl})`;const q=S*.025*bl;for(let i=0;i<5;i++){x.beginPath();x.arc(ox+b.x1*S+Math.cos(i*1.256)*q,oy+b.y1*S-r*.4+Math.sin(i*1.256)*q,q*.7,0,6.3);x.fill()}}}
 LB.forEach(l=>l.classList.toggle('on',p>=+l.dataset.at-.001&&p>0.001||(+l.dataset.at===0&&p<.2)))}
addEventListener('scroll',()=>{if(!pend){pend=true;requestAnimationFrame(draw)}});addEventListener('resize',size);build();size();
let au=!RM;['wheel','touchstart','keydown','pointerdown'].forEach(e=>addEventListener(e,()=>au=false,{once:true}));let dir=1;(function as(){if(!au)return;scrollBy(0,dir*2);if(innerHeight+scrollY>=document.documentElement.scrollHeight-2)dir=-1;if(scrollY<=0)dir=1;requestAnimationFrame(as)})();
</script>
```
