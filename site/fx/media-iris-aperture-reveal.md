# Iris Aperture Transition (Image & Media)

> Images change through a camera iris: eight shaded metal blades swing in and close to a point, the next frame is loaded behind them and the aperture opens again, with the f-number stepping through full stops as the blades move.

Source: https://promptium-jet.vercel.app/fx/media-iris-aperture-reveal.md · Live demo: https://promptium-jet.vercel.app/fx/run.html#media-iris-aperture-reveal · Library: https://promptium-jet.vercel.app

Tags: media, transition, canvas, camera, gallery

License: MIT (free for personal and commercial use). See https://promptium-jet.vercel.app/legal.html

## Instructions for the AI implementing this

1. The code below is a complete, working HTML snippet with no libraries (the Fonts effects only load Google Fonts). Recreate the same visual effect in the user's project.
2. Adapt it to the user's stack (plain HTML, React, Vue, Svelte, Next.js, etc.). In React, put the markup in JSX, the CSS in the component's stylesheet, and run the script in a `useEffect` with cleanup (cancel `requestAnimationFrame`, remove event listeners).
3. Scope it: the demo fills the whole viewport (`html, body` rules, `position: fixed`, `innerWidth`). If the user wants it inside a section, size it to that container instead (use the container's `getBoundingClientRect()` and a `ResizeObserver`), and prefix CSS class names to avoid collisions.
4. Keep the auto-demo behavior only if the user wants motion without interaction; otherwise remove it (scripts that animate on their own until a pointer event, or toggle a `.demo` class).
5. Respect `prefers-reduced-motion` and keep `devicePixelRatio` handling for sharp canvases. A canvas needs both its pixel size (`width`/`height` attributes, times devicePixelRatio) and a CSS size (for example `width:100%;height:100%`), or it will look cropped on high-density screens.
6. If the code loads Google Fonts, keep the `<link>` tags (or self-host the same font files, which are under the SIL Open Font License).

## Customize

- `IRIS`: label, seed and palette of each frame
- `blades (8)`: number of iris blades
- `close / open (420 / 640ms)`: timing of each half of the transition
- `twist (.85 rad)`: how far the blades rotate as they close
- `blade tones`: #24262c and #31343b, with a #ffffff26 edge

## Code

```html
<div class="ir"><div class="fm"><div class="im" id="im" role="img"></div><canvas id="cv" aria-hidden="true"></canvas><span class="st" id="st">f/1.4</span></div><div class="th" id="th" role="group" aria-label="Frames"></div></div>
<style>
html,body{margin:0;height:100%;overflow:hidden}
*,*::before,*::after{box-sizing:border-box}button,input,select,textarea{font:inherit;color:inherit}button{cursor:pointer}:focus-visible{outline:2px solid var(--ring,#8ab4ff);outline-offset:3px}.sr{position:absolute;width:1px;height:1px;overflow:hidden;clip:rect(0 0 0 0);white-space:nowrap}body{background:#08090c;color:#eef0f6;font-family:-apple-system,BlinkMacSystemFont,'Segoe UI',system-ui,sans-serif;-webkit-font-smoothing:antialiased;margin:0}body{display:grid;place-items:center}.ir{width:min(94vw,860px)}.fm{position:relative;aspect-ratio:16/9;max-height:76vh;border-radius:16px;overflow:hidden;background:#000;box-shadow:0 40px 80px -40px #000}.fm .im{position:absolute;inset:0;background:center/cover no-repeat}.fm canvas{position:absolute;inset:0;width:100%;height:100%;pointer-events:none}.st{position:absolute;right:12px;top:12px;font:600 12px ui-monospace,SFMono-Regular,Menlo,Consolas,monospace;letter-spacing:.1em;color:#fff;background:#0009;padding:5px 9px;border-radius:7px;backdrop-filter:blur(6px)}.th{display:flex;gap:clamp(4px,1vmin,8px);margin-top:clamp(8px,2vmin,14px)}.th button{flex:1;min-width:0;aspect-ratio:16/9;max-height:12vh;border:0;padding:0;border-radius:8px;background:center/cover no-repeat;opacity:.5;transition:opacity .4s,transform .4s cubic-bezier(.16,1,.3,1);position:relative}.th button[aria-current=true]{opacity:1;transform:translateY(-3px)}.th button:hover{opacity:.85}.th span{position:absolute;left:6px;bottom:4px;font:600 9px ui-monospace,SFMono-Regular,Menlo,Consolas,monospace;letter-spacing:.12em;text-transform:uppercase;color:#fff;text-shadow:0 1px 4px #000}@media (max-height:300px){.th span{display:none}}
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
const IRIS=[["Coastline", 6, 0], ["Marsh", 13, 1], ["Canyon", 18, 2], ["Valley", 25, 3], ["Nightfall", 37, 5]],cv=$('#cv'),g=cv.getContext('2d'),im=$('#im'),N=8;let dpr=1,W=0,H=0,cur=0,rad=0,rot=0,busy=false,RMX=1;
const IMG=IRIS.map(([l,s,p])=>sceneURL(1280,720,s,p));const STOPS=[1.4,2,2.8,4,5.6,8,11,16,22];
const TB=IRIS.map(([l],i)=>{const b=document.createElement('button');b.style.backgroundImage=`url(${IMG[i]})`;b.innerHTML=`<span>${l}</span>`;b.setAttribute('aria-label',l);b.onclick=()=>go(i);$('#th').appendChild(b);return b});
function size(){dpr=Math.min(2,devicePixelRatio||1);W=cv.clientWidth;H=cv.clientHeight;cv.width=W*dpr;cv.height=H*dpr;g.setTransform(dpr,0,0,dpr,0,0);RMX=Math.hypot(W,H)/2/Math.cos(Math.PI/N)+4;if(!busy)rad=RMX;draw()}
function draw(){g.clearRect(0,0,W,H);const k=1-rad/RMX;$('#st').textContent='f/'+STOPS[Math.round(clamp(k,0,1)*8)];if(rad>=RMX-1)return;const cx=W/2,cy=H/2,Lg=Math.hypot(W,H)*2,a0=rot+k*.85;
 const V=[];for(let i=0;i<N;i++){const a=a0+i*Math.PI*2/N;V.push([cx+Math.cos(a)*rad,cy+Math.sin(a)*rad])}
 const dir=i=>{const p=V[i%N],q=V[(i+1)%N];let dx=q[0]-p[0],dy=q[1]-p[1];const l=Math.hypot(dx,dy)||1;if(rad<.5){const a=a0+(i+.5)*Math.PI*2/N+Math.PI/2;return[Math.cos(a),Math.sin(a)]}return[dx/l,dy/l]};
 for(let i=0;i<N;i++){const v=V[(i+1)%N],d0=dir(i),d1=dir(i+1);g.beginPath();g.moveTo(v[0],v[1]);g.lineTo(v[0]+d0[0]*Lg,v[1]+d0[1]*Lg);g.lineTo(v[0]+(d0[0]+d1[0])*Lg,v[1]+(d0[1]+d1[1])*Lg);g.lineTo(v[0]+d1[0]*Lg,v[1]+d1[1]*Lg);g.closePath();
  const gr=g.createLinearGradient(v[0],v[1],v[0]+d1[0]*300,v[1]+d1[1]*300);gr.addColorStop(0,i%2?'#31343b':'#2a2c33');gr.addColorStop(1,i%2?'#1d1f24':'#24262c');g.fillStyle=gr;g.fill();
  g.strokeStyle='#ffffff26';g.lineWidth=1;g.beginPath();g.moveTo(v[0],v[1]);g.lineTo(v[0]+d0[0]*Lg,v[1]+d0[1]*Lg);g.stroke()}
 const vg=g.createRadialGradient(cx,cy,rad*.9,cx,cy,rad*1.4+40);vg.addColorStop(0,'#0000');vg.addColorStop(1,'#0006');g.fillStyle=vg;g.fillRect(0,0,W,H)}
function setImg(i){cur=i;im.style.backgroundImage=`url(${IMG[i]})`;im.setAttribute('aria-label',IRIS[i][0]);TB.forEach((b,k)=>b.setAttribute('aria-current',k===i))}
async function go(i){if(busy||i===cur)return;busy=true;if(RM){setImg(i);busy=false;return}
 const r0=rad;await tween(420,e=>{rad=lerp(r0,0,e);draw()});rad=0;draw();setImg(i);rot+=.4;await new Promise(r=>setTimeout(r,90));await tween(640,e=>{rad=lerp(0,RMX,e);draw()});rad=RMX;draw();busy=false}
setImg(0);size();addEventListener('resize',size);addEventListener('keydown',e=>{if(e.key==='ArrowRight')go((cur+1)%IRIS.length);if(e.key==='ArrowLeft')go((cur-1+IRIS.length)%IRIS.length)});
demo(()=>go((cur+1)%IRIS.length),3400);
</script>
```
