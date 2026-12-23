# Shape Mask Reveals (Image & Media)

> Pictures are unveiled through a rotating cast of animated masks, an iris, a diamond, venetian slats and a soft diagonal sweep, each settling cleanly before the next image arrives.

Source: https://promptium-jet.vercel.app/fx/media-shape-reveals.md · Live demo: https://promptium-jet.vercel.app/fx/run.html#media-shape-reveals · Library: https://promptium-jet.vercel.app

Tags: media, clip-path, mask, reveal, gallery

License: MIT (free for personal and commercial use). See https://promptium-jet.vercel.app/legal.html

## Instructions for the AI implementing this

1. The code below is a complete, working HTML snippet with no libraries (the Fonts effects only load Google Fonts). Recreate the same visual effect in the user's project.
2. Adapt it to the user's stack (plain HTML, React, Vue, Svelte, Next.js, etc.). In React, put the markup in JSX, the CSS in the component's stylesheet, and run the script in a `useEffect` with cleanup (cancel `requestAnimationFrame`, remove event listeners).
3. Scope it: the demo fills the whole viewport (`html, body` rules, `position: fixed`, `innerWidth`). If the user wants it inside a section, size it to that container instead (use the container's `getBoundingClientRect()` and a `ResizeObserver`), and prefix CSS class names to avoid collisions.
4. Keep the auto-demo behavior only if the user wants motion without interaction; otherwise remove it (scripts that animate on their own until a pointer event, or toggle a `.demo` class).
5. Respect `prefers-reduced-motion` and keep `devicePixelRatio` handling for sharp canvases. A canvas needs both its pixel size (`width`/`height` attributes, times devicePixelRatio) and a CSS size (for example `width:100%;height:100%`), or it will look cropped on high-density screens.
6. If the code loads Google Fonts, keep the `<link>` tags (or self-host the same font files, which are under the SIL Open Font License).

## Customize

- `REVEALS`: keyframe pairs of clip-path per mask style
- `duration (1100ms)`: reveal time
- `HOLD (2400ms)`: pause before the next image

## Code

```html
<div class="fr" id="fr"><span class="lb" id="lb" aria-live="polite"></span><button class="nx" id="nx">Next image</button></div>
<style>
html,body{margin:0;height:100%;overflow:hidden}
*,*::before,*::after{box-sizing:border-box}button,input,select,textarea{font:inherit;color:inherit}button{cursor:pointer}:focus-visible{outline:2px solid var(--ring,#8ab4ff);outline-offset:3px}.sr{position:absolute;width:1px;height:1px;overflow:hidden;clip:rect(0 0 0 0);white-space:nowrap}body{background:#0a0b10;color:#eef0f6;font-family:-apple-system,BlinkMacSystemFont,'Segoe UI',system-ui,sans-serif;-webkit-font-smoothing:antialiased;margin:0}body{display:grid;place-items:center}.fr{position:relative;width:min(92vw,640px);aspect-ratio:16/10;border-radius:20px;overflow:hidden;background:#111;box-shadow:0 40px 80px -40px #000}.fr .im{position:absolute;inset:0;background-size:cover;background-position:center}.lb{position:absolute;left:16px;bottom:14px;z-index:3;padding:6px 10px;border-radius:8px;background:#000a;font-size:12px;letter-spacing:.08em}.nx{position:absolute;right:14px;bottom:12px;z-index:3;border:0;border-radius:99px;padding:8px 14px;background:#fff;color:#111;font-weight:600;font-size:13px}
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
const fr=$('#fr'),lb=$('#lb');const REVEALS=[['Iris',[{clipPath:'circle(0% at 50% 50%)'},{clipPath:'circle(75% at 50% 50%)'}]],['Diamond',[{clipPath:'polygon(50% 50%,50% 50%,50% 50%,50% 50%)'},{clipPath:'polygon(50% -50%,150% 50%,50% 150%,-50% 50%)'}]],['Slats',null],['Sweep',[{clipPath:'polygon(0 0,0 0,0 0,0 0)'},{clipPath:'polygon(0 0,200% 0,100% 100%,0 200%)'}]]];
const IMG=[[5,0],[13,3],[21,4],[29,1],[37,5]].map(([s,p])=>sceneURL(1100,700,s,p));let k=0,busy=false;
function next(){if(busy)return;busy=true;const [name,kf]=REVEALS[k%REVEALS.length];const im=document.createElement('div');im.className='im';im.style.backgroundImage=`url(${IMG[k%IMG.length]})`;im.setAttribute('role','img');im.setAttribute('aria-label','Landscape '+(k%IMG.length+1));fr.insertBefore(im,lb);lb.textContent=name+' reveal';k++;
 const done=()=>{$$('.im',fr).slice(0,-1).forEach(e=>e.remove());busy=false};if(RM){done();return}
 if(!kf){const N=8;im.style.clipPath='none';im.style.opacity=0;const sl=[];for(let i=0;i<N;i++){const s=document.createElement('div');s.className='im';s.style.backgroundImage=im.style.backgroundImage;s.style.clipPath=`inset(0 ${100-(i+1)*100/N}% 0 ${i*100/N}%)`;fr.insertBefore(s,lb);sl.push(s);s.animate([{transform:'scaleX(0)',opacity:0},{transform:'scaleX(1)',opacity:1}],{duration:700,delay:i*60,easing:'cubic-bezier(.3,1,.3,1)',fill:'both'})}setTimeout(()=>{im.style.opacity=1;sl.forEach(s=>s.remove());done()},700+N*60+60);return}
 const a=im.animate(kf,{duration:1100,easing:'cubic-bezier(.6,0,.2,1)',fill:'both'});let f=false;const fin=()=>{if(!f){f=true;done()}};a.onfinish=fin;setTimeout(fin,1250)}
$('#nx').onclick=next;next();demo(next,2400);
</script>
```
