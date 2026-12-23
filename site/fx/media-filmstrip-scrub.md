# Filmstrip Hover Scrub (Image & Media)

> A video thumbnail you scrub by moving across it: a time-lapse of the sun crossing a valley plays frame by frame under the pointer, with a filmstrip and progress bar that track the current frame.

Source: https://promptium-jet.vercel.app/fx/media-filmstrip-scrub.md · Live demo: https://promptium-jet.vercel.app/fx/run.html#media-filmstrip-scrub · Library: https://promptium-jet.vercel.app

Tags: media, thumbnail, scrub, time-lapse, canvas

License: MIT (free for personal and commercial use). See https://promptium-jet.vercel.app/legal.html

## Instructions for the AI implementing this

1. The code below is a complete, working HTML snippet with no libraries (the Fonts effects only load Google Fonts). Recreate the same visual effect in the user's project.
2. Adapt it to the user's stack (plain HTML, React, Vue, Svelte, Next.js, etc.). In React, put the markup in JSX, the CSS in the component's stylesheet, and run the script in a `useEffect` with cleanup (cancel `requestAnimationFrame`, remove event listeners).
3. Scope it: the demo fills the whole viewport (`html, body` rules, `position: fixed`, `innerWidth`). If the user wants it inside a section, size it to that container instead (use the container's `getBoundingClientRect()` and a `ResizeObserver`), and prefix CSS class names to avoid collisions.
4. Keep the auto-demo behavior only if the user wants motion without interaction; otherwise remove it (scripts that animate on their own until a pointer event, or toggle a `.demo` class).
5. Respect `prefers-reduced-motion` and keep `devicePixelRatio` handling for sharp canvases. A canvas needs both its pixel size (`width`/`height` attributes, times devicePixelRatio) and a CSS size (for example `width:100%;height:100%`), or it will look cropped on high-density screens.
6. If the code loads Google Fonts, keep the `<link>` tags (or self-host the same font files, which are under the SIL Open Font License).

## Customize

- `FRAMES (16)`: number of generated frames
- `strip`: filmstrip thumbnails below
- `keyboard`: arrow keys step one frame

## Code

```html
<div class="cd"><div class="th" id="th" tabindex="0" role="slider" aria-label="Scrub time-lapse" aria-valuemin="1" aria-valuemax="16" aria-valuenow="1"><canvas id="cv" aria-hidden="true"></canvas><i class="pb" id="pb"></i><span class="tc" id="tc">05:00</span></div><div class="fs" id="fs" aria-hidden="true"></div><div class="mt"><b>Valley, dawn to dusk</b><span>Time-lapse &middot; 0:42</span></div></div>
<style>
html,body{margin:0;height:100%;overflow:hidden}
*,*::before,*::after{box-sizing:border-box}button,input,select,textarea{font:inherit;color:inherit}button{cursor:pointer}:focus-visible{outline:2px solid var(--ring,#8ab4ff);outline-offset:3px}.sr{position:absolute;width:1px;height:1px;overflow:hidden;clip:rect(0 0 0 0);white-space:nowrap}body{background:#0a0b10;color:#eef0f6;font-family:-apple-system,BlinkMacSystemFont,'Segoe UI',system-ui,sans-serif;-webkit-font-smoothing:antialiased;margin:0}body{display:grid;place-items:center}.cd{width:min(92vw,520px)}.th{position:relative;aspect-ratio:16/9;border-radius:16px;overflow:hidden;cursor:ew-resize;touch-action:none;box-shadow:0 30px 60px -30px #000}.th canvas{width:100%;height:100%;display:block}.th:focus-visible{outline:3px solid #8ab4ff}.th .pb{position:absolute;left:0;bottom:0;height:3px;background:#ffcf5c;transition:width .08s}.th .tc{position:absolute;right:10px;top:10px;padding:4px 8px;border-radius:6px;background:#000a;font:600 11px ui-monospace,SFMono-Regular,Menlo,Consolas,monospace}.fs{display:grid;grid-auto-flow:column;gap:3px;margin-top:10px;padding:5px;border-radius:10px;background:#15171f}.fs canvas{width:100%;aspect-ratio:16/9;border-radius:3px;opacity:.45;transition:opacity .2s,transform .2s}.fs canvas.on{opacity:1;transform:translateY(-2px);outline:2px solid #ffcf5c}.mt{display:flex;justify-content:space-between;margin-top:10px;font-size:13px;color:#a3abc2}.mt b{color:#eef0f6}
@media (prefers-reduced-motion:reduce){*{animation:none!important}}
</style>
<script>
const RM=matchMedia('(prefers-reduced-motion: reduce)').matches;let LIVE=true;const _stop=[];
function stopDemo(){if(!LIVE)return;LIVE=false;_stop.forEach(f=>f())}
['pointerdown','pointermove','keydown','wheel','touchstart'].forEach(t=>addEventListener(t,stopDemo,{once:true,passive:true,capture:true}));
function demo(fn,ms){const id=setInterval(()=>{if(LIVE)fn()},ms);_stop.push(()=>clearInterval(id));return id}
function later(fn,ms){const id=setTimeout(()=>{if(LIVE)fn()},ms);_stop.push(()=>clearTimeout(id));return id}
const clamp=(v,a,b)=>v<a?a:v>b?b:v,lerp=(a,b,k)=>a+(b-a)*k,$=(s,r=document)=>r.querySelector(s),$$=(s,r=document)=>[...r.querySelectorAll(s)];
const PALS=[['#1d2b64','#f8a5c2','#ffd29d','#fff4d6','#3c2a6b','#120d2a'],['#0f4c75','#7fd3e8','#f6f1d1','#ffffff','#1b6f6a','#062b2b'],['#2d1b4e','#e96479','#f5b971','#ffe7b3','#5a2a4f','#1a0f24'],['#123524','#9cd3a8','#f1f7d4','#fffbe6','#2f6b3e','#0b1f14'],['#3a1c71','#d76d77','#ffaf7b','#fff0dc','#47295e','#170d26'],['#0b132b','#5bc0be','#e0fbfc','#ffffff','#1c2541','#05080f']];
function hx(h){return [1,3,5].map(i=>parseInt(h.slice(i,i+2),16))}function mixc(a,b,k){const A=hx(a),B=hx(b);return 'rgb('+A.map((v,i)=>Math.round(v+(B[i]-v)*k)).join(',')+')'}
function scene(w,h,seed,pi){const pal=PALS[pi%PALS.length],c=document.createElement('canvas');c.width=w;c.height=h;const g=c.getContext('2d');let s=(seed*9301+49297)%233280||1;const rnd=()=>(s=(s*16807)%2147483647)/2147483647;
 const sk=g.createLinearGradient(0,0,0,h);sk.addColorStop(0,pal[0]);sk.addColorStop(.55,pal[1]);sk.addColorStop(1,pal[2]);g.fillStyle=sk;g.fillRect(0,0,w,h);
 const sx=w*(.2+rnd()*.6),sy=h*(.18+rnd()*.22),sr=h*.075;const sg=g.createRadialGradient(sx,sy,0,sx,sy,sr*5);sg.addColorStop(0,pal[3]+'cc');sg.addColorStop(1,pal[3]+'00');g.fillStyle=sg;g.fillRect(0,0,w,h);g.fillStyle=pal[3];g.beginPath();g.arc(sx,sy,sr,0,7);g.fill();
 for(let i=0;i<40;i++){g.fillStyle='rgba(255,255,255,'+(rnd()*.5)+')';g.fillRect(rnd()*w,rnd()*h*.4,1.2,1.2)}
 for(let L=0;L<4;L++){const base=h*(.46+L*.13),amp=h*(.17-L*.03),p1=rnd()*9,p2=rnd()*9;g.fillStyle=mixc(pal[4],pal[5],L/3);g.beginPath();g.moveTo(0,h);for(let x=0;x<=w;x+=w/90){g.lineTo(x,base-Math.abs(Math.sin(x/w*(2+L)+p1))*amp*.7-Math.sin(x/w*11+p2)*amp*.2-rnd()*amp*.06)}g.lineTo(w,h);g.closePath();g.fill()}
 return c}
const sceneURL=(w,h,seed,pi)=>scene(w,h,seed,pi).toDataURL('image/jpeg',.86);
const th=$('#th'),cv=$('#cv'),g=cv.getContext('2d'),fs=$('#fs');const FRAMES=16,W=640,H=360;cv.width=W;cv.height=H;
function frame(i){const c=document.createElement('canvas');c.width=W;c.height=H;const x=c.getContext('2d'),k=i/(FRAMES-1),day=Math.sin(k*Math.PI);
 const sky=x.createLinearGradient(0,0,0,H);sky.addColorStop(0,mixc('#0b1030','#3b8cff',day));sky.addColorStop(.7,mixc('#ff7a59','#bfe6ff',day));sky.addColorStop(1,mixc('#ffb36b','#f4f9ff',day));x.fillStyle=sky;x.fillRect(0,0,W,H);
 const sx=W*(.08+k*.84),sy=H*(.8-day*.62);const sg=x.createRadialGradient(sx,sy,0,sx,sy,90);sg.addColorStop(0,'rgba(255,240,200,.9)');sg.addColorStop(1,'rgba(255,240,200,0)');x.fillStyle=sg;x.fillRect(0,0,W,H);x.fillStyle='#fff6dd';x.beginPath();x.arc(sx,sy,22,0,7);x.fill();
 [['#2c3a5a','#5b8a5a',.55,60,3],['#1e2840','#3d6b46',.68,46,5],['#121a2c','#244a33',.8,30,8]].forEach(([n,d,b,a,f])=>{x.fillStyle=mixc(n,d,day);x.beginPath();x.moveTo(0,H);for(let px=0;px<=W;px+=8)x.lineTo(px,H*b-Math.abs(Math.sin(px/W*f+b*9))*a);x.lineTo(W,H);x.fill()});return c}
const F=Array.from({length:FRAMES},(_,i)=>frame(i));F.forEach((f,i)=>{if(i%2)return;const t=document.createElement('canvas');t.width=96;t.height=54;t.getContext('2d').drawImage(f,0,0,96,54);t.dataset.i=i;fs.appendChild(t)});let cur=-1;
function show(i){i=clamp(Math.round(i),0,FRAMES-1);if(i===cur)return;cur=i;g.drawImage(F[i],0,0);$('#pb').style.width=(i/(FRAMES-1)*100)+'%';const m=300+i*56;$('#tc').textContent=String(Math.floor(m/60)).padStart(2,'0')+':'+String(m%60).padStart(2,'0');th.setAttribute('aria-valuenow',i+1);$$('canvas',fs).forEach(t=>t.classList.toggle('on',Math.abs(+t.dataset.i-i)<=1&&+t.dataset.i<=i))}
th.addEventListener('pointermove',e=>{const r=th.getBoundingClientRect();show((e.clientX-r.left)/r.width*(FRAMES-1))});th.addEventListener('keydown',e=>{if(e.key==='ArrowRight')show(cur+1);if(e.key==='ArrowLeft')show(cur-1)});show(0);
let t=0;(function dm(){if(!LIVE)return;t+=RM?.02:.006;show((Math.sin(t*2-Math.PI/2)*.5+.5)*(FRAMES-1));requestAnimationFrame(dm)})();
</script>
```
