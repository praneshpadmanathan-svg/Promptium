# Ferrow · Fintech app landing page (Promptium theme)

> A bright, glassy money-app site where a 3D phone and payment card float over a drifting gradient mesh, tilting with your cursor while live transactions slide in and charts draw themselves.

Source: https://promptium-jet.vercel.app/themes/fintech-app.md · Live site: https://promptium-jet.vercel.app/themes/fintech-app.html

Built-in animations: Canvas gradient mesh blobs drifting behind glass; 3D floating phone and card that tilt with the cursor and scroll; Moving light sheen across the card; Balance ticker and live sparkline; New transactions slide into the phone feed; Savings goal ring fills with a counter; Spending bars grow in sequence; Smooth savings chart draws in with range toggle; Headline words rise in.

Sections: Hero with 3D phone and card, Features, Insights chart, Get started call to action, Footer.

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
<title>Ferrow · Money that moves with you</title>
<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Plus+Jakarta+Sans:wght@300..800&family=Martian+Mono:wght@400;500&display=swap" rel="stylesheet">
<style>
:root{--bg:#f4f5fb;--ink:#0d1030;--mute:#5d6283;--ind:#4a3aff;--mint:#19c98a;--lil:#b7a9ff;--glass:#ffffffa8;--line:#0d10301a;--ease:cubic-bezier(.16,1,.3,1)}
*{box-sizing:border-box}html{background:var(--bg)}
body{margin:0;color:var(--ink);font-family:"Plus Jakarta Sans",system-ui,sans-serif;-webkit-font-smoothing:antialiased;overflow-x:hidden}
a,button{color:inherit;text-decoration:none;font:inherit}
:focus-visible{outline:2px solid var(--ind);outline-offset:3px}
.mono{font-family:"Martian Mono",ui-monospace,monospace}
#mesh{position:fixed;inset:0;width:100%;height:100%;display:block;z-index:0;filter:saturate(1.1)}
nav{position:fixed;top:14px;left:50%;translate:-50% 0;z-index:30;width:min(1120px,92vw);display:flex;justify-content:space-between;align-items:center;padding:10px 10px 10px 22px;border-radius:18px;background:var(--glass);backdrop-filter:blur(20px) saturate(180%);-webkit-backdrop-filter:blur(20px) saturate(180%);box-shadow:0 1px 0 #fff inset,0 10px 30px -14px #0d103033}
nav b{font-weight:800;font-size:18px;letter-spacing:-.03em;display:flex;align-items:center;gap:8px}
nav b i{width:18px;height:18px;border-radius:6px;background:conic-gradient(from 200deg,var(--ind),var(--mint),var(--lil),var(--ind))}
nav .l{display:flex;gap:26px;font-size:14px;color:var(--mute)}nav .l a:hover{color:var(--ink)}
.btn{display:inline-flex;align-items:center;gap:8px;padding:12px 20px;border-radius:12px;font-weight:700;font-size:14px;transition:transform .4s var(--ease),box-shadow .4s}
.btn.p{background:var(--ink);color:#fff}.btn.p:hover{transform:translateY(-2px);box-shadow:0 14px 30px -12px #4a3affaa}
.btn.g{background:#fff;box-shadow:inset 0 0 0 1px var(--line)}.btn.g:hover{transform:translateY(-2px)}
@media(max-width:760px){nav .l{display:none}}
main{position:relative;z-index:2}
.wrap{width:min(1120px,92vw);margin:0 auto}
/* hero */
.hero{min-height:100vh;display:grid;grid-template-columns:1.05fr 1fr;align-items:center;gap:4vw;padding-top:110px}
.pill{display:inline-flex;align-items:center;gap:8px;padding:7px 12px 7px 8px;border-radius:999px;background:var(--glass);box-shadow:inset 0 0 0 1px #fff;font-size:13px;color:var(--mute);opacity:0;animation:fade 1s .2s var(--ease) forwards}
.pill b{padding:3px 8px;border-radius:999px;background:var(--mint);color:#fff;font-size:11px;font-weight:700}
h1{margin:22px 0 0;font-size:clamp(46px,6.4vw,96px);line-height:.98;letter-spacing:-.05em;font-weight:800}
h1 .w{display:inline-block;overflow:hidden;vertical-align:bottom;padding-bottom:.06em}h1 .w span{display:inline-block;transform:translateY(110%);animation:up 1.2s var(--ease) forwards}
h1 .hl{background:linear-gradient(90deg,var(--ind),#8a6cff 50%,var(--mint));-webkit-background-clip:text;background-clip:text;color:transparent}
.hero p{max-width:470px;margin:24px 0 0;font-size:18px;line-height:1.6;color:var(--mute);opacity:0;animation:fade 1s .8s var(--ease) forwards}
.hero .act{display:flex;gap:10px;margin-top:32px;opacity:0;animation:fade 1s 1s var(--ease) forwards}
@keyframes up{to{transform:none}}@keyframes fade{from{opacity:0;transform:translateY(14px)}to{opacity:1;transform:none}}
/* 3D stage */
.stage{position:relative;height:640px;perspective:1400px;opacity:0;animation:fade 1.4s .4s var(--ease) forwards}
.rig{position:absolute;inset:0;transform-style:preserve-3d;transition:transform .2s linear}
.phone{position:absolute;left:50%;top:50%;width:290px;height:590px;margin:-295px 0 0 -145px;border-radius:46px;background:#0d1030;padding:12px;transform:translateZ(0) rotateY(-16deg) rotateX(6deg);box-shadow:0 60px 90px -40px #0d103088,inset 0 0 0 2px #2a2f5a;animation:floatA 7s ease-in-out infinite}
.scr{position:relative;height:100%;border-radius:36px;background:linear-gradient(180deg,#fbfbff,#eef0fb);overflow:hidden;padding:46px 18px 18px}
.scr::before{content:"";position:absolute;top:12px;left:50%;translate:-50% 0;width:90px;height:24px;border-radius:14px;background:#0d1030}
.scr .lb{font-size:12px;color:var(--mute)}
.scr .bal{font-size:36px;font-weight:800;letter-spacing:-.04em;margin:4px 0 2px}
.scr .chg{font-size:12px;color:var(--mint);font-weight:700}
.spark{width:100%;height:80px;margin:12px 0 6px}
.qa{display:grid;grid-template-columns:repeat(3,1fr);gap:8px;margin:8px 0 14px}
.qa span{padding:10px 0;border-radius:14px;background:#fff;text-align:center;font-size:11px;font-weight:700;box-shadow:0 1px 0 var(--line)}
.tx{display:grid;gap:8px}
.t{display:flex;align-items:center;gap:10px;padding:10px;border-radius:14px;background:#fff;box-shadow:0 1px 0 var(--line);font-size:12px;animation:slidein .7s var(--ease) both}
.t i{width:30px;height:30px;border-radius:10px;flex:none}
.t b{display:block;font-size:12.5px}.t small{color:var(--mute)}.t em{margin-left:auto;font-style:normal;font-weight:700}
.t em.in{color:var(--mint)}
@keyframes slidein{from{opacity:0;transform:translateY(-16px) scale(.96)}to{opacity:1;transform:none}}
.card{position:absolute;left:50%;top:50%;width:330px;height:208px;margin:40px 0 0 -40px;border-radius:22px;padding:22px;color:#fff;background:radial-gradient(circle at var(--sx,30%) var(--sy,20%),#ffffff55,transparent 45%),linear-gradient(135deg,#4a3aff,#8a6cff 45%,#19c98a);transform:translateZ(120px) rotateY(-24deg) rotateX(14deg) rotateZ(-8deg);box-shadow:0 40px 60px -30px #4a3affaa,inset 0 0 0 1px #ffffff40;animation:floatB 6s ease-in-out infinite;overflow:hidden}
.card::after{content:"";position:absolute;inset:0;background:linear-gradient(115deg,transparent 35%,#ffffff55 50%,transparent 65%);transform:translateX(var(--sh,-60%));mix-blend-mode:overlay}
.card .chip{width:42px;height:32px;border-radius:7px;background:linear-gradient(135deg,#f3dfa0,#c9a24f);margin-top:30px;box-shadow:inset 0 0 0 1px #0002}
.card .no{margin-top:22px;font-size:16px;letter-spacing:.14em}
.card .nm{position:absolute;top:20px;right:22px;font-weight:800;letter-spacing:-.02em}
.card .ex{position:absolute;bottom:20px;right:22px;font-size:11px;opacity:.85}
@keyframes floatA{50%{translate:0 -14px}}@keyframes floatB{50%{translate:0 12px}}
.chipb{position:absolute;padding:12px 14px;border-radius:16px;background:var(--glass);backdrop-filter:blur(16px);-webkit-backdrop-filter:blur(16px);box-shadow:inset 0 0 0 1px #fff,0 20px 40px -20px #0d103055;font-size:13px;font-weight:700;transform:translateZ(80px)}
.chipb small{display:block;font-weight:500;color:var(--mute);font-size:11px}
.c1{left:2%;top:18%;animation:floatB 8s ease-in-out infinite}.c2{right:0;bottom:16%;animation:floatA 9s ease-in-out infinite}
@media(max-width:940px){.hero{grid-template-columns:1fr;text-align:left}.stage{height:600px;transform:scale(.85)}}
/* features */
.sec{padding:16vh 0}
.lbl{font-size:12px;font-weight:700;letter-spacing:.16em;text-transform:uppercase;color:var(--ind)}
h2{margin:14px 0 0;font-size:clamp(36px,4.6vw,66px);line-height:1.02;letter-spacing:-.045em;font-weight:800;max-width:16ch}
.fg{display:grid;grid-template-columns:repeat(3,1fr);gap:18px;margin-top:7vh}
.gc{position:relative;padding:30px;border-radius:26px;background:var(--glass);backdrop-filter:blur(22px) saturate(160%);-webkit-backdrop-filter:blur(22px) saturate(160%);box-shadow:inset 0 0 0 1px #fff,0 30px 60px -40px #0d103055;transition:transform .6s var(--ease)}
.gc:hover{transform:translateY(-6px)}
.gc .ic{width:48px;height:48px;border-radius:14px;display:grid;place-items:center;background:#fff;box-shadow:0 1px 0 var(--line)}
.gc h3{margin:22px 0 8px;font-size:22px;letter-spacing:-.03em}
.gc p{margin:0;color:var(--mute);line-height:1.6;font-size:15px}
.ring{width:100%;height:150px;margin-top:20px}
.ring circle{fill:none;stroke-width:12;stroke-linecap:round}
.bars2{display:flex;align-items:end;gap:8px;height:150px;margin-top:20px}
.bars2 i{flex:1;border-radius:8px 8px 4px 4px;background:linear-gradient(var(--ind),var(--lil));height:4%;transition:height 1.2s var(--ease)}
.bars2 i:nth-child(5){background:linear-gradient(var(--mint),#a6f3d4)}
.split{display:flex;margin-top:28px}.split span{width:52px;height:52px;border-radius:50%;margin-left:-12px;border:3px solid #fff;display:grid;place-items:center;font-weight:800;color:#fff;transform:translateX(30px);opacity:0;transition:transform .9s var(--ease),opacity .9s}
.in .split span{transform:none;opacity:1}.split span:first-child{margin-left:0}
@media(max-width:900px){.fg{grid-template-columns:1fr}}
/* chart */
.chart{margin-top:7vh;padding:30px;border-radius:30px;background:var(--glass);backdrop-filter:blur(22px);-webkit-backdrop-filter:blur(22px);box-shadow:inset 0 0 0 1px #fff,0 30px 60px -40px #0d103055}
.ch{display:flex;justify-content:space-between;align-items:center;flex-wrap:wrap;gap:16px}
.ch .v{font-size:clamp(32px,4vw,52px);font-weight:800;letter-spacing:-.04em}
.seg{display:flex;padding:4px;border-radius:12px;background:#0d10300d}
.seg button{border:0;background:none;padding:8px 14px;border-radius:9px;font-weight:700;font-size:13px;cursor:pointer;color:var(--mute)}
.seg button[aria-pressed=true]{background:#fff;color:var(--ink);box-shadow:0 2px 8px #0d10301a}
#big{width:100%;height:300px;margin-top:20px;overflow:visible}
#big .ln{fill:none;stroke:url(#lg);stroke-width:3;stroke-linecap:round;stroke-linejoin:round;stroke-dasharray:1;stroke-dashoffset:1;transition:stroke-dashoffset 2s var(--ease)}
.chart.in #big .ln{stroke-dashoffset:0}
#big .ar{opacity:0;transition:opacity 1.2s .8s}.chart.in #big .ar{opacity:1}
#big .gr line{stroke:var(--line)}
#dot{transition:transform .2s}
/* cta */
.cta{text-align:center;padding:14vh 0 18vh}
.cta h2{margin:14px auto 0;max-width:14ch;font-size:clamp(44px,6.5vw,104px)}
.cta .act{display:flex;justify-content:center;gap:10px;margin-top:36px}
.secure{display:flex;justify-content:center;gap:28px;flex-wrap:wrap;margin-top:40px;font-size:13px;color:var(--mute)}
.secure span::before{content:"✓ ";color:var(--mint);font-weight:800}
footer{position:relative;z-index:2;padding:30px 4vw 40px;display:flex;justify-content:space-between;flex-wrap:wrap;gap:12px;font-size:12px;color:var(--mute)}
.reveal{opacity:0;transform:translateY(36px);transition:opacity 1s var(--ease),transform 1s var(--ease)}.reveal.in{opacity:1;transform:none}
@media(prefers-reduced-motion:reduce){*,*::before,*::after{animation-duration:.01ms!important;animation-iteration-count:1!important;animation-delay:0s!important;transition-duration:.01ms!important}}
</style>
</head>
<body>
<canvas id="mesh" aria-hidden="true"></canvas>
<nav aria-label="Main"><b><i aria-hidden="true"></i>Ferrow</b><div class="l"><a href="#features">Features</a><a href="#insights">Insights</a><a href="#get">Security</a></div><a class="btn p" href="#get">Get the app</a></nav>
<main>
<section class="hero wrap" aria-label="Introduction">
 <div>
  <span class="pill"><b>New</b>Savings pots now earn daily</span>
  <h1 id="h1">Money that <span class="hl">moves</span> with you.</h1>
  <p>Spend, save and split in one calm app. See where every coin goes, set goals that fill themselves, and settle up with friends in a tap.</p>
  <div class="act"><a class="btn p" href="#get">Open an account</a><a class="btn g" href="#features">See how it works</a></div>
 </div>
 <div class="stage" aria-hidden="true">
  <div class="rig" id="rig">
   <div class="phone"><div class="scr">
    <div class="lb">Total balance</div><div class="bal mono" id="bal">$0.00</div><div class="chg">▲ 4.2% this month</div>
    <svg class="spark" viewBox="0 0 260 80" preserveAspectRatio="none"><defs><linearGradient id="sg" x1="0" x2="0" y1="0" y2="1"><stop offset="0" stop-color="#4a3aff" stop-opacity=".28"/><stop offset="1" stop-color="#4a3aff" stop-opacity="0"/></linearGradient></defs><path id="spA" fill="url(#sg)"/><path id="spL" fill="none" stroke="#4a3aff" stroke-width="2.5" stroke-linecap="round"/></svg>
    <div class="qa"><span>Send</span><span>Request</span><span>Top up</span></div>
    <div class="tx" id="tx"></div>
   </div></div>
   <div class="card" id="card"><div class="nm">Ferrow</div><div class="chip"></div><div class="no mono">•••• •••• •••• 4821</div><div class="ex mono">09/30</div></div>
   <div class="chipb c1">+ $240.00<small>Paycheck split to Travel</small></div>
   <div class="chipb c2">Goal reached 🎉<small>New laptop fund</small></div>
  </div>
 </div>
</section>
<section class="sec wrap" id="features" aria-labelledby="f-h">
 <div class="lbl reveal">Features</div>
 <h2 id="f-h" class="reveal">Everything your money needs, nothing it doesn't.</h2>
 <div class="fg">
  <article class="gc reveal" id="pots"><div class="ic" aria-hidden="true">🎯</div><h3>Savings pots</h3><p>Round up every purchase and watch each goal fill itself.</p>
   <svg class="ring" viewBox="0 0 150 150" aria-label="Goal 72 percent full" role="img"><circle cx="75" cy="75" r="58" stroke="#0d10300f"/><circle id="rg" cx="75" cy="75" r="58" stroke="url(#rgg)" stroke-dasharray="364.4" stroke-dashoffset="364.4" transform="rotate(-90 75 75)" style="transition:stroke-dashoffset 1.8s cubic-bezier(.16,1,.3,1)"/><defs><linearGradient id="rgg"><stop offset="0" stop-color="#4a3aff"/><stop offset="1" stop-color="#19c98a"/></linearGradient></defs><text x="75" y="82" text-anchor="middle" font-size="24" font-weight="800" fill="#0d1030" id="rgt">0%</text></svg></article>
  <article class="gc reveal" id="spend"><div class="ic" aria-hidden="true">📊</div><h3>Spending insights</h3><p>Weekly patterns explained in plain words, with no spreadsheets.</p>
   <div class="bars2" aria-hidden="true"><i data-h="42"></i><i data-h="64"></i><i data-h="38"></i><i data-h="80"></i><i data-h="96"></i><i data-h="55"></i><i data-h="30"></i></div></article>
  <article class="gc reveal"><div class="ic" aria-hidden="true">⚡</div><h3>Instant split</h3><p>Share a bill with friends and get paid back before dessert.</p>
   <div class="split" aria-hidden="true"><span style="background:#4a3aff;transition-delay:.1s">A</span><span style="background:#19c98a;transition-delay:.2s">M</span><span style="background:#ff7a59;transition-delay:.3s">J</span><span style="background:#b7a9ff;transition-delay:.4s">+2</span></div></article>
 </div>
</section>
<section class="sec wrap" id="insights" aria-labelledby="i-h" style="padding-top:4vh">
 <div class="lbl reveal">Insights</div>
 <h2 id="i-h" class="reveal">Watch your savings grow, day by day.</h2>
 <div class="chart reveal" id="chart">
  <div class="ch"><div><div class="lb" style="color:var(--mute);font-size:13px">Saved this period</div><div class="v mono" id="cv">$0</div></div>
   <div class="seg" role="group" aria-label="Chart range"><button aria-pressed="false" data-r="0">1W</button><button aria-pressed="true" data-r="1">1M</button><button aria-pressed="false" data-r="2">1Y</button></div></div>
  <svg id="big" viewBox="0 0 1000 300" preserveAspectRatio="none" role="img" aria-label="Savings growth chart">
   <defs><linearGradient id="lg"><stop offset="0" stop-color="#4a3aff"/><stop offset="1" stop-color="#19c98a"/></linearGradient><linearGradient id="ag" x1="0" x2="0" y1="0" y2="1"><stop offset="0" stop-color="#4a3aff" stop-opacity=".22"/><stop offset="1" stop-color="#4a3aff" stop-opacity="0"/></linearGradient></defs>
   <g class="gr"><line x1="0" x2="1000" y1="75" y2="75"/><line x1="0" x2="1000" y1="150" y2="150"/><line x1="0" x2="1000" y1="225" y2="225"/></g>
   <path class="ar" id="ar" fill="url(#ag)"/><path class="ln" id="ln" pathLength="1"/>
   <circle id="dot" r="7" fill="#fff" stroke="#4a3aff" stroke-width="3" cx="0" cy="0"/>
  </svg>
 </div>
</section>
<section class="cta wrap" id="get" aria-labelledby="g-h">
 <div class="lbl reveal">Get started</div>
 <h2 id="g-h" class="reveal">Open an account in four minutes.</h2>
 <div class="act reveal"><a class="btn p" href="#get">Download the app</a><a class="btn g" href="#features">Compare plans</a></div>
 <div class="secure reveal"><span>Bank-grade encryption</span><span>Freeze your card in one tap</span><span>Real people on support, all day</span></div>
</section>
</main>
<footer><span>Ferrow is a fictional demo brand.</span><span>© Ferrow</span><span><a href="https://promptium-jet.vercel.app/themes.html" style="color:inherit">A Promptium theme</a></span></footer>
<script>
const RM=matchMedia('(prefers-reduced-motion:reduce)').matches;
const h1=document.getElementById('h1');h1.innerHTML=h1.innerHTML.split(/(<span class="hl">.*?<\/span>|\s+)/).map((s,i)=>!s.trim()?s:`<span class="w"><span style="animation-delay:${.15+i*.06}s">${s}</span></span>`).join('');
// ---- gradient mesh background, rendered small and scaled up ----
const cv=document.getElementById('mesh'),cx=cv.getContext('2d');let run=false,raf=0,t0=performance.now();
const BL=[[74,58,255,.55],[25,201,138,.45],[183,169,255,.6],[255,170,140,.35]];
function msize(){const d=Math.min(devicePixelRatio||1,1.5);cv.width=Math.max(64,Math.round(innerWidth*d/6));cv.height=Math.max(64,Math.round(innerHeight*d/6))}
function mesh(sec){const w=cv.width,h=cv.height,sp=Math.min(1,scrollY/(innerHeight*2||1));cx.fillStyle='#f4f5fb';cx.fillRect(0,0,w,h);
 BL.forEach(([r,g,b,a],i)=>{const x=w*(.5+.38*Math.sin(sec*.11*(i+1)+i*1.7)),y=h*(.4+.32*Math.cos(sec*.09*(i+1.4)+i)+sp*.2*(i%2?1:-1)),R=Math.max(w,h)*(.38+.06*i);
  const gr=cx.createRadialGradient(x,y,0,x,y,R);gr.addColorStop(0,`rgba(${r},${g},${b},${a*.6})`);gr.addColorStop(1,`rgba(${r},${g},${b},0)`);cx.fillStyle=gr;cx.fillRect(0,0,w,h)})}
msize();mesh(4);addEventListener('resize',()=>{msize();mesh(4)});
// ---- 3D rig follows the pointer and scroll ----
const rig=document.getElementById('rig'),card=document.getElementById('card');let TX=0,TY=0,RX=0,RY=0;
addEventListener('pointermove',e=>{TX=e.clientX/innerWidth-.5;TY=e.clientY/innerHeight-.5},{passive:true});
function rigStep(){RX+=(TX-RX)*.07;RY+=(TY-RY)*.07;const s=Math.min(1,scrollY/innerHeight);
 rig.style.transform=`rotateY(${RX*18}deg) rotateX(${-RY*12+s*18}deg) translateY(${s*-60}px)`;
 card.style.setProperty('--sx',50+RX*80+'%');card.style.setProperty('--sy',30+RY*80+'%');card.style.setProperty('--sh',(-60+(RX+.5)*120)+'%')}
// ---- phone: balance ticker, live sparkline, incoming transactions ----
const bal=document.getElementById('bal'),fmt=v=>'$'+v.toLocaleString('en-US',{minimumFractionDigits:2,maximumFractionDigits:2});
let B=12480.36;(function cnt(t0){const go=t=>{const k=RM?1:Math.min(1,(t-t0)/1800);bal.textContent=fmt(B*(1-Math.pow(1-k,4)));if(k<1)requestAnimationFrame(go)};requestAnimationFrame(go)})(performance.now());
const spL=document.getElementById('spL'),spA=document.getElementById('spA');let SPK=Array.from({length:24},(_,i)=>40+Math.sin(i*.6)*12+i*.8);
function spark(){const n=SPK.length,mx=Math.max(...SPK),mn=Math.min(...SPK);const pts=SPK.map((v,i)=>[i/(n-1)*260,72-(v-mn)/((mx-mn)||1)*60]);
 const d=pts.map((p,i)=>(i?'L':'M')+p[0].toFixed(1)+' '+p[1].toFixed(1)).join(' ');spL.setAttribute('d',d);spA.setAttribute('d',d+' L260 80 L0 80 Z')}
spark();
const TXS=[['Corner Bakery','Food · just now','-$6.40','#ffb38a'],['Salary','Income · today','+$3,200.00','#19c98a'],['Night train','Travel · 2h ago','-$48.00','#b7a9ff'],['Split from Maya','Friends · 3h ago','+$22.50','#4a3aff'],['Plant shop','Home · yesterday','-$19.90','#8fd6a8'],['Bookstore','Leisure · yesterday','-$14.20','#ffd36b']];
const tx=document.getElementById('tx');let ti=0;
function push(){const [a,b,c,col]=TXS[ti++%TXS.length];const el=document.createElement('div');el.className='t';el.innerHTML=`<i style="background:${col}"></i><div><b>${a}</b><small>${b}</small></div><em class="${c[0]==='+'?'in':''}">${c}</em>`;tx.prepend(el);while(tx.children.length>4)tx.lastChild.remove();
 SPK.shift();SPK.push(SPK[SPK.length-1]+(c[0]==='+'?6:-2)+Math.random()*3);spark()}
for(let i=0;i<4;i++)push();
setInterval(()=>{if(!document.hidden&&!RM)push()},3200);
// ---- big chart with range toggle ----
const ln=document.getElementById('ln'),ar=document.getElementById('ar'),dot=document.getElementById('dot'),cvv=document.getElementById('cv');
const RANGES=[[7,320],[30,1240],[52,8640]];
function series(n,seed){let v=50,out=[];for(let i=0;i<n;i++){v+=Math.sin(i*1.3+seed)*6+Math.cos(i*.7+seed*2)*4+3;out.push(v)}return out}
function plot(ri){const [n,total]=RANGES[ri],s=series(n,ri+1),mx=Math.max(...s),mn=Math.min(...s);
 const P=s.map((v,i)=>[i/(n-1)*1000,270-(v-mn)/((mx-mn)||1)*230]);let d='M'+P[0][0]+' '+P[0][1].toFixed(1);
 for(let i=1;i<P.length;i++){const [x0,y0]=P[i-1],[x1,y1]=P[i],mxp=(x0+x1)/2;d+=` C${mxp.toFixed(1)} ${y0.toFixed(1)} ${mxp.toFixed(1)} ${y1.toFixed(1)} ${x1.toFixed(1)} ${y1.toFixed(1)}`}
 ln.style.transition='none';ln.style.strokeDashoffset='1';ln.setAttribute('d',d);ar.setAttribute('d',d+' L1000 300 L0 300 Z');
 const last=P[P.length-1];dot.setAttribute('cx',last[0]);dot.setAttribute('cy',last[1].toFixed(1));
 requestAnimationFrame(()=>requestAnimationFrame(()=>{ln.style.transition='';ln.style.strokeDashoffset=chartIn?'0':'1'}));
 const t1=performance.now();(function go(t){const k=RM?1:Math.min(1,(t-t1)/1400);cvv.textContent='$'+Math.round(total*(1-Math.pow(1-k,3))).toLocaleString('en-US');if(k<1)requestAnimationFrame(go)})(t1)}
let chartIn=false;
document.querySelectorAll('.seg button').forEach(b=>b.addEventListener('click',()=>{document.querySelectorAll('.seg button').forEach(x=>x.setAttribute('aria-pressed',x===b));plot(+b.dataset.r)}));
// ---- reveals that trigger feature animations ----
const io=new IntersectionObserver(es=>es.forEach(e=>{if(!e.isIntersecting)return;const el=e.target;el.classList.add('in');io.unobserve(el);
 if(el.id==='pots'){document.getElementById('rg').style.strokeDashoffset=364.4*(1-.72);const t1=performance.now(),tt=document.getElementById('rgt');(function go(t){const k=RM?1:Math.min(1,(t-t1)/1800);tt.textContent=Math.round(72*(1-Math.pow(1-k,3)))+'%';if(k<1)requestAnimationFrame(go)})(t1)}
 if(el.id==='spend')el.querySelectorAll('.bars2 i').forEach((b,i)=>{b.style.transitionDelay=i*80+'ms';b.style.height=b.dataset.h+'%'});
 if(el.id==='chart'){chartIn=true;plot(1)}}),{threshold:.25});
document.querySelectorAll('.reveal').forEach((el,i)=>{el.style.transitionDelay=(i%3)*100+'ms';io.observe(el)});
// ---- loop ----
function loop(now){if(!run)return;mesh((now-t0)/1000);rigStep();raf=requestAnimationFrame(loop)}
const start=()=>{if(RM||run||document.hidden)return;run=true;raf=requestAnimationFrame(loop)},stop=()=>{run=false;cancelAnimationFrame(raf)};
document.addEventListener('visibilitychange',()=>document.hidden?stop():start());
rigStep();start();
document.querySelectorAll('a[href^="#"]').forEach(a=>a.addEventListener('click',e=>{const id=a.getAttribute('href');if(id.length<2)return;const t=document.querySelector(id);if(!t)return;e.preventDefault();t.scrollIntoView({behavior:RM?'auto':'smooth'})}));
</script>
</body>
</html>
```
