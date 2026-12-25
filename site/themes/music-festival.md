# Lumen Drift · Music festival site (Promptium theme)

> A three-night desert festival site built on a neon WebGL equalizer that pulses to a steady 124 BPM beat over a glowing horizon grid, with a live countdown, scrolling marquee lineup and stage schedule tabs.

Source: https://promptium-jet.vercel.app/themes/music-festival.md · Live site: https://promptium-jet.vercel.app/themes/music-festival.html

Built-in animations: WebGL equalizer bars driven by time and a 124 BPM beat; Neon horizon grid and pulsing rings; Beat-synced glow on buttons and dots; Title letters pop in with a sliding neon gradient; Live countdown to opening night; Marquee lineup rows in opposite directions; Outlined artist names fill with neon on hover; Schedule tabs with staggered slot entry; Ticket cards that tilt with a spinning gradient border.

Sections: Hero with countdown, Lineup marquee, Stage schedule, Tickets, Footer.

License: MIT (free for personal and commercial use). See https://promptium-jet.vercel.app/legal.html

## Instructions for the AI building this site

1. This is a complete, working one-page website with its animations built in. Rebuild it in the user's stack (plain HTML, React, Next.js, Vue, Svelte, Astro). Keep every animation listed above.
2. Replace the placeholder brand, copy and section content with the user's own. Keep the structure, spacing, typography scale and motion unless the user asks otherwise.
3. Split it into components (navigation, hero, each section, footer). Run canvas and WebGL code in an effect with cleanup (cancel requestAnimationFrame, remove listeners, lose the WebGL context on unmount).
4. Keep the prefers-reduced-motion handling, the devicePixelRatio cap and the fallbacks.
5. Check contrast and keyboard focus after changing colours or copy.

## Full source

```html
<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>Lumen Drift · Three nights of sound</title>
<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Unbounded:wght@300..900&family=DM+Sans:opsz,wght@9..40,300..700&display=swap" rel="stylesheet">
<style>
:root{--bg:#0b0414;--fg:#fbf3ff;--mute:#b9a6cc;--pink:#ff2e93;--cyan:#22e4ff;--acid:#d8ff3a;--beat:0;--ease:cubic-bezier(.16,1,.3,1)}
*{box-sizing:border-box}html{background:var(--bg)}
body{margin:0;color:var(--fg);font-family:"DM Sans",system-ui,sans-serif;-webkit-font-smoothing:antialiased;overflow-x:hidden}
a,button{color:inherit;text-decoration:none;font:inherit}
:focus-visible{outline:2px solid var(--acid);outline-offset:3px}
#eq{position:fixed;inset:0;width:100%;height:100%;display:block;z-index:0}
.scan{position:fixed;inset:0;z-index:1;pointer-events:none;background:repeating-linear-gradient(0deg,#0000 0 3px,#00000022 3px 4px);mix-blend-mode:multiply}
nav{position:fixed;top:0;left:0;right:0;z-index:20;display:flex;justify-content:space-between;align-items:center;padding:18px 4vw}
nav b{font-family:Unbounded,sans-serif;font-weight:800;font-size:16px;letter-spacing:-.02em}
nav .l{display:flex;gap:26px;font-size:14px}nav .l a{opacity:.8}nav .l a:hover{opacity:1;color:var(--acid)}
.tix{padding:10px 18px;border-radius:999px;background:var(--acid);color:#0b0414;font-weight:700;font-size:14px;box-shadow:0 0 calc(10px + var(--beat)*30px) #d8ff3a88}
@media(max-width:720px){nav .l{display:none}}
main{position:relative;z-index:2}
.hero{min-height:100vh;display:flex;flex-direction:column;justify-content:center;padding:14vh 4vw 8vh}
.date{display:flex;gap:14px;align-items:center;font-size:13px;letter-spacing:.24em;text-transform:uppercase;color:var(--cyan);opacity:0;animation:fade 1s .2s var(--ease) forwards}
.date i{width:8px;height:8px;border-radius:50%;background:var(--pink);box-shadow:0 0 12px var(--pink);transform:scale(calc(1 + var(--beat)*.8))}
h1{margin:18px 0 0;font-family:Unbounded,sans-serif;font-weight:900;font-size:clamp(64px,14vw,230px);line-height:.82;letter-spacing:-.06em;text-transform:uppercase}
h1 .c{display:inline-block;opacity:0;transform:translateY(40%) scaleY(1.6);animation:pop .9s var(--ease) forwards}
h1 .g{background:linear-gradient(90deg,var(--pink),#a34bff 45%,var(--cyan));-webkit-background-clip:text;background-clip:text;color:transparent;background-size:200% 100%;animation:pop .9s var(--ease) forwards,slide 6s linear infinite}
@keyframes pop{to{opacity:1;transform:none}}@keyframes slide{to{background-position:-200% 0}}@keyframes fade{from{opacity:0;transform:translateY(16px)}to{opacity:1;transform:none}}
.sub{display:flex;flex-wrap:wrap;justify-content:space-between;align-items:end;gap:30px;margin-top:5vh}
.sub p{max-width:440px;margin:0;font-size:18px;line-height:1.55;color:#fbf3ffcc;opacity:0;animation:fade 1s .9s var(--ease) forwards}
.cd{display:flex;gap:10px;opacity:0;animation:fade 1s 1.1s var(--ease) forwards}
.cd div{min-width:86px;padding:14px 12px;border-radius:16px;background:#ffffff0d;box-shadow:inset 0 0 0 1px #ffffff22;backdrop-filter:blur(12px);-webkit-backdrop-filter:blur(12px);text-align:center}
.cd b{display:block;font-family:Unbounded,sans-serif;font-weight:600;font-size:30px;font-variant-numeric:tabular-nums}
.cd span{font-size:11px;letter-spacing:.2em;text-transform:uppercase;color:var(--mute)}
/* marquee lineup */
.line{padding:12vh 0;overflow:hidden}
.line .lbl{padding:0 4vw 4vh;font-size:13px;letter-spacing:.24em;text-transform:uppercase;color:var(--acid)}
.row{display:flex;width:max-content;animation:mq var(--d,38s) linear infinite}
.row.rev{animation-direction:reverse}
.line:hover .row{animation-play-state:paused}
.row span{display:inline-flex;align-items:center;gap:3vw;padding-right:3vw;font-family:Unbounded,sans-serif;font-weight:800;font-size:clamp(44px,7.5vw,120px);letter-spacing:-.04em;text-transform:uppercase;white-space:nowrap;color:transparent;-webkit-text-stroke:1.5px #fbf3ff88;transition:color .3s,-webkit-text-stroke-color .3s,text-shadow .3s}
.row span:hover{color:var(--fg);-webkit-text-stroke-color:transparent;text-shadow:0 0 30px var(--pink),0 0 70px #a34bff}
.row span::after{content:"✦";font-size:.4em;color:var(--pink);-webkit-text-stroke:0}
.row.mid span{font-size:clamp(30px,4.4vw,70px);-webkit-text-stroke-color:#22e4ff99}
@keyframes mq{to{transform:translateX(-50%)}}
/* stages */
.stages{padding:16vh 4vw}
h2{margin:0;font-family:Unbounded,sans-serif;font-weight:700;font-size:clamp(36px,5.2vw,80px);letter-spacing:-.045em;line-height:.95;text-transform:uppercase}
.tabs{display:flex;gap:8px;margin:5vh 0 3vh;flex-wrap:wrap}
.tabs button{cursor:pointer;padding:12px 20px;border-radius:999px;border:0;background:#ffffff10;box-shadow:inset 0 0 0 1px #ffffff26;transition:background .3s,color .3s}
.tabs button[aria-selected=true]{background:var(--fg);color:#0b0414;font-weight:700}
.slots{display:grid;gap:2px}
.slot{display:grid;grid-template-columns:110px 1fr auto;align-items:center;gap:20px;padding:22px 24px;background:#ffffff08;border-radius:14px;transition:background .4s,transform .5s var(--ease);opacity:0;transform:translateX(-24px)}
.slots.show .slot{opacity:1;transform:none}
.slot:hover{background:linear-gradient(90deg,#ff2e9333,#22e4ff22)}
.slot time{font-family:Unbounded,sans-serif;font-size:16px;color:var(--cyan)}
.slot b{font-family:Unbounded,sans-serif;font-weight:600;font-size:clamp(18px,2vw,28px);letter-spacing:-.02em}
.slot em{font-style:normal;font-size:13px;color:var(--mute)}
.bars{display:inline-flex;gap:3px;height:22px;align-items:end}
.bars i{width:4px;background:var(--pink);border-radius:2px;height:30%;animation:bb .9s ease-in-out infinite alternate}
.bars i:nth-child(2){animation-delay:-.3s;background:#a34bff}.bars i:nth-child(3){animation-delay:-.6s;background:var(--cyan)}.bars i:nth-child(4){animation-delay:-.15s;background:var(--acid)}
@keyframes bb{to{height:100%}}
@media(max-width:640px){.slot{grid-template-columns:1fr;gap:6px}}
/* tickets */
.tickets{padding:12vh 4vw 16vh}
.tg{display:grid;grid-template-columns:repeat(3,1fr);gap:20px;margin-top:6vh;perspective:1000px}
.tk{position:relative;padding:34px 30px 30px;border-radius:26px;background:#140a22cc;box-shadow:inset 0 0 0 1px #ffffff1f;backdrop-filter:blur(14px);-webkit-backdrop-filter:blur(14px);transform-style:preserve-3d;transition:transform .5s var(--ease);overflow:hidden}
.tk::before{content:"";position:absolute;inset:-1px;border-radius:inherit;padding:1px;background:conic-gradient(from var(--a,0deg),var(--pink),var(--cyan),var(--acid),var(--pink));-webkit-mask:linear-gradient(#000 0 0) content-box,linear-gradient(#000 0 0);-webkit-mask-composite:xor;mask-composite:exclude;opacity:0;transition:opacity .4s}
.tk:hover::before,.tk.hot::before{opacity:1}
.tk h3{margin:0;font-family:Unbounded,sans-serif;font-weight:600;font-size:22px;text-transform:uppercase;letter-spacing:-.02em}
.tk .p{margin:20px 0;font-family:Unbounded,sans-serif;font-weight:800;font-size:56px;letter-spacing:-.05em}
.tk .p small{font-size:16px;font-weight:400;color:var(--mute);letter-spacing:0}
.tk ul{list-style:none;margin:0 0 28px;padding:0;display:grid;gap:10px;color:#fbf3ffcc;font-size:15px}
.tk li::before{content:"→ ";color:var(--acid)}
.tk a{display:block;text-align:center;padding:14px;border-radius:999px;box-shadow:inset 0 0 0 1px #ffffff40;font-weight:700;transition:background .3s,color .3s}
.tk a:hover,.tk.hot a{background:var(--fg);color:#0b0414}
.tk.hot{background:linear-gradient(160deg,#3a0f3acc,#140a22cc)}
@media(max-width:900px){.tg{grid-template-columns:1fr}}
.reveal{opacity:0;transform:translateY(40px);transition:opacity 1s var(--ease),transform 1s var(--ease)}.reveal.in{opacity:1;transform:none}
footer{position:relative;z-index:2;padding:8vh 4vw;display:flex;justify-content:space-between;flex-wrap:wrap;gap:20px;font-size:13px;color:var(--mute);border-top:1px solid #ffffff14}
@media(prefers-reduced-motion:reduce){*,*::before,*::after{animation-duration:.01ms!important;animation-iteration-count:1!important;animation-delay:0s!important;transition-duration:.01ms!important}}
</style>
</head>
<body>
<canvas id="eq" aria-hidden="true"></canvas><div class="scan" aria-hidden="true"></div>
<nav aria-label="Main"><b>LUMEN DRIFT</b><div class="l"><a href="#lineup">Lineup</a><a href="#stages">Stages</a><a href="#tickets">Tickets</a></div><a class="tix" href="#tickets">Get tickets</a></nav>
<main>
<section class="hero" aria-label="Introduction">
 <div class="date"><i></i>July 17 to 19 · Saltflat Valley</div>
 <h1 id="ttl" aria-label="Lumen Drift"><span data-w="LUMEN"></span><br><span class="g" data-w="DRIFT"></span></h1>
 <div class="sub">
  <p>Three nights, four stages and one horizon that never stops moving. Ninety artists play from sunset until the sky turns pink again.</p>
  <div class="cd" aria-label="Countdown to opening night"><div><b id="dd">000</b><span>Days</span></div><div><b id="hh">00</b><span>Hours</span></div><div><b id="mm">00</b><span>Min</span></div><div><b id="ss">00</b><span>Sec</span></div></div>
 </div>
</section>
<section class="line" id="lineup" aria-labelledby="ln-l">
 <div class="lbl" id="ln-l">Lineup · Wave one</div>
 <div class="row" style="--d:44s"><span>Velvet Static</span><span>Nova Kiri</span><span>The Hollow Suns</span><span>Mirrorwave</span></div>
 <div class="row rev mid" style="--d:36s"><span>Ama Lux</span><span>Paper Tigers Club</span><span>Ostra</span><span>Dune Choir</span><span>Kesi Bloom</span></div>
 <div class="row" style="--d:52s"><span>Low Orbit</span><span>Juno &amp; the Glass</span><span>Fever Garden</span><span>Halcyon Run</span></div>
</section>
<section class="stages" id="stages" aria-labelledby="sg-h">
 <h2 id="sg-h" class="reveal">Four stages.<br>One long night.</h2>
 <div class="tabs" role="tablist" aria-label="Choose a night">
  <button role="tab" aria-selected="true" aria-controls="slots" data-n="0">Fri · Night one</button>
  <button role="tab" aria-selected="false" aria-controls="slots" data-n="1">Sat · Night two</button>
  <button role="tab" aria-selected="false" aria-controls="slots" data-n="2">Sun · Night three</button>
 </div>
 <div class="slots show" id="slots" role="tabpanel" aria-live="polite"></div>
</section>
<section class="tickets" id="tickets" aria-labelledby="tk-h">
 <h2 id="tk-h" class="reveal">Pick your pass</h2>
 <div class="tg">
  <article class="tk reveal"><h3>Night pass</h3><div class="p">$89<small> / night</small></div><ul><li>One night, all stages</li><li>Shuttle from town</li><li>Re-entry until 2 AM</li></ul><a href="#tickets">Choose night</a></article>
  <article class="tk hot reveal"><h3>Full weekend</h3><div class="p">$219<small> / 3 nights</small></div><ul><li>All three nights</li><li>Camping pitch included</li><li>Sunrise set access</li></ul><a href="#tickets">Get weekend</a></article>
  <article class="tk reveal"><h3>Horizon VIP</h3><div class="p">$480<small> / 3 nights</small></div><ul><li>Raised viewing deck</li><li>Glamping tent for two</li><li>Artist talks and lounge</li></ul><a href="#tickets">Go VIP</a></article>
 </div>
</section>
</main>
<footer><span>Lumen Drift · Saltflat Valley</span><span>All ages until 10 PM · Bring water</span><span>© Lumen Drift</span><span><a href="https://promptium-jet.vercel.app/themes.html" style="color:inherit">A Promptium theme</a></span></footer>
<script type="x-shader/x-fragment" id="fs">
precision highp float;
uniform vec2 r;uniform float t,b,s;
float h(float x){return fract(sin(x*127.1)*43758.5453);}
float n(float x){float i=floor(x),f=fract(x);f=f*f*(3.-2.*f);return mix(h(i),h(i+1.),f);}
vec3 neon(float x){return mix(mix(vec3(1.,.18,.58),vec3(.64,.29,1.),smoothstep(0.,.5,x)),vec3(.13,.89,1.),smoothstep(.5,1.,x));}
void main(){
 vec2 uv=gl_FragCoord.xy/r;float asp=r.x/r.y;
 float hz=.34;
 vec3 col=mix(vec3(.03,.01,.06),vec3(.16,.03,.2),smoothstep(1.,hz,uv.y));
 vec2 c=vec2((uv.x-.5)*asp,uv.y-hz);
 float d=length(c);
 float rings=sin(d*38.-t*3.-b*2.)*.5+.5;col+=neon(fract(d*.6+s))*pow(rings,12.)*.12*smoothstep(1.2,.0,d)*step(0.,c.y);
 col+=vec3(1.,.2,.6)*.35*exp(-d*3.5)*(.6+b*.6);
 float N=72.;float x=uv.x*N;float id=floor(x);float fx=fract(x);
 float k=id/N;
 float spec=n(id*.35+t*2.2)*.55+n(id*.11-t*1.3)*.45;
 spec*=.35+.65*smoothstep(1.,.0,abs(k-.5)*1.6);
 spec+=b*.5*(1.-k)*h(id+floor(t*4.));
 float bh=spec*.42;
 float y=uv.y-hz;
 float bar=step(.12,fx)*step(fx,.88);
 float up=step(0.,y)*step(y,bh)*bar;
 float cap=step(0.,y)*step(abs(y-bh-.008),.004)*bar;
 vec3 bc=neon(fract(k+s*.5));
 col+=bc*up*(.35+.65*smoothstep(0.,bh,y))*1.2;
 col+=vec3(1.)*cap*.9;
 col+=bc*step(0.,y)*bar*exp(-abs(y-bh)*40.)*.35;
 float ry=-y;float refl=step(0.,ry)*step(ry,bh*.6)*bar;
 col+=bc*refl*.25*smoothstep(bh*.6,0.,ry);
 vec2 g=vec2((uv.x-.5)/(max(hz-uv.y,.01))*.25,1./(max(hz-uv.y,.01)));
 float grid=(1.-smoothstep(0.,.04,abs(fract(g.x*4.)-.5)*2.-.92))+(1.-smoothstep(0.,.05,abs(fract(g.y*.4-t*.6)-.5)*2.-.9));
 col+=neon(.2)*grid*.12*step(uv.y,hz)*smoothstep(0.,hz,uv.y);
 col+=vec3(.9,.4,1.)*exp(-abs(uv.y-hz)*90.)*.5;
 col*=1.-.35*length(uv-.5);
 gl_FragColor=vec4(col,1.);
}
</script>
<script>
const RM=matchMedia('(prefers-reduced-motion:reduce)').matches,root=document.documentElement;
// ---- title letters ----
document.querySelectorAll('#ttl [data-w]').forEach((w,j)=>{w.innerHTML=[...w.dataset.w].map((ch,i)=>`<span class="c" style="animation-delay:${.15+j*.25+i*.06}s">${ch}</span>`).join('');w.setAttribute('aria-hidden','true')});
// ---- WebGL equalizer driven by time and a 124 BPM beat ----
const cv=document.getElementById('eq'),gl=cv.getContext('webgl',{antialias:false});
const BPM=124,BEAT=60/BPM;let run=false,raf=0,SP=0,t0=performance.now();
function beatAt(sec){const p=(sec%BEAT)/BEAT;return Math.exp(-p*6)}
let drawGL=null;
if(gl){
 const sh=(ty,src)=>{const o=gl.createShader(ty);gl.shaderSource(o,src);gl.compileShader(o);return o};
 const pr=gl.createProgram();gl.attachShader(pr,sh(gl.VERTEX_SHADER,'attribute vec2 p;void main(){gl_Position=vec4(p,0,1);}'));gl.attachShader(pr,sh(gl.FRAGMENT_SHADER,document.getElementById('fs').textContent));gl.linkProgram(pr);gl.useProgram(pr);
 gl.bindBuffer(gl.ARRAY_BUFFER,gl.createBuffer());gl.bufferData(gl.ARRAY_BUFFER,new Float32Array([-1,-1,3,-1,-1,3]),gl.STATIC_DRAW);
 const l=gl.getAttribLocation(pr,'p');gl.enableVertexAttribArray(l);gl.vertexAttribPointer(l,2,gl.FLOAT,false,0,0);
 const U=k=>gl.getUniformLocation(pr,k),ur=U('r'),ut=U('t'),ub=U('b'),us=U('s');
 const size=()=>{const d=Math.min(devicePixelRatio||1,1.5);cv.width=innerWidth*d;cv.height=innerHeight*d;gl.viewport(0,0,cv.width,cv.height)};size();addEventListener('resize',()=>{size();if(!run)drawGL(8)});
 drawGL=sec=>{const docH=document.documentElement.scrollHeight-innerHeight;SP+=((docH>0?scrollY/docH:0)-SP)*.08;gl.uniform2f(ur,cv.width,cv.height);gl.uniform1f(ut,sec);gl.uniform1f(ub,beatAt(sec));gl.uniform1f(us,SP);gl.drawArrays(gl.TRIANGLES,0,3)};
}else cv.style.background='linear-gradient(#0b0414 30%,#3a0f3a 66%,#ff2e93 66.3%,#0b0414 67%,#120624)';
function loop(now){if(!run)return;const sec=(now-t0)/1000;root.style.setProperty('--beat',beatAt(sec).toFixed(3));if(drawGL)drawGL(sec);raf=requestAnimationFrame(loop)}
const start=()=>{if(RM||run||document.hidden)return;run=true;raf=requestAnimationFrame(loop)},stop=()=>{run=false;cancelAnimationFrame(raf)};
document.addEventListener('visibilitychange',()=>document.hidden?stop():start());
if(drawGL)drawGL(8);start();
if(RM&&drawGL)addEventListener('scroll',()=>drawGL(8),{passive:true});
// ---- countdown to the next July 17, 6 PM ----
const now=new Date();let open=new Date(now.getFullYear(),6,17,18);if(open<now)open=new Date(now.getFullYear()+1,6,17,18);
const $=id=>document.getElementById(id),pad=(v,n)=>String(v).padStart(n,'0');
function tick(){let d=Math.max(0,open-new Date())/1000;$('dd').textContent=pad(Math.floor(d/86400),3);$('hh').textContent=pad(Math.floor(d%86400/3600),2);$('mm').textContent=pad(Math.floor(d%3600/60),2);$('ss').textContent=pad(Math.floor(d%60),2)}
tick();setInterval(()=>{if(!document.hidden)tick()},1000);
// ---- marquee rows: duplicate content for a seamless loop ----
document.querySelectorAll('.row').forEach(r=>{const c=r.innerHTML;r.innerHTML=c+c;[...r.children].slice(r.children.length/2).forEach(x=>x.setAttribute('aria-hidden','true'))});
// ---- stage schedule tabs ----
const NIGHTS=[[['19:30','Kesi Bloom','Dune stage'],['21:00','Ostra','Mirror tent'],['22:30','Fever Garden','Main horizon'],['00:15','Velvet Static','Main horizon'],['02:00','Low Orbit','Sunrise deck']],
 [['19:00','Paper Tigers Club','Mirror tent'],['20:45','Ama Lux','Dune stage'],['22:15','Halcyon Run','Main horizon'],['00:00','Nova Kiri','Main horizon'],['02:30','Mirrorwave','Sunrise deck']],
 [['18:30','Dune Choir','Dune stage'],['20:15','Juno & the Glass','Mirror tent'],['22:00','The Hollow Suns','Main horizon'],['23:45','Velvet Static b2b Ostra','Main horizon'],['04:40','Sunrise set','Sunrise deck']]];
const slots=$('slots'),tabs=[...document.querySelectorAll('[role=tab]')];
const esc=s=>s.replace(/&/g,'&amp;').replace(/</g,'&lt;');
function show(i){tabs.forEach((t,j)=>{t.setAttribute('aria-selected',j===i);t.tabIndex=j===i?0:-1});slots.classList.remove('show');
 slots.innerHTML=NIGHTS[i].map(([tm,a,st],k)=>`<div class="slot" style="transition-delay:${k*70}ms"><time>${tm}</time><div><b>${esc(a)}</b><br><em>${st}</em></div><span class="bars" aria-hidden="true"><i></i><i></i><i></i><i></i></span></div>`).join('');
 requestAnimationFrame(()=>requestAnimationFrame(()=>slots.classList.add('show')))}
tabs.forEach((t,i)=>{t.addEventListener('click',()=>show(i));t.addEventListener('keydown',e=>{if(e.key==='ArrowRight'||e.key==='ArrowLeft'){const n=(i+(e.key==='ArrowRight'?1:2))%3;tabs[n].focus();show(n)}})});show(0);
// ---- ticket tilt and spinning border ----
document.querySelectorAll('.tk').forEach(c=>{c.addEventListener('pointermove',e=>{if(RM)return;const r=c.getBoundingClientRect(),x=(e.clientX-r.left)/r.width-.5,y=(e.clientY-r.top)/r.height-.5;c.style.transform=`rotateY(${x*10}deg) rotateX(${-y*10}deg)`;c.style.setProperty('--a',Math.atan2(y,x)*57.3+90+'deg')});c.addEventListener('pointerleave',()=>c.style.transform='')});
// ---- reveals ----
const io=new IntersectionObserver(es=>es.forEach(e=>{if(e.isIntersecting){e.target.classList.add('in');io.unobserve(e.target)}}),{threshold:.2});
document.querySelectorAll('.reveal').forEach((el,i)=>{el.style.transitionDelay=(i%3)*110+'ms';io.observe(el)});
document.querySelectorAll('a[href^="#"]').forEach(a=>a.addEventListener('click',e=>{const id=a.getAttribute('href');if(id.length<2)return;const t=document.querySelector(id);if(!t)return;e.preventDefault();t.scrollIntoView({behavior:RM?'auto':'smooth'})}));
</script>
</body>
</html>
```
