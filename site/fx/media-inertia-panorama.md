# Inertia Panorama Viewer (Image & Media)

> A seamless 360 degree landscape you fling sideways: it glides on with momentum and eases to rest, wraps endlessly, and keeps a compass ruler, a heading readout and a minimap window in step with the view.

Source: https://promptium-jet.vercel.app/fx/media-inertia-panorama.md · Live demo: https://promptium-jet.vercel.app/fx/run.html#media-inertia-panorama · Library: https://promptium-jet.vercel.app

Tags: media, panorama, drag, inertia, canvas

License: MIT (free for personal and commercial use). See https://promptium-jet.vercel.app/legal.html

## Instructions for the AI implementing this

1. The code below is a complete, working HTML snippet with no libraries (the Fonts effects only load Google Fonts). Recreate the same visual effect in the user's project.
2. Adapt it to the user's stack (plain HTML, React, Vue, Svelte, Next.js, etc.). In React, put the markup in JSX, the CSS in the component's stylesheet, and run the script in a `useEffect` with cleanup (cancel `requestAnimationFrame`, remove event listeners).
3. Scope it: the demo fills the whole viewport (`html, body` rules, `position: fixed`, `innerWidth`). If the user wants it inside a section, size it to that container instead (use the container's `getBoundingClientRect()` and a `ResizeObserver`), and prefix CSS class names to avoid collisions.
4. Keep the auto-demo behavior only if the user wants motion without interaction; otherwise remove it (scripts that animate on their own until a pointer event, or toggle a `.demo` class).
5. Respect `prefers-reduced-motion` and keep `devicePixelRatio` handling for sharp canvases. A canvas needs both its pixel size (`width`/`height` attributes, times devicePixelRatio) and a CSS size (for example `width:100%;height:100%`), or it will look cropped on high-density screens.
6. If the code loads Google Fonts, keep the `<link>` tags (or self-host the same font files, which are under the SIL Open Font License).

## Customize

- `PW x PH (3000 x 600)`: size of the generated panorama
- `friction (2.6 per second)`: how quickly a fling slows
- `ridge harmonics (1, 2, 3, 5, 8, 13)`: integer frequencies that keep the horizon seamless
- `ruler step (15 degrees)`: spacing of compass ticks
- `auto-pan (34 px/s)`: demo drift speed

## Code

```html
<div class="pn" id="pn" role="application" aria-label="Panorama. Drag or use the arrow keys to look around" tabindex="0"><canvas id="cv"></canvas></div><div class="hd" aria-live="off"><small>Heading</small><b id="hdg">N 000&deg;</b></div><div class="mm"><canvas id="mc" aria-hidden="true"></canvas></div>
<style>
html,body{margin:0;height:100%;overflow:hidden}
*,*::before,*::after{box-sizing:border-box}button,input,select,textarea{font:inherit;color:inherit}button{cursor:pointer}:focus-visible{outline:2px solid var(--ring,#8ab4ff);outline-offset:3px}.sr{position:absolute;width:1px;height:1px;overflow:hidden;clip:rect(0 0 0 0);white-space:nowrap}body{background:#08090c;color:#eef0f6;font-family:-apple-system,BlinkMacSystemFont,'Segoe UI',system-ui,sans-serif;-webkit-font-smoothing:antialiased;margin:0}.pn{position:fixed;inset:0;touch-action:none;cursor:grab}.pn.dr{cursor:grabbing}.pn canvas{display:block;width:100%;height:100%}.hd{position:fixed;left:50%;top:clamp(26px,9vh,60px);transform:translateX(-50%);text-align:center;color:#fff;pointer-events:none;text-shadow:0 1px 12px #0009}.hd b{display:block;font:300 clamp(22px,6vmin,44px) ui-monospace,SFMono-Regular,Menlo,Consolas,monospace;letter-spacing:.04em}.hd small{font:600 10px ui-monospace,SFMono-Regular,Menlo,Consolas,monospace;letter-spacing:.3em;opacity:.8}.mm{position:fixed;left:50%;bottom:clamp(10px,4vh,28px);transform:translateX(-50%);width:min(70vw,420px);height:clamp(22px,7vh,46px);border-radius:8px;overflow:hidden;box-shadow:0 0 0 1px #ffffff40,0 10px 30px #0008;pointer-events:none}.mm canvas{width:100%;height:100%;display:block}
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
const PALS=[['#1d2b64','#f8a5c2','#ffd29d','#fff4d6','#3c2a6b','#120d2a'],['#0f4c75','#7fd3e8','#f6f1d1','#ffffff','#1b6f6a','#062b2b'],['#2d1b4e','#e96479','#f5b971','#ffe7b3','#5a2a4f','#1a0f24'],['#123524','#9cd3a8','#f1f7d4','#fffbe6','#2f6b3e','#0b1f14'],['#3a1c71','#d76d77','#ffaf7b','#fff0dc','#47295e','#170d26'],['#0b132b','#5bc0be','#e0fbfc','#ffffff','#1c2541','#05080f']];
function hx(h){return [1,3,5].map(i=>parseInt(h.slice(i,i+2),16))}function mixc(a,b,k){const A=hx(a),B=hx(b);return 'rgb('+A.map((v,i)=>Math.round(v+(B[i]-v)*k)).join(',')+')'}
function scene(w,h,seed,pi){const pal=PALS[pi%PALS.length],c=document.createElement('canvas');c.width=w;c.height=h;const g=c.getContext('2d');let s=(seed*9301+49297)%233280||1;const rnd=()=>(s=(s*16807)%2147483647)/2147483647;
 const sk=g.createLinearGradient(0,0,0,h);sk.addColorStop(0,pal[0]);sk.addColorStop(.55,pal[1]);sk.addColorStop(1,pal[2]);g.fillStyle=sk;g.fillRect(0,0,w,h);
 const sx=w*(.2+rnd()*.6),sy=h*(.18+rnd()*.22),sr=h*.075;const sg=g.createRadialGradient(sx,sy,0,sx,sy,sr*5);sg.addColorStop(0,pal[3]+'cc');sg.addColorStop(1,pal[3]+'00');g.fillStyle=sg;g.fillRect(0,0,w,h);g.fillStyle=pal[3];g.beginPath();g.arc(sx,sy,sr,0,7);g.fill();
 for(let i=0;i<40;i++){g.fillStyle='rgba(255,255,255,'+(rnd()*.5)+')';g.fillRect(rnd()*w,rnd()*h*.4,1.2,1.2)}
 for(let L=0;L<4;L++){const base=h*(.46+L*.13),amp=h*(.17-L*.03),p1=rnd()*9,p2=rnd()*9;g.fillStyle=mixc(pal[4],pal[5],L/3);g.beginPath();g.moveTo(0,h);for(let x=0;x<=w;x+=w/90){g.lineTo(x,base-Math.abs(Math.sin(x/w*(2+L)+p1))*amp*.7-Math.sin(x/w*11+p2)*amp*.2-rnd()*amp*.06)}g.lineTo(w,h);g.closePath();g.fill()}
 return c}
const sceneURL=(w,h,seed,pi)=>scene(w,h,seed,pi).toDataURL('image/jpeg',.86);
const PW=3000,PH=600,pn=$('#pn'),cv=$('#cv'),g=cv.getContext('2d'),mc=$('#mc'),mg=mc.getContext('2d');let dpr=1,W=0,H=0,off=0,v=0,drag=null;
const pano=(()=>{const c=document.createElement('canvas');c.width=PW;c.height=PH;const x=c.getContext('2d'),T=Math.PI*2;let s=17;const rnd=()=>(s=(s*16807)%2147483647)/2147483647;
 const sk=x.createLinearGradient(0,0,0,PH);sk.addColorStop(0,'#1b2350');sk.addColorStop(.45,'#c9758c');sk.addColorStop(.62,'#f6c18e');sk.addColorStop(1,'#f9dfb8');x.fillStyle=sk;x.fillRect(0,0,PW,PH);
 const sx=PW*.62,sy=PH*.5;const sg=x.createRadialGradient(sx,sy,0,sx,sy,PH*.5);sg.addColorStop(0,'#fff2d6');sg.addColorStop(.08,'#ffe1b0cc');sg.addColorStop(1,'#ffe1b000');x.fillStyle=sg;x.fillRect(0,0,PW,PH);
 for(let i=0;i<160;i++){x.fillStyle='rgba(255,255,255,'+(rnd()*.6)+')';x.fillRect(rnd()*PW,rnd()*PH*.28,1.4,1.4)}
 const cols=['#6d4a6e','#4f3858','#382a45','#211a2c'];cols.forEach((col,L)=>{const base=PH*(.5+L*.1),amp=PH*(.16-L*.025),ph=[1,2,3,5,8,13].map(()=>rnd()*T),w=[.5,.3,.18,.1,.06,.035];
  x.fillStyle=col;x.beginPath();x.moveTo(0,PH);for(let px=0;px<=PW;px+=6){let y=0;[1,2,3,5,8,13].forEach((f,j)=>y+=Math.sin(px/PW*T*f*(L+1)+ph[j])*w[j]);x.lineTo(px,base-y*amp-amp*.4)}x.lineTo(PW,PH);x.closePath();x.fill()});
 x.fillStyle='#140f1b';for(let i=0;i<90;i++){const tx=rnd()*PW,th=PH*(.04+rnd()*.07),ty=PH*.93;[tx,tx-PW,tx+PW].forEach(X=>{x.beginPath();x.moveTo(X,ty-th);x.lineTo(X+th*.28,ty);x.lineTo(X-th*.28,ty);x.closePath();x.fill()})}
 x.fillRect(0,PH*.93,PW,PH*.07);return c})();
function size(){dpr=Math.min(2,devicePixelRatio||1);W=innerWidth;H=innerHeight;cv.width=W*dpr;cv.height=H*dpr;g.setTransform(dpr,0,0,dpr,0,0);mc.width=mc.clientWidth*dpr;mc.height=mc.clientHeight*dpr;
 mg.setTransform(1,0,0,1,0,0);mg.drawImage(pano,0,0,mc.width,mc.height)}size();addEventListener('resize',size);
const CARD=['N','NE','E','SE','S','SW','W','NW'];
function draw(){const sc=H/PH,vw=W/sc;off=((off%PW)+PW)%PW;let x0=-off*sc;g.imageSmoothingQuality='high';while(x0<W){g.drawImage(pano,x0,0,PW*sc,H);x0+=PW*sc}
 g.fillStyle='#0006';g.fillRect(0,0,W,22);g.font='10px ui-monospace,monospace';g.textAlign='center';const dpp=360/PW;for(let d=0;d<360;d+=15){let px=(d/dpp-off)*sc;px=((px%(PW*sc))+PW*sc)%(PW*sc);if(px>W+20)continue;
  const md=d%360,big=md%45===0;g.fillStyle=big?'#fff':'#ffffff80';g.fillRect(Math.round(px),big?12:16,1,big?10:6);if(big){g.fillText(CARD[md/45],px,10)}}
 const hd=((off+vw/2)/PW*360)%360;$('#hdg').textContent=CARD[Math.round(hd/45)%8]+' '+String(Math.round(hd)%360).padStart(3,'0')+'\u00b0';
 const mw=mc.width,mh=mc.height;mg.drawImage(pano,0,0,mw,mh);mg.fillStyle='#0007';mg.fillRect(0,0,mw,mh);const wx=off/PW*mw,ww=vw/PW*mw;
 mg.save();mg.beginPath();[wx,wx-mw].forEach(X=>mg.rect(X,0,ww,mh));mg.clip();mg.drawImage(pano,0,0,mw,mh);mg.restore();mg.strokeStyle='#fff';mg.lineWidth=1.5*dpr;[wx,wx-mw].forEach(X=>mg.strokeRect(X+.5,.5,ww-1,mh-1))}
pn.addEventListener('pointerdown',e=>{pn.setPointerCapture(e.pointerId);pn.classList.add('dr');drag={x:e.clientX,t:performance.now()};v=0});
pn.addEventListener('pointermove',e=>{if(!drag)return;const sc=H/PH,dx=e.clientX-drag.x,n=performance.now(),dt=Math.max(1,n-drag.t)/1000;off-=dx/sc;v=lerp(v,-dx/sc/dt,.5);drag={x:e.clientX,t:n}});
const end=()=>{drag=null;pn.classList.remove('dr');if(RM)v=0};pn.addEventListener('pointerup',end);pn.addEventListener('pointercancel',end);
pn.addEventListener('wheel',e=>{v+=(Math.abs(e.deltaX)>Math.abs(e.deltaY)?e.deltaX:e.deltaY)*6},{passive:true});
addEventListener('keydown',e=>{if(e.key==='ArrowRight')v+=500;if(e.key==='ArrowLeft')v-=500;if(RM){off+=v*.4;v=0}});
let t=0;loop(dt=>{t+=dt;if(LIVE&&!RM)v=34+Math.sin(t*.4)*30;if(!drag){off+=v*dt;v*=Math.exp(-2.6*dt);if(Math.abs(v)<.5)v=0}draw()});
</script>
```
