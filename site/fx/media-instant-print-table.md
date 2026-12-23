# Instant Print Table Scatter (Image & Media)

> Instant-photo prints lie scattered across a desk at loose angles; drag any print around, click to lift it to the top with a straightened tilt, or shuffle to toss them all into a new pile.

Source: https://promptium-jet.vercel.app/fx/media-instant-print-table.md · Live demo: https://promptium-jet.vercel.app/fx/run.html#media-instant-print-table · Library: https://promptium-jet.vercel.app

Tags: media, photos, drag, scatter, physics

License: MIT (free for personal and commercial use). See https://promptium-jet.vercel.app/legal.html

## Instructions for the AI implementing this

1. The code below is a complete, working HTML snippet with no libraries (the Fonts effects only load Google Fonts). Recreate the same visual effect in the user's project.
2. Adapt it to the user's stack (plain HTML, React, Vue, Svelte, Next.js, etc.). In React, put the markup in JSX, the CSS in the component's stylesheet, and run the script in a `useEffect` with cleanup (cancel `requestAnimationFrame`, remove event listeners).
3. Scope it: the demo fills the whole viewport (`html, body` rules, `position: fixed`, `innerWidth`). If the user wants it inside a section, size it to that container instead (use the container's `getBoundingClientRect()` and a `ResizeObserver`), and prefix CSS class names to avoid collisions.
4. Keep the auto-demo behavior only if the user wants motion without interaction; otherwise remove it (scripts that animate on their own until a pointer event, or toggle a `.demo` class).
5. Respect `prefers-reduced-motion` and keep `devicePixelRatio` handling for sharp canvases. A canvas needs both its pixel size (`width`/`height` attributes, times devicePixelRatio) and a CSS size (for example `width:100%;height:100%`), or it will look cropped on high-density screens.
6. If the code loads Google Fonts, keep the `<link>` tags (or self-host the same font files, which are under the SIL Open Font License).

## Customize

- `COUNT (7)`: number of prints
- `tilt range (±16deg)`: scatter rotation
- `lift scale (1.08)`: size of a lifted print

## Code

```html
<div class="tb" id="tb"></div><button class="sh" id="sh">Shuffle prints</button>
<style>
html,body{margin:0;height:100%;overflow:hidden}
*,*::before,*::after{box-sizing:border-box}button,input,select,textarea{font:inherit;color:inherit}button{cursor:pointer}:focus-visible{outline:2px solid var(--ring,#8ab4ff);outline-offset:3px}.sr{position:absolute;width:1px;height:1px;overflow:hidden;clip:rect(0 0 0 0);white-space:nowrap}body{background:#0a0b10;color:#eef0f6;font-family:-apple-system,BlinkMacSystemFont,'Segoe UI',system-ui,sans-serif;-webkit-font-smoothing:antialiased;margin:0}.tb{position:fixed;inset:0;overflow:hidden;background:radial-gradient(circle at 50% 40%,#5b4634,#2a1f17 75%)}.pr{position:absolute;left:0;top:0;width:170px;padding:10px 10px 36px;background:#fbf8f1;border-radius:4px;box-shadow:0 14px 26px -10px #000a,0 2px 4px #0005;cursor:grab;touch-action:none;transition:transform .7s cubic-bezier(.3,1.2,.4,1),box-shadow .3s;will-change:transform;border:0;text-align:center}.pr.dr{transition:box-shadow .3s;cursor:grabbing;box-shadow:0 30px 40px -14px #000c}.pr i{display:block;width:100%;aspect-ratio:1;background-size:cover;filter:saturate(.9) contrast(1.05) sepia(.08)}.pr span{position:absolute;left:0;right:0;bottom:9px;font:italic 15px Georgia,'Times New Roman',serif;color:#4a3b2a}.sh{position:fixed;right:16px;bottom:16px;z-index:99;border:0;border-radius:99px;padding:10px 16px;background:#fbf8f1;color:#2a1f17;font-weight:600}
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
const tb=$('#tb');const NAMES=['Pier, July','Night swim','Ridge walk','Picnic','Ferry deck','Last light','Campfire'];let z=10;
const P=NAMES.map((n,i)=>{const b=document.createElement('button');b.className='pr';b.setAttribute('aria-label','Print: '+n);b.innerHTML=`<i style="background-image:url(${sceneURL(300,300,140+i*11,i)})"></i><span>${n}</span>`;tb.appendChild(b);return{b,x:0,y:0,r:0,s:1}});
function place(p){p.b.style.transform=`translate(${p.x}px,${p.y}px) rotate(${p.r}deg) scale(${p.s})`}
function scatter(){P.forEach(p=>{p.x=40+Math.random()*Math.max(60,innerWidth-260);p.y=30+Math.random()*Math.max(60,innerHeight-300);p.r=(Math.random()-.5)*32;p.s=1;p.b.style.zIndex=++z;place(p)})}
function lift(p){P.forEach(q=>{if(q.s!==1){q.s=1;place(q)}});p.b.style.zIndex=++z;p.r=(Math.random()-.5)*4;p.s=1.08;place(p)}
P.forEach(p=>{let d=null;p.b.addEventListener('pointerdown',e=>{d={x:e.clientX-p.x,y:e.clientY-p.y,m:0};p.b.setPointerCapture(e.pointerId);p.b.classList.add('dr');p.b.style.zIndex=++z});
 p.b.addEventListener('pointermove',e=>{if(!d)return;d.m++;p.x=e.clientX-d.x;p.y=e.clientY-d.y;place(p)});p.b.addEventListener('pointerup',()=>{if(d&&d.m<3)lift(p);d=null;p.b.classList.remove('dr')});p.b.addEventListener('keydown',e=>{if(e.key==='Enter'||e.key===' '){e.preventDefault();lift(p)}})});
$('#sh').onclick=scatter;if(RM)P.forEach(p=>p.b.style.transition='none');scatter();let k=0;demo(()=>{k++%4===3?scatter():lift(P[Math.floor(Math.random()*P.length)])},1600);
</script>
```
