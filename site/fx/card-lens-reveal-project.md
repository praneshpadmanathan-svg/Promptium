# Blueprint Lens Project Card (Cards)

> A portfolio case-study card whose finished rendering hides its own blueprint: a glass lens follows the pointer and shows the measured line drawing underneath through a soft circular window that springs open on hover.

Source: https://promptium-jet.vercel.app/fx/card-lens-reveal-project.md · Live demo: https://promptium-jet.vercel.app/fx/run.html#card-lens-reveal-project · Library: https://promptium-jet.vercel.app

Tags: cards, portfolio, reveal, clip-path, svg

License: MIT (free for personal and commercial use). See https://promptium-jet.vercel.app/legal.html

## Instructions for the AI implementing this

1. The code below is a complete, working HTML snippet with no libraries (the Fonts effects only load Google Fonts). Recreate the same visual effect in the user's project.
2. Adapt it to the user's stack (plain HTML, React, Vue, Svelte, Next.js, etc.). In React, put the markup in JSX, the CSS in the component's stylesheet, and run the script in a `useEffect` with cleanup (cancel `requestAnimationFrame`, remove event listeners).
3. Scope it: the demo fills the whole viewport (`html, body` rules, `position: fixed`, `innerWidth`). If the user wants it inside a section, size it to that container instead (use the container's `getBoundingClientRect()` and a `ResizeObserver`), and prefix CSS class names to avoid collisions.
4. Keep the auto-demo behavior only if the user wants motion without interaction; otherwise remove it (scripts that animate on their own until a pointer event, or toggle a `.demo` class).
5. Respect `prefers-reduced-motion` and keep `devicePixelRatio` handling for sharp canvases. A canvas needs both its pixel size (`width`/`height` attributes, times devicePixelRatio) and a CSS size (for example `width:100%;height:100%`), or it will look cropped on high-density screens.
6. If the code loads Google Fonts, keep the `<link>` tags (or self-host the same font files, which are under the SIL Open Font License).

## Customize

- `GEO`: the shared shapes drawn once as paint and once as blueprint
- `--r (88px)`: lens radius when open
- `spring (.14)`: how closely the lens trails the pointer
- `blueprint colours`: #0e2a4a paper, #cfe3ff lines
- `caption text`: case study number, title and summary

## Code

```html
<article class="pc"><div class="im" id="im"><svg class="ly paint" id="lp" viewBox="0 0 800 500" preserveAspectRatio="xMidYMid slice" aria-hidden="true"></svg><svg class="ly blue" id="lb" viewBox="0 0 800 500" preserveAspectRatio="xMidYMid slice" aria-hidden="true"></svg><i class="ring" id="ring"><b>Blueprint</b></i></div><div class="cap"><div><small>Case study 04</small><h2>Harbor Residence</h2><p>A cliffside house stepped into three cantilevered volumes, opening every room to the sea.</p></div><a href="#" aria-label="View project">&#8594;</a></div></article>
<style>
html,body{margin:0;height:100%;overflow:hidden}
*,*::before,*::after{box-sizing:border-box}button,input,select,textarea{font:inherit;color:inherit}button{cursor:pointer}:focus-visible{outline:2px solid var(--ring,#8ab4ff);outline-offset:3px}.sr{position:absolute;width:1px;height:1px;overflow:hidden;clip:rect(0 0 0 0);white-space:nowrap}body{background:#0d0e10;color:#eef0f6;font-family:-apple-system,BlinkMacSystemFont,'Segoe UI',system-ui,sans-serif;-webkit-font-smoothing:antialiased;margin:0}body{display:grid;place-items:center}.pc{width:min(92vw,560px);border-radius:22px;background:#f3f1ec;color:#191815;overflow:hidden;box-shadow:0 40px 80px -40px #000d}.im{position:relative;height:min(58vh,330px);overflow:hidden;cursor:none;touch-action:none}.ly{position:absolute;inset:0;width:100%;height:100%}.blue{clip-path:circle(var(--r,0px) at var(--x,50%) var(--y,50%))}.ring{position:absolute;left:0;top:0;width:calc(var(--r,0px)*2);height:calc(var(--r,0px)*2);border-radius:50%;transform:translate(calc(var(--x,50%) - var(--r,0px)),calc(var(--y,50%) - var(--r,0px)));box-shadow:inset 0 0 0 1.5px #ffffffd0,inset 0 0 22px #ffffff50,0 12px 30px -8px #0008;pointer-events:none}.ring b{position:absolute;left:50%;bottom:-26px;transform:translateX(-50%);font:600 10px ui-monospace,SFMono-Regular,Menlo,Consolas,monospace;letter-spacing:.16em;text-transform:uppercase;color:#fff;background:#0e2a4acc;padding:3px 7px;border-radius:6px;white-space:nowrap;opacity:calc(var(--o,0))}.cap{display:flex;justify-content:space-between;align-items:flex-end;gap:16px;padding:clamp(12px,3vmin,22px)}.cap small{font:600 10px ui-monospace,SFMono-Regular,Menlo,Consolas,monospace;letter-spacing:.18em;text-transform:uppercase;color:#8a857a}.cap h2{margin:4px 0 4px;font:400 clamp(18px,4vmin,28px)/1.1 Georgia,'Times New Roman',serif;letter-spacing:-.015em}.cap p{margin:0;font-size:clamp(11px,1.9vmin,13.5px);color:#5e5a52;max-width:34ch}.cap a{flex:none;width:44px;height:44px;border-radius:50%;display:grid;place-items:center;background:#191815;color:#f3f1ec;text-decoration:none;transition:transform .4s cubic-bezier(.16,1,.3,1)}.cap a:hover,.cap a:focus-visible{transform:rotate(-45deg)}@media (max-height:300px){.cap p{display:none}}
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
const im=$('#im');
const GEO=[['r',90,250,260,70],['r',300,190,300,60],['r',220,250,250,80],['r',470,250,140,80],['c',640,120,44],['p','M0 330 C160 300 260 340 400 330 S650 300 800 320 L800 500 L0 500Z'],['r',340,340,220,22],['t',150,300,28],['t',190,312,20],['t',680,290,34]];
function draw(el,blue){const N='http://www.w3.org/2000/svg';let h='';
 if(blue){h+='<defs><pattern id="gp" width="20" height="20" patternUnits="userSpaceOnUse"><path d="M20 0H0V20" fill="none" stroke="#ffffff14"/></pattern></defs><rect width="800" height="500" fill="#0e2a4a"/><rect width="800" height="500" fill="url(#gp)"/>'}
 else{h+='<defs><linearGradient id="sk" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#e9d8c4"/><stop offset=".7" stop-color="#f6e7d3"/></linearGradient><linearGradient id="sea" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#7c9a96"/><stop offset="1" stop-color="#3f5d5c"/></linearGradient></defs><rect width="800" height="500" fill="url(#sk)"/><rect y="300" width="800" height="200" fill="url(#sea)"/>'}
 const st='fill="none" stroke="#cfe3ff" stroke-width="1.6"';const fills=['#2a2723','#ece6dc','#3a3530','#d9d1c4'];let fi=0;
 GEO.forEach(g=>{const[k,...a]=g;if(k==='r')h+=blue?`<rect x="${a[0]}" y="${a[1]}" width="${a[2]}" height="${a[3]}" ${st}/><line x1="${a[0]}" y1="${a[1]-10}" x2="${a[0]+a[2]}" y2="${a[1]-10}" stroke="#7fb0ff" stroke-width="1"/><text x="${a[0]+a[2]/2}" y="${a[1]-14}" fill="#9cc4ff" font-size="11" font-family="monospace" text-anchor="middle">${(a[2]/24).toFixed(1)} m</text>`:`<rect x="${a[0]}" y="${a[1]}" width="${a[2]}" height="${a[3]}" fill="${fills[fi++%4]}"/><rect x="${a[0]+8}" y="${a[1]+a[3]*.25}" width="${a[2]-16}" height="${a[3]*.45}" fill="#f7d9a8" opacity=".55"/>`;
  else if(k==='c')h+=blue?`<circle cx="${a[0]}" cy="${a[1]}" r="${a[2]}" ${st} stroke-dasharray="4 5"/><path d="M${a[0]-60} ${a[1]}h120M${a[0]} ${a[1]-60}v120" stroke="#7fb0ff" stroke-width=".8"/>`:`<circle cx="${a[0]}" cy="${a[1]}" r="${a[2]}" fill="#f4b183"/>`;
  else if(k==='p')h+=blue?`<path d="${a[0]}" ${st}/>`:`<path d="${a[0]}" fill="#5b5145"/>`;
  else if(k==='t')h+=blue?`<circle cx="${a[0]}" cy="${a[1]}" r="${a[2]}" ${st}/><line x1="${a[0]}" y1="${a[1]}" x2="${a[0]}" y2="${a[1]+a[2]+16}" stroke="#cfe3ff"/>`:`<circle cx="${a[0]}" cy="${a[1]}" r="${a[2]}" fill="#4d6b4f"/><rect x="${a[0]-2}" y="${a[1]+a[2]-4}" width="4" height="20" fill="#3a3028"/>`});
 if(blue)h+='<text x="24" y="476" fill="#9cc4ff" font-size="12" font-family="monospace" letter-spacing="2">SECTION A-A · 1:200</text>';el.innerHTML=h}
draw($('#lp'),false);draw($('#lb'),true);
let x=0,y=0,tx=0,ty=0,r=0,tr=0;const R=()=>Math.min(88,im.clientHeight*.3);
im.addEventListener('pointermove',e=>{const b=im.getBoundingClientRect();tx=e.clientX-b.left;ty=e.clientY-b.top;tr=R()});im.addEventListener('pointerleave',()=>tr=0);im.addEventListener('pointerdown',e=>{const b=im.getBoundingClientRect();tx=e.clientX-b.left;ty=e.clientY-b.top;tr=R()});
let t=0;loop(dt=>{t+=dt;if(LIVE){const w=im.clientWidth,h=im.clientHeight;tx=w*(.5+.36*Math.sin(t*.6));ty=h*(.5+.28*Math.sin(t*1.05+.8));tr=R()}
 const k=RM?1:.14;x=lerp(x||tx,tx,k);y=lerp(y||ty,ty,k);r=lerp(r,tr,RM?1:.1);im.style.setProperty('--x',x.toFixed(1)+'px');im.style.setProperty('--y',y.toFixed(1)+'px');im.style.setProperty('--r',r.toFixed(1)+'px');im.style.setProperty('--o',(r/R()).toFixed(2))});
</script>
```
