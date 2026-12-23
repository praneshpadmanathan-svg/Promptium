# Colour Grade Compare (Image & Media)

> A before and after viewer for a colour grade: drag the handle (or use the arrow keys) to wipe between the flat raw frame and the warm graded version, with labels that fade as the divider passes.

Source: https://promptium-jet.vercel.app/fx/media-grade-compare.md · Live demo: https://promptium-jet.vercel.app/fx/run.html#media-grade-compare · Library: https://promptium-jet.vercel.app

Tags: media, before-after, slider, canvas, accessible

License: MIT (free for personal and commercial use). See https://promptium-jet.vercel.app/legal.html

## Instructions for the AI implementing this

1. The code below is a complete, working HTML snippet with no libraries (the Fonts effects only load Google Fonts). Recreate the same visual effect in the user's project.
2. Adapt it to the user's stack (plain HTML, React, Vue, Svelte, Next.js, etc.). In React, put the markup in JSX, the CSS in the component's stylesheet, and run the script in a `useEffect` with cleanup (cancel `requestAnimationFrame`, remove event listeners).
3. Scope it: the demo fills the whole viewport (`html, body` rules, `position: fixed`, `innerWidth`). If the user wants it inside a section, size it to that container instead (use the container's `getBoundingClientRect()` and a `ResizeObserver`), and prefix CSS class names to avoid collisions.
4. Keep the auto-demo behavior only if the user wants motion without interaction; otherwise remove it (scripts that animate on their own until a pointer event, or toggle a `.demo` class).
5. Respect `prefers-reduced-motion` and keep `devicePixelRatio` handling for sharp canvases. A canvas needs both its pixel size (`width`/`height` attributes, times devicePixelRatio) and a CSS size (for example `width:100%;height:100%`), or it will look cropped on high-density screens.
6. If the code loads Google Fonts, keep the `<link>` tags (or self-host the same font files, which are under the SIL Open Font License).

## Customize

- `RAW / GRADED filters`: CSS filter chains for each side
- `start (50%)`: initial divider position
- `step (2%)`: arrow key increment

## Code

```html
<div class="cmp" id="cmp" style="--x:50%" role="slider" tabindex="0" aria-label="Comparison position" aria-valuemin="0" aria-valuemax="100" aria-valuenow="50" aria-valuetext="50% raw"><canvas class="g" id="c1" aria-hidden="true"></canvas><canvas class="r" id="c2" aria-hidden="true"></canvas><span class="tg l" id="tl">Raw</span><span class="tg rt" id="tr">Graded</span><i class="hd"><b aria-hidden="true">&#8596;</b></i></div>
<style>
html,body{margin:0;height:100%;overflow:hidden}
*,*::before,*::after{box-sizing:border-box}button,input,select,textarea{font:inherit;color:inherit}button{cursor:pointer}:focus-visible{outline:2px solid var(--ring,#8ab4ff);outline-offset:3px}.sr{position:absolute;width:1px;height:1px;overflow:hidden;clip:rect(0 0 0 0);white-space:nowrap}body{background:#0a0b10;color:#eef0f6;font-family:-apple-system,BlinkMacSystemFont,'Segoe UI',system-ui,sans-serif;-webkit-font-smoothing:antialiased;margin:0}body{display:grid;place-items:center}.cmp{position:relative;width:min(94vw,720px);aspect-ratio:16/10;border-radius:20px;overflow:hidden;touch-action:none;cursor:ew-resize;box-shadow:0 40px 80px -40px #000}.cmp canvas{position:absolute;inset:0;width:100%;height:100%}.cmp .g{filter:saturate(1.35) contrast(1.12) sepia(.12) brightness(1.02)}.cmp .r{filter:saturate(.35) contrast(.82) brightness(1.08);clip-path:inset(0 calc(100% - var(--x)) 0 0)}.hd{position:absolute;top:0;bottom:0;left:var(--x);width:2px;margin-left:-1px;background:#fff;box-shadow:0 0 12px #0008}.hd b{position:absolute;top:50%;left:50%;width:44px;height:44px;margin:-22px;border-radius:50%;background:#fff;color:#111;display:grid;place-items:center;font-size:14px;box-shadow:0 6px 18px #0006}.tg{position:absolute;top:14px;padding:6px 10px;border-radius:8px;background:#000a;font-size:11px;letter-spacing:.16em;text-transform:uppercase;transition:opacity .3s}.tg.l{left:14px}.tg.rt{right:14px}.cmp:focus-visible{outline:3px solid #8ab4ff}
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
const cmp=$('#cmp');const src=scene(1280,800,7,2);[$('#c1'),$('#c2')].forEach(c=>{c.width=1280;c.height=800;c.getContext('2d').drawImage(src,0,0)});let p=50;
function set(v){p=clamp(v,0,100);cmp.style.setProperty('--x',p+'%');cmp.setAttribute('aria-valuenow',Math.round(p));cmp.setAttribute('aria-valuetext',Math.round(p)+'% raw');$('#tl').style.opacity=p<12?0:1;$('#tr').style.opacity=p>88?0:1}
let drag=false;const at=e=>{const r=cmp.getBoundingClientRect();set((e.clientX-r.left)/r.width*100)};
cmp.addEventListener('pointerdown',e=>{drag=true;cmp.setPointerCapture(e.pointerId);at(e)});cmp.addEventListener('pointermove',e=>{if(drag)at(e)});cmp.addEventListener('pointerup',()=>drag=false);
cmp.addEventListener('keydown',e=>{if(e.key==='ArrowLeft')set(p-2);if(e.key==='ArrowRight')set(p+2);if(e.key==='Home')set(0);if(e.key==='End')set(100)});
let t=0;(function dm(){if(!LIVE||RM)return;t+=.012;set(50+Math.sin(t)*38);requestAnimationFrame(dm)})();
</script>
```
