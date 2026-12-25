# Kettlehill · Coffee roastery shop (Promptium theme)

> A warm, grainy small-batch roastery site where soft steam curls up from a hand-drawn cup, line illustrations ink themselves in as you scroll, and a roast dial recolors a bean and its flavour notes.

Source: https://promptium-jet.vercel.app/themes/coffee-roastery.md · Live site: https://promptium-jet.vercel.app/themes/coffee-roastery.html

Built-in animations: Canvas steam wisps rising and drifting from the cup; Cup line drawing inks itself in on load; Animated warm film grain; Headline words un-blur and rise; Line illustrations draw in with scroll; Roast dial recolors the bean and swaps flavour notes; Floating bean bob; Origin cards lift and tilt on hover; Nav turns solid after the hero.

Sections: Hero with steaming cup, Roasting story, Roast dial, Origins shop, Subscription call to action.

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
<title>Kettlehill Roasters · Small-batch coffee</title>
<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Young+Serif&family=Work+Sans:wght@300..700&display=swap" rel="stylesheet">
<style>
:root{--cream:#f4eadc;--esp:#24160f;--bean:#5a3522;--ember:#c4622d;--sage:#7d8a6a;--mute:#7a6556;--ease:cubic-bezier(.16,1,.3,1)}
*{box-sizing:border-box}html{background:var(--cream)}
body{margin:0;color:var(--esp);font-family:"Work Sans",system-ui,sans-serif;-webkit-font-smoothing:antialiased;overflow-x:hidden}
a,button{color:inherit;text-decoration:none;font:inherit}
:focus-visible{outline:2px solid var(--ember);outline-offset:4px}
h1,h2,h3,.serif{font-family:"Young Serif",Georgia,serif;font-weight:400}
body::after{content:"";position:fixed;inset:-50%;z-index:60;pointer-events:none;opacity:.09;background:url("data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' width='160' height='160'%3E%3Cfilter id='n'%3E%3CfeTurbulence type='fractalNoise' baseFrequency='.9' numOctaves='3' stitchTiles='stitch'/%3E%3CfeColorMatrix values='0 0 0 0 .2 0 0 0 0 .12 0 0 0 0 .07 0 0 0 1 0'/%3E%3C/filter%3E%3Crect width='100%25' height='100%25' filter='url(%23n)'/%3E%3C/svg%3E");animation:grain 1s steps(6) infinite}
@keyframes grain{0%{transform:translate(0,0)}20%{transform:translate(-3%,2%)}40%{transform:translate(2%,-3%)}60%{transform:translate(-2%,-1%)}80%{transform:translate(3%,3%)}}
nav{position:fixed;top:0;left:0;right:0;z-index:30;display:flex;justify-content:space-between;align-items:center;padding:20px 5vw;color:var(--cream);transition:background .5s,color .5s,padding .5s}
nav.solid{background:#f4eadcee;color:var(--esp);padding:14px 5vw;backdrop-filter:blur(10px);-webkit-backdrop-filter:blur(10px);box-shadow:0 1px 0 #24160f14}
nav b{font-family:"Young Serif",serif;font-size:20px}
nav .l{display:flex;gap:28px;font-size:15px}nav .l a{opacity:.85}nav .l a:hover{opacity:1}
.shop{padding:10px 18px;border-radius:999px;border:1.5px solid currentColor;font-weight:500;font-size:14px;transition:background .3s,color .3s}
.shop:hover{background:var(--ember);border-color:var(--ember);color:var(--cream)}
@media(max-width:720px){nav .l{display:none}}
/* hero */
.hero{position:relative;min-height:100vh;background:radial-gradient(ellipse at 50% 85%,#4a2a19,var(--esp) 62%);color:var(--cream);overflow:hidden;display:grid;place-items:center;text-align:center;padding:16vh 5vw 30vh}
#steam{position:absolute;inset:0;width:100%;height:100%;display:block}
.hero .in{position:relative;z-index:2}
.kick{font-size:13px;letter-spacing:.26em;text-transform:uppercase;color:#e9b38c;opacity:0;animation:fade 1.2s .3s var(--ease) forwards}
.hero h1{margin:20px 0 0;font-size:clamp(52px,9.5vw,150px);line-height:.92;letter-spacing:-.025em}
.hero h1 .w{display:inline-block;opacity:0;filter:blur(10px);transform:translateY(24px);animation:rise 1.6s var(--ease) forwards}
.hero h1 em{font-style:normal;color:#e9b38c}
@keyframes rise{to{opacity:1;filter:none;transform:none}}@keyframes fade{from{opacity:0;transform:translateY(14px)}to{opacity:1;transform:none}}
.hero p{max-width:460px;margin:26px auto 0;font-size:18px;line-height:1.6;color:#f4eadccc;opacity:0;animation:fade 1.2s 1s var(--ease) forwards}
.cup{position:absolute;z-index:1;left:50%;bottom:-2vh;width:min(340px,58vw);translate:-50% 0}
.cup path,.cup ellipse{fill:none;stroke:#e9b38c;stroke-width:2.2;stroke-linecap:round;stroke-dasharray:1;stroke-dashoffset:1;animation:ink 2.4s .4s var(--ease) forwards}
.cup .fill{fill:#2e1b11;stroke:none;animation:none}
@keyframes ink{to{stroke-dashoffset:0}}
/* story with scroll-drawn line art */
.story{padding:22vh 5vw 10vh;max-width:1240px;margin:0 auto}
.lbl{font-size:12px;letter-spacing:.22em;text-transform:uppercase;color:var(--ember)}
.story h2{margin:16px 0 0;font-size:clamp(38px,5.2vw,80px);line-height:1;letter-spacing:-.02em;max-width:14ch}
.chap{display:grid;grid-template-columns:1fr 1fr;gap:6vw;align-items:center;padding:12vh 0;border-bottom:1px solid #24160f1a}
.chap:nth-child(odd) .ill{order:2}
.ill{aspect-ratio:1;max-width:460px;width:100%;justify-self:center}
.ill path,.ill circle,.ill ellipse,.ill rect,.ill line{fill:none;stroke:var(--esp);stroke-width:1.6;stroke-linecap:round;stroke-linejoin:round;stroke-dasharray:1;stroke-dashoffset:var(--o,1)}
.ill .acc{stroke:var(--ember)}
.chap .n{font-family:"Young Serif",serif;font-size:90px;line-height:1;color:#24160f1c}
.chap h3{margin:8px 0 16px;font-size:clamp(28px,3vw,44px);letter-spacing:-.01em}
.chap p{margin:0;font-size:17px;line-height:1.7;color:var(--mute);max-width:44ch}
@media(max-width:820px){.chap{grid-template-columns:1fr}.chap:nth-child(odd) .ill{order:0}}
/* roast dial */
.roast{margin:8vh 5vw;padding:9vh 6vw;border-radius:36px;background:var(--esp);color:var(--cream);display:grid;grid-template-columns:1fr 1fr;gap:6vw;align-items:center}
.roast h2{margin:12px 0 18px;font-size:clamp(34px,4vw,60px);line-height:1.02;letter-spacing:-.02em}
.roast p{color:#f4eadcb3;line-height:1.6;margin:0 0 30px}
.roast label{display:block;font-size:13px;letter-spacing:.14em;text-transform:uppercase;color:#e9b38c;margin-bottom:14px}
input[type=range]{-webkit-appearance:none;appearance:none;width:100%;height:10px;border-radius:999px;background:linear-gradient(90deg,#c9a074,#8a5432,#4a2716,#1c0f09);outline-offset:6px}
input[type=range]::-webkit-slider-thumb{-webkit-appearance:none;width:28px;height:28px;border-radius:50%;background:var(--cream);box-shadow:0 0 0 6px #f4eadc33;cursor:grab}
input[type=range]::-moz-range-thumb{width:28px;height:28px;border:0;border-radius:50%;background:var(--cream);box-shadow:0 0 0 6px #f4eadc33;cursor:grab}
.notes{display:flex;flex-wrap:wrap;gap:8px;margin-top:26px;min-height:40px}
.notes span{padding:8px 14px;border-radius:999px;background:#f4eadc14;box-shadow:inset 0 0 0 1px #f4eadc2a;font-size:14px;animation:fade .6s var(--ease) both}
.beanwrap{display:grid;place-items:center}
.bean{width:min(300px,60vw);aspect-ratio:.72;border-radius:50%;background:radial-gradient(ellipse at 35% 30%,#ffffff40,transparent 40%),var(--bc,#8a5432);box-shadow:inset -20px -30px 60px #0007,0 40px 80px #0006;position:relative;transform:rotate(-18deg);transition:background-color .4s;animation:bob 5s ease-in-out infinite}
.bean::after{content:"";position:absolute;left:47%;top:8%;bottom:8%;width:6%;border-radius:50%;background:#0006;box-shadow:2px 0 0 #ffffff1a;transform:rotate(6deg)}
@keyframes bob{50%{transform:rotate(-12deg) translateY(-12px)}}
@media(max-width:820px){.roast{grid-template-columns:1fr}}
/* origins */
.origins{padding:16vh 5vw}
.og{display:grid;grid-template-columns:repeat(3,1fr);gap:22px;margin-top:6vh}
.o{position:relative;padding:30px;border-radius:26px;background:#fffaf2;box-shadow:0 1px 0 #24160f14,0 20px 50px -30px #24160f55;transition:transform .6s var(--ease),box-shadow .6s;overflow:hidden}
.o:hover{transform:translateY(-8px) rotate(-.6deg);box-shadow:0 1px 0 #24160f14,0 40px 70px -30px #24160f77}
.o .tag{display:inline-block;padding:6px 12px;border-radius:999px;font-size:12px;letter-spacing:.08em;background:#7d8a6a22;color:#4f5a40}
.o h3{margin:18px 0 6px;font-size:30px}
.o .m{color:var(--mute);font-size:15px;margin:0 0 22px}
.o .lvl{display:flex;gap:4px}.o .lvl i{flex:1;height:6px;border-radius:3px;background:#24160f14}.o .lvl i.on{background:var(--ember)}
.o .pr{display:flex;justify-content:space-between;align-items:center;margin-top:26px;font-family:"Young Serif",serif;font-size:24px}
.o .pr a{font-family:"Work Sans",sans-serif;font-size:14px;font-weight:500;padding:10px 16px;border-radius:999px;background:var(--esp);color:var(--cream);transition:background .3s}
.o .pr a:hover{background:var(--ember)}
@media(max-width:900px){.og{grid-template-columns:1fr}}
.reveal{opacity:0;transform:translateY(34px);transition:opacity 1.1s var(--ease),transform 1.1s var(--ease)}.reveal.in{opacity:1;transform:none}
/* subscribe */
.sub{text-align:center;padding:14vh 5vw 18vh}
.sub h2{margin:0 auto;font-size:clamp(44px,7vw,110px);line-height:.95;letter-spacing:-.025em;max-width:12ch}
.sub h2 em{font-style:normal;color:var(--ember)}
.sub p{max-width:420px;margin:24px auto 36px;color:var(--mute);font-size:17px;line-height:1.6}
.big{display:inline-flex;align-items:center;gap:12px;padding:20px 34px;border-radius:999px;background:var(--ember);color:var(--cream);font-weight:600;font-size:17px;transition:transform .5s var(--ease),box-shadow .5s}
.big:hover{transform:translateY(-3px);box-shadow:0 20px 40px -14px #c4622daa}
.big span{transition:transform .5s var(--ease)}.big:hover span{transform:translateX(6px)}
footer{display:flex;justify-content:space-between;flex-wrap:wrap;gap:16px;padding:6vh 5vw;border-top:1px solid #24160f1a;font-size:14px;color:var(--mute)}
@media(prefers-reduced-motion:reduce){*,*::before,*::after{animation-duration:.01ms!important;animation-iteration-count:1!important;animation-delay:0s!important;transition-duration:.01ms!important}.ill path,.ill circle,.ill ellipse,.ill rect,.ill line{stroke-dashoffset:0}}
</style>
</head>
<body>
<nav id="nav" aria-label="Main"><b>Kettlehill</b><div class="l"><a href="#story">Our roast</a><a href="#dial">Roast dial</a><a href="#beans">Beans</a></div><a class="shop" href="#subscribe">Subscribe</a></nav>
<main>
<section class="hero" aria-label="Introduction">
 <canvas id="steam" aria-hidden="true"></canvas>
 <div class="in">
  <div class="kick">Roasted Tuesdays · Shipped Wednesdays</div>
  <h1 id="h1">Slow roasted, <em>poured</em> warm.</h1>
  <p>Small batches of single-origin coffee from a hillside roastery, roasted by hand in a drum older than the building it lives in.</p>
 </div>
 <svg class="cup" viewBox="0 0 340 200" aria-hidden="true">
  <path class="fill" d="M60 60 L280 60 L262 170 Q170 196 78 170 Z"/>
  <ellipse cx="170" cy="60" rx="110" ry="16" pathLength="1"/>
  <path d="M60 60 L78 170 Q170 196 262 170 L280 60" pathLength="1"/>
  <path d="M276 84 Q330 84 322 118 Q314 148 266 140" pathLength="1"/>
  <path d="M20 186 Q170 214 320 186" pathLength="1"/>
 </svg>
</section>
<section class="story" id="story" aria-labelledby="s-h">
 <div class="lbl">How we roast</div>
 <h2 id="s-h" class="reveal">From a red cherry to your morning cup.</h2>
 <div class="chap">
  <svg class="ill" viewBox="0 0 400 400" aria-hidden="true">
   <path pathLength="1" d="M200 380 C196 300 210 220 196 120 C190 80 200 40 210 20"/>
   <path pathLength="1" d="M198 270 C150 250 110 260 70 230 C110 210 160 220 198 260"/>
   <path pathLength="1" d="M200 200 C250 180 290 190 330 160 C290 140 240 150 202 190"/>
   <path pathLength="1" d="M198 130 C160 110 140 80 120 50 C160 60 190 90 198 120"/>
   <circle class="acc" pathLength="1" cx="176" cy="290" r="13"/><circle class="acc" pathLength="1" cx="200" cy="300" r="13"/><circle class="acc" pathLength="1" cx="222" cy="226" r="12"/><circle class="acc" pathLength="1" cx="238" cy="240" r="12"/>
  </svg>
  <div><div class="n">01</div><h3 class="reveal">Picked ripe, by hand</h3><p class="reveal">We buy from six small farms that pick only the reddest cherries, a few at a time, across a long harvest.</p></div>
 </div>
 <div class="chap">
  <svg class="ill" viewBox="0 0 400 400" aria-hidden="true">
   <rect pathLength="1" x="70" y="120" width="230" height="150" rx="74"/>
   <circle pathLength="1" cx="185" cy="195" r="46"/>
   <path class="acc" pathLength="1" d="M185 160 L185 230 M150 195 L220 195 M160 170 L210 220 M210 170 L160 220"/>
   <path pathLength="1" d="M300 170 L350 170 L350 120 L330 100"/>
   <path pathLength="1" d="M110 270 L90 340 M260 270 L280 340 M70 340 L310 340"/>
   <path class="acc" pathLength="1" d="M130 90 C120 70 140 60 130 40 M180 90 C170 70 190 60 180 40 M230 90 C220 70 240 60 230 40"/>
  </svg>
  <div><div class="n">02</div><h3 class="reveal">Roasted in a 1962 drum</h3><p class="reveal">Twelve kilos a batch, turned slowly over a gas flame. We listen for the first crack and pull each roast by ear.</p></div>
 </div>
 <div class="chap">
  <svg class="ill" viewBox="0 0 400 400" aria-hidden="true">
   <path pathLength="1" d="M120 80 L280 80 L220 190 L180 190 Z"/>
   <path pathLength="1" d="M170 190 L230 190 L226 210 L174 210 Z"/>
   <path class="acc" pathLength="1" d="M200 214 L200 250"/>
   <path pathLength="1" d="M130 250 L270 250 L258 350 Q200 368 142 350 Z"/>
   <path pathLength="1" d="M268 270 Q306 272 300 300 Q294 326 262 322"/>
   <path class="acc" pathLength="1" d="M290 40 Q250 30 236 70 L224 100"/>
  </svg>
  <div><div class="n">03</div><h3 class="reveal">Rested, then poured</h3><p class="reveal">Beans rest for four days to let the gas settle. Then they are packed, posted and ready for your kettle.</p></div>
 </div>
</section>
<section class="roast" id="dial" aria-labelledby="r-h">
 <div>
  <div class="lbl" style="color:#e9b38c">Roast dial</div>
  <h2 id="r-h">Find the roast that tastes like your morning.</h2>
  <p>Drag the dial from light to dark and watch the bean and its flavour notes change.</p>
  <label for="rl">Roast level: <output id="rn">Medium</output></label>
  <input id="rl" type="range" min="0" max="100" value="45">
  <div class="notes" id="notes" aria-live="polite"></div>
 </div>
 <div class="beanwrap" aria-hidden="true"><div class="bean" id="bean"></div></div>
</section>
<section class="origins" id="beans" aria-labelledby="o-h">
 <div class="lbl">This month's beans</div>
 <h2 id="o-h" class="reveal" style="margin:14px 0 0;font-size:clamp(38px,5vw,76px);letter-spacing:-.02em">Three origins, roasted fresh.</h2>
 <div class="og">
  <article class="o reveal"><span class="tag">Washed · Light</span><h3>Highland Bloom</h3><p class="m">Jasmine, peach, honey</p><div class="lvl" aria-label="Roast 2 of 5"><i class="on"></i><i class="on"></i><i></i><i></i><i></i></div><div class="pr">$18<a href="#subscribe">Add bag</a></div></article>
  <article class="o reveal"><span class="tag">Natural · Medium</span><h3>Red Terrace</h3><p class="m">Cherry, cocoa, brown sugar</p><div class="lvl" aria-label="Roast 3 of 5"><i class="on"></i><i class="on"></i><i class="on"></i><i></i><i></i></div><div class="pr">$17<a href="#subscribe">Add bag</a></div></article>
  <article class="o reveal"><span class="tag">Honey · Dark</span><h3>Ember Hill</h3><p class="m">Molasses, toasted nut, smoke</p><div class="lvl" aria-label="Roast 4 of 5"><i class="on"></i><i class="on"></i><i class="on"></i><i class="on"></i><i></i></div><div class="pr">$16<a href="#subscribe">Add bag</a></div></article>
 </div>
</section>
<section class="sub" id="subscribe" aria-labelledby="sb-h">
 <h2 id="sb-h" class="reveal">Fresh coffee, <em>every</em> other week.</h2>
 <p class="reveal">Pick a roast, pick a rhythm, and skip or pause whenever you like.</p>
 <a class="big reveal" href="#subscribe">Start a subscription <span aria-hidden="true">→</span></a>
</section>
</main>
<footer><span>Kettlehill Roasters · The Old Mill</span><span>Roastery café open weekends, 8 to 2</span><span>© Kettlehill</span><span><a href="https://promptium-jet.vercel.app/themes.html" style="color:inherit">A Promptium theme</a></span></footer>
<script>
const RM=matchMedia('(prefers-reduced-motion:reduce)').matches;
// ---- headline words ----
const h1=document.getElementById('h1');h1.innerHTML=h1.innerHTML.split(/(<em>.*?<\/em>|\s+)/).map((s,i)=>!s.trim()?s:`<span class="w" style="animation-delay:${.35+i*.07}s">${s}</span>`).join('');
// ---- steam: soft wisps rising from the cup ----
const cv=document.getElementById('steam'),cx=cv.getContext('2d'),hero=document.querySelector('.hero');
let W=0,H=0,D=1,P=[],run=false,raf=0,on=true,lt=0;
function size(){D=Math.min(devicePixelRatio||1,1.5);W=hero.clientWidth||innerWidth;H=hero.clientHeight||innerHeight;cv.width=W*D;cv.height=H*D;if(cx.setTransform)cx.setTransform(D,0,0,D,0,0)}
function spawn(){const cw=Math.min(340,W*.58)*.6;return{x:W/2+(Math.random()-.5)*cw,y:H-Math.min(200,W*.34)*.75,r:8+Math.random()*14,a:0,life:0,max:5+Math.random()*4,s:Math.random()*100,v:22+Math.random()*26}}
function noise(x,y){return Math.sin(x*1.7+Math.sin(y*.9))*.5+Math.sin(y*1.3+x*.6)*.5}
function update(dt,time){
 if(P.length<90&&Math.random()<.9)P.push(spawn());
 for(let i=P.length-1;i>=0;i--){const p=P[i];p.life+=dt;
  if(p.life>=p.max){P.splice(i,1);continue}
  const k=p.life/p.max;p.y-=p.v*dt;p.x+=noise(p.s+time*.4,p.y*.006)*28*dt*(1+k*2);p.r+=dt*(10+k*18)}}
function render(){
 cx.clearRect(0,0,W,H);cx.globalCompositeOperation='lighter';
 for(const p of P){const k=p.life/p.max,al=Math.sin(Math.PI*k)*.07;
  const g=cx.createRadialGradient(p.x,p.y,0,p.x,p.y,p.r);g.addColorStop(0,`rgba(255,236,214,${al})`);g.addColorStop(1,'rgba(255,236,214,0)');
  cx.fillStyle=g;cx.beginPath();cx.arc(p.x,p.y,p.r,0,6.283);cx.fill()}
 cx.globalCompositeOperation='source-over'}
function step(dt,time){update(dt,time);render()}
function loop(t){if(!run)return;const dt=Math.min(.05,(t-(lt||t))/1000);lt=t;step(dt,t/1000);raf=requestAnimationFrame(loop)}
const start=()=>{if(RM||run||document.hidden||!on)return;run=true;lt=0;raf=requestAnimationFrame(loop)},stop=()=>{run=false;cancelAnimationFrame(raf)};
size();addEventListener('resize',size);
if(RM){for(let j=0;j<160;j++)update(.05,j*.05);render()}
// pre-warm so the hero looks full on first frame
else{for(let j=0;j<160;j++)update(.05,j*.05);render()}
start();
document.addEventListener('visibilitychange',()=>document.hidden?stop():start());
new IntersectionObserver(e=>{on=e[0].isIntersecting;on?start():stop()}).observe(hero);
// ---- nav background after hero, scroll-drawn line art ----
const nav=document.getElementById('nav'),ills=[...document.querySelectorAll('.ill')];
function onScroll(){nav.classList.toggle('solid',scrollY>innerHeight*.7);
 if(RM)return;ills.forEach(s=>{const r=s.getBoundingClientRect(),k=Math.min(1,Math.max(0,(innerHeight-r.top)/(innerHeight*.5+r.height*.6)));s.style.setProperty('--o',(1-k).toFixed(3))})}
addEventListener('scroll',onScroll,{passive:true});onScroll();
// ---- roast dial ----
const rl=document.getElementById('rl'),rn=document.getElementById('rn'),notes=document.getElementById('notes'),bean=document.getElementById('bean');
const STOPS=[[0,[201,160,116],'Light',['Jasmine','Lemon peel','Black tea']],[35,[138,84,50],'Medium',['Cherry','Milk chocolate','Caramel']],[70,[74,39,22],'Medium dark',['Cocoa','Toasted almond','Brown sugar']],[100,[28,15,9],'Dark',['Molasses','Smoke','Dark chocolate']]];
let lastName='';
function dial(){const v=+rl.value;let a=STOPS[0],b=STOPS[1];for(let i=0;i<STOPS.length-1;i++)if(v>=STOPS[i][0]&&v<=STOPS[i+1][0]){a=STOPS[i];b=STOPS[i+1]}
 const k=(v-a[0])/((b[0]-a[0])||1),c=a[1].map((x,i)=>Math.round(x+(b[1][i]-x)*k));bean.style.setProperty('--bc',`rgb(${c})`);
 const pick=k<.5?a:b;if(pick[2]!==lastName){lastName=pick[2];rn.textContent=pick[2];notes.innerHTML=pick[3].map((n,i)=>`<span style="animation-delay:${i*80}ms">${n}</span>`).join('')}}
rl.addEventListener('input',dial);dial();
// ---- reveals ----
const io=new IntersectionObserver(es=>es.forEach(e=>{if(e.isIntersecting){e.target.classList.add('in');io.unobserve(e.target)}}),{threshold:.2});
document.querySelectorAll('.reveal').forEach((el,i)=>{el.style.transitionDelay=(i%3)*110+'ms';io.observe(el)});
document.querySelectorAll('a[href^="#"]').forEach(a=>a.addEventListener('click',e=>{const id=a.getAttribute('href');if(id.length<2)return;const t=document.querySelector(id);if(!t)return;e.preventDefault();t.scrollIntoView({behavior:RM?'auto':'smooth'})}));
</script>
</body>
</html>
```
