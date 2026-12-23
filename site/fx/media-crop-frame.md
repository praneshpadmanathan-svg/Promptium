# Crop Frame Tool (Image & Media)

> An image cropper with a draggable frame, corner handles, a rule-of-thirds grid that fades in while you adjust, a dimmed surround, and aspect presets that animate the frame to the new shape.

Source: https://promptium-jet.vercel.app/fx/media-crop-frame.md · Live demo: https://promptium-jet.vercel.app/fx/run.html#media-crop-frame · Library: https://promptium-jet.vercel.app

Tags: media, crop, editor, drag, tool

License: MIT (free for personal and commercial use). See https://promptium-jet.vercel.app/legal.html

## Instructions for the AI implementing this

1. The code below is a complete, working HTML snippet with no libraries (the Fonts effects only load Google Fonts). Recreate the same visual effect in the user's project.
2. Adapt it to the user's stack (plain HTML, React, Vue, Svelte, Next.js, etc.). In React, put the markup in JSX, the CSS in the component's stylesheet, and run the script in a `useEffect` with cleanup (cancel `requestAnimationFrame`, remove event listeners).
3. Scope it: the demo fills the whole viewport (`html, body` rules, `position: fixed`, `innerWidth`). If the user wants it inside a section, size it to that container instead (use the container's `getBoundingClientRect()` and a `ResizeObserver`), and prefix CSS class names to avoid collisions.
4. Keep the auto-demo behavior only if the user wants motion without interaction; otherwise remove it (scripts that animate on their own until a pointer event, or toggle a `.demo` class).
5. Respect `prefers-reduced-motion` and keep `devicePixelRatio` handling for sharp canvases. A canvas needs both its pixel size (`width`/`height` attributes, times devicePixelRatio) and a CSS size (for example `width:100%;height:100%`), or it will look cropped on high-density screens.
6. If the code loads Google Fonts, keep the `<link>` tags (or self-host the same font files, which are under the SIL Open Font License).

## Customize

- `ASPECTS`: preset ratios: free, 1:1, 4:5, 16:9
- `MIN (60px)`: smallest crop size
- `animate .45s`: preset transition

## Code

```html
<div class="ed"><div class="cw" id="cw"><canvas id="cv" aria-hidden="true"></canvas><div class="fr" id="fr" tabindex="0" role="group" aria-label="Crop area, arrow keys move it"><i class="gd"></i><b class="nw" data-h="nw"></b><b class="ne" data-h="ne"></b><b class="sw" data-h="sw"></b><b class="se" data-h="se"></b></div></div><div class="tl" id="tl" role="group" aria-label="Aspect ratio"></div><p class="sr" id="lv" aria-live="polite"></p></div>
<style>
html,body{margin:0;height:100%;overflow:hidden}
*,*::before,*::after{box-sizing:border-box}button,input,select,textarea{font:inherit;color:inherit}button{cursor:pointer}:focus-visible{outline:2px solid var(--ring,#8ab4ff);outline-offset:3px}.sr{position:absolute;width:1px;height:1px;overflow:hidden;clip:rect(0 0 0 0);white-space:nowrap}body{background:#0a0b10;color:#eef0f6;font-family:-apple-system,BlinkMacSystemFont,'Segoe UI',system-ui,sans-serif;-webkit-font-smoothing:antialiased;margin:0}body{display:grid;place-items:center}.ed{width:min(94vw,640px)}.cw{position:relative;aspect-ratio:16/10;border-radius:14px;overflow:hidden;touch-action:none;user-select:none}.cw canvas{width:100%;height:100%;display:block}.fr{position:absolute;box-shadow:0 0 0 9999px #000a;outline:1.5px solid #fff;cursor:move}.fr.anim{transition:left .45s cubic-bezier(.3,1,.3,1),top .45s cubic-bezier(.3,1,.3,1),width .45s cubic-bezier(.3,1,.3,1),height .45s cubic-bezier(.3,1,.3,1)}.fr .gd{position:absolute;inset:0;opacity:0;transition:opacity .3s;background:linear-gradient(90deg,transparent calc(33.33% - .5px),#fff8 0 calc(33.33% + .5px),transparent 0 calc(66.66% - .5px),#fff8 0 calc(66.66% + .5px),transparent 0),linear-gradient(transparent calc(33.33% - .5px),#fff8 0 calc(33.33% + .5px),transparent 0 calc(66.66% - .5px),#fff8 0 calc(66.66% + .5px),transparent 0)}.fr.act .gd{opacity:1}.fr b{position:absolute;width:18px;height:18px;border:3px solid #fff}.fr b.nw{left:-3px;top:-3px;border-width:3px 0 0 3px;cursor:nwse-resize}.fr b.ne{right:-3px;top:-3px;border-width:3px 3px 0 0;cursor:nesw-resize}.fr b.sw{left:-3px;bottom:-3px;border-width:0 0 3px 3px;cursor:nesw-resize}.fr b.se{right:-3px;bottom:-3px;border-width:0 3px 3px 0;cursor:nwse-resize}.tl{display:flex;gap:6px;margin-top:12px;align-items:center}.tl button{border:0;border-radius:10px;padding:8px 12px;background:#1c2030;color:#cfd6ea;font-size:13px}.tl button[aria-pressed=true]{background:#eef0f6;color:#111}.tl span{margin-left:auto;font:500 12px ui-monospace,SFMono-Regular,Menlo,Consolas,monospace;color:#8d95ad}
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
const cw=$('#cw'),fr=$('#fr'),cv=$('#cv'),tl=$('#tl');cv.width=1280;cv.height=800;cv.getContext('2d').drawImage(scene(1280,800,77,0),0,0);
const ASPECTS=[['Free',0],['1:1',1],['4:5',.8],['16:9',16/9]];const MIN=60;let R={x:.15,y:.15,w:.7,h:.7},asp=0,act=null;
function px(){const b=cw.getBoundingClientRect();return{W:b.width,H:b.height,b}}
function apply(){const {W,H}=px();Object.assign(fr.style,{left:R.x*W+'px',top:R.y*H+'px',width:R.w*W+'px',height:R.h*H+'px'});const s=tl.querySelector('span');if(s)s.textContent=Math.round(R.w*1280)+' x '+Math.round(R.h*800)}
function fit(a,anim){const {W,H}=px();if(a){let w=R.w*W,h=w/a;if(h>H*.9){h=H*.9;w=h*a}if(w>W*.9){w=W*.9;h=w/a}const cx=(R.x+R.w/2)*W,cy=(R.y+R.h/2)*H;R={x:clamp(cx-w/2,0,W-w)/W,y:clamp(cy-h/2,0,H-h)/H,w:w/W,h:h/H}}fr.classList.toggle('anim',!!anim&&!RM);apply();setTimeout(()=>fr.classList.remove('anim'),480)}
ASPECTS.forEach(([n,a],i)=>{const b=document.createElement('button');b.textContent=n;b.setAttribute('aria-pressed',i===0);b.onclick=()=>{asp=a;$$('button',tl).forEach((x,k)=>x.setAttribute('aria-pressed',k===i));fit(a,true);$('#lv').textContent='Aspect '+n};tl.appendChild(b)});tl.insertAdjacentHTML('beforeend','<span></span>');
cw.addEventListener('pointerdown',e=>{const h=e.target.dataset&&e.target.dataset.h;if(!(h||e.target===fr||e.target.classList.contains('gd')))return;act={h:h||'move',sx:e.clientX,sy:e.clientY,r:{...R}};cw.setPointerCapture(e.pointerId);fr.classList.add('act')});
cw.addEventListener('pointermove',e=>{if(!act)return;const {W,H}=px(),dx=(e.clientX-act.sx)/W,dy=(e.clientY-act.sy)/H,o=act.r;let r={...o};
 if(act.h==='move'){r.x=clamp(o.x+dx,0,1-o.w);r.y=clamp(o.y+dy,0,1-o.h)}else{const L=act.h.includes('w'),T=act.h.includes('n');let w=clamp(o.w+(L?-dx:dx),MIN/W,L?o.x+o.w:1-o.x),h=clamp(o.h+(T?-dy:dy),MIN/H,T?o.y+o.h:1-o.y);if(asp){h=w*W/asp/H;if(T?h>o.y+o.h:h>1-o.y){h=T?o.y+o.h:1-o.y;w=h*H*asp/W}}r.w=w;r.h=h;r.x=L?o.x+o.w-w:o.x;r.y=T?o.y+o.h-h:o.y}R=r;apply()});
cw.addEventListener('pointerup',()=>{act=null;fr.classList.remove('act')});fr.addEventListener('keydown',e=>{const s=.02;if(e.key==='ArrowLeft')R.x=clamp(R.x-s,0,1-R.w);if(e.key==='ArrowRight')R.x=clamp(R.x+s,0,1-R.w);if(e.key==='ArrowUp')R.y=clamp(R.y-s,0,1-R.h);if(e.key==='ArrowDown')R.y=clamp(R.y+s,0,1-R.h);apply()});
addEventListener('resize',apply);apply();let k=0;demo(()=>{const B=$$('button',tl);B[++k%B.length].click();fr.classList.add('act');later(()=>fr.classList.remove('act'),900)},1800);
</script>
```
