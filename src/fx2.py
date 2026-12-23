from fx1 import fx

AUTO = "/* auto-demo: moves on its own until the pointer moves */"

fx("comet-trail", "Comet Trail", "Cursor & Trails",
 "A glowing tail that follows the pointer and fades out smoothly behind it.",
 ["cursor","trail","canvas","glow"],
 [("LEN","trail length in points"),("HUE","base hue; it shifts along the tail"),("WIDTH","head thickness")],
r'''
<canvas id="c"></canvas>
<style>html,body{margin:0;height:100%;overflow:hidden;background:#050507;cursor:none}canvas{display:block;width:100vw;height:100vh}</style>
<script>
const c=document.getElementById('c'),x=c.getContext('2d'),d=Math.min(devicePixelRatio,2);let w,h,pts=[],m={x:0,y:0},auto=true;const LEN=40,HUE=200,WIDTH=10;
function size(){w=c.width=innerWidth*d;h=c.height=innerHeight*d}addEventListener('resize',size);size();
addEventListener('pointermove',e=>{auto=false;m.x=e.clientX*d;m.y=e.clientY*d});
(function loop(t){t/=1000;if(auto){m.x=w/2+Math.sin(t*1.3)*w*.32;m.y=h/2+Math.sin(t*2.1)*h*.28}
 const head=pts[0]||m;pts.unshift({x:head.x+(m.x-head.x)*.35,y:head.y+(m.y-head.y)*.35});if(pts.length>LEN)pts.pop();
 x.clearRect(0,0,w,h);x.lineCap='round';x.globalCompositeOperation='lighter';
 for(let i=1;i<pts.length;i++){const k=1-i/pts.length;x.strokeStyle=`hsla(${HUE+i*3},100%,65%,${k})`;x.lineWidth=WIDTH*k*d;x.shadowBlur=20*d;x.shadowColor=`hsl(${HUE},100%,60%)`;
  x.beginPath();x.moveTo(pts[i-1].x,pts[i-1].y);x.lineTo(pts[i].x,pts[i].y);x.stroke()}
 requestAnimationFrame(loop)})(0);
</script>
''')

fx("spotlight", "Spotlight Reveal", "Cursor & Trails",
 "The page is dark except for a soft circle of light around the pointer that reveals the content beneath.",
 ["cursor","css","reveal","mask"],
 [("--r","spotlight radius"),("dim color","rgba of the darkness")],
r'''
<main><h1>Look closer.</h1><p>The light follows you.</p></main><div class="dark"></div>
<style>
html,body{margin:0;height:100%;overflow:hidden;background:linear-gradient(135deg,#1d4ed8,#9333ea,#f43f5e)}
main{position:fixed;inset:0;display:grid;place-content:center;text-align:center;color:#fff;font-family:-apple-system,system-ui,sans-serif}
h1{font-size:11vmin;margin:0;letter-spacing:-.04em}p{opacity:.8;font-size:3.4vmin}
.dark{--x:50%;--y:50%;--r:22vmin;position:fixed;inset:0;pointer-events:none;background:radial-gradient(circle var(--r) at var(--x) var(--y),transparent 0,rgba(0,0,0,.6) 60%,rgba(0,0,0,.96) 100%)}
</style>
<script>
const s=document.querySelector('.dark');let auto=true,tx=innerWidth/2,ty=innerHeight/2,cx=tx,cy=ty;
addEventListener('pointermove',e=>{auto=false;tx=e.clientX;ty=e.clientY});
(function loop(t){if(auto){tx=innerWidth/2+Math.cos(t/900)*innerWidth*.3;ty=innerHeight/2+Math.sin(t/700)*innerHeight*.25}
 cx+=(tx-cx)*.12;cy+=(ty-cy)*.12;s.style.setProperty('--x',cx+'px');s.style.setProperty('--y',cy+'px');requestAnimationFrame(loop)})(0);
</script>
''')

fx("ring-cursor", "Ring Cursor", "Cursor & Trails",
 "A custom cursor: a crisp dot plus a lagging ring that grows over links and buttons.",
 ["cursor","custom-cursor","hover","ui"],
 [("ease (.15)","how far the ring lags"),("hover selector","which elements make it grow")],
r'''
<nav><a href="#">Work</a><a href="#">About</a><button>Contact</button></nav>
<div class="dot"></div><div class="ring"></div>
<style>
html,body{margin:0;height:100%;overflow:hidden;background:#f5f5f7;cursor:none;font-family:-apple-system,system-ui,sans-serif}
nav{position:fixed;inset:0;display:flex;gap:6vmin;align-items:center;justify-content:center;font-size:5vmin;font-weight:600}
a,button{color:#111;text-decoration:none;background:none;border:0;font:inherit;cursor:none}
.dot,.ring{position:fixed;left:0;top:0;pointer-events:none;border-radius:50%;translate:-50% -50%}
.dot{width:6px;height:6px;background:#111}
.ring{width:36px;height:36px;border:1.5px solid #111;transition:width .25s,height .25s,background .25s,border-color .25s}
.ring.big{width:72px;height:72px;background:#1112;border-color:transparent}
</style>
<script>
const dot=document.querySelector('.dot'),ring=document.querySelector('.ring');let mx=innerWidth/2,my=innerHeight/2,rx=mx,ry=my,auto=true;
addEventListener('pointermove',e=>{auto=false;mx=e.clientX;my=e.clientY});
document.querySelectorAll('a,button').forEach(el=>{el.onpointerenter=()=>ring.classList.add('big');el.onpointerleave=()=>ring.classList.remove('big')});
(function loop(t){if(auto){mx=innerWidth/2+Math.sin(t/800)*innerWidth*.3;my=innerHeight/2+Math.cos(t/1100)*innerHeight*.1;
  const over=document.elementFromPoint(mx,my);ring.classList.toggle('big',!!over&&over.matches('a,button'))}
 rx+=(mx-rx)*.15;ry+=(my-ry)*.15;dot.style.transform=`translate(${mx}px,${my}px)`;ring.style.transform=`translate(${rx}px,${ry}px)`;requestAnimationFrame(loop)})(0);
</script>
''')

fx("sparkle-trail", "Sparkle Trail", "Cursor & Trails",
 "Tiny stars burst from the pointer and fall away with gravity, twinkling as they fade.",
 ["cursor","particles","playful","canvas"],
 [("PER_FRAME","sparkles spawned per frame"),("GRAVITY","fall speed"),("COLORS","palette")],
r'''
<canvas id="c"></canvas>
<style>html,body{margin:0;height:100%;overflow:hidden;background:#0c0a1a}canvas{display:block;width:100vw;height:100vh}</style>
<script>
const c=document.getElementById('c'),x=c.getContext('2d'),d=Math.min(devicePixelRatio,2);let w,h,p=[],m={x:0,y:0},auto=true;
const PER_FRAME=3,GRAVITY=.06,COLORS=['#fff','#ffd36e','#ff8fd8','#8fd3ff'];
function size(){w=c.width=innerWidth*d;h=c.height=innerHeight*d}addEventListener('resize',size);size();
addEventListener('pointermove',e=>{auto=false;m.x=e.clientX*d;m.y=e.clientY*d});
function star(cx,cy,r){x.beginPath();for(let i=0;i<8;i++){const a=i*Math.PI/4,rr=i%2?r*.35:r;x.lineTo(cx+Math.cos(a)*rr,cy+Math.sin(a)*rr)}x.fill()}
(function loop(t){t/=1000;if(auto){m.x=w/2+Math.cos(t*1.2)*w*.3;m.y=h/2+Math.sin(t*2.4)*h*.22}
 for(let i=0;i<PER_FRAME;i++)p.push({x:m.x,y:m.y,vx:(Math.random()-.5)*3*d,vy:(Math.random()-1)*2*d,life:1,r:(2+Math.random()*4)*d,c:COLORS[Math.random()*COLORS.length|0]});
 x.clearRect(0,0,w,h);for(const s of p){s.vy+=GRAVITY*d;s.x+=s.vx;s.y+=s.vy;s.life-=.018;x.globalAlpha=Math.max(0,s.life)*(.6+.4*Math.sin(t*20+s.r));x.fillStyle=s.c;star(s.x,s.y,s.r*s.life)}
 p=p.filter(s=>s.life>0);x.globalAlpha=1;requestAnimationFrame(loop)})(0);
</script>
''')

fx("ink-ribbon", "Silk Ribbon", "Cursor & Trails",
 "A smooth spring-driven ribbon that flows after the pointer like a strip of silk.",
 ["cursor","trail","spring","elegant"],
 [("SEG","number of segments"),("SPRING / FRICTION","how loose the ribbon feels"),("gradient stops","ribbon colors")],
r'''
<canvas id="c"></canvas>
<style>html,body{margin:0;height:100%;overflow:hidden;background:#fafafa}canvas{display:block;width:100vw;height:100vh}</style>
<script>
const c=document.getElementById('c'),x=c.getContext('2d'),d=Math.min(devicePixelRatio,2);let w,h,m={x:0,y:0},auto=true;const SEG=30,SPRING=.45,FRICTION=.5;
const pts=Array.from({length:SEG},()=>({x:0,y:0,vx:0,vy:0}));
function size(){w=c.width=innerWidth*d;h=c.height=innerHeight*d}addEventListener('resize',size);size();
addEventListener('pointermove',e=>{auto=false;m.x=e.clientX*d;m.y=e.clientY*d});
(function loop(t){t/=1000;if(auto){m.x=w/2+Math.sin(t*.9)*w*.33;m.y=h/2+Math.sin(t*1.7)*h*.3}
 let tx=m.x,ty=m.y;for(const p of pts){p.vx+=(tx-p.x)*SPRING;p.vy+=(ty-p.y)*SPRING;p.vx*=FRICTION;p.vy*=FRICTION;p.x+=p.vx;p.y+=p.vy;tx=p.x;ty=p.y}
 x.clearRect(0,0,w,h);const g=x.createLinearGradient(pts[0].x,pts[0].y,pts[SEG-1].x,pts[SEG-1].y);g.addColorStop(0,'#111');g.addColorStop(.5,'#6d5dfc');g.addColorStop(1,'#ff6fae00');
 x.strokeStyle=g;x.lineCap=x.lineJoin='round';
 for(let i=1;i<SEG-1;i++){x.lineWidth=(1-i/SEG)*14*d;x.beginPath();x.moveTo((pts[i-1].x+pts[i].x)/2,(pts[i-1].y+pts[i].y)/2);x.quadraticCurveTo(pts[i].x,pts[i].y,(pts[i].x+pts[i+1].x)/2,(pts[i].y+pts[i+1].y)/2);x.stroke()}
 requestAnimationFrame(loop)})(0);
</script>
''')

TXT = "html,body{margin:0;height:100%;overflow:hidden;display:grid;place-items:center;font-family:-apple-system,BlinkMacSystemFont,'SF Pro Display',system-ui,sans-serif}"

fx("shimmer-text", "Shimmer Text", "Text",
 "A band of light sweeps across a headline, like the shine on brushed metal. CSS only.",
 ["text","css-only","gradient","headline"],
 [("background gradient","base and highlight colors"),("animation duration","sweep speed")],
r'''
<h1>Brilliant. Beyond.</h1>
<style>
''' + TXT + r'''
body{background:#000}
h1{font-size:13vmin;letter-spacing:-.045em;margin:0;font-weight:700;
background:linear-gradient(110deg,#6e6e73 35%,#fff 50%,#6e6e73 65%) 0 0/250% 100%;-webkit-background-clip:text;background-clip:text;color:transparent;animation:shine 3.2s ease-in-out infinite}
@keyframes shine{from{background-position:120% 0}to{background-position:-120% 0}}
</style>
''')

fx("scramble-text", "Decode Text", "Text",
 "Letters scramble through random characters and lock into place one by one, cycling through phrases.",
 ["text","js","cyber","hero"],
 [("PHRASES","list of lines to cycle"),("CHARS","scramble alphabet"),("hold time","pause between phrases (ms)")],
r'''
<h1 id="t"></h1>
<style>
''' + TXT + r'''
body{background:#0a0a0a;color:#f5f5f7}h1{font:600 8vmin/1 ui-monospace,SFMono-Regular,Menlo,monospace;letter-spacing:-.02em;margin:0}
h1 span{color:#4ade80}
</style>
<script>
const PHRASES=['Design is how it works.','Ship it today.','Make it feel alive.'],CHARS='!<>-_\\/[]{}=+*^?#ABCDEF0123';const el=document.getElementById('t');
function run(to){return new Promise(res=>{const q=[...to].map((ch,i)=>({ch,start:Math.random()*20|0,end:20+i*1.5+Math.random()*10|0}));let f=0;
 (function step(){let out='',done=0;for(const o of q){if(f>=o.end){done++;out+=o.ch}else if(f>=o.start)out+=`<span>${CHARS[Math.random()*CHARS.length|0]}</span>`;else out+='&nbsp;'}
  el.innerHTML=out;f++;done===q.length?res():requestAnimationFrame(step)})()})}
(async()=>{let i=0;for(;;){await run(PHRASES[i++%PHRASES.length]);await new Promise(r=>setTimeout(r,1600))}})();
</script>
''')

fx("rise-reveal", "Rise Reveal", "Text",
 "Each word slides up from behind a mask in a soft stagger. The classic premium product-page entrance.",
 ["text","css","stagger","entrance"],
 [("--d","delay step between words"),("easing","cubic-bezier of the rise"),("loop","remove the setInterval to play once")],
r'''
<h1 id="t">Light. Years ahead.</h1>
<style>
''' + TXT + r'''
body{background:#fff;color:#1d1d1f}h1{font-size:11vmin;letter-spacing:-.05em;margin:0;font-weight:700;text-align:center}
.w{display:inline-block;overflow:hidden;vertical-align:top;padding-bottom:.08em}
.w>span{display:inline-block;transform:translateY(110%);animation:up .9s cubic-bezier(.2,.8,.2,1) forwards;animation-delay:calc(var(--i)*90ms)}
@keyframes up{to{transform:none}}
</style>
<script>
const el=document.getElementById('t'),txt=el.textContent;
function play(){el.innerHTML=txt.split(' ').map((w,i)=>`<span class="w"><span style="--i:${i}">${w}</span></span>`).join(' ')}
play();setInterval(play,3500);
</script>
''')

fx("typewriter", "Typewriter", "Text",
 "Types a phrase, pauses, erases, and moves to the next, with a blinking caret.",
 ["text","js","hero","loop"],
 [("WORDS","rotating words"),("TYPE / ERASE ms","speed per character"),("caret color","--caret")],
r'''
<h1>Build something <span id="w"></span><i></i></h1>
<style>
''' + TXT + r'''
body{background:#0b0b0f;color:#f5f5f7}h1{font-size:7vmin;letter-spacing:-.03em;font-weight:600;margin:0 6vw}
#w{background:linear-gradient(90deg,#60a5fa,#c084fc);-webkit-background-clip:text;background-clip:text;color:transparent}
i{display:inline-block;width:.06em;height:.9em;background:#c084fc;margin-left:.06em;vertical-align:-.08em;animation:b 1s steps(1) infinite}
@keyframes b{50%{opacity:0}}
</style>
<script>
const WORDS=['beautiful.','fast.','that lasts.'],TYPE=70,ERASE=40,el=document.getElementById('w');let i=0;
const sleep=ms=>new Promise(r=>setTimeout(r,ms));
(async()=>{for(;;){const wd=WORDS[i++%WORDS.length];for(let k=1;k<=wd.length;k++){el.textContent=wd.slice(0,k);await sleep(TYPE)}await sleep(1400);
 for(let k=wd.length;k>=0;k--){el.textContent=wd.slice(0,k);await sleep(ERASE)}await sleep(300)}})();
</script>
''')

fx("glitch-text", "Glitch Text", "Text",
 "Split RGB channels and sliced jitter, firing in short bursts like a corrupted signal.",
 ["text","css-only","glitch","cyber"],
 [("--a / --b","the two offset channel colors"),("animation timing","burst frequency")],
r'''
<h1 data-t="SIGNAL">SIGNAL</h1>
<style>
''' + TXT + r'''
body{background:#050505}h1{position:relative;font-size:16vmin;font-weight:800;letter-spacing:-.04em;margin:0;color:#fff;--a:#00f0ff;--b:#ff2a6d}
h1::before,h1::after{content:attr(data-t);position:absolute;inset:0;mix-blend-mode:screen}
h1::before{color:var(--a);animation:g1 2.5s infinite steps(1)}h1::after{color:var(--b);animation:g2 2.5s infinite steps(1)}
@keyframes g1{0%,86%,100%{transform:none;clip-path:inset(0)}88%{transform:translate(-4px,2px);clip-path:inset(10% 0 55% 0)}91%{transform:translate(5px,-1px);clip-path:inset(60% 0 8% 0)}94%{transform:translate(-2px,0);clip-path:inset(30% 0 40% 0)}}
@keyframes g2{0%,86%,100%{transform:none;clip-path:inset(0)}89%{transform:translate(4px,-2px);clip-path:inset(50% 0 20% 0)}92%{transform:translate(-5px,1px);clip-path:inset(5% 0 70% 0)}95%{transform:translate(3px,0);clip-path:inset(70% 0 5% 0)}}
</style>
''')

fx("gradient-border-text", "Outline Fill", "Text",
 "Outlined letters that fill with color from left to right, then drain away. Pure CSS.",
 ["text","css-only","outline","hover"],
 [("-webkit-text-stroke","outline width and color"),("fill gradient","the color that fills in")],
r'''
<h1 data-t="Create">Create</h1>
<style>
''' + TXT + r'''
body{background:#f5f5f7}h1{position:relative;font-size:18vmin;font-weight:800;letter-spacing:-.05em;margin:0;color:transparent;-webkit-text-stroke:2px #1d1d1f}
h1::after{content:attr(data-t);position:absolute;inset:0;-webkit-text-stroke:0;background:linear-gradient(90deg,#ff375f,#5e5ce6);-webkit-background-clip:text;background-clip:text;color:transparent;clip-path:inset(0 100% 0 0);animation:f 3.4s cubic-bezier(.7,0,.3,1) infinite}
@keyframes f{45%,55%{clip-path:inset(0 0 0 0)}100%{clip-path:inset(0 0 0 100%)}}
</style>
''')
