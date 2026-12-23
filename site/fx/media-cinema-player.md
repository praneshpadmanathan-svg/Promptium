# Cinema Player Controls (Image & Media)

> A video player shell over a living painted scene: play and pause morph into each other, the scrubber shows buffered and played ranges with a time tooltip, volume slides, and the controls tuck away when idle.

Source: https://promptium-jet.vercel.app/fx/media-cinema-player.md · Live demo: https://promptium-jet.vercel.app/fx/run.html#media-cinema-player · Library: https://promptium-jet.vercel.app

Tags: media, video-player, controls, canvas, accessible

License: MIT (free for personal and commercial use). See https://promptium-jet.vercel.app/legal.html

## Instructions for the AI implementing this

1. The code below is a complete, working HTML snippet with no libraries (the Fonts effects only load Google Fonts). Recreate the same visual effect in the user's project.
2. Adapt it to the user's stack (plain HTML, React, Vue, Svelte, Next.js, etc.). In React, put the markup in JSX, the CSS in the component's stylesheet, and run the script in a `useEffect` with cleanup (cancel `requestAnimationFrame`, remove event listeners).
3. Scope it: the demo fills the whole viewport (`html, body` rules, `position: fixed`, `innerWidth`). If the user wants it inside a section, size it to that container instead (use the container's `getBoundingClientRect()` and a `ResizeObserver`), and prefix CSS class names to avoid collisions.
4. Keep the auto-demo behavior only if the user wants motion without interaction; otherwise remove it (scripts that animate on their own until a pointer event, or toggle a `.demo` class).
5. Respect `prefers-reduced-motion` and keep `devicePixelRatio` handling for sharp canvases. A canvas needs both its pixel size (`width`/`height` attributes, times devicePixelRatio) and a CSS size (for example `width:100%;height:100%`), or it will look cropped on high-density screens.
6. If the code loads Google Fonts, keep the `<link>` tags (or self-host the same font files, which are under the SIL Open Font License).

## Customize

- `DUR (94s)`: length of the demo clip
- `IDLE (2400ms)`: time before controls hide
- `buffer`: how far ahead the buffered bar runs

## Code

```html
<div class="pl" id="pl"><canvas id="cv" aria-hidden="true"></canvas><i class="big" id="big" aria-hidden="true"><svg width="30" height="30" viewBox="0 0 24 24" fill="#fff"><path id="bp" d="M7 4v16l13-8z"/></svg></i><div class="ui"><div class="sc" id="sc" role="slider" tabindex="0" aria-label="Seek" aria-valuemin="0" aria-valuemax="94" aria-valuenow="0"><div class="tr"><i class="bf" id="bf"></i><i class="pd" id="pd"></i><i class="th" id="th"></i></div><span class="tip" id="tip">0:00</span></div><div class="rw"><button class="pp" id="pp" aria-label="Play"><svg width="22" height="22" viewBox="0 0 24 24" fill="#fff" aria-hidden="true"><path id="pi" d="M7 4L7 20L20 12L20 12Z"/></svg></button><span class="tm" id="tm">0:00 / 1:34</span><span class="sp"></span><div class="vl"><button id="mu" aria-label="Mute"><svg class="ico " width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M6 16V11a6 6 0 0 1 12 0v5l2 2H4zM10 21h4"/></svg></button><label class="sr" for="vo">Volume</label><input id="vo" type="range" min="0" max="100" value="70"></div></div></div></div>
<style>
html,body{margin:0;height:100%;overflow:hidden}
*,*::before,*::after{box-sizing:border-box}button,input,select,textarea{font:inherit;color:inherit}button{cursor:pointer}:focus-visible{outline:2px solid var(--ring,#8ab4ff);outline-offset:3px}.sr{position:absolute;width:1px;height:1px;overflow:hidden;clip:rect(0 0 0 0);white-space:nowrap}body{background:#0a0b10;color:#eef0f6;font-family:-apple-system,BlinkMacSystemFont,'Segoe UI',system-ui,sans-serif;-webkit-font-smoothing:antialiased;margin:0}body{display:grid;place-items:center}.pl{position:relative;width:min(94vw,720px);aspect-ratio:16/9;border-radius:18px;overflow:hidden;background:#000;box-shadow:0 40px 80px -40px #000}.pl canvas{position:absolute;inset:0;width:100%;height:100%}.ui{position:absolute;left:0;right:0;bottom:0;padding:40px 16px 12px;background:linear-gradient(transparent,#000c);transition:opacity .4s,transform .4s}.pl.idle .ui{opacity:0;transform:translateY(10px)}.pl.idle{cursor:none}.sc{position:relative;height:16px;display:flex;align-items:center;cursor:pointer}.sc .tr{position:relative;width:100%;height:4px;border-radius:2px;background:#ffffff30;transition:height .2s}.sc:hover .tr,.sc:focus-visible .tr{height:6px}.sc .bf,.sc .pd{position:absolute;left:0;top:0;bottom:0;border-radius:2px}.sc .bf{background:#ffffff55}.sc .pd{background:#ff5a5f}.sc .th{position:absolute;top:50%;width:14px;height:14px;margin:-7px;border-radius:50%;background:#fff;transform:scale(0);transition:transform .2s}.sc:hover .th,.sc:focus-visible .th{transform:scale(1)}.tip{position:absolute;bottom:20px;padding:4px 8px;border-radius:6px;background:#000d;font:600 11px ui-monospace,SFMono-Regular,Menlo,Consolas,monospace;transform:translateX(-50%);opacity:0;pointer-events:none;transition:opacity .2s}.sc:hover .tip{opacity:1}.rw{display:flex;align-items:center;gap:12px;margin-top:8px}.rw button{width:36px;height:36px;border:0;border-radius:10px;background:none;color:#fff;display:grid;place-items:center}.rw button:hover{background:#ffffff1a}.tm{font:500 12px ui-monospace,SFMono-Regular,Menlo,Consolas,monospace;color:#dfe3ee}.vl{display:flex;align-items:center;gap:6px}.vl input{width:80px;accent-color:#fff}.sp{flex:1}.pp path{transition:d .3s}.big{position:absolute;inset:0;margin:auto;width:72px;height:72px;border-radius:50%;background:#0008;display:grid;place-items:center;opacity:0;transform:scale(.6);pointer-events:none}.big.fl{animation:bf .6s ease-out}@keyframes bf{30%{opacity:1;transform:scale(1)}100%{opacity:0;transform:scale(1.3)}}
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
const pl=$('#pl'),cv=$('#cv'),g=cv.getContext('2d'),sc=$('#sc');const DUR=94,IDLE=2400;let t=0,playing=false,last=0,idle=0,buf=12;const bg=scene(960,540,17,4);cv.width=960;cv.height=540;
const f=s=>Math.floor(s/60)+':'+String(Math.floor(s%60)).padStart(2,'0');
function paint(){const k=t/DUR;g.drawImage(bg,-k*120,0,1080,540);g.fillStyle='rgba(255,255,255,.18)';for(let i=0;i<4;i++){const x=((i*260+t*14*(1+i*.3))%1300)-200;g.beginPath();g.ellipse(x,80+i*30,120,22,0,0,7);g.fill()}}
function ui(){const k=t/DUR;$('#pd').style.width=k*100+'%';$('#th').style.left=k*100+'%';$('#bf').style.width=Math.min(100,(t+buf)/DUR*100)+'%';$('#tm').textContent=f(t)+' / '+f(DUR);sc.setAttribute('aria-valuenow',Math.round(t));sc.setAttribute('aria-valuetext',f(t))}
function setPlay(p){playing=p;$('#pi').setAttribute('d',p?'M6 4L10 4L10 20L6 20Z M14 4L18 4L18 20L14 20Z':'M7 4L7 20L20 12L20 12Z');$('#pp').setAttribute('aria-label',p?'Pause':'Play');$('#bp').setAttribute('d',p?'M7 4v16l13-8z':'M6 4h4v16H6zM14 4h4v16h-4z');const b=$('#big');b.classList.remove('fl');void b.offsetWidth;b.classList.add('fl');wake()}
function wake(){pl.classList.remove('idle');idle=performance.now()}
function loop(n){const dt=Math.min(.1,(n-(last||n))/1000);last=n;if(playing){t+=dt;if(t>=DUR){t=0}buf=Math.min(DUR,buf+dt*1.6)}if(playing&&n-idle>IDLE)pl.classList.add('idle');paint();ui();requestAnimationFrame(loop)}requestAnimationFrame(loop);
$('#pp').onclick=()=>setPlay(!playing);cv.addEventListener('click',()=>setPlay(!playing));pl.addEventListener('pointermove',wake);
const seek=e=>{const r=sc.getBoundingClientRect();t=clamp((e.clientX-r.left)/r.width,0,1)*DUR;ui()};let dr=false;sc.addEventListener('pointerdown',e=>{dr=true;sc.setPointerCapture(e.pointerId);seek(e)});sc.addEventListener('pointermove',e=>{const r=sc.getBoundingClientRect(),k=clamp((e.clientX-r.left)/r.width,0,1);$('#tip').style.left=k*100+'%';$('#tip').textContent=f(k*DUR);if(dr)seek(e)});sc.addEventListener('pointerup',()=>dr=false);
sc.addEventListener('keydown',e=>{if(e.key==='ArrowRight')t=Math.min(DUR,t+5);if(e.key==='ArrowLeft')t=Math.max(0,t-5);ui()});addEventListener('keydown',e=>{if(e.key===' '&&e.target===document.body){e.preventDefault();setPlay(!playing)}});
$('#mu').onclick=()=>{const v=$('#vo');v.value=v.value>0?0:70;$('#mu').setAttribute('aria-label',v.value>0?'Mute':'Unmute')};
later(()=>setPlay(true),600);demo(()=>{if(Math.random()<.3){t=Math.random()*DUR*.8;ui()}},2800);
</script>
```
