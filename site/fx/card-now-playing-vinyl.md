# Now Playing Vinyl Card (Cards)

> A music player card where the record slides out from behind the sleeve and spins while a track plays, with a scrubbable progress bar, a gentle equaliser and the whole palette shifting to each new cover.

Source: https://promptium-jet.vercel.app/fx/card-now-playing-vinyl.md · Live demo: https://promptium-jet.vercel.app/fx/run.html#card-now-playing-vinyl · Library: https://promptium-jet.vercel.app

Tags: cards, music, player, vinyl, media-controls

License: MIT (free for personal and commercial use). See https://promptium-jet.vercel.app/legal.html

## Instructions for the AI implementing this

1. The code below is a complete, working HTML snippet with no libraries (the Fonts effects only load Google Fonts). Recreate the same visual effect in the user's project.
2. Adapt it to the user's stack (plain HTML, React, Vue, Svelte, Next.js, etc.). In React, put the markup in JSX, the CSS in the component's stylesheet, and run the script in a `useEffect` with cleanup (cancel `requestAnimationFrame`, remove event listeners).
3. Scope it: the demo fills the whole viewport (`html, body` rules, `position: fixed`, `innerWidth`). If the user wants it inside a section, size it to that container instead (use the container's `getBoundingClientRect()` and a `ResizeObserver`), and prefix CSS class names to avoid collisions.
4. Keep the auto-demo behavior only if the user wants motion without interaction; otherwise remove it (scripts that animate on their own until a pointer event, or toggle a `.demo` class).
5. Respect `prefers-reduced-motion` and keep `devicePixelRatio` handling for sharp canvases. A canvas needs both its pixel size (`width`/`height` attributes, times devicePixelRatio) and a CSS size (for example `width:100%;height:100%`), or it will look cropped on high-density screens.
6. If the code loads Google Fonts, keep the `<link>` tags (or self-host the same font files, which are under the SIL Open Font License).

## Customize

- `TRK`: title, artist, length in seconds and the two sleeve colours
- `slide (46%)`: how far the record comes out when playing
- `spin (2.4s per turn)`: record speed
- `progress`: drag or arrow keys on the bar to scrub
- `palette transition (.8s)`: how the card retints between tracks

## Code

```html
<article class="np" id="np" aria-label="Music player"><div class="cv" aria-hidden="true"><div class="vy"><i></i></div><div class="sl"></div></div><div class="inf"><small><span class="eq" aria-hidden="true"><i></i><i></i><i></i></span><span id="stt">Paused</span></small><h2 id="ti"></h2><p id="ar"></p><div class="pg" id="pg" role="slider" tabindex="0" aria-label="Seek" aria-valuemin="0"><b><i></i></b></div><div class="tm"><span id="t0">0:00</span><span id="t1">0:00</span></div><div class="cl"><button id="pv" aria-label="Previous track"><svg viewBox="0 0 24 24"><path d="M6 5h2v14H6zM20 5v14L9 12z"/></svg></button><button class="pp" id="pp" aria-label="Play"><svg viewBox="0 0 24 24" id="ppi"><path d="M8 5v14l11-7z"/></svg></button><button id="nx" aria-label="Next track"><svg viewBox="0 0 24 24"><path d="M16 5h2v14h-2zM4 5v14l11-7z"/></svg></button></div></div></article>
<style>
html,body{margin:0;height:100%;overflow:hidden}
*,*::before,*::after{box-sizing:border-box}button,input,select,textarea{font:inherit;color:inherit}button{cursor:pointer}:focus-visible{outline:2px solid var(--ring,#8ab4ff);outline-offset:3px}.sr{position:absolute;width:1px;height:1px;overflow:hidden;clip:rect(0 0 0 0);white-space:nowrap}body{background:#0b0c10;color:#eef0f6;font-family:-apple-system,BlinkMacSystemFont,'Segoe UI',system-ui,sans-serif;-webkit-font-smoothing:antialiased;margin:0}body{display:grid;place-items:center}.np{--a:#e8b77c;--b:#7a4a2c;width:min(94vw,520px);display:flex;align-items:center;gap:clamp(14px,4vmin,34px);padding:clamp(12px,3vmin,22px);padding-right:clamp(14px,4vmin,28px);border-radius:24px;background:linear-gradient(135deg,color-mix(in srgb,var(--b) 55%,#111),#121215 70%);box-shadow:inset 0 0 0 1px #ffffff12,0 40px 80px -40px #000;transition:background .8s}.cv{position:relative;flex:none;width:clamp(96px,30vmin,180px);aspect-ratio:1}.vy{position:absolute;inset:4%;border-radius:50%;background:radial-gradient(circle,var(--a) 0 15%,#111 15.5% 17%,transparent 17.5%),repeating-radial-gradient(circle,#161616 0 1.5px,#222 2px 3px),#111;box-shadow:0 10px 30px #0009;transition:transform .9s cubic-bezier(.16,1,.3,1)}.vy::after{content:'';position:absolute;inset:0;border-radius:50%;background:conic-gradient(from 30deg,transparent,#ffffff18 10%,transparent 22%,transparent 50%,#ffffff12 60%,transparent 72%)}.vy i{position:absolute;inset:0;border-radius:50%;animation:sp 2.4s linear infinite;animation-play-state:paused}.vy i::before{content:'';position:absolute;left:50%;top:38%;width:3px;height:6%;background:#0006;border-radius:2px}.play .vy{transform:translateX(46%)}.play .vy i{animation-play-state:running}@keyframes sp{to{transform:rotate(1turn)}}.sl{position:absolute;inset:0;border-radius:8px;background:radial-gradient(90% 70% at 25% 20%,color-mix(in srgb,var(--a) 85%,#fff),transparent 60%),linear-gradient(150deg,var(--a),var(--b));box-shadow:0 18px 36px -12px #000c,inset 0 0 0 1px #ffffff20;overflow:hidden;transition:background .8s}.sl::before{content:'';position:absolute;width:62%;aspect-ratio:1;right:-14%;bottom:-14%;border-radius:50%;border:1.5px solid #ffffff60}.sl::after{content:'';position:absolute;left:10%;top:12%;width:26%;height:4%;background:#ffffffaa;border-radius:2px;box-shadow:0 10px 0 -1px #ffffff60}.inf{flex:1;min-width:0;padding-left:clamp(0px,8vmin,46px);transition:padding .9s cubic-bezier(.16,1,.3,1)}.inf small{font:600 10px ui-monospace,SFMono-Regular,Menlo,Consolas,monospace;letter-spacing:.18em;text-transform:uppercase;color:#a9a7b0;display:flex;align-items:center;gap:8px}.eq{display:inline-flex;gap:2px;align-items:flex-end;height:10px}.eq i{width:2px;height:30%;background:var(--a);border-radius:1px}.play .eq i{animation:eq .9s ease-in-out infinite alternate}.eq i:nth-child(2){animation-delay:-.3s}.eq i:nth-child(3){animation-delay:-.6s}@keyframes eq{to{height:100%}}.inf h2{margin:8px 0 2px;font:400 clamp(18px,4.4vmin,28px)/1.1 Georgia,'Times New Roman',serif;letter-spacing:-.01em;white-space:nowrap;overflow:hidden;text-overflow:ellipsis}.inf p{margin:0;font-size:clamp(11px,2vmin,13.5px);color:#bdbbc5;white-space:nowrap;overflow:hidden;text-overflow:ellipsis}.pg{margin-top:clamp(10px,2.6vmin,18px);height:18px;display:flex;align-items:center;cursor:pointer;touch-action:none}.pg b{position:relative;display:block;width:100%;height:3px;border-radius:2px;background:#ffffff24}.pg b i{position:absolute;left:0;top:0;bottom:0;width:var(--p,0%);border-radius:2px;background:var(--a);transition:background .8s}.pg b i::after{content:'';position:absolute;right:-5px;top:-4px;width:11px;height:11px;border-radius:50%;background:#fff;box-shadow:0 2px 6px #0008}.tm{display:flex;justify-content:space-between;font:11px ui-monospace,SFMono-Regular,Menlo,Consolas,monospace;color:#9d9ba6}.cl{display:flex;align-items:center;gap:clamp(6px,2vmin,14px);margin-top:clamp(6px,1.6vmin,12px)}.cl button{border:0;background:none;width:36px;height:36px;border-radius:50%;display:grid;place-items:center;color:#e9e8ee}.cl button svg{width:18px;height:18px;fill:currentColor}.cl .pp{width:44px;height:44px;background:#f1f0f5;color:#16151a;transition:transform .3s cubic-bezier(.16,1,.3,1)}.cl .pp:active{transform:scale(.92)}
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
const TRK=[["Glasshouse", "Odile Moreau", 214, "#e8b77c", "#7a4a2c"], ["Northern Line", "The Quiet Year", 188, "#9cc9c0", "#1f4b47"], ["Satellite Hymn", "Kasimir Vale", 243, "#c7b3f2", "#3b2d6e"]],np=$('#np'),pg=$('#pg');let ti=0,pos=0,playing=false;
const fmt=s=>Math.floor(s/60)+':'+String(Math.floor(s%60)).padStart(2,'0');
function load(i){ti=(i+TRK.length)%TRK.length;const[t,a,len,c1,c2]=TRK[ti];pos=0;np.style.setProperty('--a',c1);np.style.setProperty('--b',c2);$('#ti').textContent=t;$('#ar').textContent=a;$('#t1').textContent=fmt(len);pg.setAttribute('aria-valuemax',len);paint()}
function paint(){const len=TRK[ti][2];pg.style.setProperty('--p',(pos/len*100).toFixed(2)+'%');$('#t0').textContent=fmt(pos);pg.setAttribute('aria-valuenow',Math.floor(pos));pg.setAttribute('aria-valuetext',fmt(pos)+' of '+fmt(len))}
function play(p){playing=p;np.classList.toggle('play',p);$('#pp').setAttribute('aria-label',p?'Pause':'Play');$('#ppi').innerHTML=p?'<path d="M7 5h4v14H7zM13 5h4v14h-4z"/>':'<path d="M8 5v14l11-7z"/>';$('#stt').textContent=p?'Now playing':'Paused'}
$('#pp').onclick=()=>play(!playing);$('#nx').onclick=()=>load(ti+1);$('#pv').onclick=()=>pos>3?(pos=0,paint()):load(ti-1);
function seek(e){const r=pg.getBoundingClientRect();pos=clamp((e.clientX-r.left)/r.width,0,1)*TRK[ti][2];paint()}
pg.addEventListener('pointerdown',e=>{pg.setPointerCapture(e.pointerId);seek(e);pg.onpointermove=seek});pg.addEventListener('pointerup',()=>pg.onpointermove=null);
pg.addEventListener('keydown',e=>{if(e.key==='ArrowRight'){pos=Math.min(TRK[ti][2],pos+5);paint()}if(e.key==='ArrowLeft'){pos=Math.max(0,pos-5);paint()}});
load(0);let acc=0;loop(dt=>{if(!playing)return;pos+=dt*(LIVE?6:1);if(pos>=TRK[ti][2]){load(ti+1)}acc+=dt;if(acc>.25){acc=0;paint()}});
later(()=>play(true),600);let k=0;demo(()=>{k++;if(k%3===0)load(ti+1);else if(k%7===0)play(!playing);else if(!playing)play(true)},2600);
</script>
```
