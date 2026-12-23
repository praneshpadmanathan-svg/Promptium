# Waveform Audio Scrubber (Image & Media)

> A podcast-style player whose waveform is drawn from rounded bars; the played part glows in the accent colour, hovering previews a seek point, and chapter marks sit along the timeline.

Source: https://promptium-jet.vercel.app/fx/media-waveform-scrubber.md · Live demo: https://promptium-jet.vercel.app/fx/run.html#media-waveform-scrubber · Library: https://promptium-jet.vercel.app

Tags: media, audio, waveform, player, canvas

License: MIT (free for personal and commercial use). See https://promptium-jet.vercel.app/legal.html

## Instructions for the AI implementing this

1. The code below is a complete, working HTML snippet with no libraries (the Fonts effects only load Google Fonts). Recreate the same visual effect in the user's project.
2. Adapt it to the user's stack (plain HTML, React, Vue, Svelte, Next.js, etc.). In React, put the markup in JSX, the CSS in the component's stylesheet, and run the script in a `useEffect` with cleanup (cancel `requestAnimationFrame`, remove event listeners).
3. Scope it: the demo fills the whole viewport (`html, body` rules, `position: fixed`, `innerWidth`). If the user wants it inside a section, size it to that container instead (use the container's `getBoundingClientRect()` and a `ResizeObserver`), and prefix CSS class names to avoid collisions.
4. Keep the auto-demo behavior only if the user wants motion without interaction; otherwise remove it (scripts that animate on their own until a pointer event, or toggle a `.demo` class).
5. Respect `prefers-reduced-motion` and keep `devicePixelRatio` handling for sharp canvases. A canvas needs both its pixel size (`width`/`height` attributes, times devicePixelRatio) and a CSS size (for example `width:100%;height:100%`), or it will look cropped on high-density screens.
6. If the code loads Google Fonts, keep the `<link>` tags (or self-host the same font files, which are under the SIL Open Font License).

## Customize

- `BARS (96)`: number of waveform bars
- `DUR (1260s)`: episode length
- `CHAPTERS`: chapter start times and titles

## Code

```html
<div class="ap"><div class="tp"><i class="cv" id="cv"></i><div><b>The Long Way Round</b><span>Episode 41 &middot; Slow mornings</span></div></div><div class="wf" id="wf" role="slider" tabindex="0" aria-label="Seek" aria-valuemin="0" aria-valuemax="1260"><canvas id="c"></canvas></div><div class="ct"><button id="pp" aria-label="Play"><svg width="20" height="20" viewBox="0 0 24 24" fill="currentColor" aria-hidden="true"><path id="pi" d="M7 4L7 20L20 12L20 12Z"/></svg></button><span class="tm" id="tm">0:00 / 21:00</span><span class="ch" id="ch" aria-live="polite"></span></div></div>
<style>
html,body{margin:0;height:100%;overflow:hidden}
*,*::before,*::after{box-sizing:border-box}button,input,select,textarea{font:inherit;color:inherit}button{cursor:pointer}:focus-visible{outline:2px solid var(--ring,#8ab4ff);outline-offset:3px}.sr{position:absolute;width:1px;height:1px;overflow:hidden;clip:rect(0 0 0 0);white-space:nowrap}body{background:#0a0b10;color:#eef0f6;font-family:-apple-system,BlinkMacSystemFont,'Segoe UI',system-ui,sans-serif;-webkit-font-smoothing:antialiased;margin:0}body{display:grid;place-items:center}.ap{width:min(94vw,620px);padding:20px;border-radius:24px;background:linear-gradient(160deg,#171a26,#10121a);box-shadow:inset 0 0 0 1px #ffffff10,0 40px 80px -40px #000}.tp{display:flex;gap:14px;align-items:center}.cv{width:64px;height:64px;border-radius:16px;background-size:cover}.tp b{display:block;font-size:16px}.tp span{font-size:12px;color:#8d95ad}.wf{position:relative;margin:18px 0 8px;height:72px;cursor:pointer;touch-action:none}.wf canvas{width:100%;height:100%;display:block}.wf:focus-visible{outline:2px solid #8ab4ff;border-radius:8px}.ct{display:flex;align-items:center;gap:12px}.ct button{width:48px;height:48px;border-radius:50%;border:0;background:#ff9a5a;color:#1a0f08;display:grid;place-items:center}.ct .tm{font:500 12px ui-monospace,SFMono-Regular,Menlo,Consolas,monospace;color:#a3abc2}.ct .ch{margin-left:auto;font-size:12px;color:#ffcfaf}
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
const wf=$('#wf'),c=$('#c'),g=c.getContext('2d');const BARS=96,DUR=1260,CHAPTERS=[[0,'Cold open'],[180,'The ferry'],[520,'Market day'],[930,'Coming home']];let t=0,hover=-1,playing=false,last=0,dpr,W,H;$('#cv').style.backgroundImage=`url(${sceneURL(200,200,61,4)})`;
let s=7;const rnd=()=>(s=(s*16807)%2147483647)/2147483647;const A=Array.from({length:BARS},(_,i)=>.25+.75*Math.abs(Math.sin(i*.37)*.6+Math.sin(i*.11)*.4)*(.6+rnd()*.4));
function size(){dpr=Math.min(devicePixelRatio||1,2);const r=wf.getBoundingClientRect();W=c.width=Math.max(1,r.width*dpr);H=c.height=Math.max(1,r.height*dpr)}size();addEventListener('resize',size);
const f=x=>Math.floor(x/60)+':'+String(Math.floor(x%60)).padStart(2,'0');
function draw(){g.clearRect(0,0,W,H);const bw=W/BARS,k=t/DUR;CHAPTERS.forEach(([cs])=>{if(!cs)return;g.fillStyle='rgba(255,255,255,.18)';g.fillRect(cs/DUR*W-1,0,2*dpr,H)});
 A.forEach((a,i)=>{const x=i*bw+bw*.2,w=bw*.6,h=a*H*.86,p=i/BARS;g.fillStyle=p<k?'#ff9a5a':hover>=0&&p<hover?'rgba(255,154,90,.45)':'rgba(255,255,255,.22)';const y=(H-h)/2;g.beginPath();if(g.roundRect)g.roundRect(x,y,w,h,w/2);else g.rect(x,y,w,h);g.fill()});
 $('#tm').textContent=f(t)+' / '+f(DUR);wf.setAttribute('aria-valuenow',Math.round(t));wf.setAttribute('aria-valuetext',f(t));const ch=[...CHAPTERS].reverse().find(([cs])=>t>=cs);$('#ch').textContent=ch?ch[1]:''}
function loop(n){const dt=Math.min(.1,(n-(last||n))/1000);last=n;if(playing){t+=dt*12;if(t>DUR)t=0}draw();requestAnimationFrame(loop)}requestAnimationFrame(loop);
function setPlay(p){playing=p;$('#pi').setAttribute('d',p?'M6 4L10 4L10 20L6 20Z M14 4L18 4L18 20L14 20Z':'M7 4L7 20L20 12L20 12Z');$('#pp').setAttribute('aria-label',p?'Pause':'Play')}
$('#pp').onclick=()=>setPlay(!playing);const at=e=>{const r=wf.getBoundingClientRect();return clamp((e.clientX-r.left)/r.width,0,1)};
wf.addEventListener('pointermove',e=>{hover=at(e)});wf.addEventListener('pointerleave',()=>hover=-1);wf.addEventListener('pointerdown',e=>{t=at(e)*DUR});wf.addEventListener('keydown',e=>{if(e.key==='ArrowRight')t=Math.min(DUR,t+15);if(e.key==='ArrowLeft')t=Math.max(0,t-15)});
later(()=>setPlay(true),500);demo(()=>{hover=Math.random()*.9;later(()=>{t=hover*DUR;hover=-1},600)},3400);
</script>
```
