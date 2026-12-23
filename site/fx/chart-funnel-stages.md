# Funnel Stage Chart (Charts & Data)

> A horizontal funnel of tapering bands whose widths ease in stage by stage, with conversion and drop-off percentages that count up between bands and a highlighted largest leak.

Source: https://promptium-jet.vercel.app/fx/chart-funnel-stages.md · Live demo: https://promptium-jet.vercel.app/fx/run.html#chart-funnel-stages · Library: https://promptium-jet.vercel.app

Tags: chart, funnel, conversion, svg, analytics

License: MIT (free for personal and commercial use). See https://promptium-jet.vercel.app/legal.html

## Instructions for the AI implementing this

1. The code below is a complete, working HTML snippet with no libraries (the Fonts effects only load Google Fonts). Recreate the same visual effect in the user's project.
2. Adapt it to the user's stack (plain HTML, React, Vue, Svelte, Next.js, etc.). In React, put the markup in JSX, the CSS in the component's stylesheet, and run the script in a `useEffect` with cleanup (cancel `requestAnimationFrame`, remove event listeners).
3. Scope it: the demo fills the whole viewport (`html, body` rules, `position: fixed`, `innerWidth`). If the user wants it inside a section, size it to that container instead (use the container's `getBoundingClientRect()` and a `ResizeObserver`), and prefix CSS class names to avoid collisions.
4. Keep the auto-demo behavior only if the user wants motion without interaction; otherwise remove it (scripts that animate on their own until a pointer event, or toggle a `.demo` class).
5. Respect `prefers-reduced-motion` and keep `devicePixelRatio` handling for sharp canvases. A canvas needs both its pixel size (`width`/`height` attributes, times devicePixelRatio) and a CSS size (for example `width:100%;height:100%`), or it will look cropped on high-density screens.
6. If the code loads Google Fonts, keep the `<link>` tags (or self-host the same font files, which are under the SIL Open Font License).

## Customize

- `FUN`: stage labels and counts
- `taper`: band height follows the count
- `stagger (220ms)`: delay between stages

## Code

```html
<div class="cc"><header><h2>Signup funnel</h2><span>Last quarter, sample data</span></header><div class="fn"><svg id="sv" viewBox="0 0 640 230" role="img" aria-labelledby="fsum"><title id="fsum"></title><defs><linearGradient id="fg" x1="0" x2="1"><stop offset="0" stop-color="#7c9cff"/><stop offset="1" stop-color="#b38cff"/></linearGradient></defs><g id="g"></g></svg></div></div>
<style>
html,body{margin:0;height:100%;overflow:hidden}
*,*::before,*::after{box-sizing:border-box}button,input,select,textarea{font:inherit;color:inherit}button{cursor:pointer}:focus-visible{outline:2px solid var(--ring,#8ab4ff);outline-offset:3px}.sr{position:absolute;width:1px;height:1px;overflow:hidden;clip:rect(0 0 0 0);white-space:nowrap}body{background:#0b0d14;color:#eef0f6;font-family:-apple-system,BlinkMacSystemFont,'Segoe UI',system-ui,sans-serif;-webkit-font-smoothing:antialiased;margin:0}body{display:grid;place-items:center}.cc{width:min(94vw,680px);padding:22px;border-radius:22px;background:#11141d;box-shadow:inset 0 0 0 1px #ffffff0f,0 40px 80px -40px #000}.cc header{display:flex;justify-content:space-between;align-items:baseline;margin-bottom:14px}.cc h2{margin:0;font-size:17px}.cc header span{font-size:12px;color:#8d95ad}.fn svg{width:100%;height:auto;overflow:visible}.fn .bd{transition:opacity .3s}.fn text{font:12px -apple-system,BlinkMacSystemFont,'Segoe UI',system-ui,sans-serif;fill:#cfd6ea}.fn .ct{font:700 15px ui-monospace,SFMono-Regular,Menlo,Consolas,monospace;fill:#eef0f6}.fn .pc{font:600 11px ui-monospace,SFMono-Regular,Menlo,Consolas,monospace}.fn .lk{fill:#ff6b81}.fn .ok{fill:#62e3b5}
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
const FUN=[["Visited site", 48200], ["Viewed pricing", 21600], ["Started trial", 8400], ["Activated", 5100], ["Became customer", 1900]],g=$('#g');const NS='http://www.w3.org/2000/svg',W=640,BW=W/FUN.length,CY=120,HMAX=150;let D=FUN.map(f=>f[1]);
function build(){g.innerHTML='';const mx=D[0];const h=D.map(v=>Math.max(14,v/mx*HMAX));let worst=1,wv=1;for(let i=1;i<D.length;i++){const r=D[i]/D[i-1];if(r<wv){wv=r;worst=i}}
 D.forEach((v,i)=>{const x0=i*BW,x1=x0+BW-18,h0=h[i],h1=h[i+1]||h[i]*.8;const p=document.createElementNS(NS,'path');p.setAttribute('class','bd');p.setAttribute('fill','url(#fg)');p.setAttribute('opacity',(1-i*.12).toFixed(2));p.dataset.d=`M${x0} ${CY-h0/2} L${x1} ${CY-h1/2} L${x1} ${CY+h1/2} L${x0} ${CY+h0/2}Z`;p.setAttribute('d',`M${x0} ${CY} L${x0} ${CY} L${x0} ${CY} L${x0} ${CY}Z`);g.appendChild(p);
  g.insertAdjacentHTML('beforeend',`<text x="${x0}" y="20">${FUN[i][0]}</text><text class="ct" x="${x0}" y="${CY+HMAX/2+38}" data-v="${v}">0</text>`+(i?`<text class="pc ${i===worst?'lk':'ok'}" x="${x0-14}" y="${CY+4}" text-anchor="middle">${Math.round(v/D[i-1]*100)}%</text>`:''))});
 $('#fsum').textContent='Funnel: '+FUN.map((f,i)=>f[0]+' '+D[i]).join(', ')}
async function run(){build();const B=$$('.bd',g),T=$$('.ct',g);for(let i=0;i<B.length;i++){const tgt=B[i].dataset.d,from=B[i].getAttribute('d');const nums=s=>s.match(/-?[\d.]+/g).map(Number);const a=nums(from),b=nums(tgt);const v=+T[i].dataset.v;
  await tween(RM?0:420,k=>{let j=0;B[i].setAttribute('d',tgt.replace(/-?[\d.]+/g,()=>{const r=lerp(a[j],b[j],k).toFixed(1);j++;return r}));T[i].textContent=Math.round(v*k).toLocaleString('en-US')})}}
run();demo(()=>{D=FUN.map((f,i)=>Math.round(f[1]*(.8+Math.random()*.4)));for(let i=1;i<D.length;i++)D[i]=Math.min(D[i],Math.round(D[i-1]*.85));run()},4200);
</script>
```
