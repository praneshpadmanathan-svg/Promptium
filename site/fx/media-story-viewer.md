# Story Viewer (Image & Media)

> A full-height story viewer with segmented progress bars: each frame plays for a few seconds with a slow push-in, tapping the right or left half moves on or back, holding anywhere pauses, and captions rise in with every frame.

Source: https://promptium-jet.vercel.app/fx/media-story-viewer.md · Live demo: https://promptium-jet.vercel.app/fx/run.html#media-story-viewer · Library: https://promptium-jet.vercel.app

Tags: media, stories, mobile, progress, gesture

License: MIT (free for personal and commercial use). See https://promptium-jet.vercel.app/legal.html

## Instructions for the AI implementing this

1. The code below is a complete, working HTML snippet with no libraries (the Fonts effects only load Google Fonts). Recreate the same visual effect in the user's project.
2. Adapt it to the user's stack (plain HTML, React, Vue, Svelte, Next.js, etc.). In React, put the markup in JSX, the CSS in the component's stylesheet, and run the script in a `useEffect` with cleanup (cancel `requestAnimationFrame`, remove event listeners).
3. Scope it: the demo fills the whole viewport (`html, body` rules, `position: fixed`, `innerWidth`). If the user wants it inside a section, size it to that container instead (use the container's `getBoundingClientRect()` and a `ResizeObserver`), and prefix CSS class names to avoid collisions.
4. Keep the auto-demo behavior only if the user wants motion without interaction; otherwise remove it (scripts that animate on their own until a pointer event, or toggle a `.demo` class).
5. Respect `prefers-reduced-motion` and keep `devicePixelRatio` handling for sharp canvases. A canvas needs both its pixel size (`width`/`height` attributes, times devicePixelRatio) and a CSS size (for example `width:100%;height:100%`), or it will look cropped on high-density screens.
6. If the code loads Google Fonts, keep the `<link>` tags (or self-host the same font files, which are under the SIL Open Font License).

## Customize

- `STO`: title, caption and scene seed of each frame
- `DUR (5s)`: time each frame stays up
- `hold (180ms)`: press length that counts as pause rather than tap
- `push-in (scale 1.12, 6s)`: drift on the active frame
- `aspect (9:16)`: shape of the viewer

## Code

```html
<div class="ph" id="ph" role="region" aria-label="Story"><div id="fs"></div><div class="br" id="br" aria-hidden="true"></div><div class="hd"><i></i><b>Field notes</b><small>2h</small><span class="ps">Paused</span></div><div class="cp" id="cp" aria-live="polite"><small><span id="ct"></span></small><p><span id="cx"></span></p></div><button class="tz l" id="tl" aria-label="Previous frame"></button><button class="tz r" id="tr" aria-label="Next frame"></button></div>
<style>
html,body{margin:0;height:100%;overflow:hidden}
*,*::before,*::after{box-sizing:border-box}button,input,select,textarea{font:inherit;color:inherit}button{cursor:pointer}:focus-visible{outline:2px solid var(--ring,#8ab4ff);outline-offset:3px}.sr{position:absolute;width:1px;height:1px;overflow:hidden;clip:rect(0 0 0 0);white-space:nowrap}body{background:#08090c;color:#eef0f6;font-family:-apple-system,BlinkMacSystemFont,'Segoe UI',system-ui,sans-serif;-webkit-font-smoothing:antialiased;margin:0}body{display:grid;place-items:center}.ph{--h:min(94vh,700px);position:relative;height:var(--h);aspect-ratio:9/16;max-width:94vw;border-radius:calc(var(--h)*.04);overflow:hidden;background:#000;box-shadow:0 40px 80px -30px #000;user-select:none;-webkit-user-select:none;touch-action:none;font-size:calc(var(--h)*.022)}.fr{position:absolute;inset:0;background:center/cover no-repeat;opacity:0;transform:scale(1.02);transition:opacity .45s,transform 6s linear}.fr.on{opacity:1;transform:scale(1.12)}.ph::after{content:'';position:absolute;inset:0;background:linear-gradient(#0009,#0000 22%,#0000 60%,#000b);pointer-events:none}.br{position:absolute;top:2.2%;left:3.5%;right:3.5%;display:flex;gap:4px;z-index:2}.br i{flex:1;height:2.5px;border-radius:2px;background:#ffffff52;overflow:hidden}.br b{display:block;height:100%;width:0;background:#fff}.hd{position:absolute;top:5%;left:3.5%;right:3.5%;display:flex;align-items:center;gap:.6em;z-index:2;color:#fff}.hd i{width:2.2em;height:2.2em;border-radius:50%;background:conic-gradient(#f7c58b,#f08aa6,#a59cf2,#f7c58b);padding:2px}.hd i::after{content:'';display:block;width:100%;height:100%;border-radius:50%;background:radial-gradient(circle at 35% 35%,#fff6,#0000 60%),#3b2f4f;border:2px solid #000}.hd b{font-weight:600}.hd small{opacity:.7}.hd .ps{margin-left:auto;opacity:0;transition:opacity .2s;font:600 .8em ui-monospace,SFMono-Regular,Menlo,Consolas,monospace;letter-spacing:.14em}.paused .hd .ps{opacity:1}.cp{position:absolute;left:6%;right:6%;bottom:6%;z-index:2;color:#fff}.cp small,.cp p{display:block;overflow:hidden;margin:0}.cp span{display:block;transform:translateY(105%);transition:transform .8s cubic-bezier(.16,1,.3,1)}.cp.in span{transform:none}.cp.in p span{transition-delay:.08s}.cp small span{font:600 .78em ui-monospace,SFMono-Regular,Menlo,Consolas,monospace;letter-spacing:.22em;text-transform:uppercase;opacity:.85}.cp p span{font:400 1.75em/1.15 Georgia,'Times New Roman',serif;letter-spacing:-.01em;margin-top:.3em}.tz{position:absolute;top:12%;bottom:0;width:50%;z-index:3;border:0;background:none;opacity:0}.tz.l{left:0}.tz.r{right:0}.tz:focus-visible{opacity:1;outline-offset:-4px}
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
const STO=[["Day one", "We left before the light came up.", 2, 0], ["Mile 14", "The trail opens onto the salt flats.", 9, 1], ["Golden hour", "Nobody spoke for the last mile.", 16, 2], ["Camp", "Pines, a fire and a very cold lake.", 23, 3], ["Night", "More stars than we could name.", 41, 5]],ph=$('#ph'),DUR=5;let cur=0,t=0,paused=false;
const F=STO.map(s=>{const d=document.createElement('div');d.className='fr';d.style.backgroundImage=`url(${sceneURL(540,960,s[2],s[3])})`;$('#fs').appendChild(d);return d});
$('#br').innerHTML=STO.map(()=>'<i><b></b></i>').join('');const BR=$$('#br b');
function show(i){cur=(i+STO.length)%STO.length;t=0;F.forEach((f,k)=>f.classList.toggle('on',k===cur));BR.forEach((b,k)=>b.style.width=k<cur?'100%':'0');const cp=$('#cp');cp.classList.remove('in');
 $('#ct').textContent=STO[cur][0];$('#cx').textContent=STO[cur][1];void cp.offsetWidth;cp.classList.add('in')}
function pause(p){paused=p;ph.classList.toggle('paused',p);F[cur].style.transitionDuration=p?'0s':'';if(p){F[cur].style.transform=getComputedStyle(F[cur]).transform}else F[cur].style.transform=''}
let hold=null,held=false;ph.addEventListener('pointerdown',e=>{held=false;hold=setTimeout(()=>{held=true;pause(true)},180)});
addEventListener('pointerup',()=>{clearTimeout(hold);if(held){pause(false)}});
$('#tl').addEventListener('click',e=>{if(held){held=false;return}show(cur-1)});$('#tr').addEventListener('click',e=>{if(held){held=false;return}show(cur+1)});
addEventListener('keydown',e=>{if(e.key==='ArrowRight')show(cur+1);else if(e.key==='ArrowLeft')show(cur-1);else if(e.key===' '){e.preventDefault();pause(!paused)}});
show(0);loop(dt=>{if(paused)return;t+=dt;BR[cur].style.width=(clamp(t/DUR,0,1)*100)+'%';if(t>=DUR)show(cur+1)});
</script>
```
