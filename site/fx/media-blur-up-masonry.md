# Blur-Up Masonry Gallery (Image & Media)

> A masonry grid that loads like a polished photo site: each tile appears as a tiny blurred colour preview, then the sharp picture fades in over it with a slight scale settle, in a staggered wave.

Source: https://promptium-jet.vercel.app/fx/media-blur-up-masonry.md · Live demo: https://promptium-jet.vercel.app/fx/run.html#media-blur-up-masonry · Library: https://promptium-jet.vercel.app

Tags: media, masonry, lazy-load, blur-up, gallery

License: MIT (free for personal and commercial use). See https://promptium-jet.vercel.app/legal.html

## Instructions for the AI implementing this

1. The code below is a complete, working HTML snippet with no libraries (the Fonts effects only load Google Fonts). Recreate the same visual effect in the user's project.
2. Adapt it to the user's stack (plain HTML, React, Vue, Svelte, Next.js, etc.). In React, put the markup in JSX, the CSS in the component's stylesheet, and run the script in a `useEffect` with cleanup (cancel `requestAnimationFrame`, remove event listeners).
3. Scope it: the demo fills the whole viewport (`html, body` rules, `position: fixed`, `innerWidth`). If the user wants it inside a section, size it to that container instead (use the container's `getBoundingClientRect()` and a `ResizeObserver`), and prefix CSS class names to avoid collisions.
4. Keep the auto-demo behavior only if the user wants motion without interaction; otherwise remove it (scripts that animate on their own until a pointer event, or toggle a `.demo` class).
5. Respect `prefers-reduced-motion` and keep `devicePixelRatio` handling for sharp canvases. A canvas needs both its pixel size (`width`/`height` attributes, times devicePixelRatio) and a CSS size (for example `width:100%;height:100%`), or it will look cropped on high-density screens.
6. If the code loads Google Fonts, keep the `<link>` tags (or self-host the same font files, which are under the SIL Open Font License).

## Customize

- `COUNT (12)`: tiles in the grid
- `columns (3)`: column-count, 2 on narrow screens
- `LOAD delay`: simulated network time per tile

## Code

```html
<div class="ms" id="ms"></div>
<style>
html,body{margin:0;height:100%;overflow:hidden}
*,*::before,*::after{box-sizing:border-box}button,input,select,textarea{font:inherit;color:inherit}button{cursor:pointer}:focus-visible{outline:2px solid var(--ring,#8ab4ff);outline-offset:3px}.sr{position:absolute;width:1px;height:1px;overflow:hidden;clip:rect(0 0 0 0);white-space:nowrap}body{background:#0a0b10;color:#eef0f6;font-family:-apple-system,BlinkMacSystemFont,'Segoe UI',system-ui,sans-serif;-webkit-font-smoothing:antialiased;margin:0}html,body{overflow:auto!important;height:auto!important}body{padding:18px}.ms{column-count:3;column-gap:12px;max-width:760px;margin:auto}@media (max-width:560px){.ms{column-count:2}}.tl{position:relative;break-inside:avoid;margin:0 0 12px;border-radius:14px;overflow:hidden;background:#15171f}.tl .ph,.tl .hi{display:block;width:100%;height:100%;position:absolute;inset:0;background-size:cover;background-position:center}.tl .ph{filter:blur(14px);transform:scale(1.15)}.tl .hi{opacity:0;transform:scale(1.04);transition:opacity .9s ease,transform 1.2s cubic-bezier(.2,.8,.2,1)}.tl.ld .hi{opacity:1;transform:none}.tl figcaption{position:absolute;left:10px;bottom:8px;z-index:1;font-size:11px;letter-spacing:.06em;padding:4px 8px;border-radius:6px;background:#0008;opacity:0;transition:opacity .4s .5s}.tl.ld figcaption{opacity:1}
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
const ms=$('#ms');const COUNT=12,ASP=[1.3,.75,1,1.5,.8,1.2];const T=[];
for(let i=0;i<COUNT;i++){const a=ASP[i%ASP.length],w=360,h=Math.round(w*a);const f=document.createElement('figure');f.className='tl';f.style.aspectRatio=`1/${a}`;const lo=scene(12,Math.round(12*a),90+i*13,i).toDataURL();f.innerHTML=`<i class="ph" style="background-image:url(${lo})"></i><i class="hi" role="img" aria-label="Landscape ${i+1}"></i><figcaption>Frame ${String(i+1).padStart(2,'0')}</figcaption>`;f.dataset.seed=90+i*13;f.dataset.w=w;f.dataset.h=h;f.dataset.p=i;ms.appendChild(f);T.push(f)}
function load(f,d){setTimeout(()=>{const hi=$('.hi',f);if(!hi.style.backgroundImage)hi.style.backgroundImage=`url(${sceneURL(+f.dataset.w,+f.dataset.h,+f.dataset.seed,+f.dataset.p)})`;requestAnimationFrame(()=>f.classList.add('ld'))},d)}
const io=new IntersectionObserver(es=>es.forEach(e=>{if(e.isIntersecting){io.unobserve(e.target);load(e.target,RM?0:300+T.indexOf(e.target)%3*180+Math.random()*400)}}),{rootMargin:'100px'});T.forEach(f=>io.observe(f));
demo(()=>{T.forEach(f=>f.classList.remove('ld'));T.forEach((f,i)=>load(f,500+i*140))},9000);
(function(){let dir=1,v=0;function as(){if(!LIVE||RM)return;v=lerp(v,dir*2.2,.04);scrollBy(0,v);const mx=document.documentElement.scrollHeight-innerHeight;if(scrollY>=mx-2&&dir>0)dir=-1;else if(scrollY<=0&&dir<0)dir=1;requestAnimationFrame(as)}requestAnimationFrame(as)})();
</script>
```
