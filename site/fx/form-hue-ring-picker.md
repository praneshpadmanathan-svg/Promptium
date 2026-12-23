# Hue Ring Colour Picker (Forms & Inputs)

> A colour picker with a draggable knob on a hue ring around a saturation and lightness square, live swatch and hex readout, all mirrored by accessible sliders for keyboard use.

Source: https://promptium-jet.vercel.app/fx/form-hue-ring-picker.md · Live demo: https://promptium-jet.vercel.app/fx/run.html#form-hue-ring-picker · Library: https://promptium-jet.vercel.app

Tags: form, color-picker, canvas, drag, accessible

License: MIT (free for personal and commercial use). See https://promptium-jet.vercel.app/legal.html

## Instructions for the AI implementing this

1. The code below is a complete, working HTML snippet with no libraries (the Fonts effects only load Google Fonts). Recreate the same visual effect in the user's project.
2. Adapt it to the user's stack (plain HTML, React, Vue, Svelte, Next.js, etc.). In React, put the markup in JSX, the CSS in the component's stylesheet, and run the script in a `useEffect` with cleanup (cancel `requestAnimationFrame`, remove event listeners).
3. Scope it: the demo fills the whole viewport (`html, body` rules, `position: fixed`, `innerWidth`). If the user wants it inside a section, size it to that container instead (use the container's `getBoundingClientRect()` and a `ResizeObserver`), and prefix CSS class names to avoid collisions.
4. Keep the auto-demo behavior only if the user wants motion without interaction; otherwise remove it (scripts that animate on their own until a pointer event, or toggle a `.demo` class).
5. Respect `prefers-reduced-motion` and keep `devicePixelRatio` handling for sharp canvases. A canvas needs both its pixel size (`width`/`height` attributes, times devicePixelRatio) and a CSS size (for example `width:100%;height:100%`), or it will look cropped on high-density screens.
6. If the code loads Google Fonts, keep the `<link>` tags (or self-host the same font files, which are under the SIL Open Font License).

## Customize

- `RING (18px)`: hue ring thickness
- `SIZE (220px)`: picker diameter
- `sliders`: hue, saturation and lightness range inputs

## Code

```html
<div class="fm" style="width:min(94vw,460px)"><h2>Accent colour</h2><p>Drag the ring and the square, or use the sliders.</p><div class="pk"><div class="cvw" id="cvw"><canvas id="cv" aria-hidden="true"></canvas><i class="kn" id="kh"></i><i class="kn" id="ks"></i></div><div class="sd"><div class="sw" id="sw"></div><div class="hx" id="hx" aria-live="polite">#000000</div><label>Hue<input id="h" type="range" min="0" max="359" value="225"></label><label>Saturation<input id="s" type="range" min="0" max="100" value="72"></label><label>Lightness<input id="l" type="range" min="0" max="100" value="62"></label></div></div></div>
<style>
html,body{margin:0;height:100%;overflow:hidden}
*,*::before,*::after{box-sizing:border-box}button,input,select,textarea{font:inherit;color:inherit}button{cursor:pointer}:focus-visible{outline:2px solid var(--ring,#8ab4ff);outline-offset:3px}.sr{position:absolute;width:1px;height:1px;overflow:hidden;clip:rect(0 0 0 0);white-space:nowrap}body{background:radial-gradient(circle at 50% 0,#1d2340,#0a0b12 70%);color:#eef0f6;font-family:-apple-system,BlinkMacSystemFont,'Segoe UI',system-ui,sans-serif;-webkit-font-smoothing:antialiased;margin:0}body{display:grid;place-items:center}.fm{width:min(92vw,380px);padding:26px;border-radius:24px;background:#12141d;box-shadow:inset 0 0 0 1px #ffffff12,0 40px 80px -40px #000}.fm h2{margin:0 0 4px;font-size:20px}.fm>p{margin:0 0 18px;font-size:13px;color:#8d95ad}.pk{display:flex;gap:20px;align-items:center;flex-wrap:wrap;justify-content:center}.cvw{position:relative;width:220px;height:220px;touch-action:none}.cvw canvas{width:100%;height:100%;display:block}.kn{position:absolute;width:20px;height:20px;margin:-10px;border-radius:50%;border:3px solid #fff;box-shadow:0 2px 8px #0008;pointer-events:none}.sd{display:grid;gap:10px;min-width:150px}.sw{height:56px;border-radius:14px;box-shadow:inset 0 0 0 1px #ffffff22}.hx{font:600 15px ui-monospace,SFMono-Regular,Menlo,Consolas,monospace;letter-spacing:.06em}.sd label{display:grid;gap:4px;font-size:11px;color:#8d95ad}.sd input{width:100%;accent-color:#8ab4ff}
@media (prefers-reduced-motion:reduce){*{animation:none!important}}
</style>
<script>
const RM=matchMedia('(prefers-reduced-motion: reduce)').matches;let LIVE=true;const _stop=[];
function stopDemo(){if(!LIVE)return;LIVE=false;_stop.forEach(f=>f())}
['pointerdown','pointermove','keydown','wheel','touchstart'].forEach(t=>addEventListener(t,stopDemo,{once:true,passive:true,capture:true}));
function demo(fn,ms){const id=setInterval(()=>{if(LIVE)fn()},ms);_stop.push(()=>clearInterval(id));return id}
function later(fn,ms){const id=setTimeout(()=>{if(LIVE)fn()},ms);_stop.push(()=>clearTimeout(id));return id}
const clamp=(v,a,b)=>v<a?a:v>b?b:v,lerp=(a,b,k)=>a+(b-a)*k,$=(s,r=document)=>r.querySelector(s),$$=(s,r=document)=>[...r.querySelectorAll(s)];
function typeInto(el,s,ms,done){let i=0;el.value='';el.dispatchEvent(new Event('input',{bubbles:true}));const id=setInterval(()=>{if(!LIVE){clearInterval(id);return}el.value=s.slice(0,++i);el.dispatchEvent(new Event('input',{bubbles:true}));if(i>=s.length){clearInterval(id);if(done)later(done,0)}},ms);_stop.push(()=>clearInterval(id))}
const cv=$('#cv'),g=cv.getContext('2d'),wrap=$('#cvw'),kh=$('#kh'),ks=$('#ks'),H=$('#h'),S=$('#s'),Lg=$('#l');const SIZE=220,RING=18;let dpr=Math.min(devicePixelRatio||1,2);cv.width=cv.height=SIZE*dpr;
const R=SIZE/2,ri=R-RING,sq=ri*1.3,s0=R-sq/2;
function hsl2hex(h,s,l){s/=100;l/=100;const k=n=>(n+h/30)%12,a=s*Math.min(l,1-l),f=n=>l-a*Math.max(-1,Math.min(k(n)-3,9-k(n),1));return '#'+[f(0),f(8),f(4)].map(v=>Math.round(v*255).toString(16).padStart(2,'0')).join('')}
function draw(){g.setTransform(dpr,0,0,dpr,0,0);g.clearRect(0,0,SIZE,SIZE);for(let a=0;a<360;a+=1){g.beginPath();g.strokeStyle=`hsl(${a},90%,55%)`;g.lineWidth=RING;g.arc(R,R,R-RING/2,(a-91)*Math.PI/180,(a-89)*Math.PI/180);g.stroke()}
 const h=+H.value;let gr=g.createLinearGradient(s0,0,s0+sq,0);gr.addColorStop(0,`hsl(${h},0%,50%)`);gr.addColorStop(1,`hsl(${h},100%,50%)`);g.fillStyle=gr;g.fillRect(s0,s0,sq,sq);gr=g.createLinearGradient(0,s0,0,s0+sq);gr.addColorStop(0,'rgba(255,255,255,1)');gr.addColorStop(.5,'rgba(255,255,255,0)');gr.addColorStop(.5,'rgba(0,0,0,0)');gr.addColorStop(1,'rgba(0,0,0,1)');g.fillStyle=gr;g.fillRect(s0,s0,sq,sq)}
function upd(){const h=+H.value,s=+S.value,l=+Lg.value;draw();const a=(h-90)*Math.PI/180;kh.style.left=R+Math.cos(a)*(R-RING/2)+'px';kh.style.top=R+Math.sin(a)*(R-RING/2)+'px';kh.style.background=`hsl(${h},90%,55%)`;ks.style.left=s0+s/100*sq+'px';ks.style.top=s0+(1-l/100)*sq+'px';const hex=hsl2hex(h,s,l);ks.style.background=hex;$('#sw').style.background=hex;$('#hx').textContent=hex.toUpperCase();document.documentElement.style.setProperty('--ring',hex)}
[H,S,Lg].forEach(i=>i.addEventListener('input',upd));let mode=null;
function pick(e){const r=wrap.getBoundingClientRect(),x=e.clientX-r.left,y=e.clientY-r.top,d=Math.hypot(x-R,y-R);if(e.type==='pointerdown')mode=d>ri?'h':(x>=s0&&x<=s0+sq&&y>=s0&&y<=s0+sq?'s':null);if(mode==='h'){H.value=Math.round((Math.atan2(y-R,x-R)*180/Math.PI+90+360)%360)}if(mode==='s'){S.value=Math.round(clamp((x-s0)/sq,0,1)*100);Lg.value=Math.round((1-clamp((y-s0)/sq,0,1))*100)}upd()}
wrap.addEventListener('pointerdown',e=>{wrap.setPointerCapture(e.pointerId);pick(e)});wrap.addEventListener('pointermove',e=>{if(mode)pick(e)});wrap.addEventListener('pointerup',()=>mode=null);upd();
let t=0;(function dm(){if(!LIVE||RM)return;t+=.01;H.value=Math.round((225+t*60)%360);S.value=Math.round(60+Math.sin(t*2)*30);Lg.value=Math.round(55+Math.sin(t*1.3)*15);upd();requestAnimationFrame(dm)})();
</script>
```
