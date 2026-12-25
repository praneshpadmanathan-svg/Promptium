# Depth of Field Gallery (Image & Media)

> Prints hang at different distances in a dark room and a virtual lens racks focus between them: the frame in focus turns crisp and bright while the others soften in proportion to their distance, with a live readout of focus distance and aperture.

Source: https://promptium-jet.vercel.app/fx/media-depth-of-field-gallery.md · Live demo: https://promptium-jet.vercel.app/fx/run.html#media-depth-of-field-gallery · Library: https://promptium-jet.vercel.app

Tags: media, gallery, blur, 3d, focus

License: MIT (free for personal and commercial use). See https://promptium-jet.vercel.app/legal.html

## Instructions for the AI implementing this

1. The code below is a complete, working HTML snippet with no libraries (the Fonts effects only load Google Fonts). Recreate the same visual effect in the user's project.
2. Adapt it to the user's stack (plain HTML, React, Vue, Svelte, Next.js, etc.). In React, put the markup in JSX, the CSS in the component's stylesheet, and run the script in a `useEffect` with cleanup (cancel `requestAnimationFrame`, remove event listeners).
3. Scope it: the demo fills the whole viewport (`html, body` rules, `position: fixed`, `innerWidth`). If the user wants it inside a section, size it to that container instead (use the container's `getBoundingClientRect()` and a `ResizeObserver`), and prefix CSS class names to avoid collisions.
4. Keep the auto-demo behavior only if the user wants motion without interaction; otherwise remove it (scripts that animate on their own until a pointer event, or toggle a `.demo` class).
5. Respect `prefers-reduced-motion` and keep `devicePixelRatio` handling for sharp canvases. A canvas needs both its pixel size (`width`/`height` attributes, times devicePixelRatio) and a CSS size (for example `width:100%;height:100%`), or it will look cropped on high-density screens.
6. If the code loads Google Fonts, keep the `<link>` tags (or self-host the same font files, which are under the SIL Open Font License).

## Customize

- `DOF`: depth, seed, palette and caption of each print
- `blur per unit (1px per 80)`: how quickly prints soften away from the focal plane
- `max blur (9px)`: the softest a print gets
- `rack spring (.09)`: how fast focus travels
- `perspective (1100px)`: strength of the depth effect

## Code

```html
<div class="rm" id="rm" role="group" aria-label="Gallery"></div><p class="cap" id="cap" aria-live="polite"></p><div class="hud" aria-hidden="true"><span>Focus <b id="fd"></b></span><span>Aperture <b>f/1.8</b></span><span>85 mm</span></div>
<style>
html,body{margin:0;height:100%;overflow:hidden}
*,*::before,*::after{box-sizing:border-box}button,input,select,textarea{font:inherit;color:inherit}button{cursor:pointer}:focus-visible{outline:2px solid var(--ring,#8ab4ff);outline-offset:3px}.sr{position:absolute;width:1px;height:1px;overflow:hidden;clip:rect(0 0 0 0);white-space:nowrap}body{background:#08090c;color:#eef0f6;font-family:-apple-system,BlinkMacSystemFont,'Segoe UI',system-ui,sans-serif;-webkit-font-smoothing:antialiased;margin:0}.rm{position:fixed;inset:0;perspective:1100px;overflow:hidden;background:radial-gradient(80% 60% at 50% 40%,#1b1d24,#07080b)}.rm::after{content:'';position:absolute;left:0;right:0;bottom:0;height:30%;background:linear-gradient(#0000,#0006)}.pr{position:absolute;left:50%;top:50%;width:clamp(90px,24vmin,240px);aspect-ratio:4/5;margin:0;padding:clamp(4px,.9vmin,9px);border:0;background:#f3efe7;box-shadow:0 30px 60px -20px #000e;transform-style:preserve-3d;will-change:transform,filter}.pr span{display:block;width:100%;height:100%;background:center/cover no-repeat}.pr:focus-visible{outline:2px solid #fff;outline-offset:6px}.hud{position:fixed;left:0;right:0;bottom:clamp(10px,4vh,30px);display:flex;justify-content:center;gap:clamp(12px,3vw,28px);font:12px ui-monospace,SFMono-Regular,Menlo,Consolas,monospace;color:#a7abb6;letter-spacing:.08em;z-index:2000;pointer-events:none}.hud b{color:#f3efe7;font-weight:500}.cap{position:fixed;left:0;right:0;top:clamp(10px,5vh,40px);text-align:center;font:400 clamp(16px,3.6vmin,28px) Georgia,'Times New Roman',serif;color:#f3efe7;z-index:2000;pointer-events:none;transition:opacity .4s}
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
const DOF=[[-80, 12, 0, "Harbour, 06:10"], [-620, 4, 1, "Salt flats, noon"], [-300, 19, 2, "Ridge at dusk"], [-900, 27, 3, "Pine valley"], [-180, 33, 4, "Last light"], [-480, 45, 5, "Night shore"], [-760, 51, 1, "Low tide"]],rm=$('#rm');let f=-80,ft=-80,sel=0,dirty=true;
const P=DOF.map(([z,sd,pi,c],i)=>{const b=document.createElement('button');b.className='pr';b.setAttribute('aria-label',c);b.innerHTML=`<span style="background-image:url(${sceneURL(400,500,sd,pi)})"></span>`;b.onclick=()=>pick(i);b.onfocus=()=>pick(i);rm.appendChild(b);return b});
const byDepth=DOF.map((d,i)=>i).sort((a,b)=>DOF[b][0]-DOF[a][0]);
function pick(i){sel=i;ft=DOF[i][0];$('#cap').textContent=DOF[i][3];dirty=true}
function place(){const u=Math.min(innerWidth,innerHeight)/800,n=DOF.length;P.forEach((b,i)=>{const z=DOF[i][0],x=(i-(n-1)/2)*Math.min(innerWidth*.13,230),y=Math.sin(i*1.7)*innerHeight*.06;
 const d=Math.abs(z-f),bl=Math.min(9,d/80);b.style.transform=`translate(-50%,-50%) translate3d(${x}px,${y}px,${z*u*1.2}px) rotateY(${(i-(n-1)/2)*-3}deg)`;b.style.filter=`blur(${bl.toFixed(2)}px) brightness(${(1-Math.min(.45,d/1600)).toFixed(3)})`;b.style.zIndex=1000+z})}
addEventListener('resize',()=>dirty=true);let lw=0;addEventListener('wheel',e=>{const n=performance.now();if(n-lw<260)return;lw=n;const k=byDepth.indexOf(sel);pick(byDepth[clamp(k+(e.deltaY>0?1:-1),0,P.length-1)])},{passive:true});
addEventListener('keydown',e=>{const k=byDepth.indexOf(sel);if(e.key==='ArrowRight'||e.key==='ArrowDown')pick(byDepth[Math.min(P.length-1,k+1)]);if(e.key==='ArrowLeft'||e.key==='ArrowUp')pick(byDepth[Math.max(0,k-1)])});
P.forEach((b,i)=>b.addEventListener('pointerenter',()=>pick(i)));
pick(0);loop(()=>{const nf=lerp(f,ft,RM?1:.09);if(Math.abs(nf-f)>.05||dirty){f=nf;dirty=false;place();$('#fd').textContent=(1.2+(-f)/300).toFixed(1)+' m'}});
let q=0;demo(()=>{q++;pick(byDepth[q%byDepth.length])},1700);
</script>
```
