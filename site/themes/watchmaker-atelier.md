# Vaucel · Luxury watchmaker site (Promptium theme)

> A haute horlogerie atelier with a live, ticking mechanical movement drawn in canvas that tilts and explodes into its layers as you scroll, set in gold-foil Bodoni type.

Source: https://promptium-jet.vercel.app/themes/watchmaker-atelier.md · Live site: https://promptium-jet.vercel.app/themes/watchmaker-atelier.html

Built-in animations: Canvas watch movement with turning gears and a beating balance wheel; Hands that keep real time; Scroll tilts the watch and explodes it into six layers; Part labels and a step counter follow the layers; Gold foil shimmer on headlines; Counting craft figures; Dial hands sweep on hover; Gold sheen buttons.

Sections: Hero, Exploded anatomy, Craft numbers, Collection, Atelier visit.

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
<title>Vaucel · Haute horlogerie atelier</title>
<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Bodoni+Moda:ital,opsz,wght@0,6..96,400..900;1,6..96,400..900&family=Inter+Tight:wght@300..700&display=swap" rel="stylesheet">
<style>
:root{--bg:#0b0a08;--fg:#f3ede1;--mute:#a39b8a;--line:#f3ede114;--gold:#d8b46a;--gold2:#f6e2a8;--ease:cubic-bezier(.16,1,.3,1)}
*{box-sizing:border-box}html{background:var(--bg)}
body{margin:0;color:var(--fg);font-family:"Inter Tight",system-ui,sans-serif;-webkit-font-smoothing:antialiased;overflow-x:hidden}
a{color:inherit;text-decoration:none}
a:focus-visible{outline:1px solid var(--gold);outline-offset:5px}
#mv{position:fixed;inset:0;width:100%;height:100%;z-index:0;display:block;transition:opacity .8s var(--ease)}
.bgfx{position:fixed;inset:0;z-index:0;pointer-events:none;background:radial-gradient(60% 70% at 70% 50%,#2a2114 0%,#0b0a08 70%)}
#tags{position:fixed;inset:0;z-index:3;pointer-events:none}
#tags span{position:absolute;left:0;top:0;display:flex;align-items:center;gap:12px;font-size:11px;letter-spacing:.26em;text-transform:uppercase;color:var(--gold2);opacity:0;white-space:nowrap;will-change:transform,opacity}
#tags span::before{content:"";width:56px;height:1px;background:linear-gradient(90deg,transparent,var(--gold))}
nav{position:fixed;inset:0 0 auto;z-index:20;display:grid;grid-template-columns:1fr auto 1fr;align-items:center;padding:24px 5vw;font-size:12px;letter-spacing:.2em;text-transform:uppercase}
nav .l{display:flex;gap:30px;color:#f3ede1a8}nav .l a:hover{color:var(--gold2)}
nav .brand{font-family:"Bodoni Moda",serif;font-size:22px;letter-spacing:.42em;text-transform:uppercase;font-weight:500;padding-left:.42em}
nav .c{justify-self:end;border-bottom:1px solid var(--gold);padding-bottom:4px;color:var(--gold2)}
@media(max-width:760px){nav .l{display:none}nav{grid-template-columns:auto 1fr}nav .brand{grid-column:1}}
main{position:relative;z-index:2}
section{position:relative;padding:18vh 6vw}
.wrap{width:min(1200px,100%);margin:0 auto}
.foil{background:linear-gradient(110deg,#8d6c30 0%,#f6e2a8 22%,#b88f42 38%,#fff6d8 50%,#a57c36 64%,#ecd291 82%,#8d6c30 100%);background-size:260% 100%;-webkit-background-clip:text;background-clip:text;color:transparent;animation:foil 9s ease-in-out infinite alternate}
@keyframes foil{from{background-position:0% 0}to{background-position:100% 0}}
.hero{min-height:100vh;display:flex;align-items:center}
.hero .txt{max-width:560px}
.eyebrow{font-size:11px;letter-spacing:.42em;text-transform:uppercase;color:var(--mute);animation:fade 1.4s var(--ease) both}
h1{font-family:"Bodoni Moda",serif;font-weight:400;font-size:clamp(56px,8.6vw,138px);line-height:.92;letter-spacing:-.025em;margin:28px 0 0}
h1 .ln{display:block;overflow:hidden}
h1 .ln>span{display:inline-block;animation:rise 1.7s var(--ease) both}
h1 .ln:nth-child(2)>span{animation-delay:.1s}h1 .ln:nth-child(3)>span{animation-delay:.2s}
h1 i{font-style:italic}
.lead{color:#f3ede1b0;line-height:1.75;font-size:17px;max-width:420px;margin:34px 0 0;animation:fade 1.4s .35s var(--ease) both}
.btns{display:flex;gap:28px;align-items:center;margin-top:44px;animation:fade 1.4s .5s var(--ease) both}
.btn{position:relative;display:inline-flex;align-items:center;gap:14px;height:56px;padding:0 30px;font-size:12px;letter-spacing:.26em;text-transform:uppercase;color:#1a1408;background:linear-gradient(110deg,#b88f42,#f6e2a8 45%,#c9a257);background-size:200% 100%;transition:background-position 1s var(--ease),box-shadow .8s}
.btn:hover{background-position:100% 0;box-shadow:0 18px 60px -20px #d8b46a99}
.link{font-size:12px;letter-spacing:.26em;text-transform:uppercase;color:#f3ede1c0;position:relative}
.link::after{content:"";position:absolute;left:0;right:0;bottom:-6px;height:1px;background:var(--gold);transform:scaleX(.3);transform-origin:left;transition:transform .8s var(--ease)}
.link:hover::after{transform:scaleX(1)}
.ref{position:absolute;left:6vw;bottom:5vh;display:flex;gap:48px;font-size:11px;letter-spacing:.24em;text-transform:uppercase;color:var(--mute);animation:fade 1.6s .7s var(--ease) both}
.ref b{display:block;color:var(--fg);font-weight:400;margin-top:8px;font-family:"Bodoni Moda",serif;letter-spacing:.06em;font-size:16px;text-transform:none}
@keyframes rise{from{transform:translateY(105%)}to{transform:none}}
@keyframes fade{from{opacity:0;transform:translateY(16px)}to{opacity:1;transform:none}}
.lbl{font-size:11px;letter-spacing:.42em;text-transform:uppercase;color:var(--gold);margin-bottom:26px}
h2{font-family:"Bodoni Moda",serif;font-weight:400;font-size:clamp(42px,6vw,96px);line-height:.98;letter-spacing:-.02em;margin:0}
h2 i{font-style:italic}
/* anatomy (sticky) */
#anatomy{height:340vh;padding:0}
#anatomy .stick{position:sticky;top:0;height:100vh;display:flex;align-items:flex-start;padding:18vh 6vw 0}
#anatomy .txt{max-width:380px}
#anatomy p{color:#f3ede1a6;line-height:1.75;font-size:15px;margin:22px 0 0}
#anatomy ol{list-style:none;padding:0;margin:34px 0 0;counter-reset:p}
#anatomy li{counter-increment:p;display:flex;gap:16px;padding:12px 0;border-top:1px solid var(--line);font-size:13px;letter-spacing:.06em;color:#f3ede180;transition:color .6s,padding .6s var(--ease)}
#anatomy li::before{content:counter(p,decimal-leading-zero);color:var(--gold);font-size:11px;padding-top:2px}
#anatomy li.on{color:var(--fg);padding-left:8px}
.prog{position:absolute;right:6vw;bottom:8vh;font-family:"Bodoni Moda",serif;font-size:14px;color:var(--mute);letter-spacing:.1em}
.prog b{font-weight:400;color:var(--gold2);font-size:40px;font-variant-numeric:tabular-nums}
/* numbers */
.nums{display:grid;grid-template-columns:repeat(4,1fr);margin-top:80px;border-top:1px solid var(--line)}
.num{padding:40px 28px 10px 0;border-right:1px solid var(--line)}
.num:last-child{border-right:0}
.num b{display:block;font-family:"Bodoni Moda",serif;font-weight:400;font-size:clamp(44px,5vw,76px);letter-spacing:-.02em;font-variant-numeric:tabular-nums lining-nums}
.num span{display:block;margin-top:12px;color:var(--mute);font-size:13px;letter-spacing:.08em}
.solid{background:linear-gradient(#0b0a08f2,#0b0a08)}
/* collection */
.coll{display:grid;grid-template-columns:repeat(3,1fr);gap:22px;margin-top:80px}
.piece{position:relative;padding:44px 34px 34px;background:linear-gradient(180deg,#16130e,#0e0c09);box-shadow:inset 0 0 0 1px var(--line);transition:box-shadow .9s var(--ease),transform .9s var(--ease)}
.piece:hover{box-shadow:inset 0 0 0 1px #d8b46a66;transform:translateY(-6px)}
.dial{position:relative;width:72%;aspect-ratio:1;margin:0 auto 40px;border-radius:50%;background:radial-gradient(circle,#0000 58%,#000a 70%),repeating-conic-gradient(from 0deg,var(--a) 0 1.5deg,var(--b) 1.5deg 3deg);box-shadow:0 0 0 10px #1b160e,0 0 0 11px #d8b46a88,0 0 0 16px #2a2216,0 30px 60px -10px #000}
.dial::before,.dial::after{content:"";position:absolute;left:50%;bottom:50%;width:4px;margin-left:-2px;border-radius:2px;background:linear-gradient(var(--gold2),var(--gold));transform-origin:50% 100%;transition:transform 2.4s var(--ease)}
.dial::before{height:30%;transform:rotate(-60deg)}
.dial::after{height:42%;width:2px;margin-left:-1px;transform:rotate(58deg)}
.piece:hover .dial::before{transform:rotate(30deg)}.piece:hover .dial::after{transform:rotate(418deg)}
.dial i{position:absolute;inset:8%;border-radius:50%;background:repeating-conic-gradient(var(--gold) 0 .9deg,transparent .9deg 30deg);-webkit-mask:radial-gradient(circle,transparent 82%,#000 83%);mask:radial-gradient(circle,transparent 82%,#000 83%)}
.dial em{position:absolute;inset:47%;border-radius:50%;background:var(--gold2);z-index:2}
.piece h3{font-family:"Bodoni Moda",serif;font-weight:400;font-size:28px;margin:0}
.piece .sub{display:flex;justify-content:space-between;margin-top:10px;font-size:12px;letter-spacing:.14em;text-transform:uppercase;color:var(--mute)}
.piece p{color:#f3ede199;line-height:1.65;font-size:14px;margin:18px 0 0}
@media(max-width:900px){.nums,.coll{grid-template-columns:1fr 1fr}#anatomy .txt{max-width:none}}
@media(max-width:600px){.nums,.coll{grid-template-columns:1fr}}
/* end */
.end{min-height:96vh;display:grid;place-items:center;text-align:center}
.end h2{font-size:clamp(56px,9vw,150px)}
.end p{color:#f3ede1a6;max-width:460px;margin:26px auto 44px;line-height:1.75}
footer{position:relative;z-index:2;display:flex;justify-content:space-between;gap:20px;flex-wrap:wrap;padding:28px 6vw 44px;border-top:1px solid var(--line);font-size:11px;letter-spacing:.2em;text-transform:uppercase;color:var(--mute);background:var(--bg)}
.reveal{opacity:0;transform:translateY(40px);transition:opacity 1.3s var(--ease),transform 1.5s var(--ease)}
.reveal.in{opacity:1;transform:none}
@media (prefers-reduced-motion:reduce){*,*::before,*::after{animation:none!important;transition:none!important}.reveal{opacity:1;transform:none}}
</style>
</head>
<body>
<div class="bgfx" aria-hidden="true"></div>
<canvas id="mv" aria-hidden="true"></canvas>
<div id="tags" aria-hidden="true"><span>Mainplate · perlage</span><span>Going train</span><span>Balance &amp; hairspring</span><span>Bridges · côtes</span><span>Chapter ring &amp; case</span><span>Hands</span></div>
<nav aria-label="Main"><div class="l"><a href="#anatomy">Anatomy</a><a href="#craft">Craft</a><a href="#collection">Collection</a></div><a class="brand" href="#top">Vaucel</a><a class="c" href="#visit">Visit the atelier</a></nav>
<main id="top">
<section class="hero"><div class="wrap"><div class="txt">
  <div class="eyebrow">Manufacture · Est. in the high valley</div>
  <h1><span class="ln"><span>Time,</span></span><span class="ln"><span><i class="foil">assembled</i></span></span><span class="ln"><span>by hand.</span></span></h1>
  <p class="lead">Three hundred and twelve parts, finished one at a time and set beating by a single watchmaker. Nothing here is rushed, because nothing here is made to be replaced.</p>
  <div class="btns"><a class="btn" href="#collection">Discover the collection</a><a class="link" href="#anatomy">Inside the movement</a></div>
</div></div>
<div class="ref"><div>Calibre<b>V-12 Manuelle</b></div><div>Frequency<b>4 Hz</b></div><div>Reserve<b>72 hours</b></div></div>
</section>

<section id="anatomy"><div class="stick"><div class="txt">
  <div class="lbl">01 · Anatomy</div>
  <h2>Every layer,<br><i class="foil">laid open.</i></h2>
  <p>Scroll to take the calibre apart. Each level is cut, bevelled and polished before it ever meets the next.</p>
  <ol id="parts"><li>Mainplate with circular graining</li><li>Going train, four wheels</li><li>Balance wheel and hairspring</li><li>Bridges with hand-drawn stripes</li><li>Chapter ring and case</li><li>Dauphine hands</li></ol>
</div><div class="prog" aria-hidden="true"><b id="pn">00</b> / 06</div></div></section>

<section id="craft" class="solid"><div class="wrap">
  <div class="lbl reveal">02 · Craft</div>
  <h2 class="reveal">Measured in hours,<br><i>not in units.</i></h2>
  <div class="nums">
    <div class="num reveal"><b data-n="312">0</b><span>components per calibre</span></div>
    <div class="num reveal"><b data-n="72">0</b><span>hours of power reserve</span></div>
    <div class="num reveal"><b data-n="28800">0</b><span>beats every hour</span></div>
    <div class="num reveal"><b data-n="1">0</b><span>watchmaker per piece</span></div>
  </div>
</div></section>

<section id="collection" class="solid"><div class="wrap">
  <div class="lbl reveal">03 · Collection</div>
  <h2 class="reveal">Three references.<br><i class="foil">One hand.</i></h2>
  <div class="coll">
    <article class="piece reveal" style="--a:#1d2a3a;--b:#18232f"><div class="dial"><i></i><em></em></div><h3>Nocturne</h3><div class="sub"><span>Ref. 01</span><span>Midnight blue</span></div><p>A sunray dial that shifts from ink to steel as it turns toward the light.</p></article>
    <article class="piece reveal" style="--a:#efe6d2;--b:#e6dbc2"><div class="dial"><i></i><em></em></div><h3>Porcelaine</h3><div class="sub"><span>Ref. 02</span><span>Grand feu</span></div><p>Fired enamel, kiln-baked eleven times for a white that never yellows.</p></article>
    <article class="piece reveal" style="--a:#2a2117;--b:#231b12"><div class="dial"><i></i><em></em></div><h3>Bronze Vif</h3><div class="sub"><span>Ref. 03</span><span>Smoked bronze</span></div><p>A warm case that patinas with its owner, so no two age alike.</p></article>
  </div>
</div></section>

<section class="end solid" id="visit"><div>
  <div class="lbl reveal">04 · The atelier</div>
  <h2 class="reveal">Sit at<br><i class="foil">the bench.</i></h2>
  <p class="reveal">Private visits on weekdays by appointment. Watch a balance wheel take its first beat.</p>
  <div class="reveal"><a class="btn" href="#">Request a visit</a></div>
</div></section>
</main>
<footer><span>Vaucel Manufacture</span><span>A Promptium theme</span></footer>
<script>
const RM=matchMedia('(prefers-reduced-motion: reduce)').matches;
const C=document.getElementById('mv'),X=C.getContext('2d');
const tags=[...document.querySelectorAll('#tags span')],lis=[...document.querySelectorAll('#parts li')],pn=document.getElementById('pn'),an=document.getElementById('anatomy');
let W=0,H=0,D=1,running=false,raf=0,st={cx:0,cy:0,s:1,sq:1,ex:0,op:1},cur=null;
const TAU=Math.PI*2,cl=(v,a,b)=>Math.max(a,Math.min(b,v)),lerp=(a,b,k)=>a+(b-a)*k,ease=k=>1-Math.pow(1-k,3);
function size(){D=Math.min(devicePixelRatio||1,2);W=innerWidth;H=innerHeight;C.width=Math.round(W*D);C.height=Math.round(H*D)}
function gold(a,b){const g=X.createLinearGradient(-a,-a,a,a);g.addColorStop(0,'#7d5f2a');g.addColorStop(.3,'#f6e2a8');g.addColorStop(.5,'#b68c40');g.addColorStop(.72,'#fff1c9');g.addColorStop(1,b||'#8a6a2f');return g}
function gearPath(r,n,th){X.beginPath();const da=TAU/n;for(let i=0;i<n;i++){const a=i*da;X.lineTo(Math.cos(a)*r,Math.sin(a)*r);X.lineTo(Math.cos(a+da*.18)*(r+th),Math.sin(a+da*.18)*(r+th));X.lineTo(Math.cos(a+da*.46)*(r+th),Math.sin(a+da*.46)*(r+th));X.lineTo(Math.cos(a+da*.64)*r,Math.sin(a+da*.64)*r)}X.closePath()}
function gear(x,y,r,n,rot){X.save();X.translate(x,y);X.rotate(rot);gearPath(r,n,r*.09);X.moveTo(r*.74,0);X.arc(0,0,r*.74,0,TAU,true);X.fillStyle=gold(r);X.fill('evenodd');
 X.fillStyle=gold(r);for(let i=0;i<5;i++){X.save();X.rotate(i*TAU/5);X.fillRect(-r*.06,0,r*.12,r*.76);X.restore()}
 X.beginPath();X.arc(0,0,r*.2,0,TAU);X.fill();X.beginPath();X.arc(0,0,r*.08,0,TAU);X.fillStyle='#9b1b2a';X.fill();X.restore()}
function jewel(x,y,r){const g=X.createRadialGradient(x-r*.3,y-r*.3,0,x,y,r);g.addColorStop(0,'#ff9aa8');g.addColorStop(.5,'#b0182c');g.addColorStop(1,'#4a0610');X.beginPath();X.arc(x,y,r,0,TAU);X.fillStyle=g;X.fill();X.beginPath();X.arc(x,y,r+1.6,0,TAU);X.strokeStyle='#e8d6a8';X.lineWidth=1.2;X.stroke()}
function layer(z,rot){X.setTransform(D*st.s,0,0,D*st.s*st.sq,D*st.cx,D*(st.cy-z));if(rot)X.rotate(rot)}
function draw(now){const t=RM?3:now/1000;X.setTransform(1,0,0,1,0,0);X.clearRect(0,0,C.width,C.height);
 const gap=H*.11/st.s,n=6,z=i=>(i-(n-1)/2)*st.ex*gap*st.s;const ex=st.ex;
 // 0 mainplate
 layer(z(0)+0,0);let g=X.createRadialGradient(-30,-40,10,0,0,96);g.addColorStop(0,'#5c5a56');g.addColorStop(.7,'#2b2a28');g.addColorStop(1,'#1a1918');X.beginPath();X.arc(0,0,90,0,TAU);X.fillStyle=g;X.fill();
 X.strokeStyle='#ffffff10';X.lineWidth=.8;for(let i=0;i<70;i++){const a=i*2.39996,rr=Math.sqrt(i/70)*82;X.beginPath();X.arc(Math.cos(a)*rr,Math.sin(a)*rr,7,0,TAU);X.stroke()}
 [[0,0],[40,-28],[-42,-20],[20,44],[-30,40]].forEach(p=>jewel(p[0],p[1],3));
 // 1 going train
 layer(z(1));const sp=t*.25;gear(0,0,34,48,sp*.5);gear(40,-28,21,30,-sp*.8);gear(-42,-20,25,36,-sp*.66);gear(20,44,15,20,sp*2.6);
 // 2 balance
 layer(z(2));const ba=Math.sin(t*TAU*2)*2.1;X.save();X.translate(-30,40);
 X.strokeStyle='#d9c48e88';X.lineWidth=.7;X.beginPath();for(let a=0;a<TAU*6;a+=.15){const rr=3+a*1.05*(1+Math.sin(ba)*.03);X.lineTo(Math.cos(a+ba*.3)*rr,Math.sin(a+ba*.3)*rr)}X.stroke();
 X.rotate(ba);X.beginPath();X.arc(0,0,28,0,TAU);X.arc(0,0,23.5,0,TAU,true);X.fillStyle=gold(28);X.fill('evenodd');X.fillStyle=gold(28);X.fillRect(-24,-1.6,48,3.2);
 for(let i=0;i<8;i++){const a=i*TAU/8;X.beginPath();X.arc(Math.cos(a)*29.5,Math.sin(a)*29.5,1.8,0,TAU);X.fill()}X.restore();
 // 3 bridges
 layer(z(3));X.lineCap='round';const br=(pts,w)=>{X.beginPath();pts.forEach((p,i)=>i?X.lineTo(p[0],p[1]):X.moveTo(p[0],p[1]));X.lineWidth=w;X.strokeStyle=gold(90,'#6e5222');X.stroke();X.lineWidth=w-4;X.strokeStyle='#00000022';X.setLineDash([1.2,2.2]);X.stroke();X.setLineDash([])};
 br([[-78,-40],[-42,-20],[0,0],[40,-28],[74,-46]],13);br([[-30,40],[-62,62]],15);br([[20,44],[56,58]],11);
 [[-42,-20],[0,0],[40,-28],[20,44]].forEach(p=>jewel(p[0],p[1],3.4));[[-78,-40],[74,-46],[-62,62],[56,58]].forEach(p=>{X.beginPath();X.arc(p[0],p[1],4,0,TAU);X.fillStyle='#2e3440';X.fill();X.strokeStyle='#8fa0bf';X.lineWidth=1;X.beginPath();X.moveTo(p[0]-3,p[1]);X.lineTo(p[0]+3,p[1]);X.stroke()});
 // 4 chapter ring + case
 layer(z(4));X.beginPath();X.arc(0,0,104,0,TAU);X.arc(0,0,92,0,TAU,true);X.fillStyle=gold(104);X.fill('evenodd');
 X.fillStyle=gold(104);X.fillRect(103,-7,12,14);
 X.beginPath();X.arc(0,0,92,0,TAU);X.arc(0,0,78,0,TAU,true);X.fillStyle='#0e0d0bee';X.fill('evenodd');
 for(let i=0;i<60;i++){const a=i*TAU/60,big=i%5===0;X.save();X.rotate(a);X.fillStyle=big?'#f6e2a8':'#a39b8a';X.fillRect(big?80:86,-(big?1.6:.4),big?10:4,big?3.2:.8);X.restore()}
 X.fillStyle='#f6e2a8';X.font='600 6px "Bodoni Moda",serif';X.textAlign='center';X.fillText('V A U C E L',0,-64);
 // 5 hands
 const d=new Date(),sec=RM?20:d.getSeconds()+d.getMilliseconds()/1000,mn=d.getMinutes()+sec/60,hr=(d.getHours()%12)+mn/60;
 const hand=(a,len,w,col)=>{layer(z(5),a);X.beginPath();X.moveTo(0,8);X.lineTo(-w,0);X.lineTo(0,-len);X.lineTo(w,0);X.closePath();X.fillStyle=col;X.fill()};
 hand(hr/12*TAU,50,4.2,gold(60));hand(mn/60*TAU,74,3.2,gold(80));
 layer(z(5),sec/60*TAU);X.fillStyle='#c9583f';X.fillRect(-.6,-82,1.2,98);X.beginPath();X.arc(0,0,3.2,0,TAU);X.fill();
 // labels
 const show=cl((ex-.2)/.3,0,1)*st.op;
 tags.forEach((el,i)=>{el.style.transform=`translate(${st.cx+st.s*108}px,${st.cy-z(i)-7}px)`;el.style.opacity=show})}
function layout(){const r=an.getBoundingClientRect(),a=ease(cl(1-r.top/H,0,1)),p=cl(-r.top/(r.height-H),0,1),after=cl((-r.bottom+H)/(H*.6),0,1);
 const base=Math.min(W,H)/100,mob=W<760;
 st.cx=lerp(mob?W*.5:W*.7,mob?W*.42:W*.6,a);st.cy=lerp(mob?H*.7:H*.52,H*.56,a);st.s=lerp(base*(mob?.34:.36),base*(mob?.24:.27),a);st.sq=lerp(1,.38,a);
 st.ex=ease(cl(p*1.25,0,1));st.op=1-after;C.style.opacity=String(1-after*.88);
 const k=Math.min(6,Math.floor(st.ex*6.01));pn.textContent=String(k).padStart(2,'0');lis.forEach((l,i)=>l.classList.toggle('on',i<k))}
let hid=false;const tick=now=>{if(!running)return;layout();if(st.op>.01||!hid){draw(now);hid=st.op<=.01}raf=requestAnimationFrame(tick)};
const start=()=>{if(RM||running||document.hidden)return;running=true;raf=requestAnimationFrame(tick)},stop=()=>{running=false;cancelAnimationFrame(raf)};
size();layout();draw(performance.now());start();
addEventListener('resize',()=>{size();layout();draw(performance.now())});
document.addEventListener('visibilitychange',()=>document.hidden?stop():start());
if(RM)addEventListener('scroll',()=>{layout();draw(0)},{passive:true});
// reveals + counters
const io=new IntersectionObserver(es=>es.forEach(e=>{if(!e.isIntersecting)return;const el=e.target;el.classList.add('in');io.unobserve(el);
 el.querySelectorAll('[data-n]').forEach(b=>{const to=+b.dataset.n,t0=performance.now();(function s(t){const k=RM?1:Math.min(1,(t-t0)/2000),v=Math.round(to*(1-Math.pow(1-k,4)));b.textContent=v.toLocaleString('en-US');if(k<1)requestAnimationFrame(s)})(t0)})}),{threshold:.2});
document.querySelectorAll('.reveal').forEach((el,i)=>{el.style.transitionDelay=(i%4)*90+'ms';io.observe(el)});
document.querySelectorAll('a[href^="#"]').forEach(a=>a.addEventListener('click',e=>{const id=a.getAttribute('href');if(id.length<2)return;const t=document.querySelector(id);if(!t)return;e.preventDefault();t.scrollIntoView({behavior:RM?'auto':'smooth'})}));
</script>
</body>
</html>
```
