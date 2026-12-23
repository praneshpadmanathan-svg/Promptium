# Radar Comparison Chart (Charts & Data)

> A six-axis radar chart comparing two profiles as translucent polygons that grow out from the centre, then morph between datasets while vertices pulse and the legend toggles each layer.

Source: https://promptium-jet.vercel.app/fx/chart-radar-compare.md · Live demo: https://promptium-jet.vercel.app/fx/run.html#chart-radar-compare · Library: https://promptium-jet.vercel.app

Tags: chart, radar, spider, svg, comparison

License: MIT (free for personal and commercial use). See https://promptium-jet.vercel.app/legal.html

## Instructions for the AI implementing this

1. The code below is a complete, working HTML snippet with no libraries (the Fonts effects only load Google Fonts). Recreate the same visual effect in the user's project.
2. Adapt it to the user's stack (plain HTML, React, Vue, Svelte, Next.js, etc.). In React, put the markup in JSX, the CSS in the component's stylesheet, and run the script in a `useEffect` with cleanup (cancel `requestAnimationFrame`, remove event listeners).
3. Scope it: the demo fills the whole viewport (`html, body` rules, `position: fixed`, `innerWidth`). If the user wants it inside a section, size it to that container instead (use the container's `getBoundingClientRect()` and a `ResizeObserver`), and prefix CSS class names to avoid collisions.
4. Keep the auto-demo behavior only if the user wants motion without interaction; otherwise remove it (scripts that animate on their own until a pointer event, or toggle a `.demo` class).
5. Respect `prefers-reduced-motion` and keep `devicePixelRatio` handling for sharp canvases. A canvas needs both its pixel size (`width`/`height` attributes, times devicePixelRatio) and a CSS size (for example `width:100%;height:100%`), or it will look cropped on high-density screens.
6. If the code loads Google Fonts, keep the `<link>` tags (or self-host the same font files, which are under the SIL Open Font License).

## Customize

- `axes`: six axis labels
- `series`: name, colour and 0 to 10 values
- `LEVELS (5)`: concentric grid rings

## Code

```html
<div class="cc" style="width:min(94vw,560px)"><header><h2>Product scorecard</h2><span>Out of 10, sample data</span></header><div class="rd"><svg id="sv" viewBox="-150 -140 300 280" role="img" aria-labelledby="rsum"><title id="rsum"></title><g class="gr" id="gr"></g><g id="sr"></g></svg><div class="lg" id="lg" role="group" aria-label="Series"></div></div></div>
<style>
html,body{margin:0;height:100%;overflow:hidden}
*,*::before,*::after{box-sizing:border-box}button,input,select,textarea{font:inherit;color:inherit}button{cursor:pointer}:focus-visible{outline:2px solid var(--ring,#8ab4ff);outline-offset:3px}.sr{position:absolute;width:1px;height:1px;overflow:hidden;clip:rect(0 0 0 0);white-space:nowrap}body{background:#0b0d14;color:#eef0f6;font-family:-apple-system,BlinkMacSystemFont,'Segoe UI',system-ui,sans-serif;-webkit-font-smoothing:antialiased;margin:0}body{display:grid;place-items:center}.cc{width:min(94vw,680px);padding:22px;border-radius:22px;background:#11141d;box-shadow:inset 0 0 0 1px #ffffff0f,0 40px 80px -40px #000}.cc header{display:flex;justify-content:space-between;align-items:baseline;margin-bottom:14px}.cc h2{margin:0;font-size:17px}.cc header span{font-size:12px;color:#8d95ad}.rd{display:flex;gap:20px;align-items:center;justify-content:center;flex-wrap:wrap}.rd svg{width:min(80vw,300px);overflow:visible}.rd .gr polygon{fill:none;stroke:#ffffff14}.rd .gr line{stroke:#ffffff14}.rd text{fill:#a3abc2;font:12px -apple-system,BlinkMacSystemFont,'Segoe UI',system-ui,sans-serif;text-anchor:middle}.rd .sr2 polygon{stroke-width:2;fill-opacity:.22;transition:opacity .3s}.rd .sr2 circle{r:3.5;stroke:#11141d;stroke-width:2}.rd .sr2.off{opacity:0}.lg{display:grid;gap:8px}.lg button{display:flex;gap:10px;align-items:center;border:0;border-radius:10px;padding:8px 12px;background:#ffffff0a;color:#cfd6ea;font-size:13px}.lg i{width:12px;height:12px;border-radius:3px;background:var(--c)}.lg button[aria-pressed=false]{opacity:.4}
@media (prefers-reduced-motion:reduce){*{animation:none!important}}
</style>
<script>
const RM=matchMedia('(prefers-reduced-motion: reduce)').matches;let LIVE=true;const _stop=[];
function stopDemo(){if(!LIVE)return;LIVE=false;_stop.forEach(f=>f())}
['pointerdown','pointermove','keydown','wheel','touchstart'].forEach(t=>addEventListener(t,stopDemo,{once:true,passive:true,capture:true}));
function demo(fn,ms){const id=setInterval(()=>{if(LIVE)fn()},ms);_stop.push(()=>clearInterval(id));return id}
function later(fn,ms){const id=setTimeout(()=>{if(LIVE)fn()},ms);_stop.push(()=>clearTimeout(id));return id}
const clamp=(v,a,b)=>v<a?a:v>b?b:v,lerp=(a,b,k)=>a+(b-a)*k,$=(s,r=document)=>r.querySelector(s),$$=(s,r=document)=>[...r.querySelectorAll(s)];
const ease=k=>1-Math.pow(1-k,3);function tween(dur,f){return new Promise(r=>{if(RM){f(1);r();return}const t0=performance.now();(function st(n){const k=Math.min(1,(n-t0)/dur);f(ease(k));k<1?requestAnimationFrame(st):r()})(t0);setTimeout(()=>{f(1);r()},dur+150)})}
const [AX,SER]=[["Speed", "Craft", "Range", "Comfort", "Value", "Support"], [["This year", "#7c9cff", [8, 6, 7, 5, 9, 6]], ["Last year", "#ff8fb1", [5, 8, 4, 7, 6, 8]]]];const NS='http://www.w3.org/2000/svg',R=110,LEVELS=5,n=AX.length;const pt=(i,v)=>{const a=(i/n)*Math.PI*2-Math.PI/2;return[Math.cos(a)*R*v/10,Math.sin(a)*R*v/10]};
let gh='';for(let l=1;l<=LEVELS;l++)gh+=`<polygon points="${AX.map((_,i)=>pt(i,l*10/LEVELS).join(',')).join(' ')}"/>`;AX.forEach((a,i)=>{const [x,y]=pt(i,10),[tx,ty]=pt(i,12.2);gh+=`<line x1="0" y1="0" x2="${x}" y2="${y}"/><text x="${tx}" y="${ty+4}">${a}</text>`});$('#gr').innerHTML=gh;
const S=SER.map(([nm,c,v])=>{const g=document.createElementNS(NS,'g');g.setAttribute('class','sr2');g.innerHTML=`<polygon fill="${c}" stroke="${c}"/>`+AX.map(()=>`<circle r="3.5" fill="${c}"/>`).join('');$('#sr').appendChild(g);const b=document.createElement('button');b.style.setProperty('--c',c);b.setAttribute('aria-pressed','true');b.innerHTML=`<i></i>${nm}`;b.onclick=()=>{const on=b.getAttribute('aria-pressed')!=='true';b.setAttribute('aria-pressed',on);g.classList.toggle('off',!on)};$('#lg').appendChild(b);return{g,v:v.slice(),cur:v.map(()=>0),nm}});
function render(){S.forEach(s=>{const P=s.cur.map((v,i)=>pt(i,v));$('polygon',s.g).setAttribute('points',P.map(p=>p.join(',')).join(' '));$$('circle',s.g).forEach((c,i)=>{c.setAttribute('cx',P[i][0]);c.setAttribute('cy',P[i][1])})});$('#rsum').textContent=S.map(s=>s.nm+': '+AX.map((a,i)=>a+' '+s.v[i]).join(', ')).join('. ')}
function morph(){const from=S.map(s=>s.cur.slice());tween(1100,k=>{S.forEach((s,j)=>s.cur=s.v.map((v,i)=>lerp(from[j][i],v,k)));render()})}
morph();demo(()=>{S.forEach(s=>s.v=s.v.map(v=>clamp(Math.round(v+(Math.random()-.5)*5),2,10)));morph()},2600);
</script>
```
