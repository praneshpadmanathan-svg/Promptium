# Morrow Kell · Architecture studio portfolio (Promptium theme)

> An editorial architecture studio site that opens on a live facade: fins and floor slabs cast shadows from a sun that crosses the day as you scroll, followed by a pinned horizontal project gallery with curtain reveals.

Source: https://promptium-jet.vercel.app/themes/architecture-studio.md · Live site: https://promptium-jet.vercel.app/themes/architecture-studio.html

Built-in animations: Canvas facade with fins and slabs casting moving shadows; Sun clock and azimuth tied to time and scroll; Page-load curtain lift; Headline lines rise in; Statement words darken as you scroll; Pinned horizontal project scroll with counter; Curtain wipes reveal each project; Process rules draw across the page; Counting studio numbers.

Sections: Hero facade, Studio statement, Horizontal project gallery, Process, Studio numbers, Contact.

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
<title>Morrow Kell · Architecture studio</title>
<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Newsreader:ital,opsz,wght@0,6..72,300..700;1,6..72,300..700&family=Archivo:wght@300..700&display=swap" rel="stylesheet">
<style>
:root{--bg:#ebe6dd;--ink:#191816;--mute:#6d675e;--line:#19181622;--clay:#b4532a;--ease:cubic-bezier(.77,0,.18,1);--soft:cubic-bezier(.16,1,.3,1)}
*{box-sizing:border-box}html{background:var(--bg)}
body{margin:0;color:var(--ink);font-family:Archivo,system-ui,sans-serif;-webkit-font-smoothing:antialiased;overflow-x:hidden}
a{color:inherit;text-decoration:none}
.serif{font-family:Newsreader,Georgia,serif}
:focus-visible{outline:2px solid var(--clay);outline-offset:4px}
header{position:fixed;inset:0 0 auto;z-index:30;display:flex;justify-content:space-between;align-items:center;padding:22px 4vw;mix-blend-mode:difference;color:#ebe6dd}
header b{font-weight:600;letter-spacing:.02em;font-size:15px}
header nav{display:flex;gap:30px;font-size:13px;letter-spacing:.06em;text-transform:uppercase}
header nav a{position:relative}header nav a::after{content:"";position:absolute;left:0;right:0;bottom:-4px;height:1px;background:currentColor;transform:scaleX(0);transform-origin:right;transition:transform .6s var(--soft)}
header nav a:hover::after,header nav a:focus-visible::after{transform:scaleX(1);transform-origin:left}
@media(max-width:700px){header nav a:not(:last-child){display:none}}
/* hero facade */
.hero{position:relative;height:100vh;min-height:620px;overflow:hidden;background:#d9d2c6}
#fa{position:absolute;inset:0;width:100%;height:100%;display:block}
.hero .txt{position:absolute;left:4vw;right:4vw;bottom:7vh;display:grid;grid-template-columns:1fr auto;align-items:end;gap:40px}
.hero h1{margin:0;font-family:Newsreader,serif;font-weight:300;font-size:clamp(56px,10.5vw,168px);line-height:.86;letter-spacing:-.04em;color:#f6f2ea;text-shadow:0 2px 40px #0004}
.hero h1 .l{display:block;overflow:hidden}.hero h1 .l span{display:block;transform:translateY(102%);animation:up 1.5s var(--ease) forwards}
.hero h1 .l:nth-child(2) span{animation-delay:.12s}
.hero h1 i{font-weight:300}
.sun{color:#f6f2ea;font-size:12px;letter-spacing:.14em;text-transform:uppercase;text-align:right;line-height:1.9;opacity:0;animation:fade 1.2s .8s var(--soft) forwards}
.sun output{display:block;font-family:Newsreader,serif;font-size:42px;letter-spacing:-.02em;text-transform:none}
@media(max-width:700px){.hero .txt{grid-template-columns:1fr}.sun{text-align:left}}
@keyframes up{to{transform:none}}@keyframes fade{from{opacity:0;transform:translateY(14px)}to{opacity:1;transform:none}}
/* statement */
.wrap{padding:0 4vw}
.state{padding:22vh 4vw 18vh;display:grid;grid-template-columns:1fr 3fr;gap:4vw}
.lbl{font-size:12px;letter-spacing:.16em;text-transform:uppercase;color:var(--mute)}
.state p{margin:0;font-family:Newsreader,serif;font-weight:300;font-size:clamp(30px,3.9vw,60px);line-height:1.12;letter-spacing:-.02em}
.state p .w{color:#19181633;transition:color .5s}.state p .w.on{color:var(--ink)}
.state p em{font-style:italic;color:var(--clay)}
@media(max-width:800px){.state{grid-template-columns:1fr}}
/* horizontal projects */
.hs{position:relative;height:420vh}
.hs .pin{position:sticky;top:0;height:100vh;overflow:hidden;display:flex;flex-direction:column;justify-content:center}
.hs .head{display:flex;justify-content:space-between;align-items:baseline;padding:0 4vw 4vh}
.hs h2{margin:0;font-family:Newsreader,serif;font-weight:300;font-size:clamp(40px,5vw,78px);letter-spacing:-.03em}
.count{font-size:13px;letter-spacing:.12em;color:var(--mute)}.count b{color:var(--ink);font-weight:500}
.track{display:flex;gap:3vw;padding:0 4vw;will-change:transform}
.pj{flex:0 0 auto;width:min(58vw,760px)}
.pj:nth-child(even){width:min(40vw,520px);margin-top:9vh}
.ph{position:relative;aspect-ratio:4/3;overflow:hidden}
.pj:nth-child(even) .ph{aspect-ratio:3/4}
.ph .art{position:absolute;inset:-6%;transition:transform 1.6s var(--soft)}
.pj:hover .art,.pj:focus-within .art{transform:scale(1.04)}
.ph::after{content:"";position:absolute;inset:0;background:var(--ink);transform-origin:right;transition:transform 1.3s var(--ease)}
.pj.in .ph::after{transform:scaleX(0)}
.meta{display:flex;justify-content:space-between;gap:20px;margin-top:16px;font-size:14px}
.meta h3{margin:0;font-family:Newsreader,serif;font-weight:400;font-size:26px;letter-spacing:-.01em}
.meta span{color:var(--mute)}
.a1{background:linear-gradient(180deg,#c9c1b3 0 55%,#8f8a80 55% 56%,#a39c90 56%),#c9c1b3}
.a1::before{content:"";position:absolute;left:18%;right:22%;top:22%;bottom:44%;background:repeating-linear-gradient(90deg,#efe9df 0 6%,#5b564e 6% 7.5%);box-shadow:30px 30px 0 -6px #00000022}
.a1::after{content:"";position:absolute;left:10%;right:10%;top:56%;height:3%;background:#2d2a26}
.a2{background:radial-gradient(circle at 70% 20%,#f4dcc0,transparent 40%),linear-gradient(160deg,#b4532a,#6e2c14)}
.a2::before{content:"";position:absolute;left:20%;right:20%;top:15%;bottom:0;border-radius:50% 50% 0 0/30% 30% 0 0;background:linear-gradient(90deg,#e7cfb5,#c89a74 60%,#8c5537)}
.a2::after{content:"";position:absolute;left:42%;width:16%;top:55%;bottom:0;border-radius:50% 50% 0 0/20% 20% 0 0;background:#3a1a0c}
.a3{background:linear-gradient(#9fb0b3,#dfe3dc 70%)}
.a3::before{content:"";position:absolute;inset:30% 8% 0;background:repeating-linear-gradient(0deg,#2d3536 0 2px,transparent 2px 13%),linear-gradient(90deg,#5d6d70,#c2ccc9 50%,#5d6d70)}
.a3::after{content:"";position:absolute;inset:20% 30% 70% 8%;background:#2d3536}
.a4{background:linear-gradient(115deg,#efe9df 0 48%,#c9c1b3 48% 70%,#a8a092 70%)}
.a4::before{content:"";position:absolute;left:12%;top:18%;width:50%;height:64%;background:#1d1c1a;clip-path:polygon(0 0,100% 18%,100% 100%,0 100%)}
.a4::after{content:"";position:absolute;left:24%;top:42%;width:16%;height:40%;background:#d8a15d;box-shadow:0 0 60px #d8a15d}
.a5{background:radial-gradient(ellipse at 50% 110%,#556b4f,transparent 60%),linear-gradient(#d7d0c3,#bfb6a6)}
.a5::before{content:"";position:absolute;left:6%;right:6%;bottom:22%;height:28%;background:repeating-linear-gradient(90deg,#efe9df 0 9%,#191816 9% 10%);box-shadow:0 18px 0 #19181640}
.a5::after{content:"";position:absolute;left:0;right:0;bottom:0;height:22%;background:linear-gradient(#7b8a72,#43503e)}
/* process */
.proc{padding:20vh 4vw}
.proc h2{margin:0 0 8vh;font-family:Newsreader,serif;font-weight:300;font-size:clamp(40px,5vw,78px);letter-spacing:-.03em;max-width:12ch}
.step{position:relative;display:grid;grid-template-columns:120px 1fr 1.4fr;gap:4vw;padding:42px 0;align-items:start}
.step::before{content:"";position:absolute;left:0;right:0;top:0;height:1px;background:var(--ink);transform:scaleX(0);transform-origin:left;transition:transform 1.4s var(--ease)}
.step.in::before{transform:none}
.step .n{font-family:Newsreader,serif;font-size:20px;color:var(--clay)}
.step h3{margin:0;font-family:Newsreader,serif;font-weight:400;font-size:clamp(26px,2.6vw,38px);letter-spacing:-.01em}
.step p{margin:0;color:var(--mute);line-height:1.6;font-size:16px;max-width:52ch}
.reveal{opacity:0;transform:translateY(30px);transition:opacity 1.1s var(--soft),transform 1.1s var(--soft)}.reveal.in{opacity:1;transform:none}
@media(max-width:800px){.step{grid-template-columns:1fr;gap:12px}}
/* numbers */
.nums{display:grid;grid-template-columns:repeat(4,1fr);border-top:1px solid var(--line);margin:0 4vw}
.nums div{padding:40px 24px 40px 0;border-right:1px solid var(--line)}.nums div:last-child{border:0}
.nums b{display:block;font-family:Newsreader,serif;font-weight:300;font-size:clamp(48px,6vw,96px);letter-spacing:-.04em;line-height:1}
.nums span{font-size:13px;color:var(--mute);letter-spacing:.04em}
@media(max-width:800px){.nums{grid-template-columns:1fr 1fr}.nums div:nth-child(2){border:0}}
/* contact */
.contact{position:relative;margin-top:20vh;background:var(--ink);color:#ebe6dd;padding:20vh 4vw 6vh;overflow:hidden}
.contact .big{display:block;font-family:Newsreader,serif;font-weight:300;font-size:clamp(54px,11vw,190px);line-height:.9;letter-spacing:-.045em}
.contact .big i{color:#d98a5f}
.contact .big .u{position:relative;display:inline-block}
.contact .big .u::after{content:"";position:absolute;left:0;right:0;bottom:.06em;height:.04em;background:currentColor;transform:scaleX(.18);transform-origin:left;transition:transform 1s var(--ease)}
.contact a.big:hover .u::after,.contact a.big:focus-visible .u::after{transform:none}
.foot{display:flex;justify-content:space-between;flex-wrap:wrap;gap:20px;margin-top:16vh;font-size:13px;color:#ebe6dd99;border-top:1px solid #ebe6dd22;padding-top:24px}
.curtain{position:fixed;inset:0;z-index:50;background:var(--ink);transform-origin:top;animation:lift 1.3s .15s var(--ease) forwards;pointer-events:none}
@keyframes lift{to{transform:scaleY(0)}}
@media(prefers-reduced-motion:reduce){*,*::before,*::after{animation-duration:.01ms!important;animation-delay:0s!important;transition-duration:.01ms!important}}
</style>
</head>
<body>
<div class="curtain" aria-hidden="true"></div>
<header><b>Morrow Kell</b><nav aria-label="Main"><a href="#work">Work</a><a href="#process">Process</a><a href="#contact">Contact</a></nav></header>
<main>
<section class="hero" aria-label="Introduction">
 <canvas id="fa" aria-hidden="true"></canvas>
 <div class="txt">
  <h1><span class="l"><span>We draw with</span></span><span class="l"><span><i>light &amp; shadow.</i></span></span></h1>
  <div class="sun" aria-live="off">Sun on the facade<output id="clk">07:40</output><span id="az">Azimuth 104°</span></div>
 </div>
</section>
<section class="state" aria-labelledby="st-l">
 <div class="lbl" id="st-l">(01) Studio</div>
 <p id="say">Morrow Kell is a studio of nineteen architects working between the coast and the city. We make quiet buildings that change with the hour, where a single wall can hold the whole <em>day</em> in its shadows.</p>
</section>
<section class="hs" id="work" aria-labelledby="w-h">
 <div class="pin">
  <div class="head"><h2 id="w-h">Selected work</h2><div class="count"><b id="cur">01</b> / 05</div></div>
  <div class="track" id="track">
   <article class="pj"><a href="#contact" aria-label="Fold House, enquire"><div class="ph"><div class="art a1"></div></div></a><div class="meta"><h3>Fold House</h3><span>Coastal residence · 2025</span></div></article>
   <article class="pj"><a href="#contact" aria-label="The Kiln Library, enquire"><div class="ph"><div class="art a2"></div></div></a><div class="meta"><h3>The Kiln Library</h3><span>Civic · 2024</span></div></article>
   <article class="pj"><a href="#contact" aria-label="Halden Baths, enquire"><div class="ph"><div class="art a3"></div></div></a><div class="meta"><h3>Halden Baths</h3><span>Public baths · 2024</span></div></article>
   <article class="pj"><a href="#contact" aria-label="Lantern Chapel, enquire"><div class="ph"><div class="art a4"></div></div></a><div class="meta"><h3>Lantern Chapel</h3><span>Sacred · 2023</span></div></article>
   <article class="pj"><a href="#contact" aria-label="Meadow Row, enquire"><div class="ph"><div class="art a5"></div></div></a><div class="meta"><h3>Meadow Row</h3><span>Housing · 2022</span></div></article>
  </div>
 </div>
</section>
<section class="proc" id="process" aria-labelledby="p-h">
 <div class="lbl">(03) Process</div>
 <h2 id="p-h" class="reveal">Four slow steps to a calm building.</h2>
 <div class="step"><div class="n">i.</div><h3 class="reveal">Walk the site</h3><p class="reveal">We spend a full day on the land, from first light to dusk, and track where the sun lands every hour.</p></div>
 <div class="step"><div class="n">ii.</div><h3 class="reveal">Model the light</h3><p class="reveal">Clay and card models go under a sun lamp before any drawing is made. Shadow decides the plan.</p></div>
 <div class="step"><div class="n">iii.</div><h3 class="reveal">Choose few materials</h3><p class="reveal">Three materials at most, chosen to age well and to hold warmth: lime, timber and fired brick.</p></div>
 <div class="step"><div class="n">iv.</div><h3 class="reveal">Build with people nearby</h3><p class="reveal">We work with makers within a day's drive, and we stay on site until the last stone is set.</p></div>
</section>
<section class="nums reveal" aria-label="Studio in numbers">
 <div><b data-n="19">0</b><span>Architects</span></div>
 <div><b data-n="64">0</b><span>Buildings completed</span></div>
 <div><b data-n="12">0</b><span>Years of practice</span></div>
 <div><b data-n="3">0</b><span>Materials per project</span></div>
</section>
<section class="contact" id="contact" aria-labelledby="c-h">
 <div class="lbl" style="color:#ebe6dd88" id="c-h">(05) Start a project</div>
 <a class="big" href="#contact">Let's build <i>something</i><br><span class="u">quiet.</span></a>
 <div class="foot"><span>Studio 4, Harbour Yard</span><span>Open Monday to Friday, 9 to 6</span><span>© Morrow Kell</span><span><a href="https://promptium-jet.vercel.app/themes.html" style="color:inherit">A Promptium theme</a></span></div>
</section>
</main>
<script>
const RM=matchMedia('(prefers-reduced-motion:reduce)').matches;
// ---- facade: fins and floor slabs cast shadows from a sun that moves through the day ----
const cv=document.getElementById('fa'),cx=cv.getContext('2d');
let W=0,H=0,D=1,heroOn=true,raf=0,run=false,T=0,last=0;
const clk=document.getElementById('clk'),az=document.getElementById('az');
function size(){D=Math.min(devicePixelRatio||1,1.75);W=cv.clientWidth||innerWidth;H=cv.clientHeight||innerHeight;cv.width=W*D;cv.height=H*D;if(cx.setTransform)cx.setTransform(D,0,0,D,0,0)}
function mix(a,b,k){return a.map((v,i)=>Math.round(v+(b[i]-v)*k))}
function rgb(c,a){return a==null?`rgb(${c[0]},${c[1]},${c[2]})`:`rgba(${c[0]},${c[1]},${c[2]},${a})`}
function draw(){
 const p=Math.min(1,Math.max(0,scrollY/(H*0.9||1)));
 const day=((RM?.25:(T*.018)%1)*.5+p*.5)%1; // 0 morning, 1 evening
 const ang=-1.15+day*2.3; // sun azimuth relative to facade normal
 const elev=.35+Math.sin(day*Math.PI)*.6;
 const warm=Math.abs(day-.5)*2; // warmer at the ends of the day
 const wall=mix([226,219,206],[232,196,160],warm*.75),shade=mix([120,112,104],[92,72,70],warm);
 cx.fillStyle=rgb(wall);cx.fillRect(0,0,W,H);
 const g=cx.createLinearGradient(ang>0?0:W,0,ang>0?W:0,H);g.addColorStop(0,'rgba(255,248,235,.35)');g.addColorStop(1,'rgba(40,30,25,.18)');cx.fillStyle=g;cx.fillRect(0,0,W,H);
 const cols=Math.max(7,Math.round(W/120)),cw=W/cols,fw=Math.max(10,cw*.12),depth=cw*.9;
 const rows=Math.max(4,Math.round(H/170)),rh=H/rows,sh=Math.max(8,rh*.07);
 const sx=Math.tan(ang)*depth,sy=depth/Math.tan(elev)*.35;
 // windows
 for(let r=0;r<rows;r++)for(let c=0;c<cols;c++){
  const x=c*cw+fw,y=r*rh+sh,w=cw-fw,h=rh-sh;
  const lit=((c*7+r*3)%5===0);
  const wg=cx.createLinearGradient(x,y,x+w,y+h);
  wg.addColorStop(0,lit?'rgba(242,190,120,.95)':'rgba(70,74,74,.9)');wg.addColorStop(Math.min(1,Math.max(0,.5+ang*.3)),lit?'rgba(214,140,80,.9)':'rgba(140,150,150,.8)');wg.addColorStop(1,lit?'rgba(160,90,50,.9)':'rgba(45,48,48,.95)');
  cx.fillStyle=wg;cx.fillRect(x+w*.08,y+h*.12,w*.84,h*.76);
 }
 // slab shadows (down) and fin shadows (sideways)
 cx.fillStyle=rgb(shade,.55);
 for(let r=0;r<rows;r++){const y=r*rh+sh;cx.fillRect(0,y,W,Math.min(rh-sh,sy))}
 for(let c=0;c<=cols;c++){const x=c*cw;cx.beginPath();
  if(sx>=0){cx.moveTo(x+fw,0);cx.lineTo(x+fw+sx,sy*.4);cx.lineTo(x+fw+sx,H);cx.lineTo(x+fw,H)}else{cx.moveTo(x,0);cx.lineTo(x+sx,sy*.4);cx.lineTo(x+sx,H);cx.lineTo(x,H)}
  cx.closePath();cx.fill()}
 // fins and slabs themselves
 for(let r=0;r<rows;r++){const y=r*rh;const sg=cx.createLinearGradient(0,y,0,y+sh);sg.addColorStop(0,rgb(mix(wall,[255,255,255],.3)));sg.addColorStop(1,rgb(mix(wall,shade,.35)));cx.fillStyle=sg;cx.fillRect(0,y,W,sh)}
 for(let c=0;c<=cols;c++){const x=c*cw;const fg=cx.createLinearGradient(x,0,x+fw,0);
  fg.addColorStop(0,rgb(ang>0?mix(wall,[255,250,240],.35):mix(wall,shade,.5)));fg.addColorStop(1,rgb(ang>0?mix(wall,shade,.5):mix(wall,[255,250,240],.35)));cx.fillStyle=fg;cx.fillRect(x,0,fw,H)}
 // atmospheric fade at the bottom for legible type
 const bg=cx.createLinearGradient(0,H*.45,0,H);bg.addColorStop(0,'rgba(25,24,22,0)');bg.addColorStop(1,'rgba(25,24,22,.62)');cx.fillStyle=bg;cx.fillRect(0,0,W,H);
 const mins=Math.round(6*60+day*13*60),hh=String(Math.floor(mins/60)).padStart(2,'0'),mm=String(mins%60).padStart(2,'0');
 clk.textContent=hh+':'+mm;az.textContent='Azimuth '+Math.round(90+day*180)+'°';
}
function loop(t){if(!run)return;T+=(t-(last||t))/1000;last=t;draw();raf=requestAnimationFrame(loop)}
function start(){if(RM||run||document.hidden||!heroOn)return;run=true;last=0;raf=requestAnimationFrame(loop)}
function stop(){run=false;cancelAnimationFrame(raf)}
size();draw();start();
addEventListener('resize',()=>{size();draw()});
document.addEventListener('visibilitychange',()=>document.hidden?stop():start());
new IntersectionObserver(e=>{heroOn=e[0].isIntersecting;heroOn?start():stop()}).observe(document.querySelector('.hero'));
// ---- statement words light up with scroll ----
const say=document.getElementById('say');
say.innerHTML=say.innerHTML.split(/(<em>.*?<\/em>|\s+)/).map(s=>!s.trim()?s:`<span class="w">${s}</span>`).join('');
const words=[...say.querySelectorAll('.w')];
// ---- horizontal project track ----
const hs=document.querySelector('.hs'),track=document.getElementById('track'),cur=document.getElementById('cur'),pjs=[...track.children];
function onScroll(){
 const r=say.getBoundingClientRect(),k=Math.min(1,Math.max(0,(innerHeight*.85-r.top)/(r.height+innerHeight*.35)));
 const lit=Math.round(k*words.length);words.forEach((w,i)=>w.classList.toggle('on',i<lit));
 const hr=hs.getBoundingClientRect(),span=hs.offsetHeight-innerHeight,q=Math.min(1,Math.max(0,-hr.top/(span||1)));
 const max=Math.max(0,track.scrollWidth-innerWidth);track.style.transform=`translate3d(${-q*max}px,0,0)`;
 cur.textContent=String(Math.min(pjs.length,1+Math.floor(q*pjs.length*.999))).padStart(2,'0');
 pjs.forEach(p=>{const b=p.getBoundingClientRect();if(b.left<innerWidth*.92)p.classList.add('in')});
 if(RM||!run)draw();
}
addEventListener('scroll',onScroll,{passive:true});addEventListener('resize',onScroll);onScroll();
// ---- reveals and counters ----
const io=new IntersectionObserver(es=>es.forEach(e=>{if(!e.isIntersecting)return;const el=e.target;el.classList.add('in');io.unobserve(el);
 el.querySelectorAll('[data-n]').forEach(b=>{const to=+b.dataset.n,t0=performance.now();(function s(t){const k=RM?1:Math.min(1,(t-t0)/1600),v=Math.round(to*(1-Math.pow(1-k,3)));b.textContent=v;if(k<1)requestAnimationFrame(s)})(t0)})}),{threshold:.25});
document.querySelectorAll('.reveal,.step').forEach((el,i)=>{if(el.classList.contains('reveal'))el.style.transitionDelay=(i%3)*120+'ms';io.observe(el)});
document.querySelectorAll('a[href^="#"]').forEach(a=>a.addEventListener('click',e=>{const id=a.getAttribute('href');if(id.length<2)return;const t=document.querySelector(id);if(!t)return;e.preventDefault();t.scrollIntoView({behavior:RM?'auto':'smooth'})}));
</script>
</body>
</html>
```
