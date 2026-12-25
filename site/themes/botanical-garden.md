# Thornwick · Botanical garden site (Promptium theme)

> A botanic garden site that scrolls through the year: the whole palette shifts from spring blush to summer gold, autumn rust and winter frost, while vines grow down the page edges and petals, leaves or snow fall to match.

Source: https://promptium-jet.vercel.app/themes/botanical-garden.md · Live site: https://promptium-jet.vercel.app/themes/botanical-garden.html

Built-in animations: Scroll moves through four seasons and blends the whole palette; Canvas petals, leaves and snow that change with the season; Vines grow down both page edges as you scroll; Leaves and buds pop open along the vines; Sprout draws itself in the hero; Season illustrations draw and bloom on entry; Organic blob frames that reshape on hover; Headline lines rise in; Season indicator in the nav.

Sections: Hero, Four seasons, Glasshouses, Visit and hours, Footer.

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
<title>Thornwick Botanic Garden · Four seasons</title>
<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Libre+Caslon+Display&family=Libre+Caslon+Text:ital@0;1&family=Figtree:wght@300..700&display=swap" rel="stylesheet">
<style>
:root{--bg:#f6ede8;--ink:#23301f;--acc:#d9708a;--leaf:#6f9a4f;--card:#fffaf6;--ease:cubic-bezier(.16,1,.3,1)}
*{box-sizing:border-box}
html{background:var(--bg)}
body{margin:0;color:var(--ink);background:var(--bg);font-family:Figtree,system-ui,sans-serif;-webkit-font-smoothing:antialiased;overflow-x:hidden}
a{color:inherit;text-decoration:none}
:focus-visible{outline:2px solid var(--acc);outline-offset:4px}
.dsp{font-family:"Libre Caslon Display",Georgia,serif;font-weight:400}
#pet{position:fixed;inset:0;width:100%;height:100%;display:block;z-index:3;pointer-events:none}
.vines{position:absolute;top:0;left:0;width:100%;pointer-events:none;z-index:1;overflow:visible}
.vines path{fill:none;stroke:var(--leaf);stroke-width:2.2;stroke-linecap:round;stroke-dasharray:1;stroke-dashoffset:var(--g,1)}
.vines .lf{fill:var(--leaf);transform-box:fill-box;transform-origin:0 50%;transform:scale(0);transition:transform .9s var(--ease),fill .6s}
.vines .lf.on{transform:scale(1)}
.vines .bl{fill:var(--acc);transform-box:fill-box;transform-origin:center;transform:scale(0);transition:transform 1.1s var(--ease),fill .6s}
.vines .bl.on{transform:scale(1)}
nav{position:fixed;top:0;left:0;right:0;z-index:20;display:flex;justify-content:space-between;align-items:center;padding:16px 5vw;background:color-mix(in srgb,var(--bg) 82%,transparent);backdrop-filter:blur(14px);-webkit-backdrop-filter:blur(14px)}
nav b{font-family:"Libre Caslon Display",serif;font-weight:400;font-size:22px}
nav .l{display:flex;gap:26px;font-size:14px}
nav .l a{opacity:.8}nav .l a:hover{opacity:1}
.pill{padding:10px 18px;border-radius:999px;background:var(--ink);color:var(--bg);font-weight:600;font-size:14px;transition:background .6s,color .6s,transform .4s var(--ease)}
.pill:hover{transform:translateY(-2px)}
.sea{display:flex;gap:6px;font-size:12px;letter-spacing:.1em;text-transform:uppercase}
.sea span{opacity:.35;transition:opacity .4s}.sea span.on{opacity:1;font-weight:700}
@media(max-width:760px){nav .l,.sea{display:none}}
main{position:relative;z-index:2}
/* hero */
.hero{min-height:100vh;display:grid;place-items:center;text-align:center;padding:16vh 6vw}
.kick{font-size:13px;letter-spacing:.28em;text-transform:uppercase;color:var(--acc);transition:color .6s;opacity:0;animation:fade 1.2s .3s var(--ease) forwards}
.hero h1{margin:18px 0 0;font-family:"Libre Caslon Display",serif;font-weight:400;font-size:clamp(58px,11vw,180px);line-height:.9;letter-spacing:-.02em}
.hero h1 .l{display:block;overflow:hidden}.hero h1 .l>span{display:block;transform:translateY(105%);animation:up 1.6s var(--ease) forwards}
.hero h1 .l:nth-child(2)>span{animation-delay:.15s}
.hero h1 em{font-family:"Libre Caslon Text",serif;font-style:italic;color:var(--acc);transition:color .6s}
.hero p{max-width:480px;margin:28px auto 0;font-size:18px;line-height:1.65;opacity:0;animation:fade 1.2s .9s var(--ease) forwards}
.sprout{width:70px;height:120px;margin:40px auto 0;display:block}
.sprout path{fill:none;stroke:var(--leaf);stroke-width:2;stroke-linecap:round;stroke-dasharray:1;stroke-dashoffset:1;animation:draw 2.2s 1s var(--ease) forwards}
.sprout .lf2{fill:var(--leaf);stroke:none;transform-box:fill-box;transform-origin:bottom center;transform:scale(0);animation:pop 1s 2.2s var(--ease) forwards}
@keyframes up{to{transform:none}}@keyframes fade{from{opacity:0;transform:translateY(14px)}to{opacity:1;transform:none}}@keyframes draw{to{stroke-dashoffset:0}}@keyframes pop{to{transform:scale(1)}}
/* seasons */
.season{min-height:110vh;display:grid;grid-template-columns:1fr 1fr;gap:6vw;align-items:center;padding:12vh 8vw}
.season:nth-of-type(odd) .vis{order:2}
.num{font-family:"Libre Caslon Display",serif;font-size:clamp(90px,12vw,200px);line-height:.8;color:var(--acc);opacity:.25;transition:color .6s}
.season h2{margin:8px 0 18px;font-family:"Libre Caslon Display",serif;font-weight:400;font-size:clamp(44px,6vw,96px);line-height:.95;letter-spacing:-.01em}
.season p{margin:0 0 26px;font-size:17px;line-height:1.7;max-width:44ch;opacity:.85}
.bloom{display:flex;flex-wrap:wrap;gap:8px}
.bloom span{padding:8px 14px;border-radius:999px;background:var(--card);box-shadow:inset 0 0 0 1px #0000000f;font-size:14px;transition:background .6s}
.vis{position:relative;aspect-ratio:1;max-width:520px;width:100%;justify-self:center;border-radius:50% 50% 46% 54%/56% 44% 56% 44%;background:var(--card);box-shadow:0 40px 80px -50px #0005;overflow:hidden;transition:background .6s,border-radius 2s var(--ease)}
.season:hover .vis{border-radius:46% 54% 50% 50%/44% 56% 44% 56%}
.vis svg{position:absolute;inset:0;width:100%;height:100%}
.vis .st{fill:none;stroke:var(--ink);stroke-width:1.4;stroke-linecap:round;stroke-dasharray:1;stroke-dashoffset:1;transition:stroke-dashoffset 2.2s var(--ease)}
.vis .pf{fill:var(--acc);opacity:.85;transform-box:fill-box;transform-origin:center;transform:scale(0) rotate(-40deg);transition:transform 1.2s var(--ease),fill .6s}
.vis .lv{fill:var(--leaf);transform-box:fill-box;transform-origin:center;transform:scale(0);transition:transform 1.2s var(--ease),fill .6s}
.season.in .vis .st{stroke-dashoffset:0}.season.in .vis .pf,.season.in .vis .lv{transform:none}
@media(max-width:820px){.season{grid-template-columns:1fr}.season:nth-of-type(odd) .vis{order:0}}
/* glasshouses */
.glass{padding:16vh 8vw}
.glass h2{margin:0;font-family:"Libre Caslon Display",serif;font-weight:400;font-size:clamp(40px,5.5vw,84px);letter-spacing:-.01em}
.gg{display:grid;grid-template-columns:repeat(3,1fr);gap:22px;margin-top:7vh}
.gh{position:relative;padding:0 0 26px;border-radius:200px 200px 24px 24px;background:var(--card);overflow:hidden;box-shadow:0 30px 60px -44px #0006;transition:transform .7s var(--ease),background .6s}
.gh:hover{transform:translateY(-10px)}
.gh .dome{height:220px;background:repeating-linear-gradient(90deg,transparent 0 38px,#ffffff66 38px 40px),radial-gradient(ellipse at 50% 120%,var(--leaf),transparent 70%),linear-gradient(var(--bg),var(--card));transition:background .6s}
.gh h3{margin:22px 26px 6px;font-family:"Libre Caslon Display",serif;font-weight:400;font-size:30px}
.gh p{margin:0 26px;font-size:15px;line-height:1.6;opacity:.8}
.gh .t{display:block;margin:16px 26px 0;font-size:13px;color:var(--acc);font-weight:600;transition:color .6s}
@media(max-width:900px){.gg{grid-template-columns:1fr}}
/* visit */
.visit{margin:0 5vw 10vh;padding:10vh 6vw;border-radius:40px;background:var(--ink);color:var(--bg);display:grid;grid-template-columns:1.2fr 1fr;gap:6vw;transition:background .6s,color .6s}
.visit h2{margin:0;font-family:"Libre Caslon Display",serif;font-weight:400;font-size:clamp(40px,5vw,80px);line-height:.95}
.visit p{opacity:.8;line-height:1.65;max-width:42ch}
.hrs{display:grid;gap:0}
.hrs div{display:flex;justify-content:space-between;padding:16px 0;border-bottom:1px solid currentColor;border-color:color-mix(in srgb,currentColor 20%,transparent);font-size:16px}
.hrs b{font-weight:600}
.visit .pill{display:inline-block;margin-top:24px;background:var(--acc);color:#fff}
@media(max-width:820px){.visit{grid-template-columns:1fr}}
.reveal{opacity:0;transform:translateY(34px);transition:opacity 1.1s var(--ease),transform 1.1s var(--ease)}.reveal.in{opacity:1;transform:none}
footer{display:flex;justify-content:space-between;flex-wrap:wrap;gap:14px;padding:5vh 5vw 7vh;font-size:14px;opacity:.75}
@media(prefers-reduced-motion:reduce){*,*::before,*::after{animation-duration:.01ms!important;animation-delay:0s!important;transition-duration:.01ms!important}}
</style>
</head>
<body>
<canvas id="pet" aria-hidden="true"></canvas>
<nav aria-label="Main"><b>Thornwick</b><div class="sea" aria-hidden="true"><span class="on">Spring</span><span>Summer</span><span>Autumn</span><span>Winter</span></div><div class="l"><a href="#seasons">Seasons</a><a href="#glasshouses">Glasshouses</a><a class="pill" href="#visit">Plan a visit</a></div></nav>
<main id="main">
<svg class="vines" id="vines" aria-hidden="true"></svg>
<section class="hero" aria-label="Introduction">
 <div>
  <div class="kick">Botanic garden · 42 acres · Since 1874</div>
  <h1><span class="l"><span>A garden for</span></span><span class="l"><span>every <em>season.</em></span></span></h1>
  <p>Twelve thousand living plants, three Victorian glasshouses and a garden that changes its colours every time you come back. Scroll through the year.</p>
  <svg class="sprout" viewBox="0 0 70 120" aria-hidden="true"><path pathLength="1" d="M35 118 C35 90 30 70 36 40 C38 30 35 20 35 12"/><path class="lf2" d="M35 50 C20 46 10 34 8 22 C22 24 32 34 35 50 Z"/><path class="lf2" style="animation-delay:2.5s" d="M36 36 C50 32 60 22 62 10 C48 12 38 22 36 36 Z"/></svg>
 </div>
</section>
<div id="seasons">
<section class="season" data-season="0" aria-labelledby="s1">
 <div class="vis"><svg viewBox="0 0 400 400" aria-hidden="true"><path class="st" pathLength="1" d="M200 400 C196 320 210 260 200 160"/><path class="st" pathLength="1" d="M200 300 C170 280 150 250 140 220 M202 250 C232 232 252 206 260 176"/>
  <g class="pf" style="transition-delay:.6s"><ellipse cx="200" cy="140" rx="18" ry="34"/><ellipse cx="200" cy="140" rx="18" ry="34" transform="rotate(72 200 160)"/><ellipse cx="200" cy="140" rx="18" ry="34" transform="rotate(144 200 160)"/><ellipse cx="200" cy="140" rx="18" ry="34" transform="rotate(216 200 160)"/><ellipse cx="200" cy="140" rx="18" ry="34" transform="rotate(288 200 160)"/></g>
  <ellipse class="lv" style="transition-delay:.9s" cx="132" cy="214" rx="22" ry="10" transform="rotate(30 132 214)"/><ellipse class="lv" style="transition-delay:1s" cx="268" cy="170" rx="22" ry="10" transform="rotate(-30 268 170)"/></svg></div>
 <div><div class="num">01</div><h2 id="s1" class="reveal">Spring</h2><p class="reveal">Cherry walks in full blossom and forty thousand bulbs waking up along the river path. The rock garden turns pink almost overnight.</p><div class="bloom reveal"><span>Cherry blossom</span><span>Magnolia</span><span>Tulips</span><span>Bluebells</span></div></div>
</section>
<section class="season" data-season="1" aria-labelledby="s2">
 <div class="vis"><svg viewBox="0 0 400 400" aria-hidden="true"><path class="st" pathLength="1" d="M120 400 C130 320 110 260 130 200 M200 400 C200 300 206 230 200 150 M280 400 C270 320 292 250 276 190"/>
  <circle class="pf" style="transition-delay:.5s" cx="130" cy="190" r="26"/><circle class="pf" style="transition-delay:.7s" cx="200" cy="140" r="32"/><circle class="pf" style="transition-delay:.9s" cx="276" cy="180" r="24"/>
  <ellipse class="lv" style="transition-delay:1s" cx="160" cy="300" rx="30" ry="11" transform="rotate(-25 160 300)"/><ellipse class="lv" style="transition-delay:1.1s" cx="240" cy="280" rx="30" ry="11" transform="rotate(25 240 280)"/></svg></div>
 <div><div class="num">02</div><h2 id="s2" class="reveal">Summer</h2><p class="reveal">The long borders burn gold, the water lilies open on the great pond, and the lawns host open-air concerts every Friday evening.</p><div class="bloom reveal"><span>Sunflowers</span><span>Water lilies</span><span>Lavender</span><span>Roses</span></div></div>
</section>
<section class="season" data-season="2" aria-labelledby="s3">
 <div class="vis"><svg viewBox="0 0 400 400" aria-hidden="true"><path class="st" pathLength="1" d="M200 400 L200 220 M200 300 L140 240 M200 270 L262 210 M200 230 L170 170 M200 230 L236 160"/>
  <path class="pf" style="transition-delay:.5s" d="M140 240 l-30 -6 18 -10 -8 -22 20 12 10 -22 6 26 22 -8 -12 20 z"/><path class="pf" style="transition-delay:.7s" d="M262 210 l30 -6 -18 -10 8 -22 -20 12 -10 -22 -6 26 -22 -8 12 20 z"/><path class="pf" style="transition-delay:.9s" d="M200 150 l-24 4 12 -14 -10 -18 18 8 4 -22 8 22 18 -10 -6 20 z"/>
  <ellipse class="lv" style="transition-delay:1.1s" cx="120" cy="350" rx="16" ry="8" transform="rotate(20 120 350)"/><ellipse class="lv" style="transition-delay:1.2s" cx="290" cy="364" rx="16" ry="8" transform="rotate(-40 290 364)"/></svg></div>
 <div><div class="num">03</div><h2 id="s3" class="reveal">Autumn</h2><p class="reveal">The maple glade catches fire in red and amber. Walk the arboretum at dusk when lanterns light the oldest trees in the county.</p><div class="bloom reveal"><span>Maples</span><span>Asters</span><span>Seed heads</span><span>Lantern walks</span></div></div>
</section>
<section class="season" data-season="3" aria-labelledby="s4">
 <div class="vis"><svg viewBox="0 0 400 400" aria-hidden="true"><path class="st" pathLength="1" d="M200 400 L200 120 M200 330 L130 270 M200 330 L270 270 M200 260 L150 210 M200 260 L250 210 M200 190 L170 160 M200 190 L230 160"/>
  <g class="pf" style="transition-delay:.6s"><path d="M200 70 l0 60 M174 85 l52 30 M174 115 l52 -30" stroke="var(--acc)" stroke-width="4" stroke-linecap="round"/></g>
  <circle class="lv" style="transition-delay:.9s" cx="130" cy="270" r="7"/><circle class="lv" style="transition-delay:1s" cx="270" cy="270" r="7"/><circle class="lv" style="transition-delay:1.1s" cx="150" cy="210" r="6"/><circle class="lv" style="transition-delay:1.2s" cx="250" cy="210" r="6"/></svg></div>
 <div><div class="num">04</div><h2 id="s4" class="reveal">Winter</h2><p class="reveal">Frost on the seed heads, witch hazel in flower, and the glasshouses glowing warm against the snow. The quietest garden of the year.</p><div class="bloom reveal"><span>Witch hazel</span><span>Snowdrops</span><span>Hellebores</span><span>Winter light trail</span></div></div>
</section>
</div>
<section class="glass" id="glasshouses" aria-labelledby="g-h">
 <h2 id="g-h" class="reveal">Three glasshouses, three climates.</h2>
 <div class="gg">
  <article class="gh reveal"><div class="dome"></div><h3>The Palm House</h3><p>Tropical rainforest under a cast-iron dome, with a canopy walk eight metres up.</p><span class="t">28°C · Humid</span></article>
  <article class="gh reveal"><div class="dome"></div><h3>The Desert House</h3><p>Cacti, succulents and a century plant that last flowered when it was planted.</p><span class="t">32°C · Dry</span></article>
  <article class="gh reveal"><div class="dome"></div><h3>The Fern Grotto</h3><p>A misty ravine of tree ferns and mosses fed by a small waterfall.</p><span class="t">18°C · Misty</span></article>
 </div>
</section>
<section class="visit" id="visit" aria-labelledby="v-h">
 <div><h2 id="v-h">Plan your visit</h2><p>Free for members and under-fives. Day tickets from $14, with a quieter garden on weekday mornings.</p><a class="pill" href="#visit">Book tickets</a></div>
 <div class="hrs"><div><span>Spring and summer</span><b>9:00 to 19:00</b></div><div><span>Autumn</span><b>9:00 to 17:30</b></div><div><span>Winter</span><b>10:00 to 16:00</b></div><div><span>Glasshouses close</span><b>30 min earlier</b></div></div>
</section>
</main>
<footer><span>Thornwick Botanic Garden</span><span>Garden Lane, Thornwick</span><span>© Thornwick</span><span><a href="https://promptium-jet.vercel.app/themes.html" style="color:inherit">A Promptium theme</a></span></footer>
<script>
const RM=matchMedia('(prefers-reduced-motion:reduce)').matches,root=document.documentElement;
// ---- season palettes: bg, ink, accent, leaf, card, petal ----
const SEA=[
 {bg:[246,237,232],ink:[35,48,31],acc:[217,112,138],leaf:[111,154,79],card:[255,250,246],pet:[[248,196,208],[255,226,232],[236,160,180]]},
 {bg:[238,240,214],ink:[28,52,30],acc:[214,150,30],leaf:[56,120,52],card:[250,250,232],pet:[[250,214,90],[255,240,170],[180,210,120]]},
 {bg:[244,226,204],ink:[58,34,20],acc:[190,74,34],leaf:[166,104,40],card:[252,240,226],pet:[[204,86,40],[226,140,52],[160,60,30]]},
 {bg:[228,234,240],ink:[30,40,56],acc:[94,124,170],leaf:[110,132,140],card:[244,248,252],pet:[[255,255,255],[236,244,252],[220,232,246]]}];
const lerp=(a,b,k)=>a.map((v,i)=>Math.round(v+(b[i]-v)*k));
let PET=SEA[0].pet;
const seaEls=[...document.querySelectorAll('.season')],dots=[...document.querySelectorAll('.sea span')];
function palette(){
 const mid=innerHeight*.5;let f=0;
 seaEls.forEach((s,i)=>{const r=s.getBoundingClientRect();if(r.top<mid)f=i+Math.min(1,(mid-r.top)/r.height)});
 f=Math.max(0,Math.min(3,f-.5));const i=Math.floor(f),k=f-i,a=SEA[i],b=SEA[Math.min(3,i+1)];
 ['bg','ink','acc','leaf','card'].forEach(n=>root.style.setProperty('--'+n,`rgb(${lerp(a[n],b[n],k)})`));
 PET=(k<.5?a:b).pet;const cur=Math.round(f);dots.forEach((d,j)=>d.classList.toggle('on',j===cur));
}
// ---- vines grow down both edges of the page ----
const vines=document.getElementById('vines'),main=document.getElementById('main');let leaves=[],VH=1;
function vx(y,side,W){const amp=Math.min(46,W*.04),base=side?W-Math.min(56,W*.05):Math.min(56,W*.05);return base+Math.sin(y/170+side*2)*amp+Math.sin(y/53+side)*amp*.25}
function buildVines(){const W=main.clientWidth||innerWidth;VH=main.scrollHeight||document.body.scrollHeight||3000;vines.setAttribute('viewBox',`0 0 ${W} ${VH}`);vines.style.height=VH+'px';
 let out='';leaves=[];
 [0,1].forEach(side=>{let d='';for(let y=0;y<=VH;y+=24){d+=(y?'L':'M')+vx(y,side,W).toFixed(1)+' '+y}out+=`<path pathLength="1" d="${d}"/>`;
  for(let y=120+side*60;y<VH-40;y+=95+((y*7)%40)){const x=vx(y,side,W),dir=((y/95|0)%2)?1:-1,rot=dir>0?-30:210;
   const bloom=((y/95|0)%5===2);
   out+=bloom?`<circle class="bl" cx="${x.toFixed(1)}" cy="${y}" r="7" data-y="${y}"/>`:`<path class="lf" data-y="${y}" transform="translate(${x.toFixed(1)} ${y}) rotate(${rot})" d="M0 0 C8 -9 22 -9 30 0 C22 9 8 9 0 0 Z"/>`}});
 vines.innerHTML=out;leaves=[...vines.querySelectorAll('[data-y]')];grow()}
function grow(){const reach=RM?VH:scrollY+innerHeight*.85,k=Math.min(1,reach/VH);vines.style.setProperty('--g',(1-k).toFixed(4));
 leaves.forEach(l=>l.classList.toggle('on',+l.dataset.y<reach))}
// ---- falling petals, leaves and snow ----
const cv=document.getElementById('pet'),cx=cv.getContext('2d');let W=0,H=0,D=1,P=[],run=false,raf=0,lt=0;
function size(){D=Math.min(devicePixelRatio||1,1.5);W=innerWidth;H=innerHeight;cv.width=W*D;cv.height=H*D;if(cx.setTransform)cx.setTransform(D,0,0,D,0,0)}
function mk(y){return{x:Math.random()*W,y:y==null?-20:y,s:6+Math.random()*9,vy:18+Math.random()*30,ph:Math.random()*6.28,rot:Math.random()*6.28,vr:(Math.random()-.5)*2,c:Math.floor(Math.random()*3),z:.5+Math.random()*.8}}
function render(){cx.clearRect(0,0,W,H);
 for(const p of P){const c=PET[p.c];cx.save();cx.translate(p.x,p.y);cx.rotate(p.rot);cx.globalAlpha=Math.min(.8,.7*p.z);cx.fillStyle=`rgb(${c})`;
  if(PET===SEA[3].pet){cx.beginPath();cx.arc(0,0,p.s*.28,0,6.283);cx.fill()}
  else{cx.scale(1,.55+.45*Math.sin(p.ph*2));cx.beginPath();cx.moveTo(0,-p.s*.6);cx.quadraticCurveTo(p.s*.7,-p.s*.2,0,p.s*.6);cx.quadraticCurveTo(-p.s*.7,-p.s*.2,0,-p.s*.6);cx.fill()}
  cx.restore()}}
function update(dt){while(P.length<Math.min(60,Math.round(W/22)))P.push(mk(Math.random()*H));
 for(const p of P){p.ph+=dt*1.4;p.y+=p.vy*dt*p.z;p.x+=Math.sin(p.ph)*24*dt*p.z;p.rot+=p.vr*dt;if(p.y>H+20){Object.assign(p,mk())}}}
function loop(t){if(!run)return;const dt=Math.min(.05,(t-(lt||t))/1000);lt=t;update(dt);render();raf=requestAnimationFrame(loop)}
const start=()=>{if(RM||run||document.hidden)return;run=true;lt=0;raf=requestAnimationFrame(loop)},stop=()=>{run=false;cancelAnimationFrame(raf)};
size();update(0);render();
addEventListener('resize',()=>{size();buildVines();palette();if(!run)render()});
document.addEventListener('visibilitychange',()=>document.hidden?stop():start());
// ---- scroll ----
function onScroll(){palette();grow();if(!run)render()}
addEventListener('scroll',onScroll,{passive:true});
buildVines();palette();start();
addEventListener('load',buildVines);
// ---- reveals ----
const io=new IntersectionObserver(es=>es.forEach(e=>{if(e.isIntersecting){e.target.classList.add('in');io.unobserve(e.target)}}),{threshold:.25});
document.querySelectorAll('.reveal,.season').forEach((el,i)=>{if(el.classList.contains('reveal'))el.style.transitionDelay=(i%3)*110+'ms';io.observe(el)});
document.querySelectorAll('a[href^="#"]').forEach(a=>a.addEventListener('click',e=>{const id=a.getAttribute('href');if(id.length<2)return;const t=document.querySelector(id);if(!t)return;e.preventDefault();t.scrollIntoView({behavior:RM?'auto':'smooth'})}));
</script>
</body>
</html>
```
