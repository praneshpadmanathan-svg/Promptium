# Zoom Lightbox Gallery (Image & Media)

> A thumbnail grid whose pictures zoom straight out of their tile into a blurred-backdrop lightbox, with arrow keys, swipe, a caption and counter, then shrink back into the exact tile on close.

Source: https://promptium-jet.vercel.app/fx/media-zoom-lightbox.md · Live demo: https://promptium-jet.vercel.app/fx/run.html#media-zoom-lightbox · Library: https://promptium-jet.vercel.app

Tags: media, lightbox, gallery, flip, keyboard

License: MIT (free for personal and commercial use). See https://promptium-jet.vercel.app/legal.html

## Instructions for the AI implementing this

1. The code below is a complete, working HTML snippet with no libraries (the Fonts effects only load Google Fonts). Recreate the same visual effect in the user's project.
2. Adapt it to the user's stack (plain HTML, React, Vue, Svelte, Next.js, etc.). In React, put the markup in JSX, the CSS in the component's stylesheet, and run the script in a `useEffect` with cleanup (cancel `requestAnimationFrame`, remove event listeners).
3. Scope it: the demo fills the whole viewport (`html, body` rules, `position: fixed`, `innerWidth`). If the user wants it inside a section, size it to that container instead (use the container's `getBoundingClientRect()` and a `ResizeObserver`), and prefix CSS class names to avoid collisions.
4. Keep the auto-demo behavior only if the user wants motion without interaction; otherwise remove it (scripts that animate on their own until a pointer event, or toggle a `.demo` class).
5. Respect `prefers-reduced-motion` and keep `devicePixelRatio` handling for sharp canvases. A canvas needs both its pixel size (`width`/`height` attributes, times devicePixelRatio) and a CSS size (for example `width:100%;height:100%`), or it will look cropped on high-density screens.
6. If the code loads Google Fonts, keep the `<link>` tags (or self-host the same font files, which are under the SIL Open Font License).

## Customize

- `count (6)`: thumbnails in the grid
- `duration (520ms)`: zoom time
- `backdrop blur(14px)`: lightbox backdrop

## Code

```html
<div class="gr" id="gr"></div><div class="lx" id="lx" role="dialog" aria-modal="true" aria-label="Image viewer"><figure style="margin:0"><img id="li" alt=""><p id="lc" aria-live="polite"></p></figure><button class="ar pv" id="pv" aria-label="Previous">&lsaquo;</button><button class="ar nx" id="nx" aria-label="Next">&rsaquo;</button><button class="x" id="x" aria-label="Close">&times;</button></div>
<style>
html,body{margin:0;height:100%;overflow:hidden}
*,*::before,*::after{box-sizing:border-box}button,input,select,textarea{font:inherit;color:inherit}button{cursor:pointer}:focus-visible{outline:2px solid var(--ring,#8ab4ff);outline-offset:3px}.sr{position:absolute;width:1px;height:1px;overflow:hidden;clip:rect(0 0 0 0);white-space:nowrap}body{background:#0a0b10;color:#eef0f6;font-family:-apple-system,BlinkMacSystemFont,'Segoe UI',system-ui,sans-serif;-webkit-font-smoothing:antialiased;margin:0}body{display:grid;place-items:center}.gr{display:grid;grid-template-columns:repeat(3,minmax(0,170px));gap:10px}.gr button{padding:0;border:0;border-radius:14px;overflow:hidden;aspect-ratio:1;background:#111;transition:transform .3s}.gr button:hover{transform:scale(1.03)}.gr img{width:100%;height:100%;object-fit:cover;display:block}.lx{position:fixed;inset:0;z-index:5;display:grid;place-items:center;background:#05060acc;backdrop-filter:blur(14px);-webkit-backdrop-filter:blur(14px);opacity:0;pointer-events:none;transition:opacity .35s}.lx.on{opacity:1;pointer-events:auto}.lx img{max-width:86vw;max-height:72vh;border-radius:14px;box-shadow:0 30px 80px #000}.lx p{margin:14px 0 0;text-align:center;font-size:13px;color:#c5cad8}.lx .ar{position:absolute;top:50%;width:46px;height:46px;margin-top:-23px;border:0;border-radius:50%;background:#ffffff1a;color:#fff;font-size:22px}.lx .pv{left:16px}.lx .nx{right:16px}.lx .x{position:absolute;top:14px;right:14px;width:40px;height:40px;border:0;border-radius:50%;background:#ffffff1a;color:#fff;font-size:20px}.fly{position:fixed;z-index:6;border-radius:14px;object-fit:cover;pointer-events:none}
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
const gr=$('#gr'),lx=$('#lx'),li=$('#li'),lc=$('#lc');const NAMES=['Inlet at dawn','Glass bay','Rose ridge','Green hollow','Ember peaks','Night shore'];const SRC=NAMES.map((_,i)=>sceneURL(900,900,40+i*7,i));let cur=-1,lastBtn=null;
SRC.forEach((s,i)=>{const b=document.createElement('button');b.setAttribute('aria-label','Open '+NAMES[i]);b.innerHTML=`<img src="${s}" alt="">`;b.onclick=()=>open(i,b);gr.appendChild(b)});const T=$$('button',gr);
function flyFrom(a,b,img,done){if(RM){done();return}const f=document.createElement('img');f.className='fly';f.src=img;Object.assign(f.style,{left:a.left+'px',top:a.top+'px',width:a.width+'px',height:a.height+'px'});document.body.appendChild(f);
 const an=f.animate([{transform:'none'},{transform:`translate(${b.left-a.left}px,${b.top-a.top}px) scale(${b.width/a.width},${b.height/a.height})`}],{duration:520,easing:'cubic-bezier(.3,0,.1,1)',fill:'forwards'});let d=false;const fin=()=>{if(!d){d=true;f.remove();done()}};an.onfinish=fin;setTimeout(fin,640)}
function show(i){cur=(i+SRC.length)%SRC.length;li.src=SRC[cur];li.alt=NAMES[cur];lc.textContent=NAMES[cur]+'  ·  '+(cur+1)+' of '+SRC.length}
function open(i,btn){lastBtn=btn||T[i];show(i);lx.classList.add('on');li.style.visibility='hidden';requestAnimationFrame(()=>{flyFrom(T[i].getBoundingClientRect(),li.getBoundingClientRect(),SRC[i],()=>{li.style.visibility=''});$('#x').focus()})}
function close(){if(!lx.classList.contains('on'))return;const a=li.getBoundingClientRect(),b=T[cur].getBoundingClientRect();li.style.visibility='hidden';lx.classList.remove('on');flyFrom(a,b,SRC[cur],()=>{li.style.visibility=''});if(lastBtn)lastBtn.focus({preventScroll:true})}
$('#pv').onclick=()=>show(cur-1);$('#nx').onclick=()=>show(cur+1);$('#x').onclick=close;lx.addEventListener('click',e=>{if(e.target===lx)close()});
addEventListener('keydown',e=>{if(!lx.classList.contains('on'))return;if(e.key==='Escape')close();if(e.key==='ArrowRight')show(cur+1);if(e.key==='ArrowLeft')show(cur-1)});
let sx=null;lx.addEventListener('pointerdown',e=>sx=e.clientX);lx.addEventListener('pointerup',e=>{if(sx!==null&&Math.abs(e.clientX-sx)>50)show(cur+(e.clientX<sx?1:-1));sx=null});
let k=0;demo(()=>{const s=k++%4;if(s===0)open(Math.floor(Math.random()*SRC.length));else if(s<3)show(cur+1);else close()},1700);
</script>
```
