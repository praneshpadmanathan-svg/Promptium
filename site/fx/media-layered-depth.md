# Layered Depth Photo (Image & Media)

> A landscape built from separate SVG planes, sky, sun, three ridges, mist and a foreground pine, that shift against each other with the pointer, so the still picture opens up with real depth.

Source: https://promptium-jet.vercel.app/fx/media-layered-depth.md · Live demo: https://promptium-jet.vercel.app/fx/run.html#media-layered-depth · Library: https://promptium-jet.vercel.app

Tags: media, parallax, svg, depth, pointer

License: MIT (free for personal and commercial use). See https://promptium-jet.vercel.app/legal.html

## Instructions for the AI implementing this

1. The code below is a complete, working HTML snippet with no libraries (the Fonts effects only load Google Fonts). Recreate the same visual effect in the user's project.
2. Adapt it to the user's stack (plain HTML, React, Vue, Svelte, Next.js, etc.). In React, put the markup in JSX, the CSS in the component's stylesheet, and run the script in a `useEffect` with cleanup (cancel `requestAnimationFrame`, remove event listeners).
3. Scope it: the demo fills the whole viewport (`html, body` rules, `position: fixed`, `innerWidth`). If the user wants it inside a section, size it to that container instead (use the container's `getBoundingClientRect()` and a `ResizeObserver`), and prefix CSS class names to avoid collisions.
4. Keep the auto-demo behavior only if the user wants motion without interaction; otherwise remove it (scripts that animate on their own until a pointer event, or toggle a `.demo` class).
5. Respect `prefers-reduced-motion` and keep `devicePixelRatio` handling for sharp canvases. A canvas needs both its pixel size (`width`/`height` attributes, times devicePixelRatio) and a CSS size (for example `width:100%;height:100%`), or it will look cropped on high-density screens.
6. If the code loads Google Fonts, keep the `<link>` tags (or self-host the same font files, which are under the SIL Open Font License).

## Customize

- `depth per layer`: data-d multiplier, 0 to 1
- `RANGE (28px)`: maximum travel of the nearest layer
- `spring 0.06`: follow smoothness

## Code

```html
<div class="pf" id="pf" role="img" aria-label="Layered mountain landscape at sunset"><svg data-d="0.1" viewBox="0 0 1000 625" preserveAspectRatio="xMidYMid slice" aria-hidden="true"><circle cx="640" cy="230" r="70" fill="#fff3d6"/><circle cx="640" cy="230" r="120" fill="#fff3d6" opacity=".25"/></svg><svg data-d="0.25" viewBox="0 0 1000 625" preserveAspectRatio="xMidYMid slice" aria-hidden="true"><path d="M0 400 L120 300 L210 350 L330 240 L450 330 L560 260 L700 340 L820 270 L1000 360 V625 H0Z" fill="#d9849a"/></svg><div class="mist"></div><svg data-d="0.5" viewBox="0 0 1000 625" preserveAspectRatio="xMidYMid slice" aria-hidden="true"><path d="M0 460 L150 370 L260 430 L400 340 L520 420 L660 360 L800 440 L1000 380 V625 H0Z" fill="#9b5a83"/></svg><svg data-d="0.75" viewBox="0 0 1000 625" preserveAspectRatio="xMidYMid slice" aria-hidden="true"><path d="M0 520 L180 450 L320 500 L470 430 L640 510 L780 460 L1000 520 V625 H0Z" fill="#5a3466"/></svg><svg data-d="1" viewBox="0 0 1000 625" preserveAspectRatio="xMidYMid slice" aria-hidden="true"><path d="M0 590 Q250 540 500 580 T1000 570 V625 H0Z" fill="#2a1638"/><path d="M110 600 L150 380 L190 600Z M125 480 L150 420 L175 480Z" fill="#1c0e27"/><path d="M860 610 L890 450 L920 610Z" fill="#1c0e27"/></svg><span class="cp">Rose Valley &middot; 18:42</span></div>
<style>
html,body{margin:0;height:100%;overflow:hidden}
*,*::before,*::after{box-sizing:border-box}button,input,select,textarea{font:inherit;color:inherit}button{cursor:pointer}:focus-visible{outline:2px solid var(--ring,#8ab4ff);outline-offset:3px}.sr{position:absolute;width:1px;height:1px;overflow:hidden;clip:rect(0 0 0 0);white-space:nowrap}body{background:#0a0b10;color:#eef0f6;font-family:-apple-system,BlinkMacSystemFont,'Segoe UI',system-ui,sans-serif;-webkit-font-smoothing:antialiased;margin:0}body{display:grid;place-items:center}.pf{position:relative;width:min(94vw,720px);aspect-ratio:16/10;border-radius:22px;overflow:hidden;box-shadow:0 40px 80px -40px #000;background:linear-gradient(#ffb48a,#ffd9a8 55%,#ffe9c9)}.pf svg{position:absolute;left:-5%;top:-5%;width:110%;height:110%;will-change:transform}.pf .mist{position:absolute;inset:0;background:linear-gradient(transparent 50%,#fff2df99 70%,transparent 85%);mix-blend-mode:screen;animation:ms 14s ease-in-out infinite alternate}@keyframes ms{to{transform:translateX(-6%)}}.cp{position:absolute;left:20px;bottom:16px;color:#fff;font:600 14px -apple-system,BlinkMacSystemFont,'Segoe UI',system-ui,sans-serif;letter-spacing:.06em;text-shadow:0 2px 10px #0008}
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
const pf=$('#pf'),L=$$('svg',pf).map(s=>({s,d:+s.dataset.d}));const RANGE=28;let tx=0,ty=0,x=0,y=0,t=0;
pf.addEventListener('pointermove',e=>{const r=pf.getBoundingClientRect();tx=(e.clientX-r.left)/r.width-.5;ty=(e.clientY-r.top)/r.height-.5});pf.addEventListener('pointerleave',()=>{tx=ty=0});
function loop(){if(LIVE){t+=.01;tx=Math.sin(t)*.45;ty=Math.sin(t*1.4)*.25}x=lerp(x,tx,.06);y=lerp(y,ty,.06);L.forEach(l=>l.s.style.transform=`translate(${(-x*RANGE*2*l.d).toFixed(2)}px,${(-y*RANGE*l.d).toFixed(2)}px)`);requestAnimationFrame(loop)}if(!RM)loop();
</script>
```
