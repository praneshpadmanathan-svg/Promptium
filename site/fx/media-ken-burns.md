# Ken Burns Slideshow (Image & Media)

> A full-bleed slideshow where each frame slowly pans and zooms along its own path, crossfades into the next, and slides a caption and a filling progress dot in with it.

Source: https://promptium-jet.vercel.app/fx/media-ken-burns.md · Live demo: https://promptium-jet.vercel.app/fx/run.html#media-ken-burns · Library: https://promptium-jet.vercel.app

Tags: media, slideshow, ken-burns, crossfade, gallery

License: MIT (free for personal and commercial use). See https://promptium-jet.vercel.app/legal.html

## Instructions for the AI implementing this

1. The code below is a complete, working HTML snippet with no libraries (the Fonts effects only load Google Fonts). Recreate the same visual effect in the user's project.
2. Adapt it to the user's stack (plain HTML, React, Vue, Svelte, Next.js, etc.). In React, put the markup in JSX, the CSS in the component's stylesheet, and run the script in a `useEffect` with cleanup (cancel `requestAnimationFrame`, remove event listeners).
3. Scope it: the demo fills the whole viewport (`html, body` rules, `position: fixed`, `innerWidth`). If the user wants it inside a section, size it to that container instead (use the container's `getBoundingClientRect()` and a `ResizeObserver`), and prefix CSS class names to avoid collisions.
4. Keep the auto-demo behavior only if the user wants motion without interaction; otherwise remove it (scripts that animate on their own until a pointer event, or toggle a `.demo` class).
5. Respect `prefers-reduced-motion` and keep `devicePixelRatio` handling for sharp canvases. A canvas needs both its pixel size (`width`/`height` attributes, times devicePixelRatio) and a CSS size (for example `width:100%;height:100%`), or it will look cropped on high-density screens.
6. If the code loads Google Fonts, keep the `<link>` tags (or self-host the same font files, which are under the SIL Open Font License).

## Customize

- `KB`: caption, seed and palette per slide
- `HOLD (5200ms)`: time per slide
- `zoom 1.0 to 1.18`: scale range of each move

## Code

```html
<div class="ss" id="ss" style="--hold:5200ms" role="region" aria-roledescription="carousel" aria-label="Slideshow"><div class="cap" id="cap" aria-live="polite"><small id="cn"></small><h2 id="ct"></h2></div><div class="dots" id="dots"></div></div>
<style>
html,body{margin:0;height:100%;overflow:hidden}
*,*::before,*::after{box-sizing:border-box}button,input,select,textarea{font:inherit;color:inherit}button{cursor:pointer}:focus-visible{outline:2px solid var(--ring,#8ab4ff);outline-offset:3px}.sr{position:absolute;width:1px;height:1px;overflow:hidden;clip:rect(0 0 0 0);white-space:nowrap}body{background:#0a0b10;color:#eef0f6;font-family:-apple-system,BlinkMacSystemFont,'Segoe UI',system-ui,sans-serif;-webkit-font-smoothing:antialiased;margin:0}.ss{position:fixed;inset:0;overflow:hidden;background:#000}.sl{position:absolute;inset:-4%;background-size:cover;background-position:center;opacity:0;transition:opacity 1.4s ease}.sl.on{opacity:1}.cap{position:absolute;left:28px;bottom:54px;z-index:2;max-width:70%}.cap small{display:block;font-size:11px;letter-spacing:.24em;text-transform:uppercase;opacity:.75}.cap h2{margin:6px 0 0;font:600 clamp(26px,5vw,46px)/1.05 Georgia,'Times New Roman',serif;text-shadow:0 6px 24px #0008}.cap.in{animation:ci 1s cubic-bezier(.2,.8,.2,1)}@keyframes ci{from{opacity:0;transform:translateY(16px)}}.dots{position:absolute;left:28px;bottom:26px;z-index:2;display:flex;gap:8px}.dots button{position:relative;width:34px;height:4px;border:0;border-radius:2px;background:#ffffff40;overflow:hidden;padding:0}.dots button i{position:absolute;inset:0;background:#fff;transform:scaleX(0);transform-origin:0 50%}.dots button.on i{animation:pg var(--hold) linear forwards}@keyframes pg{to{transform:none}}.ss::after{content:'';position:absolute;inset:0;background:linear-gradient(transparent 50%,#0009);pointer-events:none}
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
const KB=[["Dawn over the inlet", 3, 0], ["Harbour at blue hour", 11, 1], ["The long ridge", 19, 2], ["Valley mist", 27, 3]],ss=$('#ss'),dots=$('#dots');const HOLD=5200;let cur=-1,timer=0;
const S=KB.map(([t,seed,pi],i)=>{const d=document.createElement('div');d.className='sl';d.style.backgroundImage=`url(${sceneURL(1280,800,seed,pi)})`;ss.prepend(d);const b=document.createElement('button');b.setAttribute('aria-label','Slide '+(i+1)+': '+t);b.innerHTML='<i></i>';b.onclick=()=>{clearTimeout(timer);go(i,true)};dots.appendChild(b);return d});
function go(i,manual){cur=i;const d=S[i];S.forEach((s,k)=>s.classList.toggle('on',k===i));const B=$$('button',dots);B.forEach((b,k)=>{b.classList.remove('on');b.setAttribute('aria-current',k===i)});void dots.offsetWidth;B[i].classList.add('on');
 $('#cn').textContent=String(i+1).padStart(2,'0')+' / '+String(S.length).padStart(2,'0');$('#ct').textContent=KB[i][0];const cap=$('#cap');cap.classList.remove('in');void cap.offsetWidth;cap.classList.add('in');
 if(!RM){const ox=(Math.random()-.5)*6,oy=(Math.random()-.5)*6;d.animate([{transform:`scale(1) translate(${ox}%,${oy}%)`},{transform:`scale(1.18) translate(${-ox}%,${-oy}%)`}],{duration:HOLD+1600,easing:'linear',fill:'forwards'})}
 timer=setTimeout(()=>go((cur+1)%S.length),HOLD)}
go(0);
</script>
```
