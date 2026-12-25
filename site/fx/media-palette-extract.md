# Palette Extractor (Image & Media)

> Each generated frame is read pixel by pixel and reduced to its five defining colours with k-means; the swatches glide to their new shades as frames change, and pointing at a swatch dims everything in the picture except where that colour lives.

Source: https://promptium-jet.vercel.app/fx/media-palette-extract.md · Live demo: https://promptium-jet.vercel.app/fx/run.html#media-palette-extract · Library: https://promptium-jet.vercel.app

Tags: media, palette, colour, canvas, k-means

License: MIT (free for personal and commercial use). See https://promptium-jet.vercel.app/legal.html

## Instructions for the AI implementing this

1. The code below is a complete, working HTML snippet with no libraries (the Fonts effects only load Google Fonts). Recreate the same visual effect in the user's project.
2. Adapt it to the user's stack (plain HTML, React, Vue, Svelte, Next.js, etc.). In React, put the markup in JSX, the CSS in the component's stylesheet, and run the script in a `useEffect` with cleanup (cancel `requestAnimationFrame`, remove event listeners).
3. Scope it: the demo fills the whole viewport (`html, body` rules, `position: fixed`, `innerWidth`). If the user wants it inside a section, size it to that container instead (use the container's `getBoundingClientRect()` and a `ResizeObserver`), and prefix CSS class names to avoid collisions.
4. Keep the auto-demo behavior only if the user wants motion without interaction; otherwise remove it (scripts that animate on their own until a pointer event, or toggle a `.demo` class).
5. Respect `prefers-reduced-motion` and keep `devicePixelRatio` handling for sharp canvases. A canvas needs both its pixel size (`width`/`height` attributes, times devicePixelRatio) and a CSS size (for example `width:100%;height:100%`), or it will look cropped on high-density screens.
6. If the code loads Google Fonts, keep the `<link>` tags (or self-host the same font files, which are under the SIL Open Font License).

## Customize

- `K (5)`: number of colours extracted
- `sample grid (96 x 60)`: pixels read for clustering
- `mask grid (192 x 120)`: resolution of the highlight overlay
- `dim (rgba(8,9,12,.8))`: how strongly other colours recede
- `frame cycle (4.6s)`: demo cadence

## Code

```html
<div class="px"><div class="im"><canvas id="cv" role="img" aria-label="Generated landscape"></canvas><canvas id="ov" aria-hidden="true"></canvas><button class="nx" id="nx">Next frame</button></div><div class="sw" id="sw" role="list" aria-label="Extracted palette"></div></div><p class="sr" id="sm" aria-live="polite"></p>
<style>
html,body{margin:0;height:100%;overflow:hidden}
*,*::before,*::after{box-sizing:border-box}button,input,select,textarea{font:inherit;color:inherit}button{cursor:pointer}:focus-visible{outline:2px solid var(--ring,#8ab4ff);outline-offset:3px}.sr{position:absolute;width:1px;height:1px;overflow:hidden;clip:rect(0 0 0 0);white-space:nowrap}body{background:#08090c;color:#eef0f6;font-family:-apple-system,BlinkMacSystemFont,'Segoe UI',system-ui,sans-serif;-webkit-font-smoothing:antialiased;margin:0}body{display:grid;place-items:center}.px{display:flex;gap:clamp(10px,2.4vmin,20px);width:min(95vw,860px);align-items:stretch}.im{position:relative;flex:1;min-width:0;aspect-ratio:16/10;max-height:86vh;border-radius:16px;overflow:hidden;box-shadow:0 30px 60px -30px #000}.im canvas{position:absolute;inset:0;width:100%;height:100%}#ov{opacity:0;transition:opacity .4s}#ov.on{opacity:1}.sw{flex:0 0 clamp(92px,22vmin,170px);display:flex;flex-direction:column;gap:clamp(4px,1vmin,8px)}.sw button{flex:1;min-height:0;display:flex;align-items:flex-end;justify-content:space-between;gap:6px;border:0;border-radius:12px;padding:clamp(5px,1.2vmin,10px);background:var(--c);color:var(--t);transition:background .9s cubic-bezier(.16,1,.3,1),color .9s,transform .4s cubic-bezier(.16,1,.3,1)}.sw button:hover,.sw button:focus-visible{transform:translateX(-4px)}.sw b{font:600 clamp(9px,1.6vmin,12px) ui-monospace,SFMono-Regular,Menlo,Consolas,monospace;letter-spacing:.04em}.sw small{font:clamp(9px,1.4vmin,11px) ui-monospace,SFMono-Regular,Menlo,Consolas,monospace;opacity:.75}.nx{position:absolute;right:10px;top:10px;border:0;border-radius:99px;padding:6px 12px;background:#000a;color:#fff;font-size:12px;backdrop-filter:blur(6px)}@media (max-aspect-ratio:1/1){.px{flex-direction:column}.sw{flex-direction:row;flex-basis:auto;height:clamp(46px,12vh,80px)}.sw small{display:none}}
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
const cv=$('#cv'),ov=$('#ov'),K=5,MW=192,MH=120;cv.width=960;cv.height=600;ov.width=MW;ov.height=MH;const g=cv.getContext('2d'),og=ov.getContext('2d');let fi=0,C=[],lab=null,sel=-1;
const SW=Array.from({length:K},()=>{const b=document.createElement('button');b.setAttribute('role','listitem');b.innerHTML='<b></b><small></small>';$('#sw').appendChild(b);return b});
const hex=c=>'#'+c.map(v=>Math.round(v).toString(16).padStart(2,'0')).join('');
function extract(){const s=document.createElement('canvas');s.width=96;s.height=60;const sg=s.getContext('2d');sg.drawImage(cv,0,0,96,60);const d=sg.getImageData(0,0,96,60).data,px=[];for(let i=0;i<d.length;i+=4)px.push([d[i],d[i+1],d[i+2]]);
 let c=Array.from({length:K},(_,k)=>px[Math.floor((k+.5)/K*px.length)].slice()),as=new Array(px.length).fill(0);
 for(let it=0;it<10;it++){px.forEach((p,i)=>{let b=0,bd=1e9;c.forEach((q,k)=>{const dd=(p[0]-q[0])**2+(p[1]-q[1])**2+(p[2]-q[2])**2;if(dd<bd){bd=dd;b=k}});as[i]=b});
  const sm=c.map(()=>[0,0,0,0]);px.forEach((p,i)=>{const s=sm[as[i]];s[0]+=p[0];s[1]+=p[1];s[2]+=p[2];s[3]++});sm.forEach((s,k)=>{if(s[3])c[k]=[s[0]/s[3],s[1]/s[3],s[2]/s[3]]})}
 const cnt=c.map((_,k)=>as.filter(a=>a===k).length);const o=c.map((q,k)=>({q,n:cnt[k]})).sort((a,b)=>b.n-a.n);C=o.map(x=>x.q);
 const m=document.createElement('canvas');m.width=MW;m.height=MH;const mg=m.getContext('2d');mg.drawImage(cv,0,0,MW,MH);const md=mg.getImageData(0,0,MW,MH).data;lab=new Uint8Array(MW*MH);
 for(let i=0;i<MW*MH;i++){let b=0,bd=1e9;C.forEach((q,k)=>{const dd=(md[i*4]-q[0])**2+(md[i*4+1]-q[1])**2+(md[i*4+2]-q[2])**2;if(dd<bd){bd=dd;b=k}});lab[i]=b}
 SW.forEach((b,k)=>{const q=C[k],L=(.299*q[0]+.587*q[1]+.114*q[2])/255;b.style.setProperty('--c',hex(q));b.style.setProperty('--t',L>.55?'#101114':'#f6f6f8');b.firstChild.textContent=hex(q).toUpperCase();b.lastChild.textContent=Math.round(o[k].n/px.length*100)+'%';b.setAttribute('aria-label',`${hex(q)}, ${Math.round(o[k].n/px.length*100)} percent`)});
 $('#sm').textContent='Palette: '+C.map(hex).join(', ');mask()}
function mask(){if(sel<0||!lab){ov.classList.remove('on');return}const im=og.createImageData(MW,MH),d=im.data;for(let i=0;i<MW*MH;i++){if(lab[i]!==sel){d[i*4]=8;d[i*4+1]=9;d[i*4+2]=12;d[i*4+3]=205}}og.putImageData(im,0,0);ov.classList.add('on')}
function frame(){g.drawImage(scene(960,600,5+fi*7,fi),0,0);extract();fi++}
SW.forEach((b,k)=>{const on=()=>{sel=k;mask()},off=()=>{sel=-1;mask()};b.addEventListener('pointerenter',on);b.addEventListener('focus',on);b.addEventListener('pointerleave',off);b.addEventListener('blur',off);
 b.addEventListener('click',()=>{try{navigator.clipboard&&navigator.clipboard.writeText(b.firstChild.textContent).catch(()=>{})}catch(e){}})});
$('#nx').onclick=()=>{sel=-1;frame()};frame();
let q=0;demo(()=>{q++;if(q%4===0){sel=-1;frame()}else{sel=(q%4)-1;mask()}},1150);_stop.push(()=>{sel=-1;mask()});
</script>
```
