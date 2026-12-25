# Event Horizon · Space observatory landing page (Promptium theme)

> A deep-space observatory site set in front of a live black hole: lensed stars, a glowing accretion disk and a camera that falls toward the horizon as you scroll.

Source: https://promptium-jet.vercel.app/themes/event-horizon.md · Live site: https://promptium-jet.vercel.app/themes/event-horizon.html

Built-in animations: WebGL black hole with gravitational lensing; Accretion disk with Doppler glow; Scroll pulls the camera into the black hole; Headline words rise in; Counting stats; Cards with a glow that follows the cursor; Orbiting observatory labels; Shine sweep on buttons.

Sections: Hero, Mission stats, Science cards, Orbit network, Call to action.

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
<title>Event Horizon · Deep space observatory</title>
<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Space+Grotesk:wght@300..700&family=Instrument+Serif:ital@1&display=swap" rel="stylesheet">
<style>
:root{--bg:#020205;--fg:#eef0ff;--mute:#8c90ad;--line:#ffffff1a;--hot:#ffb36b;--ease:cubic-bezier(.16,1,.3,1)}
*{box-sizing:border-box}html{background:var(--bg)}
body{margin:0;color:var(--fg);font-family:"Space Grotesk",system-ui,sans-serif;-webkit-font-smoothing:antialiased;overflow-x:hidden}
a{color:inherit;text-decoration:none}
em{font-family:"Instrument Serif",serif;font-style:italic;font-weight:400}
#bh{position:fixed;inset:0;width:100%;height:100%;z-index:0;display:block}
.veil{position:fixed;inset:0;z-index:1;pointer-events:none;background:radial-gradient(ellipse at 50% 50%,transparent 40%,#020205cc 100%)}
nav{position:fixed;top:16px;left:50%;translate:-50% 0;z-index:20;display:flex;align-items:center;gap:28px;padding:10px 12px 10px 22px;border-radius:999px;background:#ffffff0d;box-shadow:inset 0 0 0 1px #ffffff1f;backdrop-filter:blur(18px) saturate(160%);-webkit-backdrop-filter:blur(18px) saturate(160%);font-size:13px}
nav b{font-weight:600;letter-spacing:.14em;font-size:12px}
nav .l{display:flex;gap:22px;color:#eef0ffb3}nav .l a:hover{color:var(--fg)}
nav .c{padding:8px 16px;border-radius:999px;background:var(--fg);color:#020205;font-weight:500}
@media(max-width:700px){nav .l{display:none}}
main{position:relative;z-index:2}
section{min-height:100vh;display:grid;place-items:center;padding:16vh 6vw}
.hero{text-align:center;position:relative}
.eyebrow{font-size:12px;letter-spacing:.32em;text-transform:uppercase;color:var(--hot);opacity:0;animation:fade 1.4s .3s var(--ease) forwards}
h1{font-size:clamp(54px,11vw,170px);line-height:.88;letter-spacing:-.055em;font-weight:500;margin:22px 0 0}
h1 .w{display:inline-block;overflow:hidden;vertical-align:bottom}
h1 .w span{display:inline-block;transform:translateY(105%);animation:up 1.6s var(--ease) forwards}
h1 em{font-size:1.04em}
.lead{max-width:520px;margin:28px auto 0;color:#eef0ffb3;font-size:clamp(16px,1.6vw,19px);line-height:1.55;opacity:0;animation:fade 1.4s .9s var(--ease) forwards}
.cta{display:flex;gap:12px;justify-content:center;margin-top:36px;opacity:0;animation:fade 1.4s 1.1s var(--ease) forwards}
.btn{position:relative;overflow:hidden;display:inline-flex;align-items:center;gap:10px;height:50px;padding:0 26px;border-radius:999px;font-weight:500;font-size:15px;transition:translate .5s var(--ease),box-shadow .5s}
.btn.p{background:var(--fg);color:#020205}
.btn.p:hover{box-shadow:0 0 0 1px #fff4,0 10px 60px #ffb36b66}
.btn.g{box-shadow:inset 0 0 0 1px #ffffff33;backdrop-filter:blur(10px)}
.btn::after{content:"";position:absolute;inset:0;background:linear-gradient(100deg,transparent 30%,#ffffff70 50%,transparent 70%);translate:-120% 0;transition:translate .9s;mix-blend-mode:overlay}
.btn:hover::after{translate:120% 0}
@keyframes up{to{transform:none}}@keyframes fade{from{opacity:0;translate:0 16px}to{opacity:1;translate:none}}
.scroll{position:absolute;bottom:30px;left:50%;translate:-50% 0;font-size:11px;letter-spacing:.3em;color:var(--mute)}
.scroll::after{content:"";display:block;width:1px;height:42px;margin:12px auto 0;background:linear-gradient(var(--hot),transparent);animation:drip 2.4s var(--ease) infinite}
@keyframes drip{0%{transform:scaleY(0);transform-origin:top}50%{transform:scaleY(1);transform-origin:top}51%{transform-origin:bottom}100%{transform:scaleY(0);transform-origin:bottom}}
.lbl{font-size:12px;letter-spacing:.3em;text-transform:uppercase;color:var(--mute);margin-bottom:22px}
h2{font-size:clamp(40px,6.4vw,96px);line-height:.95;letter-spacing:-.05em;font-weight:500;margin:0}
.wrap{width:min(1180px,100%)}
.stats{display:grid;grid-template-columns:repeat(3,1fr);gap:18px;margin-top:64px}
.stat{padding:30px;border-radius:24px;background:#ffffff08;box-shadow:inset 0 0 0 1px var(--line);backdrop-filter:blur(14px);-webkit-backdrop-filter:blur(14px)}
.stat b{display:block;font-size:clamp(40px,5vw,68px);font-weight:500;letter-spacing:-.05em;font-variant-numeric:tabular-nums;background:linear-gradient(180deg,#fff,#ffb36b);-webkit-background-clip:text;background-clip:text;color:transparent}
.stat span{color:var(--mute);font-size:14px}
.cards{display:grid;grid-template-columns:repeat(3,1fr);gap:18px;margin-top:64px}
.card{position:relative;padding:34px;border-radius:26px;background:#05050bcc;box-shadow:inset 0 0 0 1px var(--line);overflow:hidden;min-height:280px;display:flex;flex-direction:column;justify-content:flex-end}
.card::before{content:"";position:absolute;inset:0;border-radius:inherit;padding:1px;background:radial-gradient(260px circle at var(--mx,-300px) var(--my,-300px),#ffb36b,transparent 70%);-webkit-mask:linear-gradient(#000 0 0) content-box,linear-gradient(#000 0 0);-webkit-mask-composite:xor;mask-composite:exclude;pointer-events:none}
.card::after{content:"";position:absolute;inset:0;background:radial-gradient(400px circle at var(--mx,-300px) var(--my,-300px),#ffb36b14,transparent 60%);pointer-events:none}
.card i{position:absolute;top:30px;left:34px;width:44px;height:44px;border-radius:50%;background:radial-gradient(circle at 35% 35%,#fff,#ffb36b 30%,#ff5e3a 55%,#000 72%);box-shadow:0 0 40px #ff8a4c66}
.card h3{font-size:24px;letter-spacing:-.03em;font-weight:500;margin:0 0 10px}
.card p{margin:0;color:#eef0ff99;line-height:1.55}
.reveal{opacity:0;translate:0 50px;transition:opacity 1.2s var(--ease),translate 1.3s var(--ease)}
.reveal.in{opacity:1;translate:none}
.orbit{position:relative;margin:70px auto 0;width:min(620px,86vw);aspect-ratio:1}
.orbit .ring{position:absolute;inset:0;border-radius:50%;border:1px dashed #ffffff24}
.orbit .ring:nth-child(2){inset:16%}.orbit .ring:nth-child(3){inset:32%}
.orbit .core{position:absolute;inset:43%;border-radius:50%;background:#000;box-shadow:0 0 0 2px #ffb36b88,0 0 60px 10px #ff8a4c55}
.orbit .m{position:absolute;left:50%;top:50%;width:0;height:0;animation:rev linear infinite}
.orbit .m span{position:absolute;white-space:nowrap;translate:-50% -50%;padding:8px 14px;border-radius:999px;font-size:12px;background:#0b0b14;box-shadow:inset 0 0 0 1px #ffffff26;animation:rev linear infinite reverse;animation-duration:inherit}
@keyframes rev{to{transform:rotate(1turn)}}
.end{text-align:center}
.end h2{font-size:clamp(56px,12vw,190px)}
footer{position:relative;z-index:2;display:flex;justify-content:space-between;gap:20px;flex-wrap:wrap;padding:26px 6vw 40px;border-top:1px solid var(--line);font-size:12px;color:var(--mute)}
@media(max-width:860px){.stats,.cards{grid-template-columns:1fr}}
@media (prefers-reduced-motion:reduce){*,*::before,*::after{animation:none!important;transition:none!important}h1 .w span,.eyebrow,.lead,.cta{transform:none;opacity:1}.reveal{opacity:1;translate:none}}
</style>
</head>
<body>
<canvas id="bh" aria-hidden="true"></canvas><div class="veil"></div>
<nav><b>EVENT HORIZON</b><div class="l"><a href="#mission">Mission</a><a href="#science">Science</a><a href="#orbit">Network</a></div><a class="c" href="#join">Join the crew</a></nav>
<main>
<section class="hero"><div>
  <div class="eyebrow">Deep space observatory</div>
  <h1><span class="w"><span>Beyond the</span></span><br><span class="w"><span style="animation-delay:.12s"><em>point of no return.</em></span></span></h1>
  <p class="lead">We study the edges of the universe, where light bends, time slows and gravity writes its own rules.</p>
  <div class="cta"><a class="btn p" href="#join">Start the journey &rarr;</a><a class="btn g" href="#science">See the science</a></div>
</div><div class="scroll">SCROLL</div></section>

<section id="mission"><div class="wrap">
  <div class="lbl reveal">01 · Mission</div>
  <h2 class="reveal">Mapping the darkest<br><em>objects in the sky.</em></h2>
  <div class="stats">
    <div class="stat reveal"><b data-n="4100000">0</b><span>solar masses at the galactic core</span></div>
    <div class="stat reveal"><b data-n="27000">0</b><span>light years to the centre</span></div>
    <div class="stat reveal"><b data-n="512">0</b><span>nights of observation this year</span></div>
  </div>
</div></section>

<section id="science"><div class="wrap">
  <div class="lbl reveal">02 · Science</div>
  <h2 class="reveal">Light that <em>bends</em>,<br>time that stretches.</h2>
  <div class="cards">
    <div class="card reveal"><i></i><h3>Gravitational lensing</h3><p>Background stars smear into arcs as their light curves around the mass.</p></div>
    <div class="card reveal"><i></i><h3>Accretion disks</h3><p>Gas spirals inward at a fraction of light speed, glowing hotter than any star.</p></div>
    <div class="card reveal"><i></i><h3>Time dilation</h3><p>Near the horizon, a minute for you can be years for everyone watching.</p></div>
  </div>
</div></section>

<section id="orbit"><div class="wrap" style="text-align:center">
  <div class="lbl reveal">03 · Network</div>
  <h2 class="reveal">Eight observatories.<br><em>One orbit.</em></h2>
  <div class="orbit reveal"><div class="ring"></div><div class="ring"></div><div class="ring"></div><div class="core"></div></div>
</div></section>

<section class="end" id="join"><div>
  <div class="lbl reveal">04 · Join</div>
  <h2 class="reveal">Cross the<br><em>horizon.</em></h2>
  <div class="cta reveal" style="opacity:1;animation:none"><a class="btn p" href="#">Apply to the crew &rarr;</a></div>
</div></section>
</main>
<footer><span>Event Horizon Observatory</span><span>A Promptium theme</span></footer>
<script>
const RM=matchMedia('(prefers-reduced-motion:reduce)').matches;
// ---- black hole: lensed starfield, accretion disk with Doppler beaming, photon ring ----
const cv=document.getElementById('bh'),gl=cv.getContext('webgl',{antialias:false});
let SP=0,MX=0,MY=0,TX=0,TY=0;
if(gl){
 const vs='attribute vec2 p;void main(){gl_Position=vec4(p,0,1);}';
 const fs=`precision highp float;uniform vec2 r,m;uniform float t,s;
 float h(vec2 p){return fract(sin(dot(p,vec2(127.1,311.7)))*43758.5453);}
 float n(vec2 p){vec2 i=floor(p),f=fract(p);f=f*f*(3.-2.*f);return mix(mix(h(i),h(i+vec2(1,0)),f.x),mix(h(i+vec2(0,1)),h(i+1.),f.x),f.y);}
 vec3 stars(vec2 d){vec3 c=vec3(0);for(int k=0;k<3;k++){float sc=40.+float(k)*55.;vec2 g=d*sc;vec2 id=floor(g);vec2 f=fract(g)-.5;float r=h(id+float(k)*7.);if(r>.92){float b=pow(max(0.,1.-length(f-(vec2(h(id+3.),h(id+5.))-.5)*.6)*3.5),8.);c+=b*mix(vec3(.7,.8,1.),vec3(1.,.85,.7),h(id+9.))*(1.5-float(k)*.4);}}
  float neb=n(d*3.+7.)*n(d*6.-3.);c+=vec3(.25,.12,.45)*pow(neb,2.)*.9+vec3(.05,.12,.25)*n(d*2.)*.4;return c;}
 void main(){vec2 uv=(gl_FragCoord.xy-.5*r)/r.y;uv-=m*.04;float zoom=1.+s*2.2;uv/=zoom;
  float rs=.075;float R=length(uv);vec2 dir=uv/max(R,1e-4);
  float bend=rs*rs*1.6/max(R*R,1e-4);vec2 lens=uv-dir*bend*.9;
  vec3 col=stars(lens+vec2(t*.002,0.));
  float tilt=.2+s*.35;
  // accretion disk in a tilted plane
  vec2 q=vec2(uv.x,uv.y/tilt);float dr=length(q);float ang=atan(q.y,q.x);
  float disk=smoothstep(rs*1.6,rs*2.0,dr)*smoothstep(rs*5.2,rs*2.6,dr);
  float swirl=n(vec2(ang*3.+t*.6- dr*30.,dr*40.))*.6+n(vec2(ang*7.-t*.9,dr*90.))*.4;
  float dop=.55+.45*cos(ang+3.1416);// approaching side brighter
  vec3 hot=mix(vec3(1.,.42,.15),vec3(1.,.9,.7),smoothstep(rs*4.,rs*1.8,dr));
  vec3 dc=hot*disk*(.5+swirl)*(.35+dop*1.4);
  // back half of the disk lensed over the top of the hole
  vec2 q2=vec2(uv.x,(uv.y-rs*1.15)/ (tilt*.55));float dr2=length(q2);
  float back=smoothstep(rs*1.5,rs*1.9,dr2)*smoothstep(rs*3.6,rs*2.2,dr2)*step(0.,uv.y)*.85;
  vec3 bc=hot*back*(.4+swirl*.6)*(.4+dop);
  float front=step(uv.y,0.)+step(rs*1.05,R)*step(0.,uv.y)*0.;
  col+=bc;
  col=mix(col,col+dc,1.);
  float shadow=smoothstep(rs*1.02,rs*.98,R);col*=1.-shadow;
  if(uv.y<0.)col+=dc*shadow;
  float ring=exp(-pow((R-rs*1.08)/(rs*.035),2.));col+=vec3(1.,.8,.55)*ring*1.3;
  col+=vec3(1.,.55,.25)*.06/max(R*14.,.3)*(1.-shadow);
  col=1.-exp(-col*1.25);col=pow(col,vec3(.95));
  gl_FragColor=vec4(col,1.);}`;
 const sh=(ty,src)=>{const o=gl.createShader(ty);gl.shaderSource(o,src);gl.compileShader(o);return o};
 const pr=gl.createProgram();gl.attachShader(pr,sh(gl.VERTEX_SHADER,vs));gl.attachShader(pr,sh(gl.FRAGMENT_SHADER,fs));gl.linkProgram(pr);gl.useProgram(pr);
 gl.bindBuffer(gl.ARRAY_BUFFER,gl.createBuffer());gl.bufferData(gl.ARRAY_BUFFER,new Float32Array([-1,-1,3,-1,-1,3]),gl.STATIC_DRAW);
 const l=gl.getAttribLocation(pr,'p');gl.enableVertexAttribArray(l);gl.vertexAttribPointer(l,2,gl.FLOAT,false,0,0);
 const U=k=>gl.getUniformLocation(pr,k),ur=U('r'),ut=U('t'),us=U('s'),um=U('m');
 const size=()=>{const d=Math.min(devicePixelRatio||1,1.5);cv.width=innerWidth*d;cv.height=innerHeight*d;gl.viewport(0,0,cv.width,cv.height)};size();addEventListener('resize',size);
 const t0=performance.now();
 (function f(now){const docH=document.documentElement.scrollHeight-innerHeight;const target=docH>0?scrollY/docH:0;SP+=(target-SP)*.08;MX+=(TX-MX)*.05;MY+=(TY-MY)*.05;
  gl.uniform2f(ur,cv.width,cv.height);gl.uniform1f(ut,RM?20:(now-t0)/1000);gl.uniform1f(us,SP);gl.uniform2f(um,MX,MY);gl.drawArrays(gl.TRIANGLES,0,3);if(!RM)requestAnimationFrame(f)})(t0);
 addEventListener('pointermove',e=>{TX=e.clientX/innerWidth-.5;TY=.5-e.clientY/innerHeight},{passive:true});
}else cv.style.background='radial-gradient(circle at 50% 50%,#000 6%,#ff8a4c 7%,#3a1d10 12%,#020205 40%)';
// ---- reveals, counters, card glow, orbit labels ----
const io=new IntersectionObserver(es=>es.forEach(e=>{if(!e.isIntersecting)return;const el=e.target;el.classList.add('in');io.unobserve(el);
 el.querySelectorAll('[data-n]').forEach(b=>{const to=+b.dataset.n,t0=performance.now();(function s(t){const k=RM?1:Math.min(1,(t-t0)/1800),v=Math.round(to*(1-Math.pow(1-k,4)));b.textContent=v.toLocaleString();if(k<1)requestAnimationFrame(s)})(t0)})}),{threshold:.2});
document.querySelectorAll('.reveal').forEach((el,i)=>{el.style.transitionDelay=(i%3)*90+'ms';io.observe(el)});
document.addEventListener('pointermove',e=>{const c=e.target.closest('.card');if(!c)return;const r=c.getBoundingClientRect();c.style.setProperty('--mx',e.clientX-r.left+'px');c.style.setProperty('--my',e.clientY-r.top+'px')},{passive:true});
const orb=document.querySelector('.orbit'),names=['Atacama','Mauna Kea','La Palma','Karoo','Svalbard','Pyrenees','Tasman','Gobi'];
const place=()=>{orb.querySelectorAll('.m').forEach(m=>m.remove());const R=orb.clientWidth/2;names.forEach((nm,i)=>{const m=document.createElement('div');m.className='m';m.style.animationDuration=(30+i*7)+'s';m.style.animationDelay=(-i*4.3)+'s';const rad=R*[1,.68,.36][i%3];m.innerHTML=`<span style="left:${rad}px;top:0">${nm}</span>`;orb.appendChild(m)})};place();addEventListener('resize',place);
// smooth anchor scrolling
document.querySelectorAll('a[href^="#"]').forEach(a=>a.addEventListener('click',e=>{const id=a.getAttribute('href');if(id.length<2)return;const t=document.querySelector(id);if(!t)return;e.preventDefault();t.scrollIntoView({behavior:RM?'auto':'smooth'})}));
</script>
</body>
</html>
```
