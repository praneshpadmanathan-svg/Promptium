# Grain Dissolve (Page Transitions)

> The page burns away in an organic, grainy noise pattern with a thin ember edge, then the same pattern dissolves in reverse to bring up the next page.

Source: https://promptium-jet.vercel.app/fx/pt-grain-dissolve.md · Live demo: https://promptium-jet.vercel.app/fx/run.html#pt-grain-dissolve · Library: https://promptium-jet.vercel.app

Tags: page-transition, canvas, noise, dissolve, grain

License: MIT (free for personal and commercial use). See https://promptium-jet.vercel.app/legal.html

## Instructions for the AI implementing this

1. The code below is a complete, working HTML snippet with no libraries (the Fonts effects only load Google Fonts). Recreate the same visual effect in the user's project.
2. Adapt it to the user's stack (plain HTML, React, Vue, Svelte, Next.js, etc.). In React, put the markup in JSX, the CSS in the component's stylesheet, and run the script in a `useEffect` with cleanup (cancel `requestAnimationFrame`, remove event listeners).
3. Scope it: the demo fills the whole viewport (`html, body` rules, `position: fixed`, `innerWidth`). If the user wants it inside a section, size it to that container instead (use the container's `getBoundingClientRect()` and a `ResizeObserver`), and prefix CSS class names to avoid collisions.
4. Keep the auto-demo behavior only if the user wants motion without interaction; otherwise remove it (scripts that animate on their own until a pointer event, or toggle a `.demo` class).
5. Respect `prefers-reduced-motion` and keep `devicePixelRatio` handling for sharp canvases. A canvas needs both its pixel size (`width`/`height` attributes, times devicePixelRatio) and a CSS size (for example `width:100%;height:100%`), or it will look cropped on high-density screens.
6. If the code loads Google Fonts, keep the `<link>` tags (or self-host the same font files, which are under the SIL Open Font License).

## Customize

- `SC (4)`: noise cell size in CSS pixels
- `E (0.06)`: width of the glowing edge
- `INK / EMBER`: cover and edge colours
- `octaves`: two value-noise layers plus fine grain

## Code

```html
<main class="stage" style="--bg0:#0d0c0b"><section class="pg pa" data-i="0" aria-label="Studio index"><header class="nv"><b>Halden&nbsp;&amp;&nbsp;Roe</b><nav><span>Work</span><span>Studio</span><span>Contact</span></nav></header><div class="hx"><small>Architecture &amp; landscape</small><h1 class="ht">Buildings that<br><em>keep their quiet.</em></h1></div><ol class="pl"><li><span>01</span><b>House on the Dune</b><i class="v0 th" style="--a:#ecd9bd;--b:#a6532f;--c:#f7efe2"></i><span>2025</span></li><li><span>02</span><b>Reading Room</b><i class="v1 th" style="--a:#d4dccf;--b:#36533f;--c:#eef2e9"></i><span>2024</span></li><li><span>03</span><b>Bathhouse at Lund</b><i class="v2 th" style="--a:#d8d2e8;--b:#4a4272;--c:#f3f0f8"></i><span>2023</span></li></ol><button class="go" data-go="1">View project <span aria-hidden="true">&rarr;</span></button></section><section class="pg pb" data-i="1" aria-label="Project"><header class="nv"><b>Halden&nbsp;&amp;&nbsp;Roe</b><nav><span>Project 01 of 12</span></nav></header><div class="pj"><i class="hero" style="background:linear-gradient(#17130f,#17130f) 58% 72%/24% 15% no-repeat,linear-gradient(#f6e3c4,#f6e3c4) 63% 67.5%/5% 4% no-repeat,linear-gradient(#f6e3c4,#f6e3c4) 52% 67.5%/3% 4% no-repeat,radial-gradient(140% 60% at 28% 100%,#b97a4c 0 50%,transparent 50.5%),radial-gradient(120% 50% at 92% 100%,#7c4b31 0 50%,transparent 50.5%),radial-gradient(circle at 78% 28%,#fff1d8 0 6%,#fff1d855 6.5% 9%,transparent 9.5%),linear-gradient(180deg,#e7b487,#9a8aa0 70%,#6c7a9c)"></i><div class="tx"><small>Residential &middot; Coastal</small><h1 class="ht">House on<br><em>the Dune</em></h1><dl><div><dt>Year</dt><dd>2025</dd></div><div><dt>Area</dt><dd>210 m&sup2;</dd></div><div><dt>Status</dt><dd>Complete</dd></div></dl><p>A low timber house tucked behind the marram grass, with one long window facing the sea and a sheltered court for the windy months.</p></div></div><button class="go" data-go="0"><span aria-hidden="true">&larr;</span> All projects</button></section><canvas class="gd" aria-hidden="true"></canvas></main>
<style>
html,body{margin:0;height:100%;overflow:hidden}
*,*::before,*::after{box-sizing:border-box}button,input,select,textarea{font:inherit;color:inherit}button{cursor:pointer}:focus-visible{outline:2px solid var(--ring,#d9b27c);outline-offset:3px}.sr{position:absolute;width:1px;height:1px;overflow:hidden;clip:rect(0 0 0 0);white-space:nowrap}body{background:#0c0c0e;color:#ece8e1;font-family:-apple-system,BlinkMacSystemFont,'Segoe UI',system-ui,sans-serif;-webkit-font-smoothing:antialiased;margin:0}.v0{background:radial-gradient(circle at 66% 30%,var(--c) 0 9%,transparent 9.5%),radial-gradient(130% 55% at 18% 100%,var(--b) 0 49.5%,transparent 50%),radial-gradient(110% 46% at 88% 100%,#0000002e 0 49.5%,transparent 50%),linear-gradient(180deg,var(--a),var(--c))}.v1{background:repeating-linear-gradient(180deg,transparent 0 17px,#0000000f 17px 18px),radial-gradient(46% 34% at 50% 58%,var(--b) 0 99%,transparent 100%),linear-gradient(var(--c),var(--a))}.v2{background:radial-gradient(22% 15% at 50% 42%,var(--c) 99%,transparent 100%),linear-gradient(var(--c),var(--c)) 50% 100%/44% 58% no-repeat,linear-gradient(160deg,var(--a),var(--b))}.v3{background:radial-gradient(circle at 50% 56%,var(--c) 0 11%,var(--b) 11.5% 21%,var(--a) 21.5% 29%,var(--b) 29.5% 33%,transparent 33.5%),linear-gradient(200deg,var(--a),var(--c))}.v4{background:linear-gradient(112deg,transparent 0 40%,#ffffff5c 40% 53%,transparent 53.5%),linear-gradient(var(--c),var(--c)) 0 62%/100% 2px no-repeat,linear-gradient(180deg,var(--b) 0 62%,var(--a) 62%)}.stage{position:fixed;inset:0;overflow:hidden;background:var(--bg0,#0d0c0b)}.pg{position:absolute;inset:0;padding:clamp(14px,3vh,24px) 4vw;overflow:hidden;visibility:hidden}.pg.on{visibility:visible}.pa{background:#efe9de;color:#17140f}.pb{background:#151311;color:#efe9de}.nv{display:flex;justify-content:space-between;align-items:center;font-size:13px}.nv b{font:600 15px -apple-system,BlinkMacSystemFont,'Segoe UI',system-ui,sans-serif;letter-spacing:-.01em}.nv nav{display:flex;gap:18px;opacity:.65}.hx{margin:6vh 0 4vh}.hx small,.tx small{font:500 10.5px ui-monospace,SFMono-Regular,Menlo,Consolas,monospace;letter-spacing:.18em;text-transform:uppercase;opacity:.6}.ht{margin:10px 0 0;font:400 clamp(28px,6.2vw,76px)/1 'Iowan Old Style','Palatino Linotype',Palatino,'Book Antiqua',Georgia,serif;letter-spacing:-.03em}.ht em{color:#a5532d}.pb .ht em{color:#d9a679}.pl{list-style:none;margin:0;padding:0;border-top:1px solid #17140f22}.pl li{display:grid;grid-template-columns:2.4em 1fr 64px 3em;gap:14px;align-items:center;padding:10px 0;border-bottom:1px solid #17140f22;font-size:14px}.pl li>span{font:500 11px ui-monospace,SFMono-Regular,Menlo,Consolas,monospace;opacity:.55}.pl li>span:last-child{text-align:right}.th{display:block;width:64px;height:40px;border-radius:2px}.pj{display:grid;grid-template-columns:1.25fr 1fr;gap:4vw;margin-top:4vh;align-items:end}.hero{display:block;height:64vh;border-radius:3px}.tx dl{display:grid;grid-template-columns:repeat(3,1fr);gap:10px;margin:3vh 0 2vh;padding-top:12px;border-top:1px solid #efe9de26}.tx dt{font:500 10px ui-monospace,SFMono-Regular,Menlo,Consolas,monospace;letter-spacing:.14em;text-transform:uppercase;opacity:.55}.tx dd{margin:4px 0 0;font-size:14px}.tx p{font-size:14px;line-height:1.65;color:#b9b0a3;max-width:44ch;margin:0}.go{position:absolute;right:4vw;bottom:clamp(12px,3vh,24px);border:0;border-radius:999px;padding:12px 20px;font-size:13px;font-weight:600;background:#17140f;color:#efe9de;transition:transform .5s cubic-bezier(.16,1,.3,1)}.go:hover{transform:translateY(-2px)}.pb .go{background:#efe9de;color:#17140f}@media (max-width:640px){.pj{grid-template-columns:1fr;margin-top:2vh}.hero{height:30vh}.tx p,.pl li:nth-child(3){display:none}.nv nav span:not(:last-child){display:none}}@media (max-height:460px){.hx{margin:2vh 0}.pl li:nth-child(n+2){display:none}.hero{height:52vh}.tx dl,.tx p{display:none}}.gd{position:absolute;inset:0;width:100%;height:100%;z-index:5;pointer-events:none}
@media (prefers-reduced-motion:reduce){*{animation:none!important}}
</style>
<script>
const RM=matchMedia('(prefers-reduced-motion: reduce)').matches;let LIVE=true;const _stop=[];
function stopDemo(){if(!LIVE)return;LIVE=false;_stop.forEach(f=>f())}
['pointerdown','pointermove','keydown','wheel','touchstart'].forEach(t=>addEventListener(t,stopDemo,{once:true,passive:true,capture:true}));
function demo(fn,ms){const id=setInterval(()=>{if(LIVE&&!document.hidden)fn()},ms);_stop.push(()=>clearInterval(id));return id}
function later(fn,ms){const id=setTimeout(()=>{if(LIVE)fn()},ms);_stop.push(()=>clearTimeout(id));return id}
const clamp=(v,a,b)=>v<a?a:v>b?b:v,lerp=(a,b,k)=>a+(b-a)*k,$=(s,r=document)=>r.querySelector(s),$$=(s,r=document)=>[...r.querySelectorAll(s)];
const P=$$('.pg'),stage=$('.stage');let cur=0,busy=false;
function show(i){P.forEach((p,k)=>{const on=k===i;p.classList.toggle('on',on);p.setAttribute('aria-hidden',!on);p.inert=!on})}
function A(el,k,o){return new Promise(r=>{const op=Object.assign({duration:600,easing:'cubic-bezier(.76,0,.24,1)',fill:'both'},o);const a=el.animate(k,op);let d=false;const f=()=>{if(!d){d=true;r(a)}};a.onfinish=f;setTimeout(f,op.duration+(op.delay||0)+150)})}
const wait=ms=>new Promise(r=>setTimeout(r,ms));const clean=(...e)=>e.forEach(el=>el&&el.getAnimations&&el.getAnimations().forEach(a=>a.cancel()));
function run(dur,f){return new Promise(res=>{const t0=performance.now();let done=false;const end=()=>{if(!done){done=true;f(1);res()}};(function st(n){if(done)return;const p=Math.min(1,(n-t0)/dur);f(p);p<1?requestAnimationFrame(st):end()})(t0);setTimeout(end,dur+250)})}
async function go(i,ev){if(busy||i===cur)return;busy=true;const from=P[cur],to=P[i];const swap=()=>{show(i);cur=i};
 try{if(RM)swap();else await T(from,to,swap,ev)}finally{clean(from,to);from.style.zIndex=to.style.zIndex='';busy=false}}
$$('[data-go]').forEach(b=>b.addEventListener('click',e=>go(+b.dataset.go,e)));show(0);
demo(()=>go(1-cur),4200);
const cv=$('.gd'),g=cv.getContext('2d');const SC=4,E=.06,INK=[22,19,15],EMB=[236,170,104];let lw=0,lh=0,N=null,off,og,img;
const hs=(x,y)=>{let h=Math.imul(x|0,374761393)+Math.imul(y|0,668265263);h=Math.imul(h^(h>>>13),1274126177);return((h^(h>>>16))>>>0)/4294967295};
function vn(x,y){const xi=Math.floor(x),yi=Math.floor(y),u=x-xi,v=y-yi,a=hs(xi,yi),b=hs(xi+1,yi),c=hs(xi,yi+1),d=hs(xi+1,yi+1),su=u*u*(3-2*u),sv=v*v*(3-2*v);return a+(b-a)*su+(c-a)*sv+(a-b-c+d)*su*sv}
function build(){const dpr=Math.min(devicePixelRatio||1,2);cv.width=innerWidth*dpr;cv.height=innerHeight*dpr;lw=Math.ceil(innerWidth/SC);lh=Math.ceil(innerHeight/SC);N=new Float32Array(lw*lh);const sd=Math.floor(Math.random()*9999);let mn=9,mx=-9;
 for(let y=0;y<lh;y++)for(let x=0;x<lw;x++){const n=vn(x/22+sd,y/22)*.58+vn(x/8+sd,y/8+sd)*.27+hs(x+sd,y*7+3)*.15;N[y*lw+x]=n;if(n<mn)mn=n;if(n>mx)mx=n}
 for(let i=0;i<N.length;i++)N[i]=(N[i]-mn)/(mx-mn||1);off=document.createElement('canvas');off.width=lw;off.height=lh;og=off.getContext('2d');img=og.createImageData(lw,lh)}
function draw(p,rev){const t=p*(1+2*E)-E,d=img.data;for(let i=0,j=0;i<N.length;i++,j+=4){const s=rev?N[i]-t:t-N[i];if(s<=0){d[j+3]=0;continue}const k=s>E?1:s/E;d[j]=lerp(EMB[0],INK[0],k);d[j+1]=lerp(EMB[1],INK[1],k);d[j+2]=lerp(EMB[2],INK[2],k);d[j+3]=255}
 og.putImageData(img,0,0);g.clearRect(0,0,cv.width,cv.height);g.imageSmoothingEnabled=true;g.drawImage(off,0,0,cv.width,cv.height)}
const io=p=>p<.5?2*p*p:1-Math.pow(-2*p+2,2)/2;
async function T(from,to,swap){build();await run(950,p=>draw(io(p),false));swap();await wait(80);await run(950,p=>draw(io(p),true));g.clearRect(0,0,cv.width,cv.height)}
</script>
```
