# Slope Comparison Chart (Charts & Data)

> A slope chart comparing eight neighbourhoods between two surveys: lines draw from the earlier score to the later one, rises and falls take their own colours, labels nudge apart so none collide, and choosing a row isolates its line.

Source: https://promptium-jet.vercel.app/fx/chart-slope-compare.md · Live demo: https://promptium-jet.vercel.app/fx/run.html#chart-slope-compare · Library: https://promptium-jet.vercel.app

Tags: chart, slope, comparison, svg, labels

License: MIT (free for personal and commercial use). See https://promptium-jet.vercel.app/legal.html

## Instructions for the AI implementing this

1. The code below is a complete, working HTML snippet with no libraries (the Fonts effects only load Google Fonts). Recreate the same visual effect in the user's project.
2. Adapt it to the user's stack (plain HTML, React, Vue, Svelte, Next.js, etc.). In React, put the markup in JSX, the CSS in the component's stylesheet, and run the script in a `useEffect` with cleanup (cancel `requestAnimationFrame`, remove event listeners).
3. Scope it: the demo fills the whole viewport (`html, body` rules, `position: fixed`, `innerWidth`). If the user wants it inside a section, size it to that container instead (use the container's `getBoundingClientRect()` and a `ResizeObserver`), and prefix CSS class names to avoid collisions.
4. Keep the auto-demo behavior only if the user wants motion without interaction; otherwise remove it (scripts that animate on their own until a pointer event, or toggle a `.demo` class).
5. Respect `prefers-reduced-motion` and keep `devicePixelRatio` handling for sharp canvases. A canvas needs both its pixel size (`width`/`height` attributes, times devicePixelRatio) and a CSS size (for example `width:100%;height:100%`), or it will look cropped on high-density screens.
6. If the code loads Google Fonts, keep the `<link>` tags (or self-host the same font files, which are under the SIL Open Font License).

## Customize

- `SLP`: name and the two scores for each of two metrics
- `x positions (190 / 450)`: where the two columns sit
- `label spacing (15)`: minimum vertical gap the label solver keeps
- `rise / fall colours`: #7fe0b0 and #ff9a8a
- `morph (900ms)`: transition when the metric changes

## Code

```html
<div class="cc"><header><h2>Neighbourhood scores</h2><div class="seg" id="sg" role="group" aria-label="Metric"><button aria-pressed="true">Walkability</button><button aria-pressed="false">Green space</button></div></header><svg class="sl" id="sv" viewBox="0 0 640 330" role="img" aria-labelledby="sls"><title id="sls"></title><text class="hd" x="190" y="18" text-anchor="middle">2021</text><text class="hd" x="450" y="18" text-anchor="middle">2025</text><line x1="190" x2="190" y1="28" y2="318" stroke="#ffffff14"/><line x1="450" x2="450" y1="28" y2="318" stroke="#ffffff14"/><g id="g"></g></svg></div>
<style>
html,body{margin:0;height:100%;overflow:hidden}
*,*::before,*::after{box-sizing:border-box}button,input,select,textarea{font:inherit;color:inherit}button{cursor:pointer}:focus-visible{outline:2px solid var(--ring,#8ab4ff);outline-offset:3px}.sr{position:absolute;width:1px;height:1px;overflow:hidden;clip:rect(0 0 0 0);white-space:nowrap}body{background:radial-gradient(120% 90% at 50% 0,#151a26,#0a0c12 70%);color:#eef0f6;font-family:-apple-system,BlinkMacSystemFont,'Segoe UI',system-ui,sans-serif;-webkit-font-smoothing:antialiased;margin:0}body{display:grid;place-items:center}.cc{width:min(95vw,720px);max-height:96vh;padding:clamp(12px,3vmin,26px);border-radius:22px;background:#10131b;box-shadow:inset 0 0 0 1px #ffffff0f,0 40px 80px -40px #000;overflow:hidden}.cc header{display:flex;justify-content:space-between;align-items:baseline;gap:12px;margin-bottom:clamp(6px,2vmin,16px)}.cc h2{margin:0;font:400 clamp(15px,3vmin,20px)/1.2 Georgia,'Times New Roman',serif;letter-spacing:-.01em}.cc header span{font-size:clamp(10px,1.7vmin,12px);color:#8b93a8;white-space:nowrap}.cc svg{display:block;width:100%;height:auto;max-height:calc(96vh - 90px)}.seg{display:flex;gap:4px;padding:3px;border-radius:99px;background:#ffffff0a}.seg button{border:0;background:none;border-radius:99px;padding:5px 11px;font-size:12px;color:#aeb5c8;transition:background .3s,color .3s}.seg button[aria-pressed=true]{background:#e9ecf5;color:#10131b}.sl text{font:12px -apple-system,BlinkMacSystemFont,'Segoe UI',system-ui,sans-serif;fill:#cfd5e4;transition:opacity .35s}.sl text.v{font:12px ui-monospace,SFMono-Regular,Menlo,Consolas,monospace;fill:#8b93a8}.sl line.ln{stroke-width:2.2;stroke-linecap:round;transition:opacity .35s,stroke-width .35s}.sl circle{transition:opacity .35s}.sl .hd{font:600 11px ui-monospace,SFMono-Regular,Menlo,Consolas,monospace;letter-spacing:.16em;fill:#6f7890;text-transform:uppercase}.sl .dim .r:not(.on){opacity:.16}.sl .r.on line.ln{stroke-width:3.4}.sl .r{cursor:pointer}
@media (prefers-reduced-motion:reduce){*{animation:none!important}}
</style>
<script>
const RM=matchMedia('(prefers-reduced-motion: reduce)').matches;let LIVE=true;const _stop=[];
function stopDemo(){if(!LIVE)return;LIVE=false;_stop.forEach(f=>f())}
['pointerdown','pointermove','keydown','wheel','touchstart'].forEach(t=>addEventListener(t,stopDemo,{once:true,passive:true,capture:true}));
function demo(fn,ms){const id=setInterval(()=>{if(LIVE)fn()},ms);_stop.push(()=>clearInterval(id));return id}
function later(fn,ms){const id=setTimeout(()=>{if(LIVE)fn()},ms);_stop.push(()=>clearTimeout(id));return id}
function loop(fn){let last=performance.now();(function f(n){const dt=Math.min(.05,(n-last)/1000);last=n;if(!document.hidden)fn(dt,n);requestAnimationFrame(f)})(last)}
const clamp=(v,a,b)=>v<a?a:v>b?b:v,lerp=(a,b,k)=>a+(b-a)*k,$=(s,r=document)=>r.querySelector(s),$$=(s,r=document)=>[...r.querySelectorAll(s)];
const ease=k=>1-Math.pow(1-k,4);function tween(dur,f){return new Promise(r=>{if(RM||!dur){f(1);r();return}const t0=performance.now();let done=false;(function st(n){if(done)return;const k=Math.min(1,(n-t0)/dur);f(ease(k));if(k<1)requestAnimationFrame(st);else{done=true;r()}})(t0);setTimeout(()=>{if(!done){done=true;f(1);r()}},dur+200)})}
const SLP=[["Harbourside", 62, 71, 48, 63], ["Old Market", 74, 69, 35, 39], ["Riverbend", 51, 66, 60, 72], ["North Hill", 58, 55, 72, 70], ["Canal Quarter", 80, 84, 28, 41], ["Elm Park", 45, 52, 77, 81], ["Station Row", 67, 58, 22, 30], ["Westgate", 39, 47, 54, 50]],g=$('#g'),NS='http://www.w3.org/2000/svg',XL=190,XR=450,Y0=40,Y1=310;let m=0,cur=SLP.map(()=>[50,50]),hov=-1;
const Y=v=>Y1-(v-20)/(90-20)*(Y1-Y0);
const R=SLP.map((s,i)=>{const e=document.createElementNS(NS,'g');e.setAttribute('class','r');e.setAttribute('tabindex','0');e.innerHTML='<line class="ln"/><circle r="4"/><circle r="4"/><text text-anchor="end"></text><text class="v" text-anchor="end"></text><text></text><text class="v"></text>';g.appendChild(e);
 const on=()=>{hov=i;paint()},off=()=>{hov=-1;paint()};e.addEventListener('pointerenter',on);e.addEventListener('focus',on);e.addEventListener('pointerleave',off);e.addEventListener('blur',off);return e});
function spread(ys){const o=ys.map((y,i)=>({y,i})).sort((a,b)=>a.y-b.y);for(let it=0;it<30;it++)for(let k=1;k<o.length;k++){const d=o[k].y-o[k-1].y;if(d<15){const p=(15-d)/2;o[k].y+=p;o[k-1].y-=p}}const out=[];o.forEach(q=>out[q.i]=q.y);return out}
function paint(){const yl=cur.map(c=>Y(c[0])),yr=cur.map(c=>Y(c[1])),ll=spread(yl),lr=spread(yr);
 R.forEach((e,i)=>{const[a,b]=cur[i],col=b>=a?'#7fe0b0':'#ff9a8a',[ln,c1,c2,t1,v1,t2,v2]=e.children;
  ln.setAttribute('x1',XL);ln.setAttribute('x2',XR);ln.setAttribute('y1',yl[i]);ln.setAttribute('y2',yr[i]);ln.setAttribute('stroke',col);
  c1.setAttribute('cx',XL);c1.setAttribute('cy',yl[i]);c2.setAttribute('cx',XR);c2.setAttribute('cy',yr[i]);c1.setAttribute('fill',col);c2.setAttribute('fill',col);
  t1.setAttribute('x',XL-40);t1.setAttribute('y',ll[i]+4);t1.textContent=SLP[i][0];v1.setAttribute('x',XL-12);v1.setAttribute('y',ll[i]+4);v1.textContent=Math.round(a);
  v2.setAttribute('x',XR+12);v2.setAttribute('y',lr[i]+4);v2.textContent=Math.round(b);t2.setAttribute('x',XR+40);t2.setAttribute('y',lr[i]+4);t2.textContent=SLP[i][0];
  e.classList.toggle('on',i===hov);e.setAttribute('aria-label',`${SLP[i][0]}: ${Math.round(a)} to ${Math.round(b)}`)});g.classList.toggle('dim',hov>=0)}
function go(k){m=k;const to=SLP.map(s=>[s[1+m*2],s[2+m*2]]),from=cur.map(c=>c.slice());$('#sls').textContent=['Walkability','Green space'][m]+', 2021 to 2025: '+SLP.map((s,i)=>s[0]+' '+to[i][0]+' to '+to[i][1]).join(', ');
 tween(900,e=>{cur=from.map((f,i)=>[lerp(f[0],to[i][0],e),lerp(f[1],to[i][1],e)]);paint()})}
$$('#sg button').forEach((b,i)=>b.onclick=()=>{$$('#sg button').forEach((x,j)=>x.setAttribute('aria-pressed',i===j));go(i)});go(0);
let k=0;demo(()=>{k++;if(k%6===0){hov=-1;$$('#sg button')[m?0:1].click()}else{hov=(hov+1)%SLP.length;paint()}},1500);_stop.push(()=>{hov=-1;paint()});
</script>
```
