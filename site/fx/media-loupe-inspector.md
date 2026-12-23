# Loupe Detail Inspector (Image & Media)

> A jeweller's loupe glides over a finely engraved generated map, magnifying the linework inside a glass ring with a soft chromatic edge; scroll or press plus and minus to change the zoom.

Source: https://promptium-jet.vercel.app/fx/media-loupe-inspector.md · Live demo: https://promptium-jet.vercel.app/fx/run.html#media-loupe-inspector · Library: https://promptium-jet.vercel.app

Tags: media, magnifier, canvas, zoom, pointer

License: MIT (free for personal and commercial use). See https://promptium-jet.vercel.app/legal.html

## Instructions for the AI implementing this

1. The code below is a complete, working HTML snippet with no libraries (the Fonts effects only load Google Fonts). Recreate the same visual effect in the user's project.
2. Adapt it to the user's stack (plain HTML, React, Vue, Svelte, Next.js, etc.). In React, put the markup in JSX, the CSS in the component's stylesheet, and run the script in a `useEffect` with cleanup (cancel `requestAnimationFrame`, remove event listeners).
3. Scope it: the demo fills the whole viewport (`html, body` rules, `position: fixed`, `innerWidth`). If the user wants it inside a section, size it to that container instead (use the container's `getBoundingClientRect()` and a `ResizeObserver`), and prefix CSS class names to avoid collisions.
4. Keep the auto-demo behavior only if the user wants motion without interaction; otherwise remove it (scripts that animate on their own until a pointer event, or toggle a `.demo` class).
5. Respect `prefers-reduced-motion` and keep `devicePixelRatio` handling for sharp canvases. A canvas needs both its pixel size (`width`/`height` attributes, times devicePixelRatio) and a CSS size (for example `width:100%;height:100%`), or it will look cropped on high-density screens.
6. If the code loads Google Fonts, keep the `<link>` tags (or self-host the same font files, which are under the SIL Open Font License).

## Customize

- `ZOOM (2.5, 1.5 to 5)`: magnification
- `R (80px)`: loupe radius
- `detail seed`: generated artwork

## Code

```html
<div class="wr" id="wr" tabindex="0" role="img" aria-label="Engraved topographic map with a magnifying loupe. Use plus and minus to zoom."><canvas id="base"></canvas><canvas id="lp"></canvas><span class="zm" id="zm" aria-live="polite">2.5x</span></div>
<style>
html,body{margin:0;height:100%;overflow:hidden}
*,*::before,*::after{box-sizing:border-box}button,input,select,textarea{font:inherit;color:inherit}button{cursor:pointer}:focus-visible{outline:2px solid var(--ring,#8ab4ff);outline-offset:3px}.sr{position:absolute;width:1px;height:1px;overflow:hidden;clip:rect(0 0 0 0);white-space:nowrap}body{background:#0a0b10;color:#eef0f6;font-family:-apple-system,BlinkMacSystemFont,'Segoe UI',system-ui,sans-serif;-webkit-font-smoothing:antialiased;margin:0}body{display:grid;place-items:center}.wr{position:relative;width:min(94vw,700px);aspect-ratio:16/10;border-radius:18px;overflow:hidden;cursor:none;touch-action:none;box-shadow:0 40px 80px -40px #000}.wr canvas{position:absolute;inset:0;width:100%;height:100%}.zm{position:absolute;right:14px;top:14px;padding:6px 10px;border-radius:8px;background:#000a;font:600 12px ui-monospace,SFMono-Regular,Menlo,Consolas,monospace}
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
const wr=$('#wr'),base=$('#base'),lp=$('#lp'),bx=base.getContext('2d'),lx=lp.getContext('2d');let W,H,dpr,ZOOM=2.5,R=80,mx=.5,my=.5,art;
function makeArt(w,h){const c=document.createElement('canvas');c.width=w;c.height=h;const g=c.getContext('2d');g.fillStyle='#f3ead8';g.fillRect(0,0,w,h);const f=(x,y)=>Math.sin(x*.011)*Math.cos(y*.013)+Math.sin((x+y)*.006)*.8+Math.cos(x*.023-y*.017)*.35;
 g.strokeStyle='#5a4632';for(let lv=-2.2;lv<2.2;lv+=.12){g.lineWidth=Math.abs(lv%0.6)<.07?1.6:.6;g.globalAlpha=.75;g.beginPath();for(let x=0;x<w;x+=4){for(let y=0;y<h;y+=4){const a=f(x,y)-lv,b=f(x+4,y)-lv;if(a*b<0){g.moveTo(x,y);g.lineTo(x+4,y+2)}}}g.stroke()}
 g.globalAlpha=1;g.fillStyle='#8a2f1f';g.font=`italic ${h*.03}px Georgia`;[['Mount Orrin',.3,.35],['Lake Teal',.66,.6],['Ashwood',.2,.75],['Pellam Pass',.74,.25]].forEach(([t,x,y])=>{g.beginPath();g.arc(x*w,y*h,3,0,7);g.fill();g.fillText(t,x*w+8,y*h+4)});return c}
function size(){dpr=Math.min(devicePixelRatio||1,2);const r=wr.getBoundingClientRect();W=Math.max(1,r.width*dpr);H=Math.max(1,r.height*dpr);base.width=lp.width=W;base.height=lp.height=H;art=makeArt(Math.round(W),Math.round(H));bx.drawImage(art,0,0)}size();addEventListener('resize',size);
function draw(){lx.clearRect(0,0,W,H);const x=mx*W,y=my*H,r=R*dpr;lx.save();lx.beginPath();lx.arc(x,y,r,0,7);lx.clip();lx.fillStyle='#f3ead8';lx.fillRect(x-r,y-r,r*2,r*2);lx.drawImage(art,x-x*ZOOM,y-y*ZOOM,W*ZOOM,H*ZOOM);const gl=lx.createRadialGradient(x-r*.3,y-r*.4,0,x,y,r);gl.addColorStop(0,'rgba(255,255,255,.25)');gl.addColorStop(.7,'rgba(255,255,255,0)');gl.addColorStop(1,'rgba(0,40,80,.25)');lx.fillStyle=gl;lx.fillRect(x-r,y-r,r*2,r*2);lx.restore();
 lx.lineWidth=6*dpr;lx.strokeStyle='rgba(30,24,18,.85)';lx.beginPath();lx.arc(x,y,r,0,7);lx.stroke();lx.lineWidth=1.5*dpr;lx.strokeStyle='rgba(120,200,255,.5)';lx.beginPath();lx.arc(x,y,r-4*dpr,0,7);lx.stroke()}
function zoom(z){ZOOM=clamp(z,1.5,5);$('#zm').textContent=ZOOM.toFixed(1)+'x';draw()}
wr.addEventListener('pointermove',e=>{const r=wr.getBoundingClientRect();mx=(e.clientX-r.left)/r.width;my=(e.clientY-r.top)/r.height;draw()});wr.addEventListener('wheel',e=>{e.preventDefault();zoom(ZOOM-e.deltaY*.003)},{passive:false});
wr.addEventListener('keydown',e=>{if(e.key==='+'||e.key==='=')zoom(ZOOM+.5);if(e.key==='-')zoom(ZOOM-.5);const s=.03;if(e.key==='ArrowLeft')mx-=s;if(e.key==='ArrowRight')mx+=s;if(e.key==='ArrowUp')my-=s;if(e.key==='ArrowDown')my+=s;mx=clamp(mx,0,1);my=clamp(my,0,1);draw()});draw();
let t=0;(function dm(){if(!LIVE)return;t+=RM?0:.008;mx=.5+Math.cos(t)*.3;my=.5+Math.sin(t*1.6)*.28;if(!RM)zoom(2.6+Math.sin(t*.7)*.9);else draw();if(!RM)requestAnimationFrame(dm)})();
</script>
```
