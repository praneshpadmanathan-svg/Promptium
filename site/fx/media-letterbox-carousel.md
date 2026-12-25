# Cinematic Letterbox Carousel (Image & Media)

> A full-bleed chapter carousel framed like a film: the letterbox bars close to a cut between scenes and open on the next, the frame drifts in from a slight zoom, and each title rises from behind a mask with its chapter numeral.

Source: https://promptium-jet.vercel.app/fx/media-letterbox-carousel.md · Live demo: https://promptium-jet.vercel.app/fx/run.html#media-letterbox-carousel · Library: https://promptium-jet.vercel.app

Tags: media, carousel, cinematic, letterbox, fullscreen

License: MIT (free for personal and commercial use). See https://promptium-jet.vercel.app/legal.html

## Instructions for the AI implementing this

1. The code below is a complete, working HTML snippet with no libraries (the Fonts effects only load Google Fonts). Recreate the same visual effect in the user's project.
2. Adapt it to the user's stack (plain HTML, React, Vue, Svelte, Next.js, etc.). In React, put the markup in JSX, the CSS in the component's stylesheet, and run the script in a `useEffect` with cleanup (cancel `requestAnimationFrame`, remove event listeners).
3. Scope it: the demo fills the whole viewport (`html, body` rules, `position: fixed`, `innerWidth`). If the user wants it inside a section, size it to that container instead (use the container's `getBoundingClientRect()` and a `ResizeObserver`), and prefix CSS class names to avoid collisions.
4. Keep the auto-demo behavior only if the user wants motion without interaction; otherwise remove it (scripts that animate on their own until a pointer event, or toggle a `.demo` class).
5. Respect `prefers-reduced-motion` and keep `devicePixelRatio` handling for sharp canvases. A canvas needs both its pixel size (`width`/`height` attributes, times devicePixelRatio) and a CSS size (for example `width:100%;height:100%`), or it will look cropped on high-density screens.
6. If the code loads Google Fonts, keep the `<link>` tags (or self-host the same font files, which are under the SIL Open Font License).

## Customize

- `CHAP`: numeral, title, line and scene seed of each chapter
- `aspect (2.39)`: frame ratio the bars open to
- `cut (.7s)`: how long the bars take to close and open
- `drift (scale 1.08 to 1, 7s)`: slow push-in on each new frame
- `HOLD (5.2s)`: time per chapter while the demo runs

## Code

```html
<section class="lb" id="lb" aria-roledescription="carousel" aria-label="Chapters"><div class="im" id="ia"></div><div class="im" id="ib"></div><i class="bar t"></i><i class="bar b"></i><header class="hd"><span>A film in five parts</span><span id="tc0">00:00:00</span></header><div class="ti" id="ti" aria-live="polite"><small><span id="no"></span></small><h2><span id="hd"></span></h2><p><span id="sb"></span></p></div><div class="nv"><button id="pv" aria-label="Previous chapter">&#8592;</button><div class="tk" id="tk" aria-hidden="true"></div><button id="nx" aria-label="Next chapter">&#8594;</button><span class="tc" id="ct"></span></div></section>
<style>
html,body{margin:0;height:100%;overflow:hidden}
*,*::before,*::after{box-sizing:border-box}button,input,select,textarea{font:inherit;color:inherit}button{cursor:pointer}:focus-visible{outline:2px solid var(--ring,#8ab4ff);outline-offset:3px}.sr{position:absolute;width:1px;height:1px;overflow:hidden;clip:rect(0 0 0 0);white-space:nowrap}body{background:#08090c;color:#eef0f6;font-family:-apple-system,BlinkMacSystemFont,'Segoe UI',system-ui,sans-serif;-webkit-font-smoothing:antialiased;margin:0}.lb{position:fixed;inset:0;overflow:hidden;--bh:max(7vh,calc((100vh - 100vw/2.39)/2))}.im{position:absolute;inset:0;background:center/cover no-repeat;opacity:0;transform:scale(1.08);transition:opacity .01s .7s,transform 7s cubic-bezier(.2,.6,.2,1)}.im.on{opacity:1;transform:scale(1);transition:opacity .01s,transform 7s cubic-bezier(.2,.6,.2,1)}.im::after{content:'';position:absolute;inset:0;background:linear-gradient(90deg,#000a,#0000 55%),linear-gradient(0deg,#0008,#0000 40%)}.bar{position:absolute;left:0;right:0;height:var(--bh);background:#050506;z-index:3;transition:height .7s cubic-bezier(.75,0,.2,1)}.bar.t{top:0}.bar.b{bottom:0}.cut .bar{height:50.5vh}.ti{position:absolute;left:clamp(16px,6vw,80px);bottom:calc(var(--bh) + clamp(10px,5vh,48px));z-index:2;max-width:min(80vw,640px)}.ti small,.ti h2,.ti p{display:block;overflow:hidden;margin:0}.ti small span{display:block;font:600 clamp(9px,1.4vmin,12px) ui-monospace,SFMono-Regular,Menlo,Consolas,monospace;letter-spacing:.32em;text-transform:uppercase;color:#e8dcc8}.ti h2 span{display:block;font:400 clamp(26px,7.5vmin,84px)/1.02 Georgia,'Times New Roman',serif;letter-spacing:-.02em;color:#f7f3ec;padding-bottom:.08em}.ti p span{display:block;font-size:clamp(11px,2vmin,16px);color:#d6d2cb;margin-top:6px}.ti span{transform:translateY(110%);transition:transform .9s cubic-bezier(.16,1,.3,1)}.ti.in span{transform:none}.ti.in h2 span{transition-delay:.08s}.ti.in p span{transition-delay:.16s}.nv{position:absolute;left:0;right:0;bottom:0;height:var(--bh);z-index:4;display:flex;align-items:center;gap:clamp(8px,2vw,18px);padding:0 clamp(16px,6vw,80px);transition:opacity .3s}.cut .nv{opacity:0}.nv button{flex:none;width:30px;height:30px;border-radius:50%;border:1px solid #ffffff38;background:none;color:#eee;font-size:13px}.tk{flex:1;display:flex;gap:6px}.tk i{flex:1;height:2px;background:#ffffff26;border-radius:1px;overflow:hidden}.tk i b{display:block;height:100%;width:0;background:#f0e6d6}.tk i.done b{width:100%}.tc{font:11px ui-monospace,SFMono-Regular,Menlo,Consolas,monospace;color:#a8a49c;letter-spacing:.1em}.hd{position:absolute;top:0;left:0;right:0;height:var(--bh);z-index:4;display:flex;align-items:center;justify-content:space-between;padding:0 clamp(16px,6vw,80px);font:600 10px ui-monospace,SFMono-Regular,Menlo,Consolas,monospace;letter-spacing:.3em;text-transform:uppercase;color:#8e8a83}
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
const CHAP=[["I", "The Long Coast", "Forty miles of shoreline, walked in a single autumn.", 3, 0], ["II", "Salt Country", "Where the marsh gives way to white flats.", 8, 1], ["III", "Red Hours", "The last light, held for as long as it would stay.", 14, 2], ["IV", "Pine Valley", "A week without a road in sight.", 21, 3], ["V", "Night Shore", "Low tide under a cold, clear sky.", 30, 5]],lb=$('#lb'),L=[$('#ia'),$('#ib')],ti=$('#ti'),HOLD=5200;let cur=-1,lay=0,busy=false,t0=performance.now();
const IMGS=CHAP.map(c=>sceneURL(1600,680,c[3],c[4]));$('#tk').innerHTML=CHAP.map(()=>'<i><b></b></i>').join('');const TK=$$('#tk i');
function show(i){cur=(i+CHAP.length)%CHAP.length;const c=CHAP[cur];lay^=1;L[lay].style.backgroundImage=`url(${IMGS[cur]})`;L[lay].style.zIndex=1;L[lay^1].style.zIndex=0;L[lay^1].classList.remove('on');void L[lay].offsetWidth;L[lay].classList.add('on');
 $('#no').textContent='Chapter '+c[0];$('#hd').textContent=c[1];$('#sb').textContent=c[2];$('#ct').textContent=String(cur+1).padStart(2,'0')+' / '+String(CHAP.length).padStart(2,'0');
 TK.forEach((t,k)=>{t.classList.toggle('done',k<cur);t.firstChild.style.width=k<cur?'100%':'0'});t0=performance.now();requestAnimationFrame(()=>ti.classList.add('in'))}
function go(i){if(busy)return;busy=true;ti.classList.remove('in');if(RM){show(i);busy=false;return}lb.classList.add('cut');setTimeout(()=>{show(i);lb.classList.remove('cut');setTimeout(()=>busy=false,700)},760)}
$('#nx').onclick=()=>go(cur+1);$('#pv').onclick=()=>go(cur-1);addEventListener('keydown',e=>{if(e.key==='ArrowRight')go(cur+1);if(e.key==='ArrowLeft')go(cur-1)});
show(0);let tc=0;loop(dt=>{tc+=dt;const s=Math.floor(tc),f=Math.floor((tc%1)*24);$('#tc0').textContent='00:'+String(Math.floor(s/60)).padStart(2,'0')+':'+String(s%60).padStart(2,'0')+':'+String(f).padStart(2,'0');
 if(LIVE&&!busy){const p=clamp((performance.now()-t0)/HOLD,0,1);TK[cur].firstChild.style.width=(p*100)+'%';if(p>=1)go(cur+1)}else if(!LIVE)TK[cur].firstChild.style.width='0'});
</script>
```
