# Donut Draw Chart (Charts & Data)

> A donut chart whose segments draw themselves around the ring one after another; hover, focus or tap a slice or its legend row and it eases outward while the centre shows its share.

Source: https://promptium-jet.vercel.app/fx/chart-donut-draw.md · Live demo: https://promptium-jet.vercel.app/fx/run.html#chart-donut-draw · Library: https://promptium-jet.vercel.app

Tags: chart, donut, svg, legend, interactive

License: MIT (free for personal and commercial use). See https://promptium-jet.vercel.app/legal.html

## Instructions for the AI implementing this

1. The code below is a complete, working HTML snippet with no libraries (the Fonts effects only load Google Fonts). Recreate the same visual effect in the user's project.
2. Adapt it to the user's stack (plain HTML, React, Vue, Svelte, Next.js, etc.). In React, put the markup in JSX, the CSS in the component's stylesheet, and run the script in a `useEffect` with cleanup (cancel `requestAnimationFrame`, remove event listeners).
3. Scope it: the demo fills the whole viewport (`html, body` rules, `position: fixed`, `innerWidth`). If the user wants it inside a section, size it to that container instead (use the container's `getBoundingClientRect()` and a `ResizeObserver`), and prefix CSS class names to avoid collisions.
4. Keep the auto-demo behavior only if the user wants motion without interaction; otherwise remove it (scripts that animate on their own until a pointer event, or toggle a `.demo` class).
5. Respect `prefers-reduced-motion` and keep `devicePixelRatio` handling for sharp canvases. A canvas needs both its pixel size (`width`/`height` attributes, times devicePixelRatio) and a CSS size (for example `width:100%;height:100%`), or it will look cropped on high-density screens.
6. If the code loads Google Fonts, keep the `<link>` tags (or self-host the same font files, which are under the SIL Open Font License).

## Customize

- `DON`: label, value and colour per slice
- `GAP (2deg)`: space between slices
- `pop (8px)`: how far the active slice moves out

## Code

```html
<div class="cc"><header><h2>Traffic sources</h2><span>Last 30 days</span></header><div class="dw"><svg id="sv" viewBox="-120 -120 240 240" role="img" aria-labelledby="dsum"><title id="dsum">Traffic share by source</title><g id="sg"></g><text class="ctr" id="cv" y="6">100%</text><text class="ctl" id="cl" y="26">All sources</text></svg><ul class="lg" id="lg"></ul></div></div>
<style>
html,body{margin:0;height:100%;overflow:hidden}
*,*::before,*::after{box-sizing:border-box}button,input,select,textarea{font:inherit;color:inherit}button{cursor:pointer}:focus-visible{outline:2px solid var(--ring,#8ab4ff);outline-offset:3px}.sr{position:absolute;width:1px;height:1px;overflow:hidden;clip:rect(0 0 0 0);white-space:nowrap}body{background:#0b0d14;color:#eef0f6;font-family:-apple-system,BlinkMacSystemFont,'Segoe UI',system-ui,sans-serif;-webkit-font-smoothing:antialiased;margin:0}body{display:grid;place-items:center}.cc{width:min(94vw,680px);padding:22px;border-radius:22px;background:#11141d;box-shadow:inset 0 0 0 1px #ffffff0f,0 40px 80px -40px #000}.cc header{display:flex;justify-content:space-between;align-items:baseline;margin-bottom:14px}.cc h2{margin:0;font-size:17px}.cc header span{font-size:12px;color:#8d95ad}.dw{display:flex;gap:26px;align-items:center;flex-wrap:wrap;justify-content:center}.dw svg{width:230px;height:230px;overflow:visible}.dw path{fill:none;stroke-width:30;stroke-linecap:butt;transition:transform .35s cubic-bezier(.3,1.4,.4,1),opacity .3s;cursor:pointer;outline:0}.dw svg.hv path:not(.on){opacity:.35}.ctr{font:700 34px -apple-system,BlinkMacSystemFont,'Segoe UI',system-ui,sans-serif;fill:#eef0f6;text-anchor:middle}.ctl{font:500 12px -apple-system,BlinkMacSystemFont,'Segoe UI',system-ui,sans-serif;fill:#8d95ad;text-anchor:middle}.lg{list-style:none;margin:0;padding:0;display:grid;gap:6px;min-width:180px}.lg li button{display:flex;width:100%;align-items:center;gap:10px;padding:8px 10px;border:0;border-radius:10px;background:none;text-align:left;font-size:13px;color:#cfd6ea}.lg li button:hover,.lg li button.on{background:#ffffff0d}.lg i{width:10px;height:10px;border-radius:3px;background:var(--c)}.lg b{margin-left:auto;font:600 13px ui-monospace,SFMono-Regular,Menlo,Consolas,monospace}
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
const DON=[["Direct", 38, "#7c9cff"], ["Search", 27, "#62e3b5"], ["Social", 18, "#ff8fb1"], ["Referral", 11, "#ffc26b"], ["Email", 6, "#b38cff"]],sg=$('#sg'),sv=$('#sv'),lg=$('#lg');const GAP=2,R=90,TOT=DON.reduce((s,d)=>s+d[1],0);const NS='http://www.w3.org/2000/svg';
const arc=(a0,a1)=>{const p=a=>[Math.cos((a-90)*Math.PI/180)*R,Math.sin((a-90)*Math.PI/180)*R];const [x0,y0]=p(a0),[x1,y1]=p(a1);return `M${x0.toFixed(2)} ${y0.toFixed(2)} A${R} ${R} 0 ${a1-a0>180?1:0} 1 ${x1.toFixed(2)} ${y1.toFixed(2)}`};
let a=0;const S=DON.map(([n,v,c],i)=>{const sp=v/TOT*360,a0=a+GAP/2,a1=a+sp-GAP/2,mid=(a0+a1)/2;a+=sp;const p=document.createElementNS(NS,'path');p.setAttribute('d',arc(a0,a1));p.setAttribute('stroke',c);p.setAttribute('tabindex','0');p.setAttribute('role','img');p.setAttribute('aria-label',`${n}: ${v}%`);sg.appendChild(p);
 const li=document.createElement('li');li.innerHTML=`<button style="--c:${c}"><i></i>${n}<b>${v}%</b></button>`;lg.appendChild(li);const bt=$('button',li);const m=(mid-90)*Math.PI/180;return{p,bt,n,v,dx:Math.cos(m)*8,dy:Math.sin(m)*8,len:sp/360*2*Math.PI*R}});
function on(i){sv.classList.toggle('hv',i>=0);S.forEach((s,k)=>{const o=k===i;s.p.classList.toggle('on',o);s.bt.classList.toggle('on',o);s.p.style.transform=o?`translate(${s.dx}px,${s.dy}px)`:''});$('#cv').textContent=i>=0?S[i].v+'%':'100%';$('#cl').textContent=i>=0?S[i].n:'All sources'}
S.forEach((s,i)=>{[s.p,s.bt].forEach(el=>{el.addEventListener('mouseenter',()=>on(i));el.addEventListener('focus',()=>on(i));el.addEventListener('mouseleave',()=>on(-1));el.addEventListener('blur',()=>on(-1));el.addEventListener('click',()=>on(i))})});
async function drawIn(){on(-1);S.forEach(s=>{s.p.style.strokeDasharray=s.len+' '+(s.len+10);s.p.style.strokeDashoffset=s.len});for(const s of S){await tween(380,k=>{s.p.style.strokeDashoffset=s.len*(1-k)})}}
drawIn();let k=0;demo(()=>{const s=k++%(S.length+2);if(s<S.length)on(s);else if(s===S.length)on(-1);else drawIn()},1300);
</script>
```
