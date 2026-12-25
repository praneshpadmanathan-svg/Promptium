# Water Ripple Photo (Image & Media)

> A still landscape you can touch like the surface of a pond: the pointer leaves a wake and each tap drops a stone, with a real height-field ripple simulation bending and catching light across the picture.

Source: https://promptium-jet.vercel.app/fx/media-water-ripple-photo.md · Live demo: https://promptium-jet.vercel.app/fx/run.html#media-water-ripple-photo · Library: https://promptium-jet.vercel.app

Tags: media, canvas, ripple, simulation, interactive

License: MIT (free for personal and commercial use). See https://promptium-jet.vercel.app/legal.html

## Instructions for the AI implementing this

1. The code below is a complete, working HTML snippet with no libraries (the Fonts effects only load Google Fonts). Recreate the same visual effect in the user's project.
2. Adapt it to the user's stack (plain HTML, React, Vue, Svelte, Next.js, etc.). In React, put the markup in JSX, the CSS in the component's stylesheet, and run the script in a `useEffect` with cleanup (cancel `requestAnimationFrame`, remove event listeners).
3. Scope it: the demo fills the whole viewport (`html, body` rules, `position: fixed`, `innerWidth`). If the user wants it inside a section, size it to that container instead (use the container's `getBoundingClientRect()` and a `ResizeObserver`), and prefix CSS class names to avoid collisions.
4. Keep the auto-demo behavior only if the user wants motion without interaction; otherwise remove it (scripts that animate on their own until a pointer event, or toggle a `.demo` class).
5. Respect `prefers-reduced-motion` and keep `devicePixelRatio` handling for sharp canvases. A canvas needs both its pixel size (`width`/`height` attributes, times devicePixelRatio) and a CSS size (for example `width:100%;height:100%`), or it will look cropped on high-density screens.
6. If the code loads Google Fonts, keep the `<link>` tags (or self-host the same font files, which are under the SIL Open Font License).

## Customize

- `SW x SH (360 x 225)`: simulation and render resolution
- `damping (.975)`: how long ripples last
- `refraction (.06)`: how far the picture bends under a wave
- `highlight (.35)`: light caught on wave slopes
- `drop (r 6, strength 520)`: size and force of a tap; the wake uses r 3, strength 140

## Code

```html
<div class="fr" id="fr"><canvas id="cv" role="img" aria-label="Landscape with a rippling water surface"></canvas><div class="cp"><small>Still water · No. 07</small><b>Touch the surface</b></div></div>
<style>
html,body{margin:0;height:100%;overflow:hidden}
*,*::before,*::after{box-sizing:border-box}button,input,select,textarea{font:inherit;color:inherit}button{cursor:pointer}:focus-visible{outline:2px solid var(--ring,#8ab4ff);outline-offset:3px}.sr{position:absolute;width:1px;height:1px;overflow:hidden;clip:rect(0 0 0 0);white-space:nowrap}body{background:#08090c;color:#eef0f6;font-family:-apple-system,BlinkMacSystemFont,'Segoe UI',system-ui,sans-serif;-webkit-font-smoothing:antialiased;margin:0}body{display:grid;place-items:center}.fr{position:relative;width:min(94vw,900px);aspect-ratio:16/10;max-height:90vh;border-radius:18px;overflow:hidden;box-shadow:0 40px 80px -40px #000;touch-action:none;cursor:crosshair}.fr canvas{position:absolute;inset:0;width:100%;height:100%}.cp{position:absolute;left:clamp(12px,3vmin,24px);bottom:clamp(12px,3vmin,22px);pointer-events:none;color:#fff;text-shadow:0 1px 12px #0008}.cp small{display:block;font:600 10px ui-monospace,SFMono-Regular,Menlo,Consolas,monospace;letter-spacing:.24em;text-transform:uppercase;opacity:.8}.cp b{display:block;font:400 clamp(18px,4.2vmin,34px) Georgia,'Times New Roman',serif;letter-spacing:-.01em;margin-top:2px}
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
const cv=$('#cv'),g=cv.getContext('2d'),fr=$('#fr'),SW=360,SH=225;cv.width=SW;cv.height=SH;
const src=scene(SW,SH,11,1).getContext('2d').getImageData(0,0,SW,SH).data,out=g.createImageData(SW,SH),od=out.data;let A=new Float32Array(SW*SH),B=new Float32Array(SW*SH),act=0;
function drop(x,y,r,s){x=Math.round(x);y=Math.round(y);for(let j=-r;j<=r;j++)for(let i=-r;i<=r;i++){const d=i*i+j*j;if(d>r*r)continue;const xx=x+i,yy=y+j;if(xx>0&&xx<SW-1&&yy>0&&yy<SH-1)A[yy*SW+xx]+=s*(1-d/(r*r))}act=360}
function step(){for(let y=1;y<SH-1;y++){let i=y*SW+1;for(let x=1;x<SW-1;x++,i++)B[i]=((A[i-1]+A[i+1]+A[i-SW]+A[i+SW])*.5-B[i])*.975}const t=A;A=B;B=t}
function render(){for(let y=0;y<SH;y++){for(let x=0;x<SW;x++){const i=y*SW+x,dx=(x>0&&x<SW-1)?A[i-1]-A[i+1]:0,dy=(y>0&&y<SH-1)?A[i-SW]-A[i+SW]:0;
 let sx=(x+dx*.06)|0,sy=(y+dy*.06)|0;sx=sx<0?0:sx>=SW?SW-1:sx;sy=sy<0?0:sy>=SH?SH-1:sy;const si=(sy*SW+sx)*4,o=i*4,l=(dx+dy)*.35;od[o]=src[si]+l;od[o+1]=src[si+1]+l;od[o+2]=src[si+2]+l;od[o+3]=255}}g.putImageData(out,0,0)}
render();const P=e=>{const r=fr.getBoundingClientRect();return[(e.clientX-r.left)/r.width*SW,(e.clientY-r.top)/r.height*SH]};let lx=-1,ly=-1;
fr.addEventListener('pointermove',e=>{if(RM)return;const[x,y]=P(e);if(lx<0||Math.hypot(x-lx,y-ly)>2){drop(x,y,3,140);lx=x;ly=y}});fr.addEventListener('pointerdown',e=>{if(RM)return;const[x,y]=P(e);drop(x,y,6,520)});
if(!RM){loop(()=>{if(act>0){step();render();act--}});let t=0;demo(()=>{t+=.05;drop(SW*(.5+.38*Math.sin(t*1.3)),SH*(.55+.3*Math.sin(t*2.1)),3,150);if(Math.random()<.06)drop(Math.random()*SW,Math.random()*SH,6,480)},50)}
</script>
```
