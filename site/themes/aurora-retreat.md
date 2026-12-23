# Veilmoor · Wellness retreat landing page (Promptium theme)

> A northern-light wellness retreat with a live aurora drifting over layered mountains, a breathing circle that paces your breath and a calm, editorial serif layout.

Source: https://promptium-jet.vercel.app/themes/aurora-retreat.md · Live site: https://promptium-jet.vercel.app/themes/aurora-retreat.html

Built-in animations: WebGL aurora curtains with twinkling stars; Mountain ridges that part with scroll parallax; Breathing circle with in, hold and out cues; Headline lines rise in; Quote words light up as you scroll; Cards that lift with a soft glow; Buttons with a gradient fill wipe; Film grain overlay.

Sections: Hero, Breathing practice, Daily rituals, Week schedule, Guest quote, Booking call to action.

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
<title>Veilmoor · Northern light retreat</title>
<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Cormorant+Garamond:ital,wght@0,300..700;1,300..700&family=Manrope:wght@300..700&display=swap" rel="stylesheet">
<style>
:root{--bg:#030a10;--fg:#eaf6f1;--mute:#93aaa6;--line:#d8fff01c;--glow:#7cf5c4;--violet:#b9a2ff;--ease:cubic-bezier(.16,1,.3,1)}
*{box-sizing:border-box}html{background:var(--bg);scroll-behavior:auto}
body{margin:0;color:var(--fg);font-family:Manrope,system-ui,sans-serif;-webkit-font-smoothing:antialiased;overflow-x:hidden;font-weight:400}
a{color:inherit;text-decoration:none}
a:focus-visible,button:focus-visible{outline:2px solid var(--glow);outline-offset:4px;border-radius:999px}
.serif{font-family:"Cormorant Garamond",serif;font-weight:300}
em{font-family:"Cormorant Garamond",serif;font-style:italic;font-weight:300}
#sky{position:fixed;inset:0;width:100%;height:100%;z-index:0;display:block;background:linear-gradient(#020509,#06202a 70%,#0b2f33)}
.grain{position:fixed;inset:-50%;z-index:1;pointer-events:none;opacity:.07;background-image:url("data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' width='160' height='160'%3E%3Cfilter id='n'%3E%3CfeTurbulence type='fractalNoise' baseFrequency='.9' numOctaves='2' stitchTiles='stitch'/%3E%3C/filter%3E%3Crect width='100%25' height='100%25' filter='url(%23n)'/%3E%3C/svg%3E")}
nav{position:fixed;top:0;left:0;right:0;z-index:20;display:flex;align-items:center;justify-content:space-between;padding:26px 5vw;font-size:13px;letter-spacing:.04em}
nav .brand{font-family:"Cormorant Garamond",serif;font-size:26px;letter-spacing:.02em;font-weight:500}
nav .brand i{display:inline-block;width:8px;height:8px;border-radius:50%;background:var(--glow);box-shadow:0 0 14px var(--glow);margin-right:10px;vertical-align:middle;animation:pulse 6s ease-in-out infinite}
nav .l{display:flex;gap:34px;color:#eaf6f1b8}nav .l a{position:relative}nav .l a::after{content:"";position:absolute;left:0;right:0;bottom:-6px;height:1px;background:currentColor;transform:scaleX(0);transform-origin:right;transition:transform .7s var(--ease)}nav .l a:hover::after{transform:scaleX(1);transform-origin:left}
nav .c{padding:11px 20px;border-radius:999px;box-shadow:inset 0 0 0 1px #eaf6f155;backdrop-filter:blur(12px);-webkit-backdrop-filter:blur(12px);transition:background .6s var(--ease),color .6s}
nav .c:hover{background:var(--fg);color:var(--bg)}
@media(max-width:760px){nav .l{display:none}}
main{position:relative;z-index:2}
section{position:relative;padding:18vh 6vw}
.wrap{width:min(1160px,100%);margin:0 auto}
.hero{min-height:100vh;display:flex;align-items:flex-end;padding-bottom:16vh}
.eyebrow{font-size:12px;letter-spacing:.34em;text-transform:uppercase;color:var(--glow);display:flex;align-items:center;gap:14px;animation:fade 1.4s .05s var(--ease) both}
.eyebrow::before{content:"";width:40px;height:1px;background:currentColor}
h1{font-family:"Cormorant Garamond",serif;font-weight:300;font-size:clamp(60px,10.5vw,168px);line-height:.86;letter-spacing:-.03em;margin:26px 0 0}
h1 .ln{display:block;overflow:hidden;padding-bottom:.08em}
h1 .ln span{display:inline-block;animation:rise 1.8s var(--ease) both}
h1 .ln:nth-child(2) span{animation-delay:.12s}
h1 em{background:linear-gradient(100deg,#eaf6f1 10%,var(--glow) 45%,var(--violet) 80%);-webkit-background-clip:text;background-clip:text;color:transparent;padding-right:.08em}
.hero .row{display:flex;justify-content:space-between;align-items:flex-end;gap:40px;margin-top:40px;flex-wrap:wrap}
.lead{max-width:440px;color:#eaf6f1c4;font-size:clamp(16px,1.5vw,18px);line-height:1.7;margin:0;animation:fade 1.4s .35s var(--ease) both}
.btns{display:flex;gap:12px;animation:fade 1.4s .5s var(--ease) both}
.btn{position:relative;display:inline-flex;align-items:center;gap:12px;height:54px;padding:0 28px;border-radius:999px;font-weight:500;font-size:15px;overflow:hidden;isolation:isolate;transition:color .6s var(--ease)}
.btn.p{background:var(--fg);color:#052019}
.btn.p::before{content:"";position:absolute;inset:0;z-index:-1;background:linear-gradient(90deg,var(--glow),var(--violet));transform:translateY(101%);transition:transform .7s var(--ease)}
.btn.p:hover::before{transform:none}
.btn.g{box-shadow:inset 0 0 0 1px #eaf6f14d;backdrop-filter:blur(10px);-webkit-backdrop-filter:blur(10px)}
.btn.g:hover{box-shadow:inset 0 0 0 1px var(--glow)}
.btn .ar{transition:transform .6s var(--ease)}.btn:hover .ar{transform:translateX(5px)}
.meta{position:absolute;right:6vw;top:50%;translate:0 -50%;writing-mode:vertical-rl;font-size:11px;letter-spacing:.34em;color:var(--mute);text-transform:uppercase;animation:fade 2s .6s var(--ease) both}
@keyframes rise{from{transform:translateY(110%) rotate(2deg)}to{transform:none}}
@keyframes fade{from{opacity:0;transform:translateY(18px)}to{opacity:1;transform:none}}
@keyframes pulse{0%,100%{opacity:.55;transform:scale(.8)}50%{opacity:1;transform:scale(1.15)}}
.lbl{font-size:12px;letter-spacing:.32em;text-transform:uppercase;color:var(--mute);margin-bottom:26px;display:flex;gap:14px;align-items:center}
.lbl b{color:var(--glow);font-weight:500}
h2{font-family:"Cormorant Garamond",serif;font-weight:300;font-size:clamp(44px,6.6vw,104px);line-height:.94;letter-spacing:-.025em;margin:0}
/* breathing */
.breathe{display:grid;grid-template-columns:1.1fr 1fr;gap:6vw;align-items:center}
.breathe p{color:#eaf6f1b8;line-height:1.75;max-width:440px;font-size:17px}
.orb{position:relative;width:min(460px,80vw);aspect-ratio:1;margin:0 auto;display:grid;place-items:center}
.orb .ring{position:absolute;inset:0;border-radius:50%;border:1px solid #eaf6f11f}
.orb .ring:nth-child(2){inset:12%}.orb .ring:nth-child(3){inset:24%}
.orb .core{position:absolute;inset:22%;border-radius:50%;background:radial-gradient(circle at 40% 35%,#d8fff0,#7cf5c4 28%,#2c8f8a 58%,#0b2f3300 72%);filter:blur(.5px);box-shadow:0 0 80px 10px #7cf5c433;animation:breath 12s cubic-bezier(.45,0,.55,1) infinite}
.orb .halo{position:absolute;inset:6%;border-radius:50%;background:conic-gradient(from 0deg,#7cf5c400,#7cf5c455,#b9a2ff55,#7cf5c400 70%);-webkit-mask:radial-gradient(circle,transparent 62%,#000 63%,#000 66%,transparent 67%);mask:radial-gradient(circle,transparent 62%,#000 63%,#000 66%,transparent 67%);animation:spin 24s linear infinite}
.orb .say{position:relative;font-family:"Cormorant Garamond",serif;font-size:30px;font-style:italic;height:40px;width:200px;text-align:center;color:#04201b}
.orb .say span{position:absolute;inset:0;opacity:0;animation:say 12s infinite}
.orb .say span:nth-child(2){animation-delay:4s}.orb .say span:nth-child(3){animation-delay:8s}
@keyframes breath{0%{transform:scale(.62)}33%{transform:scale(1)}66%{transform:scale(1)}100%{transform:scale(.62)}}
@keyframes say{0%{opacity:0;transform:translateY(8px)}6%,27%{opacity:1;transform:none}33%,100%{opacity:0;transform:translateY(-8px)}}
@keyframes spin{to{transform:rotate(1turn)}}
/* rituals */
.rituals{display:grid;grid-template-columns:repeat(3,1fr);gap:20px;margin-top:70px}
.rit{position:relative;padding:36px 32px 34px;border-radius:28px;background:linear-gradient(180deg,#0b23281a,#04121766);box-shadow:inset 0 0 0 1px var(--line);backdrop-filter:blur(16px);-webkit-backdrop-filter:blur(16px);min-height:340px;display:flex;flex-direction:column;justify-content:space-between;transition:transform .9s var(--ease),box-shadow .9s var(--ease)}
.rit:hover{transform:translateY(-8px);box-shadow:inset 0 0 0 1px #7cf5c455,0 30px 80px -30px #7cf5c444}
.rit .n{font-family:"Cormorant Garamond",serif;font-size:64px;font-weight:300;line-height:1;color:transparent;-webkit-text-stroke:1px #eaf6f166}
.rit h3{font-family:"Cormorant Garamond",serif;font-weight:400;font-size:32px;margin:0 0 12px;letter-spacing:-.01em}
.rit p{margin:0;color:#eaf6f1a8;line-height:1.65;font-size:15px}
.rit .t{font-size:12px;letter-spacing:.2em;text-transform:uppercase;color:var(--glow);margin-top:22px}
/* schedule */
.days{margin-top:70px;border-top:1px solid var(--line)}
.day{display:grid;grid-template-columns:120px 1fr 1fr 40px;gap:30px;align-items:center;padding:32px 0;border-bottom:1px solid var(--line);transition:padding .7s var(--ease),background .7s}
.day:hover{padding-left:18px;background:linear-gradient(90deg,#7cf5c40d,transparent)}
.day .d{font-size:12px;letter-spacing:.3em;color:var(--mute)}
.day h4{font-family:"Cormorant Garamond",serif;font-size:clamp(26px,3vw,40px);font-weight:300;margin:0}
.day p{margin:0;color:#eaf6f19c;line-height:1.6;font-size:15px}
.day .plus{width:40px;height:40px;border-radius:50%;box-shadow:inset 0 0 0 1px #eaf6f140;display:grid;place-items:center;transition:transform .7s var(--ease),background .7s}
.day:hover .plus{transform:rotate(90deg);background:var(--glow);color:#052019}
@media(max-width:860px){.breathe,.rituals{grid-template-columns:1fr}.day{grid-template-columns:1fr;gap:10px}.day .plus{display:none}.meta{display:none}}
/* quote */
.quote{text-align:center}
.quote blockquote{margin:0 auto;max-width:980px;font-family:"Cormorant Garamond",serif;font-weight:300;font-size:clamp(32px,4.6vw,66px);line-height:1.12;letter-spacing:-.015em}
.quote .w{opacity:.14;transition:opacity .9s var(--ease)}
.quote .w.on{opacity:1}
.quote cite{display:block;margin-top:36px;font-style:normal;font-size:13px;letter-spacing:.24em;text-transform:uppercase;color:var(--mute)}
/* end */
.end{min-height:90vh;display:grid;place-items:center;text-align:center}
.end h2{font-size:clamp(60px,11vw,180px)}
.end p{color:#eaf6f1b0;max-width:480px;margin:26px auto 40px;line-height:1.7}
footer{position:relative;z-index:2;display:flex;justify-content:space-between;gap:20px;flex-wrap:wrap;padding:28px 6vw 44px;border-top:1px solid var(--line);font-size:12px;color:var(--mute);letter-spacing:.06em}
.reveal{opacity:0;transform:translateY(46px);transition:opacity 1.3s var(--ease),transform 1.5s var(--ease)}
.reveal.in{opacity:1;transform:none}
@media (prefers-reduced-motion:reduce){*,*::before,*::after{animation:none!important;transition:none!important}.reveal{opacity:1;transform:none}.orb .core{transform:scale(.9)}.orb .say span:first-child{opacity:1}.quote .w{opacity:1}}
</style>
</head>
<body>
<canvas id="sky" aria-hidden="true"></canvas><div class="grain" aria-hidden="true"></div>
<nav aria-label="Main"><a class="brand" href="#top"><i></i>Veilmoor</a><div class="l"><a href="#breathe">Breathe</a><a href="#rituals">Rituals</a><a href="#stay">The stay</a></div><a class="c" href="#book">Reserve a week</a></nav>
<main id="top">
<section class="hero"><div class="wrap">
  <div class="eyebrow">A retreat at 69° north</div>
  <h1><span class="ln"><span>Rest beneath</span></span><span class="ln"><span><em>the moving sky.</em></span></span></h1>
  <div class="row">
    <p class="lead">Seven quiet nights in a glass cabin above the fjord. Slow mornings, cold water, warm saunas, and the aurora drifting overhead while you sleep.</p>
    <div class="btns"><a class="btn p" href="#book">Reserve a week <span class="ar">&rarr;</span></a><a class="btn g" href="#breathe">Take a breath</a></div>
  </div>
</div><div class="meta" aria-hidden="true">Season · September to March</div></section>

<section id="breathe"><div class="wrap breathe">
  <div>
    <div class="lbl reveal"><b>01</b> Breathe with us</div>
    <h2 class="reveal">Four counts in.<br><em>Four counts out.</em></h2>
    <p class="reveal">Every day begins with the same small practice. Follow the light as it grows and softens. By the third round your shoulders drop and the day slows to the pace of the sky.</p>
  </div>
  <div class="orb reveal" role="img" aria-label="A glowing circle that grows and shrinks to pace your breathing"><div class="ring"></div><div class="ring"></div><div class="ring"></div><div class="halo"></div><div class="core"></div><div class="say" aria-hidden="true"><span>breathe in</span><span>hold</span><span>let go</span></div></div>
</div></section>

<section id="rituals"><div class="wrap">
  <div class="lbl reveal"><b>02</b> Daily rituals</div>
  <h2 class="reveal">Small, steady things<br><em>that add up to calm.</em></h2>
  <div class="rituals">
    <article class="rit reveal"><div class="n">i.</div><div><h3>Cold water dawn</h3><p>A guided plunge in the fjord at first light, followed by birch tea by the fire.</p><div class="t">06:40 · 20 min</div></div></article>
    <article class="rit reveal"><div class="n">ii.</div><div><h3>Forest walking</h3><p>Unhurried hours through pine and moss with a guide who knows every trail by heart.</p><div class="t">10:00 · 2 hrs</div></div></article>
    <article class="rit reveal"><div class="n">iii.</div><div><h3>Night watching</h3><p>Blankets, a clear dome and a sky guide on call to wake you when the lights appear.</p><div class="t">22:00 · until late</div></div></article>
  </div>
</div></section>

<section id="stay"><div class="wrap">
  <div class="lbl reveal"><b>03</b> The stay</div>
  <h2 class="reveal">A week, <em>gently shaped.</em></h2>
  <div class="days">
    <div class="day reveal"><span class="d">DAY 01</span><h4>Arrival &amp; unwinding</h4><p>Boat transfer across the water, a long sauna and a slow supper.</p><span class="plus" aria-hidden="true">+</span></div>
    <div class="day reveal"><span class="d">DAY 02–03</span><h4>Settling the body</h4><p>Breathwork, mobility and cold exposure, at whatever pace feels right.</p><span class="plus" aria-hidden="true">+</span></div>
    <div class="day reveal"><span class="d">DAY 04–05</span><h4>Into the wild</h4><p>A night in the high cabin, far from light, listening to the snow.</p><span class="plus" aria-hidden="true">+</span></div>
    <div class="day reveal"><span class="d">DAY 06–07</span><h4>Carrying it home</h4><p>A simple routine to keep, written with your guide on the last morning.</p><span class="plus" aria-hidden="true">+</span></div>
  </div>
</div></section>

<section class="quote"><div class="wrap">
  <div class="lbl reveal" style="justify-content:center"><b>04</b> From a guest</div>
  <blockquote id="q">I came to see the northern lights. I left having learned how to sit still long enough to notice them.</blockquote>
  <cite class="reveal">Guest, winter season</cite>
</div></section>

<section class="end" id="book"><div>
  <div class="lbl reveal" style="justify-content:center"><b>05</b> Reserve</div>
  <h2 class="reveal">Come north.<br><em>Slow down.</em></h2>
  <p class="reveal">Twelve guests per week. Arrivals every Sunday from September through March.</p>
  <div class="reveal"><a class="btn p" href="#">Check available weeks <span class="ar">&rarr;</span></a></div>
</div></section>
</main>
<footer><span>Veilmoor Retreat · 69° N</span><span>A Promptium theme</span></footer>

<script type="x-shader/x-fragment" id="fs">
precision mediump float;
uniform vec2 r,m;uniform float t,s;
float h(vec2 p){return fract(sin(dot(p,vec2(127.1,311.7)))*43758.5453);}
float n(vec2 p){vec2 i=floor(p),f=fract(p);f=f*f*(3.-2.*f);return mix(mix(h(i),h(i+vec2(1.,0.)),f.x),mix(h(i+vec2(0.,1.)),h(i+1.),f.x),f.y);}
float fbm(vec2 p){float v=0.,a=.5;for(int i=0;i<4;i++){v+=a*n(p);p=p*2.03+1.7;a*=.5;}return v;}
float ridge(float x,float sd,float amp){return amp*(fbm(vec2(x*1.2+sd,sd*3.1))-.5)*2.+amp*.35*sin(x*1.7+sd);}
void main(){
 vec2 uv=gl_FragCoord.xy/r;float asp=r.x/r.y;vec2 p=vec2((uv.x-.5)*asp,uv.y);
 vec3 col=mix(vec3(.05,.16,.19),vec3(.004,.012,.03),smoothstep(.05,.95,uv.y));
 // stars
 vec2 g=p*vec2(150.);vec2 id=floor(g);float st=h(id);
 if(st>.985){float tw=.6+.4*sin(t*2.+st*90.);col+=vec3(.8,.9,1.)*pow(max(0.,1.-length(fract(g)-.5)*2.6),3.)*tw*smoothstep(.35,.8,uv.y);}
 // aurora curtains
 vec3 au=vec3(0.);float lift=s*.18;
 for(int i=0;i<5;i++){float fi=float(i);
  float y=.56+fi*.05+lift+.07*sin(p.x*1.3+t*.06+fi*1.9)+.09*(fbm(vec2(p.x*.7+fi*2.3,t*.04+fi))-.5);
  float d=uv.y-y;
  float c=smoothstep(-.012,.0,d)*exp(-max(d,0.)*(5.+fi*1.5));
  float streak=.45+.55*n(vec2(p.x*32.+fi*13.+t*.25,fi));
  float fold=.6+.4*sin(p.x*4.-t*.12+fi);
  vec3 hue=mix(vec3(.2,1.,.62),vec3(.62,.42,1.),clamp(fi/4.+d*1.6,0.,1.));
  au+=hue*c*streak*fold*(.42-.05*fi);
 }
 col+=au*1.25;
 col+=vec3(.12,.5,.4)*.18*exp(-abs(uv.y-.52-lift)*6.);
 // mountain layers with parallax
 float px=m.x*.03;
 float b1=.40-s*.10+ridge(p.x+px*.4+0.,1.,.07);
 float b2=.30-s*.20+ridge(p.x*1.4+px+4.,7.,.06);
 float b3=.18-s*.32+ridge(p.x*2.1+px*1.8+9.,13.,.05);
 vec3 c1=vec3(.03,.09,.12),c2=vec3(.018,.055,.075),c3=vec3(.008,.025,.035);
 float e1=smoothstep(b1+.002,b1-.002,uv.y);col=mix(col,c1+au*.12,e1);col+=vec3(.5,1.,.8)*.08*exp(-abs(uv.y-b1)*160.)*(1.-e1*.5);
 col+=vec3(.1,.25,.25)*.25*exp(-abs(uv.y-b2-.02)*22.);
 float e2=smoothstep(b2+.002,b2-.002,uv.y);col=mix(col,c2+au*.06,e2);
 col+=vec3(.1,.25,.25)*.2*exp(-abs(uv.y-b3-.02)*20.);
 float e3=smoothstep(b3+.002,b3-.002,uv.y);col=mix(col,c3,e3);
 // vignette + tone
 col*=1.-.35*length(uv-.5);
 col=1.-exp(-col*1.6);
 gl_FragColor=vec4(col,1.);
}
</script>
<script>
const RM=matchMedia('(prefers-reduced-motion: reduce)').matches;
const cv=document.getElementById('sky');let gl=null;try{gl=cv.getContext('webgl',{antialias:false,alpha:false,powerPreference:'low-power'})}catch(e){}
let SP=0,MX=0,TX=0,running=false,raf=0;
if(gl){
 const sh=(ty,src)=>{const o=gl.createShader(ty);gl.shaderSource(o,src);gl.compileShader(o);return o};
 const pr=gl.createProgram();gl.attachShader(pr,sh(gl.VERTEX_SHADER,'attribute vec2 p;void main(){gl_Position=vec4(p,0.,1.);}'));gl.attachShader(pr,sh(gl.FRAGMENT_SHADER,document.getElementById('fs').textContent));gl.linkProgram(pr);gl.useProgram(pr);
 gl.bindBuffer(gl.ARRAY_BUFFER,gl.createBuffer());gl.bufferData(gl.ARRAY_BUFFER,new Float32Array([-1,-1,3,-1,-1,3]),gl.STATIC_DRAW);
 const l=gl.getAttribLocation(pr,'p');gl.enableVertexAttribArray(l);gl.vertexAttribPointer(l,2,gl.FLOAT,false,0,0);
 const U=k=>gl.getUniformLocation(pr,k),ur=U('r'),ut=U('t'),us=U('s'),um=U('m');
 const size=()=>{const d=Math.min(devicePixelRatio||1,1.5)*.75;cv.width=Math.round(innerWidth*d);cv.height=Math.round(innerHeight*d);gl.viewport(0,0,cv.width,cv.height);draw(performance.now())};
 const t0=performance.now()-30000;
 const draw=now=>{const H=document.documentElement.scrollHeight-innerHeight;const tg=H>0?scrollY/H:0;SP+=(tg-SP)*.07;MX+=(TX-MX)*.04;
  gl.uniform2f(ur,cv.width,cv.height);gl.uniform1f(ut,RM?30:(now-t0)/1000);gl.uniform1f(us,SP);gl.uniform2f(um,MX,0);gl.drawArrays(gl.TRIANGLES,0,3)};
 const loop=now=>{if(!running)return;draw(now);raf=requestAnimationFrame(loop)};
 const start=()=>{if(RM||running||document.hidden)return;running=true;raf=requestAnimationFrame(loop)};
 const stop=()=>{running=false;cancelAnimationFrame(raf)};
 document.addEventListener('visibilitychange',()=>document.hidden?stop():start());
 addEventListener('resize',size);size();start();
 if(RM)addEventListener('scroll',()=>{SP=scrollY/Math.max(1,document.documentElement.scrollHeight-innerHeight);draw(0)},{passive:true});
 addEventListener('pointermove',e=>{TX=e.clientX/innerWidth-.5},{passive:true});
}
// reveals
const io=new IntersectionObserver(es=>es.forEach(e=>{if(e.isIntersecting){e.target.classList.add('in');io.unobserve(e.target)}}),{threshold:.15,rootMargin:'0px 0px -5% 0px'});
document.querySelectorAll('.reveal').forEach((el,i)=>{el.style.transitionDelay=(i%3)*100+'ms';io.observe(el)});
// quote words light up with scroll
const q=document.getElementById('q');q.innerHTML=q.textContent.split(' ').map(w=>`<span class="w">${w}</span>`).join(' ');
const ws=[...q.querySelectorAll('.w')];
const lightQuote=()=>{const r=q.getBoundingClientRect(),k=Math.min(1,Math.max(0,(innerHeight*.85-r.top)/(r.height+innerHeight*.4)));const c=Math.round(k*ws.length);ws.forEach((w,i)=>w.classList.toggle('on',i<c))};
if(!RM){addEventListener('scroll',lightQuote,{passive:true});lightQuote()}
document.querySelectorAll('a[href^="#"]').forEach(a=>a.addEventListener('click',e=>{const id=a.getAttribute('href');if(id.length<2)return;const t=document.querySelector(id);if(!t)return;e.preventDefault();t.scrollIntoView({behavior:RM?'auto':'smooth'})}));
</script>
</body>
</html>
```
