# Pelagia · Deep ocean research site (Promptium theme)

> A marine research institute that dives with you: shimmering light caustics fade into the dark as a depth meter counts down to the trench floor, past rising bubbles and glowing deep-sea life.

Source: https://promptium-jet.vercel.app/themes/deep-ocean.md · Live site: https://promptium-jet.vercel.app/themes/deep-ocean.html

Built-in animations: WebGL water caustics that dim with depth; Scroll sets a live depth meter from the surface to 10,900 m; Background color shifts through ocean zones; Rising bubble streams; Bioluminescent particles drifting in the dark; Headline lines rise in; Creature cards with a glow that follows the cursor; Counting research figures.

Sections: Hero, Twilight zone, Midnight zone, Abyss, Expedition call to action.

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
<title>Pelagia · Deep ocean research</title>
<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Fraunces:ital,opsz,wght@0,9..144,300..700;1,9..144,300..700&family=IBM+Plex+Mono:wght@400;500&display=swap" rel="stylesheet">
<style>
:root{--fg:#e8fbff;--mute:#8fb4c0;--line:#bff6ff1f;--cy:#7ff3ff;--mag:#d58bff;--ease:cubic-bezier(.16,1,.3,1);--surf:1}
*{box-sizing:border-box}html{background:#011018}
body{margin:0;color:var(--fg);font-family:Fraunces,Georgia,serif;-webkit-font-smoothing:antialiased;overflow-x:hidden;font-optical-sizing:auto}
a{color:inherit;text-decoration:none}
a:focus-visible{outline:2px solid var(--cy);outline-offset:4px;border-radius:6px}
.mono{font-family:"IBM Plex Mono",monospace}
#sea{position:fixed;inset:0;width:100%;height:100%;z-index:0;display:block;background:linear-gradient(#0d6c86,#03263a 50%,#010810)}
.bubbles{position:fixed;inset:0;z-index:1;pointer-events:none;overflow:hidden;opacity:var(--surf)}
.bubbles i{position:absolute;bottom:-40px;border-radius:50%;background:radial-gradient(circle at 35% 30%,#ffffffcc,#ffffff22 35%,#ffffff08 60%,transparent 70%);box-shadow:inset 0 0 0 1px #ffffff33;animation:rise linear infinite}
.bubbles i::after{content:"";position:absolute;inset:0;border-radius:50%;animation:wob 2.2s ease-in-out infinite alternate}
@keyframes rise{from{transform:translate3d(0,0,0)}to{transform:translate3d(var(--dx,20px),-115vh,0)}}
nav{position:fixed;inset:0 0 auto;z-index:20;display:flex;align-items:center;justify-content:space-between;padding:24px 5vw;font-family:"IBM Plex Mono",monospace;font-size:12px;letter-spacing:.12em;text-transform:uppercase}
nav .brand{font-family:Fraunces,serif;font-size:24px;letter-spacing:-.01em;text-transform:none;font-weight:500;font-style:italic}
nav .l{display:flex;gap:30px;color:#e8fbffaa}nav .l a:hover{color:var(--cy)}
nav .c{padding:10px 18px;border-radius:999px;box-shadow:inset 0 0 0 1px #7ff3ff66;color:var(--cy);transition:background .5s,color .5s}
nav .c:hover{background:var(--cy);color:#011018}
@media(max-width:760px){nav .l{display:none}}
/* depth meter */
.meter{position:fixed;right:3vw;top:50%;translate:0 -50%;z-index:15;height:56vh;display:flex;gap:14px;align-items:stretch;font-family:"IBM Plex Mono",monospace;font-size:10px;letter-spacing:.1em;color:var(--mute)}
.meter .scale{position:relative;width:1px;background:linear-gradient(#7ff3ff88,#7ff3ff11)}
.meter .scale i{position:absolute;right:0;width:8px;height:1px;background:#7ff3ff55}
.meter .mk{position:absolute;right:-4px;top:0;width:9px;height:9px;border-radius:50%;background:var(--cy);box-shadow:0 0 14px var(--cy),0 0 0 4px #7ff3ff22;translate:0 -50%}
.meter .read{display:flex;flex-direction:column;justify-content:space-between;text-align:right}
.meter .now{position:absolute;right:28px;top:0;translate:0 -50%;white-space:nowrap;text-align:right}
.meter .now b{display:block;font-size:20px;font-weight:500;color:var(--fg);letter-spacing:0;font-variant-numeric:tabular-nums}
@media(max-width:860px){.meter{display:none}}
main{position:relative;z-index:2}
section{position:relative;min-height:100vh;padding:18vh 12vw 18vh 7vw;display:flex;align-items:center}
.wrap{width:min(1100px,100%)}
.zone{font-family:"IBM Plex Mono",monospace;font-size:11px;letter-spacing:.24em;text-transform:uppercase;color:var(--cy);display:flex;align-items:center;gap:12px;margin-bottom:24px}
.zone::before{content:"";width:8px;height:8px;border-radius:50%;background:var(--cy);box-shadow:0 0 12px var(--cy)}
h1{font-weight:300;font-size:clamp(56px,10vw,160px);line-height:.9;letter-spacing:-.035em;margin:0;font-variation-settings:"SOFT" 100}
h1 i,h2 i{font-weight:300}
h1 .ln{display:block;overflow:hidden;padding-bottom:.06em}
h1 .ln span{display:inline-block;animation:up 1.7s var(--ease) both}
h1 .ln:nth-child(2) span{animation-delay:.12s}
@keyframes up{from{transform:translateY(110%)}to{transform:none}}
@keyframes fade{from{opacity:0;transform:translateY(16px)}to{opacity:1;transform:none}}
.lead{max-width:480px;margin:30px 0 0;color:#e8fbffc4;font-size:clamp(17px,1.6vw,20px);line-height:1.6;animation:fade 1.4s .35s var(--ease) both}
.cta{display:flex;gap:14px;margin-top:38px;animation:fade 1.4s .5s var(--ease) both;flex-wrap:wrap}
.btn{position:relative;display:inline-flex;align-items:center;gap:12px;height:54px;padding:0 26px;border-radius:999px;font-family:"IBM Plex Mono",monospace;font-size:13px;letter-spacing:.08em;text-transform:uppercase;transition:box-shadow .7s var(--ease),background .7s}
.btn.p{background:var(--cy);color:#011018}
.btn.p:hover{box-shadow:0 0 0 6px #7ff3ff26,0 0 60px #7ff3ff88}
.btn.g{box-shadow:inset 0 0 0 1px #e8fbff44;backdrop-filter:blur(8px);-webkit-backdrop-filter:blur(8px)}
.btn.g:hover{box-shadow:inset 0 0 0 1px var(--cy)}
.hint{position:absolute;left:7vw;bottom:6vh;font-family:"IBM Plex Mono",monospace;font-size:11px;letter-spacing:.2em;color:var(--mute);display:flex;align-items:center;gap:14px}
.hint i{width:1px;height:40px;background:linear-gradient(var(--cy),transparent);animation:sink 2.6s var(--ease) infinite;transform-origin:top}
@keyframes sink{0%{transform:scaleY(0)}60%{transform:scaleY(1);opacity:1}100%{transform:scaleY(1);opacity:0}}
h2{font-weight:300;font-size:clamp(42px,6.4vw,100px);line-height:.95;letter-spacing:-.03em;margin:0}
.body{max-width:520px;color:#e8fbffb8;font-size:18px;line-height:1.65;margin:28px 0 0}
/* creatures */
.creatures{display:grid;grid-template-columns:repeat(3,1fr);gap:18px;margin-top:60px}
.cr{position:relative;border-radius:24px;padding:30px;min-height:320px;background:#02131d99;box-shadow:inset 0 0 0 1px var(--line);backdrop-filter:blur(12px);-webkit-backdrop-filter:blur(12px);overflow:hidden;display:flex;flex-direction:column;justify-content:flex-end;isolation:isolate}
.cr::before{content:"";position:absolute;inset:0;z-index:-1;background:radial-gradient(220px circle at var(--mx,50%) var(--my,30%),color-mix(in srgb,var(--hue) 28%,transparent),transparent 70%);opacity:.6;transition:opacity .8s}
.cr:hover::before{opacity:1}
.cr .glow{position:absolute;left:50%;top:34%;translate:-50% -50%;width:90px;height:90px;border-radius:50%;background:radial-gradient(circle,#fff 0,var(--hue) 22%,transparent 68%);filter:blur(1px);animation:lume 4.5s ease-in-out infinite}
.cr .glow::before,.cr .glow::after{content:"";position:absolute;border-radius:50%;inset:-30px;border:1px solid color-mix(in srgb,var(--hue) 40%,transparent);animation:ping 4.5s var(--ease) infinite}
.cr .glow::after{animation-delay:1.5s}
@keyframes lume{0%,100%{opacity:.55;transform:scale(.86)}50%{opacity:1;transform:scale(1.05)}}
@keyframes ping{0%{transform:scale(.4);opacity:.9}100%{transform:scale(1.6);opacity:0}}
.cr h3{font-weight:400;font-size:28px;margin:0 0 8px;letter-spacing:-.01em}
.cr .d{font-family:"IBM Plex Mono",monospace;font-size:11px;letter-spacing:.14em;color:var(--mute);text-transform:uppercase;margin-bottom:12px}
.cr p{margin:0;color:#e8fbffa6;font-size:15px;line-height:1.55}
/* data */
.data{display:grid;grid-template-columns:repeat(3,1fr);margin-top:64px;border-top:1px solid var(--line)}
.data div{padding:34px 24px 0 0}
.data b{display:block;font-weight:300;font-size:clamp(46px,5.6vw,84px);letter-spacing:-.03em;font-variant-numeric:tabular-nums}
.data span{font-family:"IBM Plex Mono",monospace;font-size:12px;letter-spacing:.1em;color:var(--mute);text-transform:uppercase}
@media(max-width:860px){.creatures,.data{grid-template-columns:1fr}section{padding:16vh 7vw}}
/* sonar */
.end{text-align:center;justify-content:center}
.sonar{position:relative;width:min(420px,80vw);aspect-ratio:1;margin:0 auto 50px;border-radius:50%;background:radial-gradient(circle,#7ff3ff10,transparent 70%)}
.sonar i{position:absolute;inset:0;border-radius:50%;border:1px solid #7ff3ff55;animation:ping 4s cubic-bezier(.2,.6,.3,1) infinite}
.sonar i:nth-child(2){animation-delay:1.33s}.sonar i:nth-child(3){animation-delay:2.66s}
.sonar .sweep{position:absolute;inset:8%;border-radius:50%;background:conic-gradient(from 0deg,#7ff3ff00 0 300deg,#7ff3ff66 360deg);animation:sweep 5s linear infinite;-webkit-mask:radial-gradient(circle,#000 69%,transparent 70%);mask:radial-gradient(circle,#000 69%,transparent 70%)}
.sonar .dot{position:absolute;width:8px;height:8px;border-radius:50%;background:var(--mag);box-shadow:0 0 16px var(--mag);animation:lume 2.5s ease-in-out infinite}
.sonar b{position:absolute;inset:47%;border-radius:50%;background:var(--cy);box-shadow:0 0 20px var(--cy)}
@keyframes sweep{to{transform:rotate(1turn)}}
footer{position:relative;z-index:2;display:flex;justify-content:space-between;gap:20px;flex-wrap:wrap;padding:26px 7vw 40px;border-top:1px solid var(--line);font-family:"IBM Plex Mono",monospace;font-size:11px;letter-spacing:.1em;color:var(--mute)}
.reveal{opacity:0;transform:translateY(40px);transition:opacity 1.3s var(--ease),transform 1.5s var(--ease)}
.reveal.in{opacity:1;transform:none}
@media (prefers-reduced-motion:reduce){*,*::before,*::after{animation:none!important;transition:none!important}.reveal{opacity:1;transform:none}.bubbles{display:none}}
</style>
</head>
<body>
<canvas id="sea" aria-hidden="true"></canvas>
<div class="bubbles" id="bub" aria-hidden="true"></div>
<nav aria-label="Main"><a class="brand" href="#top">Pelagia</a><div class="l"><a href="#twilight">Mission</a><a href="#midnight">Life below</a><a href="#abyss">Data</a></div><a class="c" href="#descend">Join a dive</a></nav>
<div class="meter" aria-hidden="true"><div class="read"><span>0 m</span><span>11 000 m</span></div><div class="scale" id="scale"><span class="mk" id="mk"></span><span class="now" id="now"><b>0 m</b><span id="zn">Sunlight zone</span></span></div></div>
<main id="top">
<section data-depth="0"><div class="wrap">
  <div class="zone">0 m · Sunlight zone</div>
  <h1><span class="ln"><span>Ninety-five percent</span></span><span class="ln"><span><i>is still unseen.</i></span></span></h1>
  <p class="lead">Pelagia is a floating research station mapping the deep ocean, one slow descent at a time. Come down with us.</p>
  <div class="cta"><a class="btn p" href="#descend">Begin descent ↓</a><a class="btn g" href="#midnight">Meet the residents</a></div>
</div><div class="hint"><i></i>SCROLL TO DIVE</div></section>

<section id="twilight" data-depth="200"><div class="wrap">
  <div class="zone reveal">200 m · Twilight zone</div>
  <h2 class="reveal">Where the light<br><i>gives up.</i></h2>
  <p class="body reveal">Below two hundred metres, sunlight fades to a dim blue haze. Our remote vehicles drift here for weeks, recording the largest daily migration on the planet as billions of animals rise each night to feed.</p>
</div></section>

<section id="midnight" data-depth="1000"><div class="wrap">
  <div class="zone reveal">1 000 m · Midnight zone</div>
  <h2 class="reveal">Life that makes<br><i>its own light.</i></h2>
  <div class="creatures">
    <article class="cr reveal" style="--hue:#7ff3ff"><span class="glow"></span><div class="d">Seen at 1 200 m</div><h3>Lantern drifter</h3><p>Rows of tiny photophores let it vanish against faint light from above.</p></article>
    <article class="cr reveal" style="--hue:#d58bff"><span class="glow" style="animation-delay:-1.4s"></span><div class="d">Seen at 2 400 m</div><h3>Violet comb jelly</h3><p>Beating cilia scatter rainbows along its body as it swims.</p></article>
    <article class="cr reveal" style="--hue:#7dffb2"><span class="glow" style="animation-delay:-2.6s"></span><div class="d">Seen at 3 100 m</div><h3>Glass squid</h3><p>Almost fully transparent, with a single glowing organ beneath each eye.</p></article>
  </div>
</div></section>

<section id="abyss" data-depth="4000"><div class="wrap">
  <div class="zone reveal">4 000 m · Abyssal zone</div>
  <h2 class="reveal">Cold, dark,<br><i>and crowded with data.</i></h2>
  <div class="data">
    <div class="reveal"><b data-n="4100">0</b><span>hours of footage</span></div>
    <div class="reveal"><b data-n="212">0</b><span>new species logged</span></div>
    <div class="reveal"><b data-n="2">0</b><span>°C at the seafloor</span></div>
  </div>
</div></section>

<section class="end" id="descend" data-depth="10900"><div class="wrap">
  <div class="sonar reveal" aria-hidden="true"><i></i><i></i><i></i><span class="sweep"></span><span class="dot" style="left:68%;top:30%"></span><span class="dot" style="left:28%;top:62%;animation-delay:-1s"></span><b></b></div>
  <div class="zone reveal" style="justify-content:center">10 900 m · Hadal zone</div>
  <h2 class="reveal">The bottom<br><i>is only the beginning.</i></h2>
  <p class="body reveal" style="margin-left:auto;margin-right:auto">Six researcher berths open each season aboard the station. Apply to ride the next descent.</p>
  <div class="cta reveal" style="justify-content:center"><a class="btn p" href="#">Apply for a berth</a></div>
</div></section>
</main>
<footer><span>Pelagia Deep Ocean Station</span><span>A Promptium theme</span></footer>

<script type="x-shader/x-fragment" id="fs">
precision mediump float;
uniform vec2 r;uniform float t,d;
float h(vec2 p){return fract(sin(dot(p,vec2(127.1,311.7)))*43758.5453);}
float caus(vec2 p,float tm){vec2 i=p;float c=1.;for(int n=0;n<4;n++){float tt=tm*(1.-(3.5/float(n+1)));i=p+vec2(cos(tt-i.x)+sin(tt+i.y),sin(tt-i.y)+cos(tt+i.x));c+=1./length(vec2(p.x/(sin(i.x+tt)/.005),p.y/(cos(i.y+tt)/.005)));}c/=4.;c=1.17-pow(c,1.4);return pow(abs(c),8.);}
vec3 motes(vec2 uv,float sc,float sp,float th,vec3 c1,vec3 c2){vec2 g=uv*sc+vec2(0.,t*sp);vec2 id=floor(g);float k=h(id);if(k<th)return vec3(0.);vec2 o=vec2(h(id+3.1),h(id+7.7))*.6+.2+.12*vec2(sin(t*.5+k*30.),cos(t*.4+k*20.));float dd=length(fract(g)-o);float tw=.4+.6*pow(.5+.5*sin(t*(1.+k*2.)+k*50.),3.);return mix(c1,c2,h(id+1.3))*exp(-dd*dd*90.)*tw;}
void main(){
 vec2 uv=gl_FragCoord.xy/r;vec2 p=(gl_FragCoord.xy-.5*r)/r.y;
 float dep=clamp(d,0.,1.);
 vec3 top=mix(vec3(.05,.48,.58),vec3(.0,.03,.06),smoothstep(0.,.45,dep));
 vec3 bot=mix(vec3(.01,.16,.26),vec3(.0,.004,.012),smoothstep(0.,.35,dep));
 vec3 col=mix(bot,top,pow(uv.y,1.3));
 float surf=1.-smoothstep(0.,.3,dep);
 // god rays
 float a=atan(p.x-.25*sin(t*.05),p.y-1.2);
 float rays=pow(.5+.5*sin(a*26.+t*.25)*sin(a*13.-t*.17),3.)*smoothstep(-.6,.6,p.y);
 col+=vec3(.5,.9,1.)*rays*.22*surf;
 // caustics near the top
 float cs=caus(mod(p*4.5+vec2(t*.03,0.),6.2832)-250.,t*.45+23.);
 col+=vec3(.6,1.,1.)*cs*.55*surf*smoothstep(.15,1.,uv.y);
 // marine snow
 col+=motes(p,26.,-.15,.85,vec3(.8),vec3(.6,.8,.9))*.35*(.4+dep);
 // bioluminescence rising with depth
 float bio=smoothstep(.12,.55,dep);
 col+=motes(p+vec2(13.,0.),9.,.05,.88,vec3(.5,1.,1.),vec3(.85,.55,1.))*1.2*bio;
 col+=motes(p+vec2(5.,2.),5.,.03,.93,vec3(.45,1.,.7),vec3(.5,.9,1.))*1.4*bio;
 col*=1.-.45*length(uv-.5);
 gl_FragColor=vec4(col,1.);
}
</script>
<script>
const RM=matchMedia('(prefers-reduced-motion: reduce)').matches;
const secs=[...document.querySelectorAll('section[data-depth]')],mk=document.getElementById('mk'),now=document.getElementById('now'),zn=document.getElementById('zn'),scale=document.getElementById('scale');
const MAXD=11000,zones=[[0,'Sunlight zone'],[200,'Twilight zone'],[1000,'Midnight zone'],[4000,'Abyssal zone'],[6000,'Hadal zone']];
[0,1000,2000,4000,6000,8000,10000].forEach(v=>{const i=document.createElement('i');i.style.top=(v/MAXD*100)+'%';scale.append(i)});
let depth=0,shown=0;
function readDepth(){const c=innerHeight*.5;let dv=0;for(let i=0;i<secs.length;i++){const r=secs[i].getBoundingClientRect();if(r.top<=c){const a=+secs[i].dataset.depth,b=secs[i+1]?+secs[i+1].dataset.depth:a;const k=Math.min(1,Math.max(0,(c-r.top)/r.height));dv=a+(b-a)*k}}return dv}
function meter(){depth=readDepth();shown+=(depth-shown)*(RM?1:.12);const k=shown/MAXD;mk.style.top=now.style.top=(k*100)+'%';now.firstElementChild.textContent=Math.round(shown).toLocaleString('en-US').replace(/,/g,' ')+' m';let z=zones[0][1];zones.forEach(q=>{if(shown>=q[0])z=q[1]});zn.textContent=z;document.documentElement.style.setProperty('--surf',Math.max(0,1-shown/300).toFixed(3))}
const nd=v=>Math.pow(Math.min(1,v/MAXD),.45);
// bubbles
const bub=document.getElementById('bub');if(!RM)for(let i=0;i<16;i++){const b=document.createElement('i');const s=4+Math.random()*16;b.style.cssText=`left:${Math.random()*100}%;width:${s}px;height:${s}px;animation-duration:${8+Math.random()*10}s;animation-delay:${-Math.random()*18}s;--dx:${(Math.random()-.5)*80}px`;bub.append(b)}
// WebGL sea
const cv=document.getElementById('sea');let gl=null;try{gl=cv.getContext('webgl',{antialias:false,alpha:false,powerPreference:'low-power'})}catch(e){}
let running=false,raf=0,draw=()=>{};
if(gl){
 const sh=(ty,src)=>{const o=gl.createShader(ty);gl.shaderSource(o,src);gl.compileShader(o);return o};
 const pr=gl.createProgram();gl.attachShader(pr,sh(gl.VERTEX_SHADER,'attribute vec2 p;void main(){gl_Position=vec4(p,0.,1.);}'));gl.attachShader(pr,sh(gl.FRAGMENT_SHADER,document.getElementById('fs').textContent));gl.linkProgram(pr);gl.useProgram(pr);
 gl.bindBuffer(gl.ARRAY_BUFFER,gl.createBuffer());gl.bufferData(gl.ARRAY_BUFFER,new Float32Array([-1,-1,3,-1,-1,3]),gl.STATIC_DRAW);
 const l=gl.getAttribLocation(pr,'p');gl.enableVertexAttribArray(l);gl.vertexAttribPointer(l,2,gl.FLOAT,false,0,0);
 const U=k=>gl.getUniformLocation(pr,k),ur=U('r'),ut=U('t'),ud=U('d');const t0=performance.now()-20000;
 draw=n=>{gl.uniform2f(ur,cv.width,cv.height);gl.uniform1f(ut,RM?20:(n-t0)/1000);gl.uniform1f(ud,nd(shown));gl.drawArrays(gl.TRIANGLES,0,3)};
 const size=()=>{const dp=Math.min(devicePixelRatio||1,1.5)*.8;cv.width=Math.round(innerWidth*dp);cv.height=Math.round(innerHeight*dp);gl.viewport(0,0,cv.width,cv.height);draw(performance.now())};
 addEventListener('resize',size);size();
}else{cv.style.background='linear-gradient(#0d6c86,#03263a 50%,#010810)'}
const loop=n=>{if(!running)return;meter();draw(n);raf=requestAnimationFrame(loop)};
const start=()=>{if(RM||running||document.hidden)return;running=true;raf=requestAnimationFrame(loop)},stop=()=>{running=false;cancelAnimationFrame(raf)};
document.addEventListener('visibilitychange',()=>document.hidden?stop():start());
meter();start();
if(RM)addEventListener('scroll',()=>{meter();draw(0)},{passive:true});
// creature glow follows cursor
document.addEventListener('pointermove',e=>{const c=e.target.closest&&e.target.closest('.cr');if(!c)return;const r=c.getBoundingClientRect();c.style.setProperty('--mx',e.clientX-r.left+'px');c.style.setProperty('--my',e.clientY-r.top+'px')},{passive:true});
// reveals and counters
const io=new IntersectionObserver(es=>es.forEach(e=>{if(!e.isIntersecting)return;const el=e.target;el.classList.add('in');io.unobserve(el);
 el.querySelectorAll('[data-n]').forEach(b=>{const to=+b.dataset.n,t0=performance.now();(function s(t){const k=RM?1:Math.min(1,(t-t0)/2000),v=Math.round(to*(1-Math.pow(1-k,4)));b.textContent=v.toLocaleString('en-US').replace(/,/g,' ');if(k<1)requestAnimationFrame(s)})(t0)})}),{threshold:.2});
document.querySelectorAll('.reveal').forEach((el,i)=>{el.style.transitionDelay=(i%3)*100+'ms';io.observe(el)});
document.querySelectorAll('a[href^="#"]').forEach(a=>a.addEventListener('click',e=>{const id=a.getAttribute('href');if(id.length<2)return;const t=document.querySelector(id);if(!t)return;e.preventDefault();t.scrollIntoView({behavior:RM?'auto':'smooth'})}));
</script>
</body>
</html>
```
