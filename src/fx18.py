# Batch 18: modern product and SaaS landing pages, in the spirit of award-winning tech sites
# (glowing grid floors, beam borders, spotlight cards, bento reveals, terminals, globes, docks,
# palettes, tickers, streaming chat). 80 effects across all ten categories. All original work:
# no brand names, logos or copies of real sites, no external libraries.
import json, math, random
from fx1 import fx, FX
from fx3 import shader
from fx5 import css
from fx6 import btn, JS
from fx8 import page, AUTOSCROLL
from fx12 import cv, PTR, P3, TOG
from fx14 import S, CL, ON

_START = len(FX)
RM = "const RM=matchMedia('(prefers-reduced-motion: reduce)').matches;\n"
SANS = "-apple-system,BlinkMacSystemFont,'Segoe UI',system-ui,sans-serif"
MONO = "ui-monospace,SFMono-Regular,Menlo,Consolas,monospace"


def cvr(bg, js, warm=1, html="", style=""):
    """Full-screen 2D canvas in device pixels. js defines frame() and may set onsize. Reduced motion renders a still."""
    return ('<canvas id="c"></canvas>' + html + r'''
<style>html,body{margin:0;height:100%;overflow:hidden;background:''' + bg + r'''}canvas{display:block;width:100vw;height:100vh}''' + style + r'''</style>
<script>
const c=document.getElementById('c'),x=c.getContext('2d'),d=Math.min(devicePixelRatio,2),R=Math.random,RM=matchMedia('(prefers-reduced-motion: reduce)').matches;
let w=0,h=0,T=0,m={x:-1e4,y:-1e4,down:false},onsize=()=>{};
function size(){w=c.width=Math.round(innerWidth*d);h=c.height=Math.round(innerHeight*d);onsize();if(RM)still()}
addEventListener('resize',size);
addEventListener('pointermove',e=>{m.x=e.clientX*d;m.y=e.clientY*d});addEventListener('pointerleave',()=>{m.x=m.y=-1e4});
addEventListener('pointerdown',()=>m.down=true);addEventListener('pointerup',()=>m.down=false);
''' + js.strip() + r'''
function still(){for(let i=0;i<''' + str(warm) + r''';i++){T=6+i/60;frame()}}
size();if(!RM)(function L(ms){T=ms/1000;frame();requestAnimationFrame(L)})(0);
</script>
''')


def SH(slug, name, summary, tags, params, body):
    fx(slug, name, "Shaders", summary + " WebGL, one fragment shader.", ["webgl", "shader"] + tags,
       params + [("t multiplier", "overall animation speed")], shader(body))


def KV(slug, name, cat, summary, tags, params, bg, js, warm=1, html="", style=""):
    fx(slug, name, cat, summary, tags, params, cvr(bg, js, warm, html, style))


def D(slug, name, cat, summary, html, style, js="", bg="#07070b", fg="#ededf2", tags=None, params=None):
    """Full-viewport DOM effect (no centering)."""
    st = ("body{background:" + bg + ";color:" + fg + ";font-family:" + SANS + ";-webkit-font-smoothing:antialiased}" + style)
    fx(slug, name, cat, summary, tags or ["js", "css", "ui"], params or [], page(st, html, (RM + js) if js else ""))


def C(slug, name, cat, summary, html, style, js="", bg="#07070b", fg="#ededf2", tags=None, params=None):
    """Centered DOM effect on the css() stage."""
    code = css(html, style, bg, fg) + (("<script>\n" + RM + js.strip() + "\n</script>\n") if js else "")
    fx(slug, name, cat, summary, tags or ["css", "ui"], params or [], code)


# Pointer with auto-demo (CSS px); call pt(t) each frame.
AUTO = r'''let mx=innerWidth/2,my=innerHeight/2,auto=true;addEventListener('pointermove',e=>{auto=false;mx=e.clientX;my=e.clientY});
function pt(t){if(!auto||RM)return;const s=1,W=innerWidth,H=innerHeight;mx=W/2+Math.sin(t*.0009*s)*W*.3+Math.sin(t*.0023*s)*W*.05;my=H/2+Math.sin(t*.0014*s+1)*H*.26}
'''

# ======================================================================== BACKGROUNDS
KV("pulse-grid-floor", "Pulse Grid Floor", "Backgrounds",
   "A dark perspective grid floor scrolls toward a violet horizon glow while light packets race down its lanes toward the viewer.",
   ["canvas", "grid", "perspective", "hero", "glow"],
   [("f = h*.55", "camera focal length (grid steepness)"), ("R()<.08", "how often new packets launch"), ("hue 250 / 190", "packet colours, violet and cyan")],
   "#04050a", r'''
let P=[],lt=0;
function spawn(z){P.push({i:Math.round((R()-.5)*18),z:z??30,v:5+R()*7,hue:R()<.55?250:190})}
onsize=()=>{P=[];for(let k=0;k<10;k++)spawn(2+R()*26)};
function frame(){const cx=w/2,hz=h*.38,f=h*.55,dt=Math.min(.05,Math.max(0,T-lt));lt=T;
 x.fillStyle='#04050a';x.fillRect(0,0,w,h);
 let g=x.createRadialGradient(cx,hz,0,cx,hz,w*.75);g.addColorStop(0,'rgba(124,108,255,.42)');g.addColorStop(.35,'rgba(60,80,200,.12)');g.addColorStop(1,'rgba(0,0,0,0)');x.fillStyle=g;x.fillRect(0,0,w,h);
 const pr=(X,Z)=>[cx+X/Z*f,hz+1.2/Z*f];
 const lg=x.createLinearGradient(0,hz,0,h);lg.addColorStop(0,'rgba(140,150,255,0)');lg.addColorStop(.2,'rgba(140,150,255,.16)');lg.addColorStop(1,'rgba(150,160,255,.5)');
 x.strokeStyle=lg;x.lineWidth=d;x.beginPath();
 for(let i=-40;i<=40;i++){const a=pr(i,60),b=pr(i,.3);x.moveTo(a[0],a[1]);x.lineTo(b[0],b[1])}
 const off=(T*1.6)%1;for(let k=0;k<60;k++){const Z=.3+k+1-off;const y=pr(0,Z)[1];if(y>h)continue;x.moveTo(0,y);x.lineTo(w,y)}x.stroke();
 if(R()<.08)spawn();x.globalCompositeOperation='lighter';x.lineCap='round';
 for(let j=P.length-1;j>=0;j--){const p=P[j];p.z-=p.v*dt;if(p.z<.45){P.splice(j,1);continue}
  const a=pr(p.i,p.z),b=pr(p.i,p.z+1.6),s=Math.min(1,3/p.z);
  const sg=x.createLinearGradient(b[0],b[1],a[0],a[1]);sg.addColorStop(0,`hsla(${p.hue},100%,70%,0)`);sg.addColorStop(1,`hsla(${p.hue},100%,75%,${.9*s})`);
  x.strokeStyle=sg;x.lineWidth=(1+2.2*s)*d;x.beginPath();x.moveTo(b[0],b[1]);x.lineTo(a[0],a[1]);x.stroke();
  x.fillStyle=`hsla(${p.hue},100%,82%,${s})`;x.beginPath();x.arc(a[0],a[1],(1.4+3*s)*d,0,7);x.fill()}
 x.globalCompositeOperation='source-over';
 const hl=x.createLinearGradient(0,0,w,0);hl.addColorStop(0,'rgba(180,170,255,0)');hl.addColorStop(.5,'rgba(200,190,255,.85)');hl.addColorStop(1,'rgba(180,170,255,0)');x.fillStyle=hl;x.fillRect(0,hz-d*.5,w,d);
 g=x.createLinearGradient(0,0,0,hz);g.addColorStop(0,'#04050a');g.addColorStop(1,'rgba(4,5,10,0)');x.fillStyle=g;x.fillRect(0,0,w,hz)}
''', warm=60)

KV("hero-mesh-glow", "Hero Mesh Glow", "Backgrounds",
   "Five large colour pools of indigo, cyan and pink drift and blend additively under a fine dot grid that fades out toward the fold.",
   ["canvas", "gradient", "mesh", "hero", "ambient"],
   [("COLS", "the five pool colours"), ("r = .48", "pool size relative to the screen"), (".dots mask", "where the dot grid fades out")],
   "#06061a", r'''
const COLS=['#6d5dfc','#22d3ee','#f472b6','#3b82f6','#a78bfa'];
function frame(){x.globalCompositeOperation='source-over';x.fillStyle='#06061a';x.fillRect(0,0,w,h);x.globalCompositeOperation='lighter';
 const M=Math.max(w,h);COLS.forEach((c,i)=>{const a=T*.11+i*1.7,px=w*(.5+.36*Math.sin(a*1.3+i)),py=h*(.42+.3*Math.cos(a*.9+i*2.1)),r=M*(.42+.06*Math.sin(a*2+i));
  const g=x.createRadialGradient(px,py,0,px,py,r);g.addColorStop(0,c+'88');g.addColorStop(.5,c+'2a');g.addColorStop(1,c+'00');x.fillStyle=g;x.fillRect(0,0,w,h)});
 x.globalCompositeOperation='source-over';const v=x.createLinearGradient(0,h*.55,0,h);v.addColorStop(0,'rgba(6,6,26,0)');v.addColorStop(1,'rgba(6,6,26,.92)');x.fillStyle=v;x.fillRect(0,0,w,h)}
''', html='<div class="dots"></div><div class="hc"><span>Now in public beta</span><h1>Build the thing<br>you keep sketching.</h1></div>',
   style=".dots{position:fixed;inset:0;background:radial-gradient(#ffffff30 1px,transparent 1.3px) 0 0/22px 22px;-webkit-mask:linear-gradient(#000 20%,transparent 75%);mask:linear-gradient(#000 20%,transparent 75%);pointer-events:none}"
   ".hc{position:fixed;inset:0;display:grid;place-content:center;justify-items:center;gap:20px;text-align:center;color:#fff;font-family:" + SANS + "}"
   ".hc span{font-size:12px;padding:6px 12px;border-radius:99px;background:#ffffff14;box-shadow:inset 0 0 0 1px #ffffff26;backdrop-filter:blur(8px)}"
   ".hc h1{margin:0;font-size:clamp(28px,7vmin,64px);line-height:1.04;letter-spacing:-.045em;font-weight:650}")

D("grid-beams", "Grid Beams", "Backgrounds",
  "Comet-like beams of light shoot along the lines of a faint square grid, vertically and horizontally, behind a vignetted hero.",
  '<div class="hc"><small>Infrastructure</small><h1>Every request,<br>accounted for.</h1></div>',
  ".bm{position:fixed;pointer-events:none;will-change:transform}.bm.v{top:0;width:1px;height:160px;background:linear-gradient(transparent,#8b7cff,#fff);box-shadow:0 0 10px #8b7cff}"
  ".bm.hz{left:0;height:1px;width:160px;background:linear-gradient(90deg,transparent,#22d3ee,#fff);box-shadow:0 0 10px #22d3ee}.bm.v.rv{background:linear-gradient(#fff,#8b7cff,transparent)}.bm.hz.rv{background:linear-gradient(90deg,#fff,#22d3ee,transparent)}"
  "body{background-image:linear-gradient(#ffffff0e 1px,transparent 1px),linear-gradient(90deg,#ffffff0e 1px,transparent 1px);background-size:64px 64px}"
  "body::after{content:'';position:fixed;inset:0;background:radial-gradient(ellipse 60% 55% at 50% 45%,transparent,#07070b 85%);pointer-events:none;z-index:2}"
  ".hc{position:fixed;inset:0;z-index:3;display:grid;place-content:center;justify-items:center;gap:14px;text-align:center}.hc small{font:500 11px " + MONO + ";letter-spacing:.2em;text-transform:uppercase;color:#a5a3ff}"
  ".hc h1{margin:0;font-size:clamp(28px,7.5vmin,68px);line-height:1.02;letter-spacing:-.045em;font-weight:650;background:linear-gradient(#fff,#a1a1b5);-webkit-background-clip:text;background-clip:text;color:transparent}",
  r'''const G=64;
function beam(){const v=Math.random()<.6,back=Math.random()<.3,e=document.createElement('i');e.className='bm '+(v?'v':'hz')+(back?' rv':'');const n=Math.floor((v?innerWidth:innerHeight)/G),k=1+Math.floor(Math.random()*Math.max(1,n-1));
 if(v)e.style.left=k*G+'px';else e.style.top=k*G+'px';document.body.appendChild(e);const L=(v?innerHeight:innerWidth)+160,ax=v?'Y':'X';
 const fr=[{transform:`translate${ax}(-160px)`},{transform:`translate${ax}(${L}px)`}];if(back)fr.reverse();
 const a=e.animate(fr,{duration:1700+Math.random()*1700,easing:'cubic-bezier(.45,0,.25,1)'});a.onfinish=()=>e.remove()}
if(RM){for(let i=0;i<5;i++)beam();document.getAnimations().forEach(a=>{a.currentTime=700;a.pause()})}else{beam();setInterval(beam,520)}''',
  tags=["css", "grid", "beams", "hero", "js"],
  params=[("G", "grid cell size in px (match background-size)"), ("520 (ms)", "time between beams"), ("beam gradients", ".bm.v / .bm.hz colours and length")])

D("cursor-dot-spotlight", "Dot Matrix Spotlight", "Backgrounds",
  "A faint dot matrix lights up in an indigo-to-cyan gradient wherever the pointer hovers, with a soft halo, behind a frosted card.",
  '<div class="dt"></div><div class="lit"></div><div class="halo"></div><div class="card"><small>Realtime</small><b>Insights the moment<br>they happen.</b></div>',
  ".dt,.lit,.halo{position:fixed;inset:0;pointer-events:none}.dt{background:radial-gradient(#ffffff18 1.1px,transparent 1.5px) 0 0/18px 18px}"
  ".lit{background:linear-gradient(120deg,#818cf8,#22d3ee 50%,#f0abfc);-webkit-mask:radial-gradient(#000 1.3px,transparent 1.7px) 0 0/18px 18px,radial-gradient(220px circle at var(--x,50%) var(--y,50%),#000,transparent 70%);-webkit-mask-composite:source-in;mask:radial-gradient(#000 1.3px,transparent 1.7px) 0 0/18px 18px,radial-gradient(220px circle at var(--x,50%) var(--y,50%),#000,transparent 70%);mask-composite:intersect}"
  ".halo{background:radial-gradient(360px circle at var(--x,50%) var(--y,50%),#6366f11f,transparent 70%)}"
  ".card{position:fixed;left:50%;top:50%;transform:translate(-50%,-50%);padding:28px 34px;border-radius:18px;background:#0b0b12b3;backdrop-filter:blur(10px);-webkit-backdrop-filter:blur(10px);box-shadow:inset 0 0 0 1px #ffffff1a,0 30px 60px #0008}"
  ".card small{display:block;font:500 11px " + MONO + ";letter-spacing:.18em;text-transform:uppercase;color:#7dd3fc;margin-bottom:10px}.card b{font-size:clamp(20px,4.4vmin,34px);line-height:1.1;letter-spacing:-.035em;font-weight:600}",
  AUTO + r'''const b=document.body.style,set=()=>{b.setProperty('--x',mx+'px');b.setProperty('--y',my+'px')};
if(RM){set();addEventListener('pointermove',set)}else(function l(t){pt(t);set();requestAnimationFrame(l)})(0);''',
  tags=["css", "mask", "dots", "cursor", "interactive"],
  params=[("18px", "dot spacing (keep both masks equal)"), ("220px circle", "spotlight radius"), ("linear-gradient(120deg,...)", "lit dot colours")])

KV("data-flow-lines", "Data Flow Lines", "Backgrounds",
   "Six curved wires feed glowing pulses into a central core chip, which flashes and sends them on along six wires to the other side.",
   ["canvas", "data", "lines", "tech", "flow"],
   [("n = 6", "wires per side"), ("p.v", "pulse speed"), ("hue 250 / 190", "incoming and outgoing pulse colours")],
   "#05060c", r'''
let A=[],B=[],Q=[],flash=0,cw=0,ch=0;
onsize=()=>{A=[];B=[];Q=[];const cx=w/2,cy=h/2,n=6;cw=Math.min(w*.18,170*d);ch=cw*.62;
 for(let i=0;i<n;i++){const y=h*(.14+.72*i/(n-1)),o=(i-(n-1)/2)*ch*.13;
  A.push([[w*.05,y],[w*.28,y],[cx-cw*1.3,cy+o],[cx-cw/2,cy+o]]);B.push([[cx+cw/2,cy+o],[cx+cw*1.3,cy+o],[w*.72,y],[w*.95,y]])}
 for(let k=0;k<5;k++)Q.push({c:A[k%6],t:R(),v:.25+R()*.2,hue:250,side:0})};
const bz=(P,t)=>{const u=1-t;return[u*u*u*P[0][0]+3*u*u*t*P[1][0]+3*u*t*t*P[2][0]+t*t*t*P[3][0],u*u*u*P[0][1]+3*u*u*t*P[1][1]+3*u*t*t*P[2][1]+t*t*t*P[3][1]]};
let lt=0;
function frame(){const dt=Math.min(.05,Math.max(0,T-lt));lt=T;x.fillStyle='#05060c';x.fillRect(0,0,w,h);const cx=w/2,cy=h/2;
 x.lineWidth=d;x.strokeStyle='rgba(255,255,255,.08)';for(const P of A.concat(B)){x.beginPath();x.moveTo(...P[0]);x.bezierCurveTo(...P[1],...P[2],...P[3]);x.stroke()}
 for(const P of A.concat(B)){const e=A.includes(P)?P[0]:P[3];x.strokeStyle='rgba(255,255,255,.25)';x.fillStyle='#05060c';x.beginPath();x.arc(e[0],e[1],4*d,0,7);x.fill();x.stroke()}
 if(R()<.04&&Q.length<16)Q.push({c:A[R()*6|0],t:0,v:.25+R()*.25,hue:250,side:0});
 x.globalCompositeOperation='lighter';x.lineCap='round';
 for(let j=Q.length-1;j>=0;j--){const q=Q[j];q.t+=q.v*dt;if(q.t>=1){Q.splice(j,1);if(!q.side){flash=1;Q.push({c:B[R()*6|0],t:0,v:.25+R()*.25,hue:190,side:1})}continue}
  for(let k=0;k<14;k++){const tt=q.t-k*.012;if(tt<0)break;const p=bz(q.c,tt),a=(1-k/14);x.fillStyle=`hsla(${q.hue},100%,${70+a*15}%,${a*.8})`;x.beginPath();x.arc(p[0],p[1],(1+a*2.4)*d,0,7);x.fill()}}
 x.globalCompositeOperation='source-over';flash*=.93;
 x.save();x.shadowColor=`rgba(124,108,255,${.35+flash*.6})`;x.shadowBlur=(30+flash*50)*d;x.fillStyle='#0c0e1c';x.beginPath();x.roundRect(cx-cw/2,cy-ch/2,cw,ch,14*d);x.fill();x.restore();
 const sg=x.createLinearGradient(cx-cw/2,cy-ch/2,cx+cw/2,cy+ch/2);sg.addColorStop(0,'#8b7cff');sg.addColorStop(1,'#22d3ee');x.strokeStyle=sg;x.lineWidth=1.2*d;x.beginPath();x.roundRect(cx-cw/2,cy-ch/2,cw,ch,14*d);x.stroke();
 x.fillStyle=`rgba(230,232,255,${.75+flash*.25})`;x.font=`600 ${Math.round(ch*.2)}px ui-monospace,Menlo,monospace`;x.textAlign='center';x.textBaseline='middle';x.fillText('core',cx,cy);
 x.fillStyle='rgba(160,165,200,.6)';x.font=`500 ${Math.round(ch*.1)}px ui-monospace,Menlo,monospace`;x.fillText(`${(1200+Math.sin(T)*80|0)} req/s`,cx,cy+ch*.25)}
''', warm=90)

fx("hero-light-rays", "Hero Light Rays", "Backgrounds",
   "Soft volumetric rays fan down from a bright point above the headline, shimmering as two striped light layers turn against each other.",
   ["css", "light", "rays", "hero", "dark"],
   [("repeating-conic-gradient", "ray width and spacing"), ("--a keyframes", "how far the rays sway"), (".src", "the bright light source")],
   page("@property --a{syntax:'<angle>';inherits:false;initial-value:0deg}body{background:#030308;font-family:" + SANS + ";color:#fff}"
        ".ry{position:fixed;left:50%;top:-8vh;width:180vmax;height:120vh;margin-left:-90vmax;background:repeating-conic-gradient(from calc(170deg + var(--a)) at 50% 0,#a5b4fc00 0deg,#a5b4fc40 1.6deg,#a5b4fc00 4.2deg);"
        "-webkit-mask:radial-gradient(ellipse 45% 80% at 50% 0,#000 10%,transparent 75%);mask:radial-gradient(ellipse 45% 80% at 50% 0,#000 10%,transparent 75%);filter:blur(5px);animation:sw 9s ease-in-out infinite alternate}"
        ".ry.b{background:repeating-conic-gradient(from calc(172deg - var(--a)) at 50% 0,#67e8f900 0deg,#67e8f92e 2.4deg,#67e8f900 6.1deg);animation-duration:13s;mix-blend-mode:screen}"
        ".src{position:fixed;left:50%;top:-6vh;width:70vmin;height:16vh;margin-left:-35vmin;border-radius:50%;background:radial-gradient(closest-side,#fff,#c7d2fe88 40%,transparent);filter:blur(8px);animation:br 5s ease-in-out infinite alternate}"
        ".hc{position:fixed;inset:0;display:grid;place-content:center;justify-items:center;gap:16px;text-align:center;padding-top:10vh}.hc h1{margin:0;font-size:clamp(30px,8vmin,76px);line-height:1;letter-spacing:-.05em;font-weight:650;background:linear-gradient(#fff 30%,#8a8aa3);-webkit-background-clip:text;background-clip:text;color:transparent}"
        ".hc p{margin:0;color:#9b9bb0;font-size:clamp(13px,2.2vmin,17px)}"
        "@keyframes sw{from{--a:-4deg}to{--a:4deg}}@keyframes br{to{opacity:.7;transform:scaleX(.85)}}",
        '<div class="ry"></div><div class="ry b"></div><div class="src"></div><div class="hc"><h1>Light the way<br>to production.</h1><p>Previews, checks and rollbacks in one place.</p></div>'))

KV("isometric-tile-pulse", "Isometric Tile Pulse", "Backgrounds",
   "An isometric field of small cubes rises and falls in rings around a wandering source, their lit tops shifting from indigo to cyan.",
   ["canvas", "isometric", "3d", "wave", "grid"],
   [("N = 16", "cubes per side"), ("dist*.62 - T*2.4", "ring spacing and speed"), ("s*1.7", "maximum cube height")],
   "#06060d", r'''
const N=16;
function face(pts,col){x.fillStyle=col;x.beginPath();x.moveTo(pts[0],pts[1]);for(let i=2;i<pts.length;i+=2)x.lineTo(pts[i],pts[i+1]);x.closePath();x.fill()}
function frame(){x.fillStyle='#06060d';x.fillRect(0,0,w,h);const s=Math.min(w*.46/N,h*.62/N),cx=w/2,cy=h/2-N*s*.5+s*.6;
 const si=N/2+Math.sin(T*.5)*N*.3,sj=N/2+Math.cos(T*.37)*N*.3;
 for(let j=0;j<N;j++)for(let i=0;i<N;i++){const dist=Math.hypot(i-si,j-sj),k=Math.pow(Math.sin(dist*.62-T*2.4)*.5+.5,3)*Math.max(0,1-dist/(N*.8)),H=k*s*1.7+s*.12;
  const px=cx+(i-j)*s,py=cy+(i+j)*s*.5,tp=py-H;
  face([px,tp-s*.5,px+s,tp,px,tp+s*.5,px-s,tp],`hsl(${238-k*50},${70+k*20}%,${22+k*48}%)`);
  face([px-s,tp,px,tp+s*.5,px,py+s*.5,px-s,py],`hsl(${240-k*40},45%,${12+k*18}%)`);
  face([px+s,tp,px,tp+s*.5,px,py+s*.5,px+s,py],`hsl(${242-k*40},45%,${8+k*12}%)`);
  if(k>.6){x.fillStyle=`rgba(120,240,255,${(k-.6)*1.2})`;x.beginPath();x.arc(px,tp,1.6*d,0,7);x.fill()}}}
''')

fx("horizon-glow-arc", "Horizon Glow Arc", "Backgrounds",
   "The rim of a dark planet curves across the bottom of the screen, its atmosphere glowing and a highlight gliding along it under faint stars.",
   ["css", "space", "glow", "hero", "launch"],
   [(".pl box-shadow", "atmosphere glow layers"), ("gl keyframes", "how far the rim highlight travels"), ("#818cf8", "atmosphere colour")],
   page("body{background:radial-gradient(ellipse 80% 60% at 50% 100%,#1e1b4b66,transparent),#000;font-family:" + SANS + ";color:#fff}"
        "body::before,body::after{content:'';position:fixed;inset:0;background-image:" + ",".join(f"radial-gradient(1px 1px at {x}% {y}%,#fff{a},transparent)" for x, y, a in [(12, 18, 'c'), (28, 8, '8'), (44, 22, 'a'), (63, 12, 'f'), (78, 26, '9'), (88, 9, 'c'), (7, 38, '8'), (35, 40, '9'), (55, 33, 'b'), (92, 41, 'a'), (70, 46, '7'), (20, 52, '8')]) + ";animation:tw 4s ease-in-out infinite alternate}"
        "body::after{transform:translate(3vw,4vh) scale(-1,1);animation-delay:-2s}"
        ".pl{position:fixed;left:50%;top:64vh;width:240vw;aspect-ratio:1;margin-left:-120vw;border-radius:50%;background:radial-gradient(circle at 50% 0,#14123a,#000 22%);"
        "box-shadow:0 -1px 0 #e0e7ff,0 -8px 30px #818cf8aa,0 -40px 120px #6366f166,inset 0 2px 24px #a5b4fc88;animation:at 6s ease-in-out infinite alternate}"
        ".rim{position:fixed;left:50%;top:64vh;width:240vw;aspect-ratio:1;margin-left:-120vw;border-radius:50%;padding:2px;box-sizing:border-box;background:conic-gradient(from -8deg,transparent,#fff 4deg,#67e8f9 8deg,transparent 16deg);"
        "-webkit-mask:linear-gradient(#000 0 0) content-box,linear-gradient(#000 0 0);-webkit-mask-composite:xor;mask:linear-gradient(#000 0 0) content-box exclude,linear-gradient(#000 0 0);filter:drop-shadow(0 0 6px #67e8f9);animation:gl 9s ease-in-out infinite alternate}"
        ".hc{position:fixed;left:0;right:0;top:24vh;text-align:center}.hc small{font:500 11px " + MONO + ";letter-spacing:.22em;color:#a5b4fc;text-transform:uppercase}.hc h1{margin:14px 0 0;font-size:clamp(28px,7.5vmin,70px);line-height:1;letter-spacing:-.05em;font-weight:650}"
        "@keyframes tw{to{opacity:.35}}@keyframes at{to{box-shadow:0 -1px 0 #e0e7ff,0 -12px 40px #818cf8cc,0 -60px 160px #6366f188,inset 0 2px 30px #a5b4fcaa}}@keyframes gl{from{transform:rotate(-14deg)}to{transform:rotate(14deg)}}",
        '<div class="pl"></div><div class="rim"></div><div class="hc"><small>Launch week &middot; Day 1</small><h1>Above the horizon</h1></div>'))

# ======================================================================== SHADERS
SH("fluid-product-noise", "Fluid Product Noise",
   "Deep indigo noise folds over itself in slow domain-warped currents, with cyan and pink veins surfacing under fine animated grain.",
   ["noise", "fluid", "gradient", "hero"],
   [("c1..c4", "the four palette colours"), ("3.*q / 2.5*rr", "warp strength"), (".035", "grain amount")],
   r"""
vec2 p=uv*1.3;float T=t*.08;vec2 q=vec2(fbm(p+vec2(0.,T)),fbm(p+vec2(5.2,1.3)-T));
vec2 rr=vec2(fbm(p+3.*q+vec2(1.7,9.2)+T*1.5),fbm(p+3.*q+vec2(8.3,2.8)-T));float f=fbm(p+2.5*rr);
vec3 c1=vec3(.03,.03,.09),c2=vec3(.35,.25,.95),c3=vec3(.1,.75,.95),c4=vec3(.95,.45,.85);
col=mix(c1,c2,smoothstep(.2,.8,f));col=mix(col,c3,smoothstep(.5,1.,length(q))*.6);col=mix(col,c4,smoothstep(.55,.9,rr.x)*.45);
col*=.55+.9*f*f;col*=1.-.35*dot(uv*.6,uv*.6);col+=(h(gl_FragCoord.xy+fract(t))-.5)*.035;
""")

SH("glow-grid-plane", "Glow Grid Plane",
   "An endless ground grid recedes into fog beneath a violet horizon, lit by a roaming glow and streaked by cyan pulses running down its lanes.",
   ["grid", "3d", "perspective", "interactive"],
   [("1.6 in rd", "camera field of view"), (".09 fog", "how quickly the grid fades"), ("L", "glow position (follows the pointer)")],
   r"""
vec3 rd=normalize(vec3(uv.x,uv.y-.25,1.6));
vec3 sky=vec3(.015,.015,.04)+vec3(.35,.3,1.)*exp(-abs(uv.y-.25)*9.)*.35;col=sky;
if(rd.y<0.){float tt=-1./rd.y;vec3 P=rd*tt;vec2 g=P.xz+vec2(0.,t*1.2);vec2 gd=abs(fract(g+.5)-.5);float wd=.012*tt+.01;
float ln=max(smoothstep(wd,0.,gd.x),smoothstep(wd,0.,gd.y));
float id=floor(g.x+.5);float pz=fract(g.y*.06-t*.25+h(vec2(id,3.)));float pulse=smoothstep(.86,1.,pz)*smoothstep(wd,0.,gd.x)*step(.55,h(vec2(id,7.)));
vec2 L=vec2((m.x-.5)*8.+sin(t*.4)*2.,4.+m.y*6.+cos(t*.3)*1.5);float gl=exp(-length(P.xz-L)*.7);float fog=exp(-tt*.09);
vec3 lc=vec3(.35,.38,1.)*ln*(.3+gl*1.6)+vec3(.3,.9,1.)*pulse*2.+vec3(.06,.05,.2)*gl;col=mix(sky,lc,fog);}
col=pow(col,vec3(.9));
""")

SH("launch-spotlights", "Launch Spotlights",
   "Three hazy stage spotlights rise from below and sweep across each other like a keynote reveal, catching drifting smoke in their beams.",
   ["light", "beams", "stage", "hero"],
   [("O", "beam origins along the bottom edge"), ("*7.", "beam narrowness"), ("bc", "beam colours")],
   r"""
vec3 c=vec3(0);float asp=max(1.,r.x/r.y*.8);
for(int i=0;i<3;i++){float fi=float(i);vec2 O=vec2((fi-1.)*1.1*asp,-1.15);float a=(fi-1.)*-.35+sin(t*.5+fi*2.1)*.32;vec2 dv=uv-O;
float b=exp(-pow((atan(dv.x,dv.y)-a)*7.,2.))*exp(-length(dv)*.35);vec3 bc=fi<.5?vec3(.45,.35,1.):(fi<1.5?vec3(.6,.62,1.):vec3(.3,.85,1.));c+=bc*b;}
float haze=.55+.65*fbm(uv*2.+vec2(t*.05,-t*.1));col=c*haze*.9+vec3(.02,.02,.05);
col+=vec3(.25,.25,.6)*exp(-pow((uv.y+1.)*3.,2.))*.4;col=1.-exp(-col*1.6);
""")

SH("iridescent-core", "Iridescent Core",
   "A glass orb with a swirling violet interior and a thin-film rainbow rim floats over a fading blueprint grid, glowing at its edge.",
   ["glass", "orb", "iridescent", "ai"],
   [("R = .48", "orb radius"), ("pal()", "thin-film rim colours"), ("vec3(-.4,.5,.8)", "highlight light direction")],
   r"""
float rr=length(uv);float R=.48+.01*sin(t*1.3);vec2 gg=abs(fract(uv*6.)-.5);
float grid=smoothstep(.47,.5,max(gg.x,gg.y))*.09*smoothstep(1.6,.2,rr);col=vec3(.01,.01,.025)+vec3(.4,.4,1.)*grid;
vec3 ring=pal(atan(uv.y,uv.x)*.159+t*.05,vec3(.5),vec3(.5),vec3(1.),vec3(0.,.33,.67));
if(rr<R){float z=sqrt(R*R-rr*rr)/R;float fr=pow(1.-z,3.);vec2 q=uv/R;float sw=fbm(q*2.5+vec2(t*.15,-t*.1)+fbm(q*3.-t*.1));
vec3 film=pal(fr*1.3+atan(uv.y,uv.x)*.159+t*.05,vec3(.5),vec3(.5),vec3(1.),vec3(0.,.33,.67));
vec3 inner=mix(vec3(.05,.03,.2),vec3(.3,.2,.9),sw)*(.4+z*.6);
col=inner+film*fr*1.4+vec3(1.)*pow(max(0.,dot(normalize(vec3(q,z)),normalize(vec3(-.4,.5,.8)))),40.)*.8;}
else col+=ring*exp(-(rr-R)*5.)*.3;
""")

SH("signal-ribbons", "Signal Ribbons",
   "Six translucent ribbons of light undulate across a dark field at different tempos, thickening and thinning as their colours drift.",
   ["waves", "lines", "glow", "hero"],
   [("6 iterations", "number of ribbons"), (".25 / .08", "wave heights"), ("pal()", "ribbon colours")],
   r"""
col=vec3(.012,.012,.03);
for(int i=0;i<6;i++){float fi=float(i);float y=sin(uv.x*(1.2+fi*.25)+t*(.4+fi*.07)+fi*1.3)*.25+sin(uv.x*2.7-t*.3+fi)*.08+(fi-2.5)*.06;
float dd=abs(uv.y-y);float th=.004+.06*(.5+.5*sin(uv.x*1.5+fi+t*.5));
vec3 c=pal(fi/6.+uv.x*.08,vec3(.55,.5,.75),vec3(.45,.4,.35),vec3(1.),vec3(.6,.75,.95));col+=c*(smoothstep(th,0.,dd)*.35+.0025/(dd+.003));}
col=1.-exp(-col*1.4);
""")

SH("led-matrix-field", "LED Matrix Field",
   "A dense panel of LED dots swells and dims with flowing noise and a diagonal sweep, while random pixels flash like live telemetry.",
   ["dots", "matrix", "display", "data"],
   [("S = 42", "rows of LEDs on screen"), (".985", "threshold for random flashes"), ("mix colours", "dim and bright LED colours")],
   r"""
float S=42.;vec2 g=gl_FragCoord.xy/(r.y/S);vec2 id=floor(g),f=fract(g)-.5;
float v=smoothstep(.3,.8,fbm(id*.07+vec2(t*.15,-t*.08)));float sp=step(.985,h(id+floor(t*2.)))*.8;
float wave=.5+.5*sin(id.x*.25-t*2.+sin(id.y*.2+t)*1.5);v=max(v*(.6+.4*wave),sp);
float rad=.08+.32*v;float dt=smoothstep(rad,rad-.06,length(f));
col=mix(vec3(.25,.2,.9),vec3(.25,.95,1.),v)*dt*(.25+v)+vec3(.01,.01,.03);
vec2 q=gl_FragCoord.xy/r;col*=1.-.5*pow(length(q-.5)*1.3,2.);
""")

SH("data-stream-tunnel", "Data Stream Tunnel",
   "Flying down a square tunnel of 64 lanes where bright data packets streak past at different speeds between faint passing rings.",
   ["tunnel", "data", "speed", "3d"],
   [("L = 64", "number of lanes"), ("step(.45,...)", "share of lanes carrying packets"), ("pow(k,10.)", "packet length")],
   r"""
float rr=max(abs(uv.x),abs(uv.y))+.001;float z=.35/rr;
float ang=atan(uv.y,uv.x)/6.28318+.5;float L=64.;float lane=floor(ang*L);float lf=fract(ang*L);
float sp=.4+h(vec2(lane,1.))*1.2;float k=fract(z*.12-t*.35*sp+h(vec2(lane,2.)));
float streak=pow(k,10.)*step(.45,h(vec2(lane,5.)))*smoothstep(.5,.25,abs(lf-.5));
float rg=smoothstep(.05,0.,.5-abs(fract(z*.5-t*.5)-.5));float ed=smoothstep(.08,0.,.5-abs(lf-.5));
col=vec3(.2,.25,.7)*(rg*.25+ed*.1)+mix(vec3(.55,.45,1.),vec3(.3,1.,1.),h(vec2(lane,9.)))*streak*1.6;
col*=smoothstep(.03,.4,rr);col+=vec3(.3,.3,1.)*exp(-rr*8.)*.3;
""")

SH("contour-heatmap", "Contour Heatmap",
   "Glowing topographic isolines trace a slowly shifting heat map from deep blue to amber, with a hotspot that rises under the pointer.",
   ["contours", "data", "heatmap", "interactive"],
   [("f*14.", "contour line density"), ("k/5.", "every fifth line is a major line"), ("heat mix", "the blue, violet, pink, amber ramp")],
   r"""
vec2 mp=(m*2.-1.)*r/min(r.x,r.y);
float f=fbm(uv*1.1+vec2(t*.04,t*.02)+.5*fbm(uv*2.-t*.05))+.22*exp(-dot(uv-mp,uv-mp)*3.);
float k=f*14.;float ln=smoothstep(.08,0.,.5-abs(fract(k)-.5));float mj=smoothstep(.05,0.,.5-abs(fract(k/5.)-.5));
vec3 heat=mix(mix(vec3(.08,.06,.35),vec3(.55,.2,.85),smoothstep(.25,.5,f)),mix(vec3(.95,.35,.55),vec3(1.,.8,.35),smoothstep(.65,.85,f)),smoothstep(.5,.65,f));
col=heat*.16+heat*ln*.75+vec3(1.)*mj*.25*ln+vec3(.01,.01,.02);
""")

# ======================================================================== PARTICLES (1-4)
KV("packet-network", "Packet Network", "Particles",
   "A jittered mesh of nodes and links where hundreds of glowing packets hop from node to node, each arrival making its node ping.",
   ["canvas", "particles", "network", "data", "tech"],
   [("G", "node spacing"), (".7 / .15", "chance of straight and diagonal links"), ("*.35", "packets per node")],
   "#05060b", r'''
let N=[],K=[];
function link(a,b){N[a].adj.push(b);N[b].adj.push(a)}
function go(p,f){p.a=f;p.b=N[f.adj[R()*f.adj.length|0]]??f;p.t=0;p.v=.6+R()*1.1;p.hue=R()<.75?235:185;return p}
onsize=()=>{N=[];K=[];const G=Math.max(64*d,Math.min(w,h)/7),cols=Math.ceil(w/G)+1,rows=Math.ceil(h/G)+1,at=(i,j)=>j*cols+i;
 for(let j=0;j<rows;j++)for(let i=0;i<cols;i++)N.push({x:i*G+(R()-.5)*G*.5,y:j*G+(R()-.5)*G*.5,adj:[],f:0});
 for(let j=0;j<rows;j++)for(let i=0;i<cols;i++){if(i<cols-1&&R()<.7)link(at(i,j),at(i+1,j));if(j<rows-1&&R()<.7)link(at(i,j),at(i,j+1));if(i<cols-1&&j<rows-1&&R()<.15)link(at(i,j),at(i+1,j+1))}
 const L=N.filter(n=>n.adj.length);for(let k=0;k<Math.round(N.length*.35);k++){const p=go({},L[R()*L.length|0]);p.t=R();K.push(p)}};
let lt=0;
function frame(){const dt=Math.min(.05,Math.max(0,T-lt));lt=T;x.fillStyle='#05060b';x.fillRect(0,0,w,h);
 x.strokeStyle='rgba(150,160,255,.09)';x.lineWidth=d;x.beginPath();for(const n of N)for(const b of n.adj){const o=N[b];if(o.x>n.x||(o.x===n.x&&o.y>n.y)){x.moveTo(n.x,n.y);x.lineTo(o.x,o.y)}}x.stroke();
 for(const n of N){n.f*=.94;x.fillStyle=`rgba(190,195,255,${.25+n.f*.7})`;x.beginPath();x.arc(n.x,n.y,(1.4+n.f*1.6)*d,0,7);x.fill();
  if(n.f>.05){x.strokeStyle=`rgba(140,150,255,${n.f*.6})`;x.beginPath();x.arc(n.x,n.y,(4+(1-n.f)*14)*d,0,7);x.stroke()}}
 x.globalCompositeOperation='lighter';x.lineCap='round';
 for(const p of K){p.t+=p.v*dt;if(p.t>=1){p.b.f=1;go(p,p.b)}const a=p.a,b=p.b,t0=Math.max(0,p.t-.45);
  const hx=a.x+(b.x-a.x)*p.t,hy=a.y+(b.y-a.y)*p.t,tx=a.x+(b.x-a.x)*t0,ty=a.y+(b.y-a.y)*t0;
  const g=x.createLinearGradient(tx,ty,hx,hy);g.addColorStop(0,`hsla(${p.hue},100%,70%,0)`);g.addColorStop(1,`hsla(${p.hue},100%,75%,.9)`);
  x.strokeStyle=g;x.lineWidth=1.6*d;x.beginPath();x.moveTo(tx,ty);x.lineTo(hx,hy);x.stroke();x.fillStyle=`hsl(${p.hue},100%,85%)`;x.beginPath();x.arc(hx,hy,1.6*d,0,7);x.fill()}
 x.globalCompositeOperation='source-over'}
''', warm=30)

KV("prompt-sparks", "Prompt Sparks", "Particles",
   "Streams of sparks spiral in from the edges and are absorbed by a glowing prompt box, which brightens as it types out each request.",
   ["canvas", "particles", "ai", "input", "glow"],
   [("SW = .9", "how strongly sparks swirl as they fall in"), ("R()<.7", "spark spawn rate"), ("Q", "the prompts typed into the box")],
   "#05050a", r'''
let P=[],glow=0;const box=document.querySelector('.pb'),tx=document.querySelector('.pb b'),SW=.9;
const Q=['Summarize this week\u2019s incidents','Draft a migration plan','Find slow queries in checkout','Write release notes for v2.4'];let qi=0,ci=0,hold=0;
function spawn(){const a=R()*6.283,rad=Math.hypot(w,h)*.55;P.push({x:w/2+Math.cos(a)*rad,y:h/2+Math.sin(a)*rad,vx:0,vy:0,hue:R()<.6?255:190,l:0})}
function frame(){x.fillStyle='rgba(5,5,10,.28)';x.fillRect(0,0,w,h);const r=box.getBoundingClientRect(),cx=(r.left+r.width/2)*d,cy=(r.top+r.height/2)*d,bw=r.width*d/2,bh=r.height*d/2;
 for(let i=0;i<3;i++)if(R()<.7)spawn();x.globalCompositeOperation='lighter';
 for(let i=P.length-1;i>=0;i--){const p=P[i],dx=cx-p.x,dy=cy-p.y,dd=Math.hypot(dx,dy)||1,f=.5*d/Math.max(.35,dd/(300*d));
  p.vx+=dx/dd*f-dy/dd*f*SW;p.vy+=dy/dd*f+dx/dd*f*SW;p.vx*=.95;p.vy*=.95;const ox=p.x,oy=p.y;p.x+=p.vx;p.y+=p.vy;p.l++;
  if(Math.abs(p.x-cx)<bw&&Math.abs(p.y-cy)<bh||p.l>600){P.splice(i,1);glow=Math.min(1,glow+.02);continue}
  x.strokeStyle=`hsla(${p.hue},100%,72%,.8)`;x.lineWidth=1.3*d;x.beginPath();x.moveTo(ox,oy);x.lineTo(p.x,p.y);x.stroke()}
 x.globalCompositeOperation='source-over';glow*=.97;box.style.setProperty('--g',glow.toFixed(3));
 if(hold>0)hold--;else if(ci<Q[qi].length){if(Math.round(T*60)%3===0)tx.textContent=Q[qi].slice(0,++ci)}else{hold=110;ci=0;qi=(qi+1)%Q.length}}
''', warm=120,
   html='<div class="pb"><i>&#10022;</i><b></b><span>&#8629;</span></div>',
   style=".pb{--g:0;position:fixed;left:50%;top:50%;transform:translate(-50%,-50%);width:min(78vw,460px);height:56px;box-sizing:border-box;display:flex;align-items:center;gap:12px;padding:0 16px;border-radius:14px;background:#0d0d16;"
   "font:500 15px " + SANS + ";color:#e8e8f0;box-shadow:inset 0 0 0 1px rgb(165 160 255/calc(.2 + var(--g)*.6)),0 0 calc(20px + var(--g)*60px) rgb(124 108 255/calc(.2 + var(--g)*.6))}"
   ".pb i{font-style:normal;color:#a5a0ff}.pb b{flex:1;font-weight:500;white-space:nowrap;overflow:hidden}.pb b::after{content:'';display:inline-block;width:2px;height:1.1em;margin-left:2px;vertical-align:-.15em;background:#a5a0ff;animation:bl 1s steps(1) infinite}"
   ".pb span{font-size:13px;padding:4px 8px;border-radius:7px;background:#ffffff12;color:#9a9ab0}@keyframes bl{50%{opacity:0}}@media (prefers-reduced-motion:reduce){.pb b::after{animation:none}}")

KV("mark-assemble", "Mark Assemble", "Particles",
   "Two thousand particles spring together into a hexagonal product mark, scatter in a burst, then regroup as a version number.",
   ["canvas", "particles", "logo", "morph", "launch"],
   [("STEP", "sampling gap (lower = more particles)"), ("shapes", "the mark and the label they assemble into"), ("k=.06 / .86", "spring strength and damping")],
   "#06060c", r'''
let P=[],S=[],si=0,phase=0,pt=0;
function sample(draw){const o=document.createElement('canvas');o.width=w;o.height=h;const g=o.getContext('2d');draw(g);const D=g.getImageData(0,0,w,h).data,out=[],STEP=Math.max(4,Math.round(Math.min(w,h)/150));
 for(let y=0;y<h;y+=STEP)for(let xx=0;xx<w;xx+=STEP)if(D[(y*w+xx)*4+3]>128)out.push([xx,y]);return out}
onsize=()=>{const s=Math.min(w,h)*.26,cx=w/2,cy=h/2;
 S=[sample(g=>{g.lineWidth=s*.16;g.lineJoin='round';g.strokeStyle='#fff';g.beginPath();for(let i=0;i<6;i++){const a=i*Math.PI/3-Math.PI/2;g.lineTo(cx+Math.cos(a)*s,cy+Math.sin(a)*s)}g.closePath();g.stroke();
   g.lineWidth=s*.12;g.beginPath();g.moveTo(cx,cy);g.lineTo(cx,cy-s*.55);g.moveTo(cx,cy);g.lineTo(cx+s*.48,cy+s*.28);g.moveTo(cx,cy);g.lineTo(cx-s*.48,cy+s*.28);g.stroke();g.beginPath();g.arc(cx,cy,s*.14,0,7);g.fillStyle='#fff';g.fill()}),
  sample(g=>{g.fillStyle='#fff';g.font=`800 ${Math.round(s*1.2)}px -apple-system,system-ui,sans-serif`;g.textAlign='center';g.textBaseline='middle';g.fillText('v2.0',cx,cy)})];
 const n=Math.max(S[0].length,S[1].length);P=Array.from({length:n},(_,i)=>({x:R()*w,y:R()*h,vx:0,vy:0,i}));phase=0;pt=T};
function frame(){x.fillStyle='rgba(6,6,12,.35)';x.fillRect(0,0,w,h);const el=T-pt;
 if(phase===0&&el>3.4){phase=1;pt=T;for(const p of P){const a=R()*6.283,v=(4+R()*10)*d;p.vx=Math.cos(a)*v;p.vy=Math.sin(a)*v}}
 else if(phase===1&&el>1.1){phase=0;pt=T;si=1-si}
 const tg=S[si];x.globalCompositeOperation='lighter';
 for(const p of P){const t=tg[p.i%tg.length];if(phase===0){p.vx=(p.vx+(t[0]-p.x)*.06)*.86;p.vy=(p.vy+(t[1]-p.y)*.06)*.86}else{p.vx*=.97;p.vy*=.97}p.x+=p.vx;p.y+=p.vy;
  const u=p.x/w;x.fillStyle=`hsl(${250-u*70},95%,${62+Math.min(20,Math.hypot(p.vx,p.vy)*2)}%)`;x.fillRect(p.x,p.y,1.6*d,1.6*d)}
 x.globalCompositeOperation='source-over'}
''', warm=200)

KV("voice-orb-particles", "Voice Orb Particles", "Particles",
   "A ring of particles breathes with a simulated voice: syllable peaks push it outward in ripples and silences let it settle into a calm halo.",
   ["canvas", "particles", "voice", "ai", "audio"],
   [("N = 900", "particles in the ring"), ("env()", "the fake speech envelope; replace with a real AnalyserNode level"), ("R0", "resting ring radius")],
   "#050509", r'''
const N=900;let P=[],lv=0;
onsize=()=>{P=Array.from({length:N},(_,i)=>({a:i/N*6.283+R()*.01,o:R()*6.283,j:R(),r:0}))};
function env(t){const syl=Math.max(0,Math.sin(t*7.3))*Math.max(0,Math.sin(t*2.1+1))*(.6+.4*Math.sin(t*13.7)),talk=Math.sin(t*.45)>-.3?1:0;return syl*talk}
function frame(){x.fillStyle='rgba(5,5,9,.3)';x.fillRect(0,0,w,h);lv+=(env(T)-lv)*.18;const cx=w/2,cy=h/2,R0=Math.min(w,h)*.22;
 const g=x.createRadialGradient(cx,cy,R0*.2,cx,cy,R0*1.6);g.addColorStop(0,`rgba(110,90,255,${.12+lv*.25})`);g.addColorStop(1,'rgba(110,90,255,0)');x.fillStyle=g;x.fillRect(0,0,w,h);
 x.globalCompositeOperation='lighter';
 for(const p of P){const wob=Math.sin(p.a*6+T*2+p.o)*.04+Math.sin(p.a*11-T*3.1)*.03*lv,push=lv*(.25+.35*Math.sin(p.a*3+T*4)**2)*(.6+p.j*.8);
  const tr=R0*(1+wob+push),rr=p.r+=(tr-p.r)*.2,px=cx+Math.cos(p.a+T*.05)*rr,py=cy+Math.sin(p.a+T*.05)*rr;
  x.fillStyle=`hsla(${200+p.a/6.283*90+lv*30},95%,${60+lv*25}%,${.5+p.j*.5})`;x.fillRect(px,py,(1+lv*1.5)*d,(1+lv*1.5)*d)}
 x.globalCompositeOperation='source-over';x.fillStyle=`rgba(230,230,255,${.7})`;x.font=`500 ${Math.round(13*d)}px -apple-system,system-ui,sans-serif`;x.textAlign='center';x.fillText(lv>.12?'Listening\u2026':'Say something',cx,cy+5*d)}
''', warm=60)

# ======================================================================== PARTICLES (5-8)
KV("conversion-funnel", "Conversion Funnel", "Particles",
   "Particles stream through a narrowing funnel past four stage gates, some dropping out in grey at each one, while live counts and rates tick up.",
   ["canvas", "particles", "data", "funnel", "analytics"],
   [("ST", "stage names"), ("DROP", "share of particles lost at each later gate"), ("half()", "funnel shape (half height along x)")],
   "#06060c", r'''
const ST=['Visits','Sign-ups','Activated','Paid'],DROP=[.38,.42,.5];let P=[],cnt=[0,0,0,0],lt=0,acc=0;
const gx=i=>w*(.12+i*.25),half=X=>{const u=Math.max(0,Math.min(1,(X-w*.1)/(w*.8)));return h*(.3-.22*u)};
function spawn(){P.push({x:-8*d,y:h/2+(R()-.5)*h*.5,vx:(1.2+R()*.9)*d,vy:0,st:0,dead:0,a:1,hue:250})}
onsize=()=>{P=[];cnt=[0,0,0,0]};
function frame(){const dt=Math.min(.05,Math.max(0,T-lt));lt=T;x.fillStyle='#06060c';x.fillRect(0,0,w,h);const cy=h/2;
 const fg=x.createLinearGradient(0,0,w,0);fg.addColorStop(0,'rgba(124,108,255,.10)');fg.addColorStop(1,'rgba(34,211,238,.14)');x.fillStyle=fg;x.beginPath();
 for(let X=0;X<=w;X+=8*d)x.lineTo(X,cy-half(X));for(let X=w;X>=0;X-=8*d)x.lineTo(X,cy+half(X));x.closePath();x.fill();x.strokeStyle='rgba(165,160,255,.25)';x.lineWidth=d;x.stroke();
 x.font=`500 ${Math.round(11*d)}px ui-monospace,Menlo,monospace`;x.textAlign='center';
 for(let i=0;i<4;i++){const X=gx(i),hh=half(X);x.setLineDash([3*d,4*d]);x.strokeStyle='rgba(255,255,255,.18)';x.beginPath();x.moveTo(X,cy-hh-18*d);x.lineTo(X,cy+hh+6*d);x.stroke();x.setLineDash([]);
  x.fillStyle='rgba(200,200,220,.7)';x.fillText(ST[i].toUpperCase(),X,cy-hh-40*d);x.fillStyle='#fff';x.font=`600 ${Math.round(16*d)}px -apple-system,system-ui,sans-serif`;x.fillText(cnt[i].toLocaleString(),X,cy-hh-22*d);
  x.font=`500 ${Math.round(11*d)}px ui-monospace,Menlo,monospace`;if(i){x.fillStyle='rgba(125,211,252,.8)';x.fillText((cnt[0]?cnt[i]/cnt[0]*100:0).toFixed(1)+'%',X,cy+hh+22*d)}}
 acc+=dt*55;while(acc>1){acc--;spawn()}x.globalCompositeOperation='lighter';
 for(let j=P.length-1;j>=0;j--){const p=P[j];
  if(!p.dead){const lim=half(p.x)*.9;if(Math.abs(p.y-cy)>lim)p.vy+=(cy-p.y)*.003;p.vy*=.92;p.y+=p.vy+(R()-.5)*.6*d;p.x+=p.vx;
   if(p.st<4&&p.x>gx(p.st)){if(p.st>0&&R()<DROP[p.st-1])p.dead=1;else{cnt[p.st]++;p.st++;p.hue=250-p.st*22}}}
  else{p.vy+=.12*d;p.vx*=.97;p.x+=p.vx;p.y+=p.vy;p.a-=.015}
  if(p.a<=0||p.x>w+10*d||p.y>h+10*d){P.splice(j,1);continue}
  x.fillStyle=p.dead?`rgba(140,140,160,${p.a*.6})`:`hsla(${p.hue},95%,70%,.85)`;x.beginPath();x.arc(p.x,p.y,1.6*d,0,7);x.fill()}
 x.globalCompositeOperation='source-over'}
''', warm=240)

KV("token-stream", "Token Stream", "Particles",
   "Word tokens emerge one by one from a glowing slit as small labelled chips, drifting right in a gentle wave and fading, like a model writing.",
   ["canvas", "particles", "ai", "text", "tokens"],
   [("W", "the sentence split into tokens"), ("acc*5.5", "tokens per second"), ("hue by length", "chip colour rule")],
   "#06060b", r'''
const W='The model reads every token , weighs the context around it , and writes the next word one small piece at a time .'.split(' ');
let P=[],k=0,acc=0,lt=0,n=0;
function frame(){const dt=Math.min(.05,Math.max(0,T-lt));lt=T;x.fillStyle='#06060b';x.fillRect(0,0,w,h);const sx=w*.1,cy=h/2;
 const g=x.createRadialGradient(sx,cy,0,sx,cy,h*.45);g.addColorStop(0,'rgba(124,108,255,.35)');g.addColorStop(1,'rgba(124,108,255,0)');x.fillStyle=g;x.fillRect(0,0,w,h);
 const lg=x.createLinearGradient(0,cy-h*.25,0,cy+h*.25);lg.addColorStop(0,'rgba(200,195,255,0)');lg.addColorStop(.5,'#fff');lg.addColorStop(1,'rgba(200,195,255,0)');x.fillStyle=lg;x.fillRect(sx-d,cy-h*.25,2*d,h*.5);
 acc+=dt*5.5;while(acc>1){acc--;const t=W[k++%W.length];n++;P.push({t,x:sx,y:cy+(R()-.5)*h*.06,vx:(1.1+R()*.5)*d,vy:(R()-.5)*.35*d,ph:R()*6,hue:t.length<3?190:(t.length>5?285:250),a:0})}
 x.font=`500 ${Math.round(13*d)}px ui-monospace,Menlo,monospace`;x.textBaseline='middle';
 for(let j=P.length-1;j>=0;j--){const p=P[j];p.x+=p.vx;p.y+=p.vy+Math.sin(T*1.6+p.ph)*.35*d;const u=(p.x-sx)/(w*.9);p.a=Math.min(1,u*8)*Math.min(1,(1-u)*3);if(u>1){P.splice(j,1);continue}
  const tw=x.measureText(p.t).width,bw=tw+14*d,bh=22*d;x.globalAlpha=Math.max(0,p.a);x.fillStyle=`hsla(${p.hue},60%,16%,.9)`;x.beginPath();x.roundRect(p.x,p.y-bh/2,bw,bh,6*d);x.fill();
  x.strokeStyle=`hsla(${p.hue},90%,72%,.6)`;x.lineWidth=d;x.stroke();x.fillStyle='#ecebff';x.fillText(p.t,p.x+7*d,p.y+d*.5)}
 x.globalAlpha=1;x.fillStyle='rgba(170,170,200,.7)';x.font=`500 ${Math.round(11*d)}px ui-monospace,Menlo,monospace`;x.textAlign='right';x.fillText(`${n} tokens \u00b7 5.5/s`,w-20*d,24*d);x.textAlign='left'}
''', warm=200)

KV("cluster-sort", "Cluster Sort", "Particles",
   "Seven hundred grey points flow into five coloured clusters around labelled centroids, which keep relocating so the data regroups.",
   ["canvas", "particles", "data", "clusters", "ml"],
   [("K = 5", "number of clusters"), ("4.6 (s)", "time between regroupings"), ("sig", "cluster spread")],
   "#07070d", r'''
const K=5,HUE=[250,190,320,150,35];let P=[],C=[],pt=-99;
function cents(){const out=[];let tries=0;while(out.length<K&&tries++<400){const c={x:w*(.15+R()*.7),y:h*(.18+R()*.64),n:0};if(out.every(o=>Math.hypot(o.x-c.x,o.y-c.y)>Math.min(w,h)*.24))out.push(c)}while(out.length<K)out.push({x:w*R(),y:h*R(),n:0});return out}
const gs=()=>(R()+R()+R()-1.5);
onsize=()=>{C=cents();P=Array.from({length:700},(_,i)=>({x:R()*w,y:R()*h,vx:0,vy:0,c:i%K,ox:gs(),oy:gs(),col:0}));pt=T};
function frame(){if(T-pt>4.6){pt=T;C=cents();for(const p of P)if(R()<.25)p.c=R()*K|0}
 x.fillStyle='rgba(7,7,13,.4)';x.fillRect(0,0,w,h);const sig=Math.min(w,h)*.06;for(const c of C)c.n=0;
 for(const p of P){const c=C[p.c];c.n++;const tx=c.x+p.ox*sig,ty=c.y+p.oy*sig;p.vx=(p.vx+(tx-p.x)*.012)*.9;p.vy=(p.vy+(ty-p.y)*.012)*.9;p.x+=p.vx;p.y+=p.vy;p.col=Math.min(1,p.col+.01);
  const sp=Math.hypot(p.vx,p.vy);x.fillStyle=`hsla(${HUE[p.c]},${p.col*90}%,${60+Math.min(25,sp*3)}%,.9)`;x.beginPath();x.arc(p.x,p.y,1.5*d,0,7);x.fill()}
 x.font=`500 ${Math.round(11*d)}px ui-monospace,Menlo,monospace`;x.textAlign='left';
 C.forEach((c,i)=>{const s=7*d;x.strokeStyle=`hsl(${HUE[i]},90%,75%)`;x.lineWidth=1.4*d;x.beginPath();x.moveTo(c.x-s,c.y);x.lineTo(c.x+s,c.y);x.moveTo(c.x,c.y-s);x.lineTo(c.x,c.y+s);x.stroke();
  x.beginPath();x.arc(c.x,c.y,s*1.6,0,7);x.stroke();const lb=`C${i+1} \u00b7 ${c.n}`,tw=x.measureText(lb).width;x.fillStyle='rgba(12,12,22,.85)';x.beginPath();x.roundRect(c.x+s*2,c.y-s*3.2,tw+12*d,18*d,5*d);x.fill();
  x.fillStyle=`hsl(${HUE[i]},90%,80%)`;x.fillText(lb,c.x+s*2+6*d,c.y-s*3.2+12.5*d)})}
''', warm=200)

KV("embedding-space", "Embedding Space", "Particles",
   "A rotating 3D cloud of six coloured clusters where a pulsing query point jumps around every few seconds and links to its six nearest neighbours.",
   ["canvas", "particles", "3d", "ai", "vectors"],
   [("K = 6", "neighbours linked to the query"), ("3 (s)", "time before the query moves"), ("80 per cluster", "points in each cluster")],
   "#050509", r'''
let P=[],q=0,qt=-99,NB=[];const HUE=[250,190,320,150,35,210];
onsize=()=>{P=[];for(let c=0;c<6;c++){const a=R()*6.283,b=Math.acos(2*R()-1),cx=Math.sin(b)*Math.cos(a)*.62,cy=Math.cos(b)*.62,cz=Math.sin(b)*Math.sin(a)*.62;
 for(let i=0;i<80;i++){const g=()=>(R()+R()+R()-1.5)*.2;P.push({p:[cx+g(),cy+g(),cz+g()],c})}}qt=-99};
function pick(){q=R()*P.length|0;const Q=P[q].p;NB=P.map((o,i)=>[i,Math.hypot(o.p[0]-Q[0],o.p[1]-Q[1],o.p[2]-Q[2])]).filter(v=>v[0]!==q).sort((a,b)=>a[1]-b[1]).slice(0,6)}
function frame(){if(T-qt>3){qt=T;pick()}x.fillStyle='#050509';x.fillRect(0,0,w,h);const ay=T*.22,ax=.38,ca=Math.cos(ay),sa=Math.sin(ay),cb=Math.cos(ax),sb=Math.sin(ax),S=Math.min(w,h)*.42,cx=w/2,cy=h/2;
 const pr=v=>{let X=v[0]*ca-v[2]*sa,Z=v[0]*sa+v[2]*ca,Y=v[1]*cb-Z*sb;Z=v[1]*sb+Z*cb;const k=2.6/(3.2-Z);return[cx+X*S*k,cy+Y*S*k,Z]};
 const V=P.map(o=>pr(o.p)),ord=V.map((v,i)=>i).sort((a,b)=>V[a][2]-V[b][2]);
 for(const i of ord){const v=V[i],z=(v[2]+1)/2;x.fillStyle=`hsla(${HUE[P[i].c]},85%,${45+z*30}%,${.35+z*.6})`;x.beginPath();x.arc(v[0],v[1],(1+z*1.8)*d,0,7);x.fill()}
 const Qv=V[q],e=Math.min(1,(T-qt)*2);x.font=`500 ${Math.round(10*d)}px ui-monospace,Menlo,monospace`;x.textAlign='center';
 NB.forEach(([i,dist],k)=>{const v=V[i],u=Math.min(1,Math.max(0,e*1.6-k*.12));const ex=Qv[0]+(v[0]-Qv[0])*u,ey=Qv[1]+(v[1]-Qv[1])*u;x.strokeStyle=`rgba(200,210,255,${.55})`;x.lineWidth=d;x.beginPath();x.moveTo(Qv[0],Qv[1]);x.lineTo(ex,ey);x.stroke();
  if(u>=1){x.strokeStyle='#fff';x.beginPath();x.arc(v[0],v[1],4*d,0,7);x.stroke();x.fillStyle='rgba(220,225,255,.85)';x.fillText((1-dist*dist/2).toFixed(2),(Qv[0]+v[0])/2,(Qv[1]+v[1])/2-4*d)}});
 const pu=(T*1.2)%1;x.strokeStyle=`rgba(255,255,255,${1-pu})`;x.lineWidth=1.5*d;x.beginPath();x.arc(Qv[0],Qv[1],(5+pu*18)*d,0,7);x.stroke();x.fillStyle='#fff';x.beginPath();x.arc(Qv[0],Qv[1],4*d,0,7);x.fill();
 x.textAlign='left';x.fillStyle='rgba(170,170,200,.7)';x.font=`500 ${Math.round(11*d)}px ui-monospace,Menlo,monospace`;x.fillText('query \u2192 top 6 by similarity',20*d,28*d)}
''', warm=30)

# ======================================================================== CURSOR & TRAILS
def K(slug, name, summary, js, params, bg="#07070b", tags=None, html="", style=""):
    fx(slug, name, "Cursor & Trails", summary, tags or ["canvas", "cursor", "interactive"], params, cv(js, bg, html, style))


K("grid-cursor-glow", "Grid Cursor Glow",
  "Grid lines brighten in a soft indigo radius around the pointer, intersections sprout plus marks and the hovered cell snaps a highlight with live coordinates.",
  r'''const G=40;let hx=0,hy=0;
function lines(){x.beginPath();for(let gx=.5;gx<W;gx+=G){x.moveTo(gx,0);x.lineTo(gx,H)}for(let gy=.5;gy<H;gy+=G){x.moveTo(0,gy);x.lineTo(W,gy)}x.stroke()}
function frame(){x.clearRect(0,0,W,H);const RR=190;const glow=x.createRadialGradient(mx,my,0,mx,my,RR*1.4);glow.addColorStop(0,'rgba(99,102,241,.16)');glow.addColorStop(1,'rgba(99,102,241,0)');x.fillStyle=glow;x.fillRect(0,0,W,H);
 x.lineWidth=1;x.strokeStyle='rgba(255,255,255,.055)';lines();const g=x.createRadialGradient(mx,my,0,mx,my,RR);g.addColorStop(0,'rgba(165,180,252,.85)');g.addColorStop(1,'rgba(165,180,252,0)');x.strokeStyle=g;lines();
 for(let gx=0;gx<=W;gx+=G)for(let gy=0;gy<=H;gy+=G){const dd=Math.hypot(gx-mx,gy-my);if(dd>RR)continue;const a=1-dd/RR,s=2+a*4;x.strokeStyle=`rgba(224,231,255,${a})`;x.beginPath();x.moveTo(gx-s+.5,gy+.5);x.lineTo(gx+s+.5,gy+.5);x.moveTo(gx+.5,gy-s+.5);x.lineTo(gx+.5,gy+s+.5);x.stroke()}
 const cx=Math.floor(mx/G)*G,cy=Math.floor(my/G)*G;hx+=(cx-hx)*.3;hy+=(cy-hy)*.3;x.fillStyle='rgba(129,140,248,.14)';x.fillRect(hx,hy,G,G);x.strokeStyle='rgba(199,210,254,.9)';x.strokeRect(hx+.5,hy+.5,G,G);
 const s=`x ${Math.round(mx)}  y ${Math.round(my)}`;x.font='500 11px ui-monospace,Menlo,monospace';const tw=x.measureText(s).width;x.fillStyle='rgba(15,15,30,.9)';x.beginPath();x.roundRect(mx+16,my+16,tw+14,22,6);x.fill();x.strokeStyle='rgba(165,180,252,.4)';x.stroke();x.fillStyle='#e0e7ff';x.fillText(s,mx+23,my+31)}''',
  [("G", "grid cell size"), ("RR", "glow radius around the pointer"), (".3", "how quickly the cell highlight snaps")], tags=["canvas", "cursor", "grid", "glow", "interactive"])

D("inspector-cursor", "Inspector Cursor", "Cursor & Trails",
  "Hovering a mock app outlines the element under the pointer like a design inspector, with crosshair guides and a label showing its name and size.",
  '<div class="app"><nav class="ix" data-n="nav.topbar"><b class="ix" data-n="div.logo"></b><i class="ix" data-n="a.link"></i><i class="ix" data-n="a.link"></i><i class="ix" data-n="a.link"></i><u class="ix" data-n="button.cta">Sign up</u></nav>'
  '<aside class="ix" data-n="aside.sidebar">' + ''.join('<i class="ix" data-n="li.item"></i>' for _ in range(6)) + '</aside>'
  '<main><section class="ix hero" data-n="section.hero"><h2 class="ix" data-n="h2.title">Usage this month</h2><p class="ix" data-n="p.subtitle">Requests across all projects</p></section>'
  '<div class="ix card" data-n="div.card"><s class="ix" data-n="span.metric">48.2k</s></div><div class="ix card" data-n="div.card"><s class="ix" data-n="span.metric">99.98%</s></div><div class="ix card" data-n="div.card"><s class="ix" data-n="span.metric">212ms</s></div></main></div>'
  '<i class="gx"></i><i class="gy"></i><div class="ov"><span></span></div>',
  ".app{position:fixed;inset:0;display:grid;grid-template:56px 1fr/200px 1fr;gap:14px;padding:14px;box-sizing:border-box}nav{grid-column:1/3;display:flex;align-items:center;gap:14px;padding:0 16px;border-radius:12px;background:#11111a}"
  "nav b{width:26px;height:26px;border-radius:8px;background:linear-gradient(135deg,#818cf8,#22d3ee)}nav i{width:58px;height:10px;border-radius:5px;background:#ffffff1a}nav u{margin-left:auto;text-decoration:none;font-size:13px;padding:8px 14px;border-radius:8px;background:#ededf2;color:#000}"
  "aside{border-radius:12px;background:#0e0e16;padding:16px;display:grid;align-content:start;gap:12px}aside i{height:12px;border-radius:6px;background:#ffffff14}aside i:first-child{background:#818cf855}"
  "main{display:grid;grid-template:auto 1fr/repeat(3,1fr);gap:14px}.hero{grid-column:1/4;padding:20px;border-radius:12px;background:#0e0e16}.hero h2{margin:0;font-size:22px;letter-spacing:-.02em;display:inline-block}.hero p{margin:6px 0 0;color:#8a8aa0;font-size:13px}"
  ".card{border-radius:12px;background:#0e0e16;box-shadow:inset 0 0 0 1px #ffffff10;display:grid;place-items:center}.card s{text-decoration:none;font-size:26px;font-weight:600;letter-spacing:-.03em}"
  ".gx,.gy{position:fixed;pointer-events:none;background:#f472b655}.gx{left:0;right:0;height:1px;top:0}.gy{top:0;bottom:0;width:1px;left:0}"
  ".ov{position:fixed;left:0;top:0;pointer-events:none;border:1px solid #f472b6;background:#f472b614;border-radius:3px;transition:all .16s cubic-bezier(.2,.8,.2,1)}"
  ".ov span{position:absolute;left:-1px;bottom:calc(100% + 4px);white-space:nowrap;font:500 11px " + MONO + ";padding:3px 7px;border-radius:4px;background:#f472b6;color:#1a0010}@media (max-width:560px){.app{grid-template-columns:90px 1fr}}",
  AUTO + r'''const ov=document.querySelector('.ov'),lb=ov.querySelector('span'),gx=document.querySelector('.gx'),gy=document.querySelector('.gy');let cur=null;
(function l(t){pt(t);gx.style.transform=`translateY(${my}px)`;gy.style.transform=`translateX(${mx}px)`;const el=document.elementFromPoint(mx,my),ix=el&&el.closest('.ix');
 if(ix&&ix!==cur){cur=ix;const r=ix.getBoundingClientRect();Object.assign(ov.style,{left:r.left+'px',top:r.top+'px',width:r.width+'px',height:r.height+'px',opacity:1});lb.textContent=`${ix.dataset.n}  ${Math.round(r.width)} \u00d7 ${Math.round(r.height)}`}
 else if(!ix){cur=null;ov.style.opacity=0}requestAnimationFrame(l)})(0);''',
  tags=["cursor", "inspector", "devtools", "js", "ui"],
  params=[("data-n", "label shown for each inspectable element"), (".ix", "class that makes an element inspectable"), ("#f472b6", "inspector highlight colour")])

D("marquee-select", "Marquee Select", "Cursor & Trails",
  "Dragging draws a translucent selection rectangle over a grid of file tiles, each one lighting up and counting as the box sweeps across it.",
  '<div class="gr">' + ''.join(f'<div class="ti"><i style="--h:{(i*37)%360}"></i><span>{n}</span></div>' for i, n in enumerate(["brief.md", "logo.svg", "q3-plan.pdf", "hero.png", "tokens.json", "api.ts", "notes.txt", "deck.key", "audit.csv", "flow.fig", "build.log", "theme.css", "faq.md", "icons.svg", "copy.doc", "seed.sql", "intro.mp4", "map.png"])) + '</div><div class="mq"></div><div class="ct">0 selected</div>',
  "body{user-select:none}.gr{position:fixed;inset:0;margin:auto;width:min(92vw,640px);height:fit-content;display:grid;grid-template-columns:repeat(6,1fr);gap:12px}"
  ".ti{display:grid;justify-items:center;gap:8px;padding:12px 4px;border-radius:12px;transition:background .15s,box-shadow .15s}.ti i{width:38px;height:46px;border-radius:6px 14px 6px 6px;background:linear-gradient(160deg,hsl(var(--h),70%,62%),hsl(calc(var(--h) + 40),70%,42%));box-shadow:0 6px 14px #0006}"
  ".ti span{font-size:11px;color:#a0a0b5;max-width:100%;overflow:hidden;text-overflow:ellipsis;white-space:nowrap}.ti.sel{background:#6366f126;box-shadow:inset 0 0 0 1px #818cf8}.ti.sel span{color:#fff}"
  ".mq{position:fixed;left:0;top:0;border:1px solid #818cf8;background:#6366f11f;border-radius:3px;pointer-events:none;display:none}"
  ".ct{position:fixed;left:50%;bottom:22px;transform:translateX(-50%);font:500 12px " + MONO + ";padding:7px 12px;border-radius:99px;background:#15151f;box-shadow:inset 0 0 0 1px #ffffff1a;color:#c7d2fe}",
  r'''const mq=document.querySelector('.mq'),ct=document.querySelector('.ct'),T=[...document.querySelectorAll('.ti')];let auto=true,dn=false,ax=0,ay=0;
function sel(x0,y0,x1,y1){const l=Math.min(x0,x1),t=Math.min(y0,y1),r=Math.max(x0,x1),b=Math.max(y0,y1);Object.assign(mq.style,{display:'block',left:l+'px',top:t+'px',width:r-l+'px',height:b-t+'px'});let n=0;
 T.forEach(e=>{const q=e.getBoundingClientRect(),on=q.right>l&&q.left<r&&q.bottom>t&&q.top<b;e.classList.toggle('sel',on);n+=on});ct.textContent=n+' selected'}
addEventListener('pointerdown',e=>{auto=false;dn=true;ax=e.clientX;ay=e.clientY;sel(ax,ay,ax,ay)});addEventListener('pointermove',e=>{if(dn)sel(ax,ay,e.clientX,e.clientY)});addEventListener('pointerup',()=>{dn=false;mq.style.display='none'});
let A=null,Bp=null,t0=0;function demo(t){if(!auto)return;const g=document.querySelector('.gr').getBoundingClientRect(),k=(t-t0)/1700;
 if(!A||k>1.6){t0=t;A=[g.left-10+Math.random()*g.width*.4,g.top-10+Math.random()*g.height*.3];Bp=[A[0]+g.width*(.3+Math.random()*.45),A[1]+g.height*(.4+Math.random()*.5)]}
 const e=Math.min(1,k),s=e<.5?2*e*e:1-Math.pow(-2*e+2,2)/2;if(k<1.3)sel(A[0],A[1],A[0]+(Bp[0]-A[0])*s,A[1]+(Bp[1]-A[1])*s);else mq.style.display='none';requestAnimationFrame(demo)}
if(RM){const g=document.querySelector('.gr').getBoundingClientRect();sel(g.left,g.top,g.left+g.width*.5,g.top+g.height*.6)}else requestAnimationFrame(demo);''',
  tags=["cursor", "selection", "drag", "js", "ui"],
  params=[(".mq", "selection box border and fill"), ("1700 (ms)", "duration of each demo drag"), (".ti.sel", "selected tile style")])

CUR = ["Ava", "Kenji", "Noor", "Leo"]
D("multiplayer-cursors", "Multiplayer Cursors", "Cursor & Trails",
  "Four named teammate cursors glide around a shared whiteboard, pausing on sticky notes and popping little typing bubbles, alongside your own.",
  '<div class="bd"><div class="nt" style="left:14%;top:20%;--c:#fde68a">Ship onboarding v2</div><div class="nt" style="left:58%;top:16%;--c:#bbf7d0">Fix flaky tests</div><div class="nt" style="left:22%;top:60%;--c:#c7d2fe">Pricing copy?</div><div class="nt" style="left:62%;top:58%;--c:#fbcfe8">Launch checklist</div></div>'
  + ''.join(f'<div class="cu" style="--c:{c}"><svg viewBox="0 0 20 20"><path d="M3 2l13 7-6 1.6L7.4 17z"/></svg><span>{n}</span><em>typing\u2026</em></div>' for n, c in zip(CUR + ["You"], ["#f472b6", "#22d3ee", "#a78bfa", "#fb923c", "#ededf2"])),
  ".bd{position:fixed;inset:0;background:radial-gradient(#ffffff17 1px,transparent 1.3px) 0 0/24px 24px}.nt{position:absolute;width:min(26vw,170px);padding:14px;border-radius:6px;background:var(--c);color:#1a1a1a;font-size:13px;font-weight:600;box-shadow:0 10px 24px #0006;transform:rotate(-2deg)}"
  ".cu{position:fixed;left:0;top:0;pointer-events:none;will-change:transform}.cu svg{width:20px;height:20px;fill:var(--c);stroke:#0007;stroke-width:1;display:block}.cu span{position:absolute;left:16px;top:16px;font-size:11px;font-weight:600;padding:3px 8px;border-radius:6px 99px 99px 99px;background:var(--c);color:#111;white-space:nowrap}"
  ".cu em{position:absolute;left:16px;top:38px;font:italic 500 11px " + SANS + ";padding:3px 8px;border-radius:99px;background:#1c1c26;color:#ddd;opacity:0;transform:translateY(-4px);transition:.25s}.cu.ty em{opacity:1;transform:none}.cu:last-child{display:none}",
  r'''const C=[...document.querySelectorAll('.cu')],me=C.pop(),N=[...document.querySelectorAll('.nt')];addEventListener('pointermove',e=>{me.style.display='block';me.style.transform=`translate(${e.clientX}px,${e.clientY}px)`});
const S=C.map((e,i)=>({e,x:innerWidth*Math.random(),y:innerHeight*Math.random(),tx:0,ty:0,wait:0,k:i}));
function aim(s){if(Math.random()<.6){const r=N[Math.floor(Math.random()*N.length)].getBoundingClientRect();s.tx=r.left+r.width*(.2+Math.random()*.6);s.ty=r.top+r.height*(.3+Math.random()*.5)}else{s.tx=innerWidth*(.1+Math.random()*.8);s.ty=innerHeight*(.1+Math.random()*.8)}}
S.forEach(aim);let lt=0;(function l(t){const dt=Math.min(50,t-lt);lt=t;S.forEach(s=>{if(s.wait>0){s.wait-=dt;if(s.wait<=0){s.e.classList.remove('ty');aim(s)}}else{const dx=s.tx-s.x,dy=s.ty-s.y;s.x+=dx*.045+Math.sin(t/300+s.k)*.4;s.y+=dy*.045+Math.cos(t/350+s.k)*.4;
 if(Math.hypot(dx,dy)<3){s.wait=900+Math.random()*1800;if(Math.random()<.45)s.e.classList.add('ty')}}s.e.style.transform=`translate(${s.x}px,${s.y}px)`});if(!RM)requestAnimationFrame(l)})(0);''',
  tags=["cursor", "collaboration", "multiplayer", "js", "ui"],
  params=[("CUR", "teammate names (and colours in --c)"), (".045", "how quickly cursors glide to their next spot"), (".45", "chance of a typing bubble while paused")])

K("node-wire-cursor", "Node Wire Cursor",
  "In a workflow builder, a glowing wire stretches from a trigger node to the pointer and snaps onto the nearest input port, connecting it with a flash.",
  r'''const NODES=[['Trigger',.16,.5,0],['Send email',.62,.2,1],['Update record',.72,.42,1],['Post message',.62,.66,1],['Open ticket',.76,.84,1]];let links=[],snap=null,held=0,flash=[0,0,0,0,0],lt=0;
const np=i=>{const n=NODES[i];return{x:n[1]*W,y:n[2]*H,w:Math.min(150,W*.26),h:44}},port=(i,out)=>{const p=np(i);return out?[p.x+p.w/2,p.y]:[p.x-p.w/2,p.y]};
function wire(a,b,col,wd,dash){const dx=Math.max(40,Math.abs(b[0]-a[0])*.5);x.strokeStyle=col;x.lineWidth=wd;x.setLineDash(dash||[]);x.beginPath();x.moveTo(a[0],a[1]);x.bezierCurveTo(a[0]+dx,a[1],b[0]-dx,b[1],b[0],b[1]);x.stroke();x.setLineDash([])}
function frame(t){const dt=Math.min(.05,Math.max(0,t/1000-lt));lt=t/1000;x.clearRect(0,0,W,H);x.fillStyle='rgba(255,255,255,.05)';for(let gx=12;gx<W;gx+=24)for(let gy=12;gy<H;gy+=24)x.fillRect(gx,gy,1.2,1.2);
 const src=port(0,1);x.lineDashOffset=-t/40;for(const k of links)wire(src,port(k,0),'rgba(129,140,248,.85)',2,[6,6]);
 snap=null;let best=70;for(let i=1;i<NODES.length;i++){const p=port(i,0),dd=Math.hypot(p[0]-mx,p[1]-my);if(dd<best&&!links.includes(i)){best=dd;snap=i}}
 const end=snap?port(snap,0):[mx,my];wire(src,end,snap?'#67e8f9':'rgba(199,210,254,.8)',2.4);
 if(snap){held+=dt;if(held>.55){links.push(snap);flash[snap]=1;held=0;if(links.length>=4)setTimeout(()=>links=[],1400)}}else held=0;
 NODES.forEach((n,i)=>{const p=np(i);flash[i]*=.95;x.save();x.shadowColor=`rgba(103,232,249,${flash[i]*.8})`;x.shadowBlur=30*flash[i];x.fillStyle='#12121c';x.beginPath();x.roundRect(p.x-p.w/2,p.y-p.h/2,p.w,p.h,10);x.fill();x.restore();
  x.strokeStyle=i===0?'#818cf8':(links.includes(i)?'#67e8f9':'rgba(255,255,255,.14)');x.lineWidth=1;x.beginPath();x.roundRect(p.x-p.w/2+.5,p.y-p.h/2+.5,p.w,p.h,10);x.stroke();
  x.fillStyle='#e8e8f2';x.font='600 13px -apple-system,system-ui,sans-serif';x.textBaseline='middle';x.fillText(n[0],p.x-p.w/2+30,p.y);x.fillStyle=i===0?'#818cf8':'#67e8f9';x.beginPath();x.arc(p.x-p.w/2+16,p.y,4,0,7);x.fill();
  const pp=port(i,i===0);x.fillStyle=(snap===i)?'#67e8f9':'#0b0b12';x.strokeStyle='rgba(199,210,254,.8)';x.beginPath();x.arc(pp[0],pp[1],snap===i?6:4.5,0,7);x.fill();x.stroke()})}''',
  [("NODES", "node labels and positions (fractions of the screen)"), ("70 (px)", "snap distance to a port"), (".55 (s)", "hover time before a wire connects")],
  tags=["canvas", "cursor", "workflow", "nodes", "interactive"])

K("velocity-trail", "Velocity Trail",
  "The pointer leaves a tapered trail coloured by speed, from calm indigo to hot pink, with a tiny gauge riding beside it that reads out pixels per second.",
  r'''const L=[];let sp=0,lx=null,ly=null,lt=0;
function frame(t){const dt=Math.max(.001,(t-lt)/1000);lt=t;if(lx===null){lx=mx;ly=my}const v=Math.hypot(mx-lx,my-ly)/dt;lx=mx;ly=my;sp+=(Math.min(v,3000)-sp)*.12;L.push([mx,my,Math.min(1,v/2200)]);if(L.length>48)L.shift();
 x.clearRect(0,0,W,H);x.lineCap='round';for(let i=1;i<L.length;i++){const a=L[i-1],b=L[i],k=i/L.length,s=b[2];x.strokeStyle=`hsla(${245+s*90},95%,${62+s*12}%,${k})`;x.lineWidth=1+k*7*(.4+s);x.beginPath();x.moveTo(a[0],a[1]);x.lineTo(b[0],b[1]);x.stroke()}
 const s=Math.min(1,sp/2200),gx=mx+30,gy=my-30,Rr=16;x.lineWidth=3;x.strokeStyle='rgba(255,255,255,.1)';x.beginPath();x.arc(gx,gy,Rr,Math.PI*.75,Math.PI*2.25);x.stroke();
 x.strokeStyle=`hsl(${245+s*90},95%,68%)`;x.beginPath();x.arc(gx,gy,Rr,Math.PI*.75,Math.PI*(.75+1.5*s));x.stroke();x.fillStyle='#e8e8f2';x.font='600 10px ui-monospace,Menlo,monospace';x.textAlign='center';x.textBaseline='middle';x.fillText(Math.round(sp),gx,gy);
 x.fillStyle='rgba(200,200,220,.55)';x.font='500 9px ui-monospace,Menlo,monospace';x.fillText('px/s',gx,gy+Rr+8);x.textAlign='left';x.fillStyle='#fff';x.beginPath();x.arc(mx,my,3,0,7);x.fill()}''',
  [("48", "trail length in samples"), ("2200", "speed (px/s) that counts as full scale"), ("hue 245 + s*90", "colour ramp from slow to fast")],
  tags=["canvas", "cursor", "trail", "speed", "hud"])

CODE = ['<span class="k">&lt;section</span> <span class="a">class</span>=<span class="s">"plan pro"</span><span class="k">&gt;</span>', '  <span class="k">&lt;h3&gt;</span>Pro<span class="k">&lt;/h3&gt;</span>',
        '  <span class="k">&lt;p</span> <span class="a">class</span>=<span class="s">"price"</span><span class="k">&gt;</span>$24<span class="k">&lt;/p&gt;</span>', '  <span class="k">&lt;ul&gt;</span>', '    <span class="k">&lt;li&gt;</span>Unlimited projects<span class="k">&lt;/li&gt;</span>',
        '    <span class="k">&lt;li&gt;</span>Priority builds<span class="k">&lt;/li&gt;</span>', '  <span class="k">&lt;/ul&gt;</span>', '  <span class="k">&lt;button&gt;</span>Upgrade<span class="k">&lt;/button&gt;</span>', '<span class="k">&lt;/section&gt;</span>', '',
        '<span class="c">/* styles */</span>', '<span class="a">.plan</span> { <span class="p">border-radius</span>: <span class="n">20px</span>; }', '<span class="a">.price</span> { <span class="p">font-size</span>: <span class="n">48px</span>; }', '<span class="a">button</span> { <span class="p">background</span>: <span class="s">#ededf2</span>; }']
D("code-xray-lens", "Code X-Ray Lens", "Cursor & Trails",
  "A circular lens follows the pointer over a pricing card and shows the syntax-highlighted code that builds it, as if seeing through the UI.",
  '<div class="ui"><div class="pc"><h3>Pro</h3><p class="pr">$24<small>/mo</small></p><ul><li>Unlimited projects</li><li>Priority builds</li><li>Team roles</li></ul><button>Upgrade</button></div></div>'
  '<pre class="cd">' + "\n".join(CODE * 3) + '</pre><i class="rg"></i>',
  ".ui{position:fixed;inset:0;display:grid;place-items:center;background:radial-gradient(circle at 50% 30%,#1b1840,#07070b 70%)}.pc{width:min(78vw,280px);padding:28px;border-radius:20px;background:linear-gradient(160deg,#17172a,#0e0e18);box-shadow:inset 0 0 0 1px #ffffff1a,0 30px 70px #0009}"
  ".pc h3{margin:0;font-size:15px;color:#a5b4fc}.pr{margin:10px 0 18px;font-size:48px;font-weight:700;letter-spacing:-.04em}.pr small{font-size:14px;color:#8a8aa0;font-weight:500}.pc ul{margin:0 0 22px;padding:0;list-style:none;display:grid;gap:10px;font-size:14px;color:#c8c8d8}.pc li::before{content:'\\2713';color:#67e8f9;margin-right:8px}"
  ".pc button{width:100%;padding:12px;border:0;border-radius:10px;background:#ededf2;color:#000;font:600 14px " + SANS + "}"
  ".cd{position:fixed;inset:0;margin:0;padding:6vh 8vw;background:#05050a;color:#c9c9d6;font:500 clamp(11px,1.8vmin,14px)/1.7 " + MONO + ";white-space:pre;overflow:hidden;clip-path:circle(var(--r,110px) at var(--x,50%) var(--y,50%))}"
  ".cd .k{color:#f472b6}.cd .a{color:#a5b4fc}.cd .s{color:#86efac}.cd .p{color:#67e8f9}.cd .n{color:#fdba74}.cd .c{color:#6b6b80}"
  ".rg{position:fixed;left:0;top:0;width:220px;height:220px;margin:-110px;border-radius:50%;box-shadow:0 0 0 1px #a5b4fc88,0 0 40px #6366f155,inset 0 0 30px #6366f133;pointer-events:none}",
  AUTO + r'''const b=document.body.style,rg=document.querySelector('.rg');function set(){b.setProperty('--x',mx+'px');b.setProperty('--y',my+'px');rg.style.transform=`translate(${mx}px,${my}px)`}
if(RM){set();addEventListener('pointermove',set)}else(function l(t){pt(t);set();requestAnimationFrame(l)})(0);''',
  tags=["cursor", "lens", "code", "clip-path", "js"],
  params=[("--r", "lens radius (keep .rg size at twice it)"), ("CODE", "the code shown inside the lens"), ("syntax colours", ".k .a .s .p .n .c")])

random.seed(18)
BARS = [round(30 + 60 * (0.5 + 0.5 * math.sin(i * .5)) * random.uniform(.6, 1)) for i in range(24)]
D("chart-tooltip-cursor", "Chart Tooltip Cursor", "Cursor & Trails",
  "Moving across a bar chart highlights the bar under the pointer with a guide line, while a tooltip card glides after it with the value and change.",
  '<div class="ch"><header><b>Weekly sign-ups</b><span>Last 24 weeks</span></header><div class="pl">' + ''.join(f'<i style="--v:{v}"></i>' for v in BARS) + '</div><i class="gl"></i></div><div class="tt"><small></small><b></b><em></em></div>',
  ".ch{position:fixed;inset:0;margin:auto;width:min(90vw,640px);height:min(70vh,360px);padding:22px;box-sizing:border-box;border-radius:18px;background:#0e0e17;box-shadow:inset 0 0 0 1px #ffffff12;display:grid;grid-template-rows:auto 1fr;gap:18px}"
  ".ch header{display:flex;justify-content:space-between;align-items:baseline;font-size:14px}.ch header span{color:#77778c;font-size:12px}.pl{position:relative;display:flex;align-items:flex-end;gap:5px;border-bottom:1px solid #ffffff14;background:repeating-linear-gradient(#0000 0 calc(25% - 1px),#ffffff0a calc(25% - 1px) 25%)}"
  ".pl i{flex:1;height:calc(var(--v)*1%);border-radius:4px 4px 1px 1px;background:linear-gradient(#6366f1aa,#6366f133);transition:background .2s,transform .2s;transform-origin:bottom}.pl i.on{background:linear-gradient(#a5b4fc,#6366f1);transform:scaleY(1.02)}"
  ".gl{position:fixed;top:0;width:1px;background:#a5b4fc66;pointer-events:none;opacity:0;transition:opacity .2s}"
  ".tt{position:fixed;left:0;top:0;min-width:130px;padding:10px 12px;border-radius:10px;background:#1a1a28f2;box-shadow:0 12px 30px #0008,inset 0 0 0 1px #ffffff1a;pointer-events:none;display:grid;gap:2px;opacity:0;transition:opacity .2s}"
  ".tt small{font-size:11px;color:#8a8aa0}.tt b{font-size:18px;letter-spacing:-.02em}.tt em{font-style:normal;font-size:11px;font-weight:600}",
  AUTO + r'''const B=[...document.querySelectorAll('.pl i')],tt=document.querySelector('.tt'),gl=document.querySelector('.gl'),[sm,bb,em]=tt.children;let tx=0,ty=0,cur=-1;
(function l(t){pt(t);const pr=document.querySelector('.pl').getBoundingClientRect();let k=-1;if(mx>=pr.left&&mx<=pr.right&&my>=pr.top-30&&my<=pr.bottom+20)k=Math.min(B.length-1,Math.floor((mx-pr.left)/pr.width*B.length));
 if(k!==cur){if(cur>=0)B[cur].classList.remove('on');cur=k;if(k>=0){B[k].classList.add('on');const v=+B[k].style.getPropertyValue('--v'),p=k?+B[k-1].style.getPropertyValue('--v'):v,dl=((v-p)/p*100);
  sm.textContent='Week '+(k+1);bb.textContent=(v*41).toLocaleString()+' sign-ups';em.textContent=(dl>=0?'\u25b2 ':'\u25bc ')+Math.abs(dl).toFixed(1)+'%';em.style.color=dl>=0?'#86efac':'#fca5a5'}}
 tt.style.opacity=gl.style.opacity=k>=0?1:0;if(k>=0){const r=B[k].getBoundingClientRect();gl.style.left=r.left+r.width/2+'px';gl.style.top=pr.top+'px';gl.style.height=pr.height+'px'}
 const fx=Math.min(innerWidth-150,mx+18),fy=Math.max(10,my-70);tx+=(fx-tx)*.2;ty+=(fy-ty)*.2;tt.style.transform=`translate(${tx}px,${ty}px)`;requestAnimationFrame(l)})(0);''',
  tags=["cursor", "chart", "tooltip", "data", "js"],
  params=[("--v", "bar heights in percent"), ("*41", "maps bar height to the shown value"), (".2", "tooltip follow smoothing")])

# ======================================================================== TEXT
def TX(slug, name, summary, html, style, js, tags, params, bg="#07070b", fg="#ededf2"):
    C(slug, name, "Text", summary, html, style, js, bg, fg, tags, params)


TX("terminal-session", "Terminal Session",
   "A terminal window types a deploy command, then streams resolved packages, braille spinners, a block progress bar and green checks until the build is live.",
   '<div class="tm"><header><i></i><i></i><i></i><span>deploy &mdash; zsh</span></header><div class="o" id="o"></div></div>',
   ".tm{width:min(92vw,620px);border-radius:14px;background:#0c0c12;box-shadow:inset 0 0 0 1px #ffffff17,0 40px 80px #000a;overflow:hidden}.tm header{display:flex;align-items:center;gap:7px;padding:12px 14px;background:#13131b;border-bottom:1px solid #ffffff0f}"
   ".tm header i{width:11px;height:11px;border-radius:50%;background:#3a3a46}.tm header span{margin:0 auto;font:500 12px " + SANS + ";color:#7a7a8c;transform:translateX(-20px)}"
   ".o{height:min(52vh,300px);padding:16px 18px;box-sizing:border-box;font:500 clamp(11px,1.9vmin,14px)/1.75 " + MONO + ";color:#d4d4de;overflow:hidden;display:flex;flex-direction:column;justify-content:flex-end}"
   ".ln{white-space:pre;overflow:hidden;text-overflow:ellipsis}.ln b{color:#818cf8;font-weight:600}.ln i{color:#f472b6;font-style:normal}.ln em{color:#67e8f9;font-style:normal}.ln u{color:#4ade80;text-decoration:none}.ln q{color:#818cf8;quotes:none}.ln s{color:#2c2c3a;text-decoration:none}"
   ".dim,.ln .dim{color:#6b6b7e}.ok{color:#4ade80}.ok b{color:#4ade80;animation:pu 1.4s ease-in-out infinite}.cmd span::after{content:'';display:inline-block;width:.55em;height:1.1em;vertical-align:-.2em;background:#d4d4de;margin-left:1px;animation:bl 1s steps(1) infinite}"
   ".ln:not(:last-child) span::after{display:none}@keyframes bl{50%{opacity:0}}@keyframes pu{50%{opacity:.35}}",
   r'''const o=document.getElementById('o'),sl=ms=>new Promise(r=>setTimeout(r,RM?0:ms)),SP='\u280b\u2819\u2839\u2838\u283c\u2834\u2826\u2827\u2807\u280f';
function line(cls){const l=document.createElement('div');l.className='ln '+(cls||'');o.appendChild(l);while(o.children.length>14)o.firstChild.remove();return l}
async function type(t){const l=line('cmd');l.innerHTML='<b>~/app</b> <i>$</i> <span></span>';const s=l.querySelector('span');for(const ch of t){s.textContent+=ch;await sl(35+Math.random()*60)}await sl(350)}
async function spin(t,n,done){const l=line();for(let k=0;k<n&&!RM;k++){l.innerHTML=`<em>${SP[k%10]}</em> ${t}`;await sl(80)}l.innerHTML=`<u>\u2713</u> ${done}`}
async function bar(t){const l=line();for(let p=0;p<=100;p+=RM?100:4){const n=Math.round(p/5);l.innerHTML=`<em>\u2191</em> ${t} <q>${'\u2588'.repeat(n)}<s>${'\u2591'.repeat(20-n)}</s></q> ${p}%`;await sl(45)}}
async function run(){for(;;){o.innerHTML='';await type('ship deploy --env production');line('dim').textContent='  Resolving 214 packages\u2026';await sl(400);
 await spin('Building application',20,'Built in 2.41s');await bar('Uploading');line().innerHTML='<u>\u2713</u> 128 assets <span class="dim">(1.9 MB)</span>';await sl(300);
 await spin('Running checks',16,'12 of 12 checks passed');line('ok').innerHTML='<b>\u25cf</b> Live on production <span class="dim">\u00b7 build 7f3c2a \u00b7 eu-west</span>';if(RM)return;await sl(3800)}}
run();''',
   ["text", "terminal", "typing", "cli", "js"],
   [("run()", "the scripted session: commands, spinners and outputs"), ("SP", "braille spinner frames"), ("14", "lines kept before old ones scroll off")])

TX("streaming-answer", "Streaming Answer",
   "A chat assistant thinks for a beat, then streams its answer token by token, each word resolving from a soft blur with a pulsing caret leading.",
   '<div class="cv"><div class="u"></div><div class="a"><i class="av"></i><div class="bd"><span class="th"><i></i><i></i><i></i></span><p></p></div></div></div>',
   ".cv{width:min(92vw,560px);display:grid;gap:16px;font:400 clamp(13px,2.1vmin,16px)/1.6 " + SANS + "}.u{justify-self:end;max-width:80%;padding:11px 15px;border-radius:16px 16px 4px 16px;background:#22223a;color:#f2f2fa;animation:in .4s cubic-bezier(.2,.8,.2,1)}"
   ".a{display:flex;gap:12px;align-items:flex-start}.av{flex:none;width:28px;height:28px;border-radius:9px;background:conic-gradient(from 200deg,#818cf8,#22d3ee,#f472b6,#818cf8);box-shadow:0 0 18px #818cf866}"
   ".bd{min-height:28px;color:#d6d6e2}.bd p{margin:4px 0 0}.bd code{font:500 .9em " + MONO + ";padding:2px 6px;border-radius:5px;background:#ffffff12;color:#a5f3fc}.bd .t{animation:tk .5s ease-out both}"
   ".bd p.on::after{content:'';display:inline-block;width:8px;height:8px;margin-left:4px;border-radius:50%;background:#a5b4fc;animation:pl .8s ease-in-out infinite}"
   ".th{display:none;gap:5px;padding-top:10px}.th.on{display:flex}.th i{width:6px;height:6px;border-radius:50%;background:#8b8ba3;animation:bo 1s ease-in-out infinite}.th i:nth-child(2){animation-delay:.15s}.th i:nth-child(3){animation-delay:.3s}"
   "@keyframes tk{from{opacity:0;filter:blur(4px)}}@keyframes pl{50%{transform:scale(.6);opacity:.5}}@keyframes bo{50%{transform:translateY(-4px);opacity:.4}}@keyframes in{from{opacity:0;transform:translateY(8px)}}",
   r'''const QA=[["How do I rotate an API key?","Open Settings, choose `Keys` and press `Rotate` . The old key keeps working for 24 hours so you can update your services without downtime ."],
 ["Can I limit a key to one project?","Yes . When you create a key , pick a project under `Scope` . Requests from other projects will be rejected with a clear error ."],
 ["What happens if a key leaks?","Revoke it right away from the `Keys` page . We also scan public code and will alert you if a key shows up somewhere it should not ."]];
const u=document.querySelector('.u'),p=document.querySelector('.bd p'),th=document.querySelector('.th'),sl=ms=>new Promise(r=>setTimeout(r,ms));let k=0;
async function run(){for(;;){const [q,a]=QA[k++%QA.length];u.style.animation='none';void u.offsetWidth;u.style.animation='';u.textContent=q;p.innerHTML='';p.classList.remove('on');
 if(RM){p.innerHTML=a.replace(/ ([.,])/g,'$1').replace(/`([^`]+)`/g,'<code>$1</code>');return}
 th.classList.add('on');await sl(1100);th.classList.remove('on');p.classList.add('on');
 for(const tk of a.split(' ')){const s=document.createElement('span');s.className='t';if(/^`.+`$/.test(tk)){const c=document.createElement('code');c.textContent=tk.slice(1,-1);s.appendChild(c)}else s.textContent=tk;
  if(!/^[.,]$/.test(tk))p.appendChild(document.createTextNode(' '));p.appendChild(s);await sl(45+Math.random()*70)}
 p.classList.remove('on');await sl(3200)}}
run();''',
   ["text", "ai", "chat", "streaming", "js"],
   [("QA", "question and answer pairs; wrap code in backticks"), ("45 + rand*70 (ms)", "delay between tokens"), ("@keyframes tk", "how each token resolves")])

DIFF = [(" ", "export function total(items) {"), ("-", "  let sum = 0;"), ("-", "  for (const i of items) sum += i.price;"), ("+", "  const sum = items.reduce((s, i) =>"), ("+", "    s + i.price * i.qty, 0);"),
        (" ", "  const tax = sum * TAX_RATE;"), ("-", "  return sum + tax;"), ("+", "  const discount = applyCoupons(sum);"), ("+", "  return round(sum - discount + tax);"), (" ", "}")]
TX("code-diff-reveal", "Code Diff Reveal",
   "A code block shows its old version, then removed lines flash red and collapse while new lines slide open in green, as the change counter ticks.",
   '<div class="df"><header><span>src/billing/total.ts</span><b><em class="pa">+0</em> <em class="mi">&minus;0</em></b></header><div class="cd">'
   + ''.join(f'<div class="row {"del" if k == "-" else ("add hid" if k == "+" else "ctx")}"><div><i>{n}</i><s>{k}</s><code>{t.replace("<", "&lt;")}</code></div></div>' for n, (k, t) in enumerate(DIFF, 1)) + '</div></div>',
   ".df{width:min(94vw,600px);border-radius:14px;background:#0c0c13;box-shadow:inset 0 0 0 1px #ffffff15,0 30px 70px #0009;overflow:hidden;font:500 clamp(11px,1.9vmin,14px)/1.8 " + MONO + "}"
   ".df header{display:flex;justify-content:space-between;padding:10px 14px;background:#13131c;color:#9a9ab0;border-bottom:1px solid #ffffff0f}.df header b{font-weight:600}.pa{color:#4ade80;font-style:normal}.mi{color:#f87171;font-style:normal}"
   ".cd{padding:8px 0}.row{display:grid;grid-template-rows:1fr;transition:grid-template-rows .5s cubic-bezier(.6,0,.2,1),background .35s,opacity .4s}.row>div{overflow:hidden;display:flex;white-space:pre;min-height:0}"
   ".row i{width:34px;flex:none;text-align:right;padding-right:10px;color:#4a4a5c;font-style:normal}.row s{width:18px;flex:none;text-decoration:none;color:transparent}.row code{font:inherit;color:#cfcfe0}"
   ".row.hid{grid-template-rows:0fr;opacity:0}.row.del.red{background:#f8717122}.row.del.red s{color:#f87171}.row.del.red code{color:#fca5a5;text-decoration:line-through;text-decoration-color:#f8717188}"
   ".row.add.grn{background:#4ade801c}.row.add.grn s{color:#4ade80}.row.add.grn code{color:#bbf7d0}",
   r'''const R=[...document.querySelectorAll('.row')],pa=document.querySelector('.pa'),mi=document.querySelector('.mi'),sl=ms=>new Promise(r=>setTimeout(r,ms));
const D=R.filter(r=>r.classList.contains('del')),A=R.filter(r=>r.classList.contains('add'));
function reset(){D.forEach(r=>r.classList.remove('red','hid'));A.forEach(r=>{r.classList.remove('grn');r.classList.add('hid')});pa.textContent='+0';mi.textContent='\u22120'}
async function run(){for(;;){reset();await sl(1600);for(const [i,r] of D.entries()){r.classList.add('red');mi.textContent='\u2212'+(i+1);await sl(260)}await sl(700);
 D.forEach(r=>r.classList.add('hid'));await sl(450);for(const [i,r] of A.entries()){r.classList.remove('hid');r.classList.add('grn');pa.textContent='+'+(i+1);await sl(300)}await sl(3600)}}
if(RM){D.forEach(r=>r.classList.add('red'));A.forEach(r=>{r.classList.remove('hid');r.classList.add('grn')});pa.textContent='+'+A.length;mi.textContent='\u2212'+D.length}else run();''',
   ["text", "code", "diff", "review", "js"],
   [("DIFF", "lines as (marker, text): ' ' context, '-' removed, '+' added"), ("grid-template-rows 0fr/1fr", "how lines collapse and open"), ("260 / 300 (ms)", "stagger between removed and added lines")])

TX("keyword-gradient-cycle", "Keyword Gradient Cycle",
   "A product headline swaps its key word every few seconds, the new word rising out of a blur in a flowing gradient while its slot resizes smoothly.",
   '<div class="w"><small>Developer platform</small><h1>Ship <span class="kw"><b class="in">faster</b></span><br>with every commit.</h1><i class="ul"></i></div>',
   ".w{text-align:center;padding:0 5vw}.w small{display:inline-block;font:500 12px " + MONO + ";letter-spacing:.14em;text-transform:uppercase;color:#a5b4fc;padding:6px 12px;border-radius:99px;box-shadow:inset 0 0 0 1px #a5b4fc44;margin-bottom:22px}"
   "h1{margin:0;font-size:clamp(32px,9vmin,92px);line-height:1.02;letter-spacing:-.055em;font-weight:700}.kw{display:inline-grid;vertical-align:baseline;justify-items:start;clip-path:inset(0 -.3em -.28em -.1em);transition:width .55s cubic-bezier(.6,0,.2,1);text-align:left}"
   ".kw b{grid-area:1/1;white-space:nowrap;padding-right:.06em;background:linear-gradient(90deg,#818cf8,#22d3ee,#f472b6,#818cf8) 0 0/300% 100%;-webkit-background-clip:text;background-clip:text;color:transparent;animation:fl 6s linear infinite;transition:transform .6s cubic-bezier(.2,.8,.2,1),opacity .5s,filter .5s}"
   ".kw b.out{transform:translateY(-70%);opacity:0;filter:blur(8px)}.kw b.pre{transform:translateY(70%);opacity:0;filter:blur(8px);transition:none}"
   ".ul{display:block;width:min(40vw,240px);height:2px;margin:28px auto 0;border-radius:2px;background:linear-gradient(90deg,transparent,#818cf8,#22d3ee,transparent) 0 0/200% 100%;animation:fl 3s linear infinite}@keyframes fl{to{background-position:-300% 0}}",
   r'''const W=['faster','safer','together','globally','with confidence'],kw=document.querySelector('.kw');let k=0;
function wid(t){const s=document.createElement('b');s.textContent=t;s.style.cssText='position:absolute;visibility:hidden';kw.appendChild(s);const v=s.offsetWidth;s.remove();return v}
kw.style.width=wid(W[0])+'px';
function next(){k=(k+1)%W.length;const old=kw.querySelector('b.in'),nb=document.createElement('b');nb.className='pre';nb.textContent=W[k];kw.appendChild(nb);kw.style.width=wid(W[k])+'px';
 old.classList.remove('in');old.classList.add('out');setTimeout(()=>old.remove(),650);requestAnimationFrame(()=>requestAnimationFrame(()=>{nb.className='in'}))}
if(!RM)setInterval(next,2600);addEventListener('resize',()=>kw.style.width=wid(W[k])+'px');''',
   ["text", "headline", "gradient", "rotate", "js"],
   [("W", "the rotating key words"), ("2600 (ms)", "time each word stays"), ("linear-gradient", "keyword gradient colours")])

LOG = [("Feature", "Branch previews now deploy in under 10 seconds"), ("Fix", "Webhook retries respect custom timeouts"), ("Improved", "Search across logs is 3\u00d7 faster"), ("Feature", "Role-based access for billing settings"),
       ("Fix", "Dark mode contrast in the query editor"), ("Improved", "Smaller bundles with automatic code splitting"), ("Feature", "Scheduled jobs with cron syntax"), ("Improved", "Clearer errors for failed builds")]
TX("changelog-ticker", "Changelog Ticker",
   "A product changelog where each new release slides in at the top with its version, coloured type tag and a glowing New badge, pushing older notes down.",
   '<div class="cl"><header><b>Changelog</b><span><i></i>Live</span></header><div class="ls"></div></div>',
   ".cl{width:min(92vw,520px);border-radius:16px;background:#0d0d15;box-shadow:inset 0 0 0 1px #ffffff14,0 30px 70px #0009;padding:18px;box-sizing:border-box}.cl header{display:flex;justify-content:space-between;align-items:center;margin-bottom:10px;font-size:15px}"
   ".cl header span{display:flex;align-items:center;gap:6px;font:500 11px " + MONO + ";color:#86efac}.cl header i{width:7px;height:7px;border-radius:50%;background:#4ade80;box-shadow:0 0 10px #4ade80;animation:pu 1.6s infinite}"
   ".ls{height:min(48vh,262px);overflow:hidden;-webkit-mask:linear-gradient(#000 70%,transparent);mask:linear-gradient(#000 70%,transparent)}.it{display:grid;grid-template-rows:1fr;transition:grid-template-rows .6s cubic-bezier(.2,.8,.2,1),opacity .6s}.it.new{grid-template-rows:0fr;opacity:0}"
   ".it>div{overflow:hidden;min-height:0}.it article{display:grid;grid-template-columns:auto 1fr;gap:4px 12px;padding:12px 4px;border-top:1px solid #ffffff0d}.it em{font:600 11px " + MONO + ";color:#8a8aa0;font-style:normal;align-self:center}"
   ".it p{margin:0;font-size:14px;color:#dcdce6;grid-column:2}.it .tg{grid-column:2;display:flex;gap:6px;align-items:center}.tg b{font-size:10px;font-weight:600;letter-spacing:.04em;text-transform:uppercase;padding:3px 7px;border-radius:5px}"
   ".tg .Feature{background:#6366f126;color:#a5b4fc}.tg .Fix{background:#f8717122;color:#fca5a5}.tg .Improved{background:#22d3ee1f;color:#67e8f9}.tg u{text-decoration:none;font-size:10px;font-weight:700;padding:3px 7px;border-radius:5px;background:#4ade80;color:#052e12;box-shadow:0 0 14px #4ade8099;transition:opacity 1s 2s}"
   ".it:not(:first-child) .tg u{opacity:0}@keyframes pu{50%{opacity:.35}}",
   "const L=" + json.dumps(LOG) + r''',ls=document.querySelector('.ls');let k=0,v=[2,4,0];
function item(){const [t,txt]=L[k++%L.length];v[2]++;if(v[2]>9){v[2]=0;v[1]++}const e=document.createElement('div');e.className='it new';
 e.innerHTML=`<div><article><em>v${v.join('.')}</em><span class="tg"><b class="${t}">${t}</b><u>New</u></span><p>${txt}</p></article></div>`;ls.prepend(e);requestAnimationFrame(()=>requestAnimationFrame(()=>e.classList.remove('new')));
 while(ls.children.length>6)ls.lastChild.remove()}
for(let i=0;i<4;i++){item();ls.firstChild.classList.remove('new')}if(!RM)setInterval(item,2600);''',
   ["text", "changelog", "list", "product", "js"],
   [("L", "changelog entries as [type, text]"), ("2600 (ms)", "time between new entries"), (".tg classes", "colour of each entry type")])

FEAT = [("Instant previews", "Every branch gets its own live URL with comments built in."), ("Edge functions", "Run code close to users with no servers to manage."), ("Access controls", "Fine-grained roles, audit trails and single sign-on."),
        ("Usage analytics", "See real performance from real visitors, by page."), ("Typed SDK", "Autocomplete for every endpoint, generated from your schema.")]
SCR = ['<div class="s0">' + ''.join(f'<i style="--h:{v}%"></i>' for v in (40, 65, 52, 80, 58, 92, 74)) + '</div>',
       '<div class="s1">' + ''.join(f'<i><b style="--c:{c}"></b></i>' for c in ("#4ade80", "#4ade80", "#facc15", "#4ade80")) + '</div>',
       '<div class="s2">' + ''.join(f'<i class="{"on" if k else ""}"><b></b></i>' for k in (1, 0, 1, 1)) + '</div>',
       '<div class="s3"><i></i><span>98.4</span></div>', '<div class="s4">' + ''.join(f'<i style="--w:{v}%;--c:{c}"></i>' for v, c in ((60, "#f472b6"), (82, "#a5b4fc"), (45, "#67e8f9"), (70, "#a5b4fc"), (35, "#86efac"))) + '</div>']
TX("feature-focus-list", "Feature Focus List",
   "An auto-advancing feature list where the active item brightens, opens its description and fills a progress line while a matching preview swaps in beside it.",
   '<div class="ff"><ol>' + ''.join(f'<li><b>{t}</b><div class="dx"><p>{s}</p></div><i class="pg"></i></li>' for t, s in FEAT) + '</ol><div class="pv">' + ''.join(f'<div class="sc">{h}</div>' for h in SCR) + '</div></div>',
   ".ff{width:min(94vw,820px);display:grid;grid-template-columns:1fr 1fr;gap:5vmin;align-items:center}ol{margin:0;padding:0;list-style:none;display:grid;gap:4px}li{position:relative;padding:12px 0 14px;cursor:pointer;border-bottom:1px solid #ffffff10}"
   "li b{font-size:clamp(16px,3vmin,24px);font-weight:600;letter-spacing:-.025em;color:#55556a;transition:color .4s}li.on b{color:#fff}.dx{display:grid;grid-template-rows:0fr;transition:grid-template-rows .5s cubic-bezier(.2,.8,.2,1)}li.on .dx{grid-template-rows:1fr}"
   ".dx p{margin:0;overflow:hidden;min-height:0;font-size:13px;line-height:1.5;color:#9a9ab0;padding-top:4px}.pg{position:absolute;left:0;bottom:-1px;height:1px;width:100%;background:linear-gradient(90deg,#818cf8,#22d3ee);transform:scaleX(0);transform-origin:left}li.on .pg{animation:pg 3.2s linear forwards}"
   ".pv{position:relative;aspect-ratio:1;border-radius:22px;background:radial-gradient(circle at 30% 20%,#25204f,#0d0d15 70%);box-shadow:inset 0 0 0 1px #ffffff14}.sc{position:absolute;inset:14%;display:grid;place-items:center;opacity:0;transform:scale(.94) translateY(10px);filter:blur(6px);transition:.6s cubic-bezier(.2,.8,.2,1)}.sc.on{opacity:1;transform:none;filter:none}"
   ".s0{width:100%;height:70%;display:flex;align-items:flex-end;gap:6%}.s0 i{flex:1;height:var(--h);border-radius:6px;background:linear-gradient(#818cf8,#6366f144)}"
   ".s1,.s2,.s4{width:100%;display:grid;gap:10px}.s1 i,.s2 i{height:34px;border-radius:9px;background:#ffffff0d;display:flex;align-items:center;padding:0 12px}.s1 b{width:9px;height:9px;border-radius:50%;background:var(--c);box-shadow:0 0 10px var(--c)}"
   ".s2 i{justify-content:flex-end}.s2 b{width:34px;height:20px;border-radius:99px;background:#33334a;position:relative}.s2 b::after{content:'';position:absolute;top:3px;left:3px;width:14px;height:14px;border-radius:50%;background:#fff}.s2 .on b{background:#6366f1}.s2 .on b::after{left:17px}"
   ".s3{position:relative;width:75%;aspect-ratio:1}.s3 i{position:absolute;inset:0;border-radius:50%;background:conic-gradient(#22d3ee 0 82%,#ffffff12 0);-webkit-mask:radial-gradient(closest-side,transparent 74%,#000 75%);mask:radial-gradient(closest-side,transparent 74%,#000 75%)}.s3 span{position:absolute;inset:0;display:grid;place-items:center;font-size:clamp(20px,5vmin,40px);font-weight:700;letter-spacing:-.04em}"
   ".s4 i{height:12px;width:var(--w);border-radius:6px;background:var(--c);opacity:.85}@keyframes pg{to{transform:scaleX(1)}}@media (max-width:560px){.ff{grid-template-columns:1fr}.pv{display:none}}",
   r'''const L=[...document.querySelectorAll('li')],S=[...document.querySelectorAll('.sc')];let k=0,it;
function go(i){k=i;L.forEach((l,j)=>l.classList.toggle('on',j===i));S.forEach((s,j)=>s.classList.toggle('on',j===i))}
L.forEach((l,i)=>l.addEventListener('click',()=>{clearInterval(it);go(i)}));go(0);if(!RM)it=setInterval(()=>go((k+1)%L.length),3200);''',
   ["text", "features", "tabs", "list", "js"],
   [("FEAT", "feature titles and descriptions"), ("3200 (ms)", "time per feature (match the pg animation)"), (".sc previews", "one mock screen per feature")])

ICON = {"user": '<i class="av" style="--c:{c}">{l}</i>', "hash": '<i class="ic">#</i>', "cal": '<i class="ic"><svg viewBox="0 0 16 16"><rect x="2" y="3" width="12" height="11" rx="2"/><path d="M2 7h12M5 1.5v3M11 1.5v3"/></svg></i>',
        "flag": '<i class="ic"><svg viewBox="0 0 16 16"><path d="M3 15V2h9l-2 3.5 2 3.5H3"/></svg></i>', "pr": '<i class="ic"><svg viewBox="0 0 16 16"><circle cx="4" cy="3.5" r="1.8"/><circle cx="4" cy="12.5" r="1.8"/><circle cx="12" cy="12.5" r="1.8"/><path d="M4 5.3v5.4M12 10.7V7a3 3 0 00-3-3H7"/></svg></i>'}
SENT = [["Assign", ("user", "Maya Chen", "#f472b6", "M"), "to", ("hash", "billing", None, None), "and ship it by", ("cal", "Friday", None, None)],
        ["Ask", ("user", "Omar", "#22d3ee", "O"), "to review", ("pr", "Checkout refactor", None, None), "before", ("flag", "v3 launch", None, None)],
        ["Move", ("hash", "design-system", None, None), "tasks to", ("user", "Priya", "#a78bfa", "P"), "starting", ("cal", "next sprint", None, None)]]


def _chip(p):
    k, lab, c, l = p
    return f'<span class="ch">{ICON[k].format(c=c, l=l)}{lab}</span>'


TX("inline-chip-sentence", "Inline Chip Sentence",
   "A large sentence assembles word by word with inline chips for people, channels, pull requests and dates springing into place between the words.",
   '<div class="st"></div>',
   ".st{width:min(92vw,760px);font-size:clamp(22px,5.4vmin,46px);line-height:1.5;letter-spacing:-.03em;font-weight:600;color:#ededf2;text-align:center}"
   ".st>*{display:inline-block;opacity:0;transform:translateY(.3em);filter:blur(6px);transition:opacity .5s,transform .6s cubic-bezier(.2,.8,.2,1),filter .5s;margin:0 .14em}.st>.on{opacity:1;transform:none;filter:none}"
   ".st>.ch{transform:scale(.4);transition:opacity .3s,transform .55s cubic-bezier(.3,1.6,.5,1),filter .3s}.st>.ch.on{transform:none}"
   ".ch{padding:.06em .4em .06em .16em;border-radius:.4em;background:#1a1a29;box-shadow:inset 0 0 0 1px #ffffff1f;font-size:.72em;vertical-align:.12em;color:#e0e7ff;white-space:nowrap}"
   ".ch .av,.ch .ic{display:inline-grid;place-items:center;width:1.3em;height:1.3em;margin-right:.3em;border-radius:50%;vertical-align:-.25em;font-style:normal;font-size:.85em}.ch .av{background:var(--c);color:#111}"
   ".ch .ic{border-radius:.35em;background:#6366f133;color:#a5b4fc}.ch svg{width:.8em;height:.8em;fill:none;stroke:currentColor;stroke-width:1.6;stroke-linecap:round;stroke-linejoin:round}.st.out>*{opacity:0;filter:blur(6px);transition-delay:0s!important}",
   "const S=" + json.dumps([[p if isinstance(p, str) else _chip(p) for p in s] for s in SENT]) + r''',st=document.querySelector('.st'),sl=ms=>new Promise(r=>setTimeout(r,ms));let k=0;
async function run(){for(;;){const s=S[k++%S.length];st.className='st';st.innerHTML=s.map(p=>p.startsWith('<')?p:p.split(' ').map(w=>`<span>${w}</span>`).join('')).join('');
 const P=[...st.children];if(RM){P.forEach(p=>p.classList.add('on'));return}await sl(60);for(const p of P){p.classList.add('on');await sl(p.classList.contains('ch')?220:110)}await sl(2800);st.classList.add('out');await sl(600)}}
run();''',
   ["text", "chips", "mentions", "sentence", "js"],
   [("SENT", "sentences built from words and chips (user, hash, cal, flag, pr)"), ("cubic-bezier(.3,1.6,.5,1)", "chip spring"), ("110 / 220 (ms)", "stagger for words and chips")])

TX("ghost-autocomplete", "Ghost Autocomplete",
   "A search field types a query while a faint ghost completion runs ahead of the caret, a Tab keycap presses to accept it and the matching suggestion lights up.",
   '<div class="sx"><div class="in"><svg viewBox="0 0 20 20"><circle cx="9" cy="9" r="6"/><path d="M14 14l4 4"/></svg><span class="ty"></span><span class="gh"></span><kbd>Tab</kbd></div><ul></ul></div>',
   ".sx{width:min(92vw,520px)}.in{display:flex;align-items:center;gap:10px;height:58px;padding:0 16px;border-radius:14px;background:#10101a;box-shadow:inset 0 0 0 1px #ffffff1c,0 0 0 4px #6366f11a,0 24px 60px #0008;font:500 clamp(15px,2.6vmin,19px) " + SANS + "}"
   ".in svg{width:18px;height:18px;flex:none;fill:none;stroke:#77778c;stroke-width:2;stroke-linecap:round}.ty{color:#f2f2fa;white-space:pre}.ty::after{content:'';display:inline-block;width:2px;height:1.15em;vertical-align:-.2em;margin-left:1px;background:#a5b4fc;animation:bl 1s steps(1) infinite}"
   ".gh{flex:1;color:#5b5b70;white-space:pre;margin-left:-3px;transition:color .2s}.gh.ok{color:#f2f2fa}kbd{font:600 11px " + MONO + ";padding:5px 8px;border-radius:7px;background:#1d1d2b;color:#9a9ab0;box-shadow:inset 0 -2px 0 #0006,inset 0 0 0 1px #ffffff1a;opacity:0;transition:opacity .2s,transform .1s}"
   "kbd.show{opacity:1}kbd.dn{transform:translateY(2px);box-shadow:inset 0 0 0 1px #a5b4fc;color:#e0e7ff}ul{margin:10px 0 0;padding:6px;list-style:none;border-radius:14px;background:#0d0d16;box-shadow:inset 0 0 0 1px #ffffff12;font-size:14px;color:#9a9ab0}"
   "li{padding:9px 12px;border-radius:9px;display:flex;justify-content:space-between;transition:background .2s,color .2s}li mark{background:none;color:#ededf2;font-weight:600}li small{font:500 11px " + MONO + ";color:#5b5b70}li.hi{background:#6366f126;color:#e0e7ff}@keyframes bl{50%{opacity:0}}",
   r'''const Q=[['dep','deploy to staging',['deploy to staging','deploy logs','dependencies']],['inv','invite teammate',['invite teammate','invoices','inventory sync']],['rol','roll back last release',['roll back last release','roles and permissions','rollout schedule']]];
const ty=document.querySelector('.ty'),gh=document.querySelector('.gh'),kb=document.querySelector('kbd'),ul=document.querySelector('ul'),sl=ms=>new Promise(r=>setTimeout(r,ms));let k=0;
function list(items,typed){ul.innerHTML=items.map((s,i)=>`<li><span><mark>${s.slice(0,typed.length)}</mark>${s.slice(typed.length)}</span><small>${['Action','Page','Setting'][i]}</small></li>`).join('')}
async function run(){for(;;){const [pre,full,items]=Q[k++%Q.length];ty.textContent='';gh.textContent='';gh.classList.remove('ok');kb.className='';ul.innerHTML='';await sl(500);
 for(let i=1;i<=pre.length+3;i++){const t=full.slice(0,i);ty.textContent=t;gh.textContent=full.slice(i);list([...new Set(items.filter(s=>s.startsWith(t)).concat(items))].slice(0,3),t);await sl(110+Math.random()*90)}
 kb.classList.add('show');await sl(700);kb.classList.add('dn');ul.firstChild.classList.add('hi');gh.classList.add('ok');await sl(160);kb.classList.remove('dn');ty.textContent=full;gh.textContent='';list(items,full);ul.firstChild.classList.add('hi');await sl(2400)}}
if(RM){const [p,f,it]=Q[0];ty.textContent=p;gh.textContent=f.slice(p.length);kb.className='show';list(it,p)}else run();''',
   ["text", "search", "autocomplete", "input", "js"],
   [("Q", "[typed prefix, completion, suggestions]"), ("110 + rand*90 (ms)", "typing speed"), (".gh", "ghost completion colour")])

# ======================================================================== FONTS
# Product-style specimens: a live type tester, a weight-ladder poster and a code editor card.
# Every family is an OFL Google Font not used elsewhere in the library.
def GF(*fams):
    q = "&".join("family=" + f.replace(" ", "+") for f in fams)
    return ('<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>'
            f'<link href="https://fonts.googleapis.com/css2?{q}&display=swap" rel="stylesheet">\n')


FPAR = [("<link> tag", "Google Fonts import (both families are SIL Open Font License)"), ("--df / --bf", "display and text font stacks"), ("--bg / --fg / --acc", "palette")]
FCSS = r'''html,body{margin:0;height:100%;overflow:hidden;background:var(--bg)}
:root{--bg:BG;--fg:FG;--acc:ACC;--mute:MUTE;--df:DF;--bf:BF}
.sp{position:fixed;inset:0;box-sizing:border-box;padding:6vmin 7vmin;display:grid;grid-template-rows:auto 1fr auto;gap:3vmin;background:var(--bg);color:var(--fg);font-family:var(--bf)}
.sp header{display:flex;justify-content:space-between;align-items:center;gap:3vmin;font:500 1.6vmin/1 var(--bf);letter-spacing:.06em;color:var(--mute);text-transform:uppercase}
.sp header b{font:600 2.4vmin/1 var(--df);letter-spacing:-.02em;color:var(--fg);text-transform:none}.sp header em{font-style:normal;padding:.6vmin 1.2vmin;border-radius:99px;box-shadow:inset 0 0 0 1px color-mix(in srgb,var(--acc) 50%,transparent);color:var(--acc)}
.sp footer{display:flex;justify-content:space-between;align-items:flex-end;gap:4vmin;border-top:1px solid color-mix(in srgb,var(--fg) 12%,transparent);padding-top:2vmin}
.sp footer p{margin:0;max-width:46ch;font:400 2vmin/1.6 var(--bf);color:var(--mute)}.sp footer span{font:500 1.6vmin var(--bf);color:var(--acc);white-space:nowrap}
.mid{align-self:center;animation:in 1.1s cubic-bezier(.2,.8,.2,1) backwards .1s}@keyframes in{from{opacity:0;transform:translateY(14px)}}
'''


def FS(slug, name, summary, dname, dspec, dgen, bname, bspec, pal, kind, head, para, axes=None, extra_css="", tags_extra=()):
    bg, fg, acc, mute = pal
    df, bf = f"'{dname}',{dgen}", f"'{bname}',{'monospace' if 'Mono' in bname or 'Code' in bname else 'sans-serif'}"
    hdr = f'<header><b>{dname}</b><em>{kind}</em><span>Text &middot; {bname}</span></header>'
    ftr = f'<footer><p>{para}</p><span>OFL &middot; Google Fonts</span></footer>'
    js = ""
    if kind == "Type tester":
        ax = axes or [("wght", 100, 900)]
        ctl = ''.join(f'<div class="ct" data-a="{a}" data-lo="{lo}" data-hi="{hi}"><label>{ {"wght": "Weight", "wdth": "Width"}[a] }</label><div class="tr"><i></i></div><output>{lo}</output></div>' for a, lo, hi in ax)
        body = f'{hdr}<div class="mid"><div class="cts">{ctl}</div><h1 contenteditable="true" spellcheck="false">{head}</h1><div class="gl">Aa Bb Gg Rr Qq &amp; 0123456789 &rarr; &check; @ #</div></div>{ftr}'
        css_k = r'''.cts{display:flex;gap:4vmin;flex-wrap:wrap;margin-bottom:4vmin}.ct{display:flex;align-items:center;gap:1.6vmin;font:500 1.6vmin var(--bf);color:var(--mute);text-transform:uppercase;letter-spacing:.06em}
.tr{position:relative;width:min(28vw,220px);height:2px;background:color-mix(in srgb,var(--fg) 18%,transparent);border-radius:2px;cursor:pointer;touch-action:none}.tr::before{content:'';position:absolute;left:0;top:0;bottom:0;width:var(--p,0%);background:var(--acc);border-radius:2px}
.tr i{position:absolute;top:50%;left:var(--p,0%);width:14px;height:14px;margin:-7px;border-radius:50%;background:var(--fg);box-shadow:0 0 0 4px color-mix(in srgb,var(--acc) 35%,transparent)}
.ct output{min-width:4ch;color:var(--fg);font-variant-numeric:tabular-nums}
h1{margin:0;font:400 11vmin/1 var(--df);letter-spacing:-.035em;outline:none;caret-color:var(--acc)}.gl{margin-top:3.6vmin;font:400 3.2vmin/1.3 var(--df);letter-spacing:.06em;color:var(--mute)}'''
        js = r'''const C=[...document.querySelectorAll('.ct')],h=document.querySelector('h1'),gl=document.querySelector('.gl'),V={};let auto=true;
function apply(){const s=Object.entries(V).map(([a,v])=>`"${a}" ${v}`).join(',');h.style.fontVariationSettings=gl.style.fontVariationSettings=s;if(V.wght)h.style.fontWeight=gl.style.fontWeight=V.wght;if(V.wdth)h.style.fontStretch=V.wdth+'%'}
function set(c,u){const lo=+c.dataset.lo,hi=+c.dataset.hi,v=Math.round(lo+(hi-lo)*u);V[c.dataset.a]=v;c.querySelector('.tr').style.setProperty('--p',u*100+'%');c.querySelector('output').textContent=v;apply()}
C.forEach(c=>{const tr=c.querySelector('.tr');const mv=e=>{const r=tr.getBoundingClientRect();set(c,Math.max(0,Math.min(1,(e.clientX-r.left)/r.width)))};tr.addEventListener('pointerdown',e=>{auto=false;tr.setPointerCapture(e.pointerId);mv(e);tr.onpointermove=mv});tr.addEventListener('pointerup',()=>tr.onpointermove=null)});
h.addEventListener('focus',()=>auto=false);C.forEach((c,i)=>set(c,i?.5:.35));
if(!RM)(function l(t){if(!auto)return;C.forEach((c,i)=>set(c,.5+.5*Math.sin(t/(1600+i*900)+i*1.7)));requestAnimationFrame(l)})(0);'''
    elif kind == "Weight ladder":
        ws = [200, 300, 400, 500, 600, 700, 800]
        lad = ''.join(f'<li style="--i:{i};font-weight:{wt}"><span>{wt}</span>{head}</li>' for i, wt in enumerate(ws))
        body = f'{hdr}<div class="mid"><ol>{lad}</ol></div>{ftr}'
        css_k = r'''ol{margin:0;padding:0;list-style:none;display:grid;gap:.6vmin}li{position:relative;display:flex;align-items:baseline;gap:3vmin;font:400 7vmin/1.05 var(--df);letter-spacing:-.035em;white-space:nowrap;animation:lu 7s cubic-bezier(.2,.8,.2,1) infinite backwards;animation-delay:calc(var(--i)*.09s)}
li span{width:5ch;flex:none;font:500 1.5vmin var(--bf);letter-spacing:.08em;color:var(--mute)}li::after{content:'';position:absolute;inset:0 -2vmin;border-radius:1vmin;background:color-mix(in srgb,var(--acc) 14%,transparent);opacity:0;animation:hl 7s ease infinite;animation-delay:calc(1.2s + var(--i)*.55s)}
@keyframes lu{0%{opacity:0;transform:translateX(-3vmin);filter:blur(4px)}12%,88%{opacity:1;transform:none;filter:none}100%{opacity:0}}@keyframes hl{0%,100%{opacity:0}4%,10%{opacity:1}16%{opacity:0}}
li:nth-child(odd){color:color-mix(in srgb,var(--fg) 78%,var(--bg))}'''
    else:  # Code editor
        body = (f'{hdr}<div class="mid ed"><div class="win"><div class="bar"><i></i><i></i><i></i><span>pipeline.ts</span></div><pre class="code">{head}</pre></div>'
                f'<div class="lg"><small>Ligatures</small><b class="lig">=&gt; != === &lt;= &gt;= -&gt; ::</b><u>on</u></div></div>{ftr}')
        css_k = r'''.ed{display:grid;grid-template-columns:1fr auto;gap:5vmin;align-items:center}.win{border-radius:1.6vmin;background:color-mix(in srgb,var(--fg) 5%,var(--bg));box-shadow:inset 0 0 0 1px color-mix(in srgb,var(--fg) 12%,transparent);overflow:hidden}
.bar{display:flex;gap:.8vmin;align-items:center;padding:1.4vmin 1.8vmin;border-bottom:1px solid color-mix(in srgb,var(--fg) 8%,transparent)}.bar i{width:1.2vmin;height:1.2vmin;border-radius:50%;background:color-mix(in srgb,var(--fg) 22%,transparent)}.bar span{margin-left:1.2vmin;font:500 1.5vmin var(--df);color:var(--mute)}
.code{position:relative;margin:0;padding:2.4vmin 2.8vmin;font:400 2.3vmin/1.75 var(--df);white-space:pre;color:var(--fg)}.code::before{content:'';position:absolute;left:0;right:0;height:1.75em;top:2.4vmin;background:color-mix(in srgb,var(--acc) 12%,transparent);box-shadow:inset 2px 0 0 var(--acc);animation:ln 9s steps(1) infinite}
.code .k{color:var(--acc)}.code .s{color:color-mix(in srgb,var(--acc) 40%,#9be7a8)}.code .c{color:var(--mute)}.code .n{color:color-mix(in srgb,var(--acc) 30%,#f5b97a)}
.lg{display:grid;gap:1.4vmin;justify-items:start}.lg small{font:500 1.5vmin var(--bf);letter-spacing:.1em;text-transform:uppercase;color:var(--mute)}.lig{font:500 4.4vmin/1.2 var(--df);color:var(--fg);transition:opacity .3s}
.lg u{text-decoration:none;font:600 1.4vmin var(--bf);padding:.6vmin 1.2vmin;border-radius:99px;background:var(--acc);color:var(--bg)}.lg.off .lig{font-variant-ligatures:none}.lg.off u{background:transparent;color:var(--mute);box-shadow:inset 0 0 0 1px var(--mute)}
@keyframes ln{0%{transform:translateY(0)}14%{transform:translateY(1.75em)}28%{transform:translateY(3.5em)}42%{transform:translateY(5.25em)}57%{transform:translateY(7em)}71%{transform:translateY(8.75em)}85%{transform:translateY(10.5em)}}
@media (max-width:600px){.ed{grid-template-columns:1fr}}'''
        js = r'''const lg=document.querySelector('.lg'),u=lg.querySelector('u');if(!RM)setInterval(()=>{lg.classList.toggle('off');u.textContent=lg.classList.contains('off')?'off':'on'},2200);'''
    style = FCSS + css_k + "\n" + extra_css + "\n@media (prefers-reduced-motion:reduce){*,*::before,*::after{animation:none!important;transition:none!important}}"
    for k, v in (("BG", bg), ("FG", fg), ("ACC", acc), ("MUTE", mute), ("DF", df), ("BF", bf)):
        style = style.replace(k, v)
    code = GF(f"{dname}:{dspec}", f"{bname}:{bspec}") + f'<main class="sp">{body}</main>\n<style>\n{style}\n</style>\n' + (f"<script>\n{RM}{js}\n</script>\n" if js else "")
    extra = {"Type tester": [("sliders", "drag to set the axis; the demo animates them until you do"), ("contenteditable h1", "type your own sample text")],
             "Weight ladder": [("ws", "weights shown in the ladder"), ("hl keyframes", "the highlight that walks down the ladder")],
             "Code editor": [("pre.code", "sample code (wrap tokens in .k .s .c .n)"), ("2200 (ms)", "ligature on/off toggle interval")]}[kind]
    fx(slug, name, "Fonts", summary, ["typography", "google-fonts", "specimen", "product"] + list(tags_extra), FPAR + extra, code)


CODE_TS = ('<span class="c">// retry failed jobs with backoff</span>\n<span class="k">export const</span> run = <span class="k">async</span> (job) =&gt; {\n  <span class="k">for</span> (<span class="k">let</span> i = <span class="n">0</span>; i &lt;= <span class="n">3</span>; i++) {\n'
           '    <span class="k">const</span> res = <span class="k">await</span> job.exec();\n    <span class="k">if</span> (res.ok !== <span class="k">false</span>) <span class="k">return</span> res;\n    <span class="k">await</span> sleep(<span class="n">2</span> ** i * <span class="n">250</span>);\n  }\n  <span class="k">throw new</span> Error(<span class="s">"gave up"</span>);\n};')
FS("font-geist-tester", "Interface Geist",
   "A live type tester for Geist with an animated weight slider sweeping 100 to 900 across an editable headline, labelled in Geist Mono.",
   "Geist", "wght@100..900", "sans-serif", "Geist Mono", "wght@400;500", ("#0a0a0a", "#ededed", "#7c7cff", "#8a8a8a"), "Type tester",
   "Build at the speed of thought.", "A clean, neutral grotesk for product interfaces, with a matching mono for code, keys and numbers.", tags_extra=["variable"])
FS("font-mona-stretch", "Stretch Mona Sans",
   "Mona Sans flexes on two live sliders, width from 75 to 125 percent and weight from 200 to 900, for wide or compact product headlines.",
   "Mona Sans", "wdth,wght@75..125,200..900", "sans-serif", "Reddit Mono", "wght@400;500", ("#f5f5f2", "#16161a", "#e5484d", "#6f6f78"), "Type tester",
   "Stretch to fit.", "A variable grotesk with width and weight axes, set beside a calm monospace for labels and data.", axes=[("wdth", 75, 125), ("wght", 200, 900)], tags_extra=["variable"])
FS("font-urbanist-tester", "Geometric Urbanist",
   "Urbanist's geometric shapes swell from thin to black on an animated weight slider over a deep indigo card, paired with DM Mono details.",
   "Urbanist", "wght@100..900", "sans-serif", "DM Mono", "wght@400;500", ("#100f2e", "#f1efff", "#9d8cff", "#8e89b8"), "Type tester",
   "Simple shapes, clear minds.", "A low-contrast geometric sans for friendly product pages, with a monospace that keeps numbers tidy.", tags_extra=["variable"])
FS("font-instrument-ladder", "Launch Instrument Sans",
   "Instrument Sans in a seven-step weight ladder from 200 to 800, each line sliding in while a highlight walks down the scale, with IBM Plex Mono labels.",
   "Instrument Sans", "wdth,wght@75..100,400..700", "sans-serif", "IBM Plex Mono", "wght@400;500", ("#f7f6f3", "#111", "#2f5bff", "#77736b"), "Weight ladder",
   "Launch day", "A precise, slightly condensed grotesk that holds up from body text to bold headlines.")
FS("font-albert-ladder", "Ladder Albert Sans",
   "Albert Sans steps through its weights from hairline to heavy on a dark card, each rung stamped with its weight in Azeret Mono.",
   "Albert Sans", "wght@200..900", "sans-serif", "Azeret Mono", "wght@400;500", ("#0b0d10", "#eef1f5", "#3ee6a8", "#7d8794"), "Weight ladder",
   "Every weight", "A geometric sans with a Scandinavian feel, wide weight range and tidy figures for dashboards.")
FS("font-oxanium-ladder", "Telemetry Oxanium",
   "Squared-off Oxanium in a weight ladder on charcoal with amber highlights, its techy forms paired with Kode Mono for readouts.",
   "Oxanium", "wght@200..800", "sans-serif", "Kode Mono", "wght@400..700", ("#121212", "#f2efe8", "#ffb224", "#8a857a"), "Weight ladder",
   "Systems nominal", "A squared display face with a technical edge, ideal for dashboards, games and hardware pages.")
FS("font-fira-code-editor", "Ligature Fira Code",
   "Fira Code shown in a code editor card with a stepping line highlight, beside a ligature sample that toggles its programming ligatures on and off.",
   "Fira Code", "wght@300..700", "monospace", "Fira Sans", "wght@400;500", ("#0f1117", "#e6e8ef", "#82aaff", "#6b7280"), "Code editor",
   CODE_TS, "A monospace with ligatures for common operators, paired with its humanist sans sibling for docs and UI.", tags_extra=["monospace"])
FS("font-chakra-editor", "HUD Chakra Petch",
   "Chakra Petch's angular forms set as a code card in mint on near-black, with Spline Sans Mono labels and a toggling ligature row.",
   "Chakra Petch", "wght@500;700", "sans-serif", "Spline Sans Mono", "wght@400;500", ("#07100d", "#e3f5ee", "#3ef0b0", "#6f8a80"), "Code editor",
   CODE_TS, "A squarish display with sharp corners for heads-up displays and dev tools, beside a modern mono.", tags_extra=["display"])

# ======================================================================== BUTTONS & HOVER
def BT(slug, name, summary, html, style, js="", bg="#07070b", fg="#ededf2", tags=None, params=None):
    C(slug, name, "Buttons & Hover", summary, html, style, js, bg, fg, tags or ["css", "hover", "ui", "button"], params)


BT("beam-border-button", "Beam Border Button",
   "A dark CTA whose hairline border carries two short comet beams racing around it, speeding up and blooming when hovered.",
   '<a class="bb" href="#"><span>Start building</span><i>&rarr;</i></a>',
   "@property --a{syntax:'<angle>';inherits:false;initial-value:0deg}.bb{position:relative;display:inline-flex;align-items:center;gap:10px;padding:16px 26px;border-radius:12px;background:#0d0d16;color:#fff;text-decoration:none;font:600 16px " + SANS + ";isolation:isolate;transition:transform .3s}"
   ".bb::before{content:'';position:absolute;inset:0;border-radius:inherit;padding:1px;background:conic-gradient(from var(--a),transparent 0 70deg,#a5b4fc 88deg,#fff 90deg,transparent 92deg 250deg,#67e8f9 268deg,#fff 270deg,transparent 272deg),#ffffff1f;"
   "-webkit-mask:linear-gradient(#000 0 0) content-box,linear-gradient(#000 0 0);-webkit-mask-composite:xor;mask:linear-gradient(#000 0 0) content-box exclude,linear-gradient(#000 0 0);animation:sp 3.2s linear infinite;z-index:-1}"
   ".bb::after{content:'';position:absolute;inset:-14px;border-radius:24px;background:conic-gradient(from var(--a),transparent 0 70deg,#818cf8 90deg,transparent 110deg 250deg,#22d3ee 270deg,transparent 290deg);filter:blur(18px);opacity:.25;z-index:-2;animation:sp 3.2s linear infinite;transition:opacity .3s}"
   ".bb i{font-style:normal;transition:transform .3s}.bb:hover,.bb.demo{transform:translateY(-1px)}.bb:hover::before,.bb.demo::before,.bb:hover::after,.bb.demo::after{animation-duration:1.4s}.bb:hover::after,.bb.demo::after{opacity:.7}.bb:hover i,.bb.demo i{transform:translateX(4px)}"
   "@keyframes sp{to{--a:360deg}}", TOG(".bb", 1800),
   params=[("conic-gradient stops", "beam lengths (the 88-92deg and 268-272deg bands)"), ("3.2s / 1.4s", "beam speed at rest and on hover"), ("padding:1px", "border thickness")])

BENTO = [("Global edge", "Served from 40 regions", "g", "c2 r2"), ("Analytics", "Live, privacy-first", "b", "c2"), ("Uptime", "99.99% over 90 days", "u", ""), ("Logs", "Search in milliseconds", "l", ""), ("Teams", "Roles and SSO", "t", "c2")]
BT("bento-hover-focus", "Bento Hover Focus",
   "A bento grid of feature tiles where the hovered tile lifts, catches a pointer-tracked glow on its border and animates its little illustration while the rest dim.",
   '<div class="bn">' + ''.join(f'<div class="tl {cls}" data-k="{k}"><div class="art {k}">' + {"g": '<i></i><i></i><i></i>', "b": ''.join(f'<i style="--h:{v}%"></i>' for v in (30, 55, 42, 75, 60, 90)), "u": '<i></i>', "l": '<i></i><i></i><i></i>', "t": '<i></i><i></i><i></i><i></i>'}[k] + f'</div><b>{t}</b><span>{s}</span></div>' for t, s, k, cls in BENTO) + '</div>',
   ".bn{width:min(94vw,640px);display:grid;grid-template-columns:repeat(4,1fr);grid-auto-rows:min(19vh,120px);gap:10px}.tl{position:relative;padding:14px;border-radius:16px;background:radial-gradient(240px circle at var(--x,-200px) var(--y,-200px),#ffffff12,transparent 60%),#0e0e17;"
   "box-shadow:inset 0 0 0 1px #ffffff12;display:flex;flex-direction:column;justify-content:flex-end;gap:3px;overflow:hidden;transition:transform .4s cubic-bezier(.2,.8,.2,1),opacity .4s,filter .4s}"
   ".tl::before{content:'';position:absolute;inset:0;border-radius:inherit;padding:1px;background:radial-gradient(180px circle at var(--x,-200px) var(--y,-200px),#a5b4fc,transparent 70%);-webkit-mask:linear-gradient(#000 0 0) content-box,linear-gradient(#000 0 0);-webkit-mask-composite:xor;mask:linear-gradient(#000 0 0) content-box exclude,linear-gradient(#000 0 0)}"
   ".c2{grid-column:span 2}.r2{grid-row:span 2}.tl b{font-size:14px;font-weight:600;position:relative}.tl span{font-size:12px;color:#8a8aa0;position:relative}.bn:hover .tl:not(:hover),.bn.demo .tl:not(.on){opacity:.45;filter:saturate(.4)}.tl:hover,.tl.on{transform:translateY(-3px)}"
   ".art{position:absolute;inset:12px 12px 52px}.art.g i{position:absolute;left:50%;top:50%;border-radius:50%;border:1px solid #818cf855;transform:translate(-50%,-50%)}.art.g i:nth-child(1){width:40%;aspect-ratio:1}.art.g i:nth-child(2){width:70%;aspect-ratio:1;border-style:dashed}.art.g i:nth-child(3){width:100%;aspect-ratio:1;border-color:#22d3ee33}"
   ".tl:hover .art.g i,.tl.on .art.g i{animation:rt 6s linear infinite}.art.b{display:flex;align-items:flex-end;gap:5px}.art.b i{flex:1;height:var(--h);border-radius:3px;background:#6366f155;transform-origin:bottom;transition:transform .5s cubic-bezier(.3,1.4,.5,1)}.tl:hover .art.b i,.tl.on .art.b i{background:#818cf8;transform:scaleY(1.12)}"
   ".art.u i{position:absolute;inset:20% 30%;border-radius:50%;background:conic-gradient(#4ade80 0 99%,#ffffff14 0);-webkit-mask:radial-gradient(closest-side,transparent 70%,#000 72%);mask:radial-gradient(closest-side,transparent 70%,#000 72%)}.tl:hover .art.u i,.tl.on .art.u i{animation:rt 2s cubic-bezier(.6,0,.4,1)}"
   ".art.l{display:grid;align-content:center;gap:6px}.art.l i{height:6px;border-radius:3px;background:#ffffff14;transform-origin:left}.art.l i:nth-child(2){width:70%}.art.l i:nth-child(3){width:45%}.tl:hover .art.l i,.tl.on .art.l i{background:#67e8f966;animation:ty 1.2s steps(6) infinite}"
   ".art.t{display:flex;align-items:center;justify-content:center}.art.t i{width:30px;height:30px;margin-left:-8px;border-radius:50%;border:2px solid #0e0e17;background:linear-gradient(135deg,#f472b6,#818cf8);transition:transform .4s}.art.t i:nth-child(2){background:linear-gradient(135deg,#22d3ee,#4ade80)}.art.t i:nth-child(3){background:linear-gradient(135deg,#facc15,#fb923c)}.art.t i:nth-child(4){background:#33334a}"
   ".tl:hover .art.t i,.tl.on .art.t i{transform:translateX(calc(var(--n,0)*1px))}.tl:hover .art.t i:nth-child(1),.tl.on .art.t i:nth-child(1){--n:-10}.tl:hover .art.t i:nth-child(4),.tl.on .art.t i:nth-child(4){--n:10}"
   "@keyframes rt{to{transform:translate(-50%,-50%) rotate(1turn)}}.art.u i{animation-name:none}.tl:hover .art.u i,.tl.on .art.u i{animation-name:sp}@keyframes sp{to{transform:rotate(1turn)}}@keyframes ty{from{transform:scaleX(.2)}}",
   r'''const bn=document.querySelector('.bn'),T=[...document.querySelectorAll('.tl')];let k=0,it=null;
function at(px,py){T.forEach(t=>{const r=t.getBoundingClientRect();t.style.setProperty('--x',px-r.left+'px');t.style.setProperty('--y',py-r.top+'px')})}
addEventListener('pointermove',e=>{if(it){clearInterval(it);it=null;bn.classList.remove('demo');T.forEach(t=>t.classList.remove('on'))}at(e.clientX,e.clientY)});
function demo(){T.forEach((t,i)=>t.classList.toggle('on',i===k));const r=T[k].getBoundingClientRect();at(r.left+r.width*.7,r.top+r.height*.3);k=(k+1)%T.length}
if(!RM){bn.classList.add('demo');demo();it=setInterval(demo,1500)}''',
   tags=["css", "hover", "bento", "cards", "spotlight"],
   params=[("BENTO", "tile titles and spans (c2 = two columns, r2 = two rows)"), ("radial-gradient 180px", "border glow radius"), (".art", "each tile's mini illustration")])

DOCK = [("Home", "#818cf8"), ("Search", "#22d3ee"), ("Inbox", "#f472b6"), ("Calendar", "#fb923c"), ("Files", "#4ade80"), ("Analytics", "#a78bfa"), ("Settings", "#94a3b8")]
DOCK_SVG = {"Home": '<path d="M4 11l8-7 8 7v8a1 1 0 01-1 1h-4v-6H9v6H5a1 1 0 01-1-1z"/>', "Search": '<circle cx="11" cy="11" r="6"/><path d="M16 16l4 4"/>', "Inbox": '<path d="M4 13l3-8h10l3 8v6H4zM4 13h5l1 2h4l1-2h5"/>',
            "Calendar": '<rect x="4" y="5" width="16" height="15" rx="2"/><path d="M4 10h16M9 3v4M15 3v4"/>', "Files": '<path d="M4 6a2 2 0 012-2h4l2 2h6a2 2 0 012 2v10a2 2 0 01-2 2H6a2 2 0 01-2-2z"/>',
            "Analytics": '<path d="M5 20V10M10 20V4M15 20v-7M20 20v-11"/>', "Settings": '<circle cx="12" cy="12" r="3"/><path d="M12 3v3M12 18v3M3 12h3M18 12h3M5.6 5.6l2.1 2.1M16.3 16.3l2.1 2.1M5.6 18.4l2.1-2.1M16.3 7.7l2.1-2.1"/>'}
BT("glass-dock-magnify", "Glass Dock Magnify",
   "A frosted glass dock of app icons that swell smoothly by distance to the pointer, lifting with a label tooltip and a dot under the active app.",
   '<div class="bg"></div><nav class="dk">' + ''.join(f'<a href="#" style="--c:{c}"><svg viewBox="0 0 24 24">{DOCK_SVG[n]}</svg><span>{n}</span></a>' for n, c in DOCK) + '</nav>',
   ".bg{position:fixed;inset:0;background:radial-gradient(circle at 25% 30%,#4f46e5aa,transparent 45%),radial-gradient(circle at 75% 60%,#db2777aa,transparent 45%),radial-gradient(circle at 50% 100%,#0891b2aa,transparent 50%),#0a0a14}"
   ".dk{position:fixed;left:50%;bottom:12vh;transform:translateX(-50%);display:flex;align-items:flex-end;gap:10px;padding:10px 12px;border-radius:22px;background:#ffffff1a;backdrop-filter:blur(20px) saturate(160%);-webkit-backdrop-filter:blur(20px) saturate(160%);box-shadow:inset 0 0 0 1px #ffffff33,0 20px 50px #0006}"
   ".dk a{--s:1;position:relative;width:calc(48px*var(--s));height:calc(48px*var(--s));display:grid;place-items:center;border-radius:calc(13px*var(--s));background:linear-gradient(160deg,color-mix(in srgb,var(--c) 85%,#fff),color-mix(in srgb,var(--c) 70%,#000));box-shadow:0 6px 14px #0005,inset 0 1px 0 #ffffff66;transition:width .12s,height .12s}"
   ".dk svg{width:52%;height:52%;fill:none;stroke:#fff;stroke-width:1.8;stroke-linecap:round;stroke-linejoin:round}.dk span{position:absolute;bottom:calc(100% + 10px);left:50%;transform:translateX(-50%) translateY(4px);font:500 12px " + SANS + ";padding:5px 9px;border-radius:7px;background:#000c;color:#fff;white-space:nowrap;opacity:0;transition:.15s;pointer-events:none}"
   ".dk a.hi span{opacity:1;transform:translateX(-50%)}.dk a::after{content:'';position:absolute;bottom:-7px;width:4px;height:4px;border-radius:50%;background:#fff;opacity:0}.dk a:first-child::after,.dk a.hi::after{opacity:.8}",
   r'''const A=[...document.querySelectorAll('.dk a')];let auto=true,mx=-1e4;
function upd(px){let best=null,bd=1e9;A.forEach(a=>{const r=a.getBoundingClientRect(),c=r.left+r.width/2,dd=Math.abs(px-c),s=1+.85*Math.exp(-dd*dd/(2*70*70));a.style.setProperty('--s',s.toFixed(3));if(dd<bd){bd=dd;best=a}});A.forEach(a=>a.classList.toggle('hi',a===best&&bd<50))}
const dk=document.querySelector('.dk');dk.addEventListener('pointermove',e=>{auto=false;upd(e.clientX)});dk.addEventListener('pointerleave',()=>{A.forEach(a=>{a.style.setProperty('--s',1);a.classList.remove('hi')})});
if(!RM)(function l(t){if(!auto)return;const r=dk.getBoundingClientRect();upd(r.left+r.width*(.5+.48*Math.sin(t/1300)));requestAnimationFrame(l)})(0);''',
   tags=["dock", "hover", "glass", "magnify", "js"],
   params=[("70 (px)", "magnification falloff distance"), (".85", "extra scale at the pointer"), ("DOCK", "app names and colours")])

PLANS = [("Starter", 12, 10), ("Team", 29, 24), ("Scale", 79, 63)]
BT("pricing-period-toggle", "Pricing Period Toggle",
   "A monthly or yearly switch with a sliding pill and a savings badge, where each plan's price rolls digit by digit to its new value.",
   '<div class="pp"><div class="sw"><i></i><button class="on">Monthly</button><button>Yearly <em>&minus;20%</em></button></div><div class="pl">'
   + ''.join(f'<div class="cd{" ft" if i == 1 else ""}" data-m="{m}" data-y="{y}"><small>{n}</small><p><sup>$</sup><span class="pr"></span><sub>/mo</sub></p><u>{"Billed monthly"}</u></div>' for i, (n, m, y) in enumerate(PLANS)) + '</div></div>',
   ".pp{display:grid;justify-items:center;gap:26px}.sw{position:relative;display:flex;padding:4px;border-radius:99px;background:#14141f;box-shadow:inset 0 0 0 1px #ffffff14}.sw button{position:relative;z-index:1;border:0;background:none;color:#8a8aa0;font:600 14px " + SANS + ";padding:10px 18px;cursor:pointer;transition:color .3s;display:flex;gap:8px;align-items:center}"
   ".sw button.on{color:#0b0b12}.sw em{font-style:normal;font-size:11px;padding:2px 7px;border-radius:99px;background:#4ade8026;color:#4ade80;transition:.3s}.sw button.on em{background:#16a34a;color:#fff}"
   ".sw i{position:absolute;top:4px;bottom:4px;left:4px;border-radius:99px;background:#ededf2;transition:transform .45s cubic-bezier(.3,1.3,.5,1),width .45s cubic-bezier(.3,1.3,.5,1)}"
   ".pl{display:flex;gap:12px}.cd{width:min(27vw,150px);padding:18px;border-radius:16px;background:#0e0e17;box-shadow:inset 0 0 0 1px #ffffff12;display:grid;gap:6px}.cd.ft{background:linear-gradient(160deg,#1e1b4b,#0e0e17);box-shadow:inset 0 0 0 1px #818cf866}"
   ".cd small{font-size:13px;color:#a5b4fc;font-weight:600}.cd p{margin:0;display:flex;align-items:flex-start;font-weight:700;letter-spacing:-.04em}.cd sup{font-size:18px;margin-top:6px}.cd sub{align-self:flex-end;font-size:12px;color:#8a8aa0;font-weight:500;letter-spacing:0;margin-bottom:8px}"
   ".pr{display:flex;height:44px;overflow:hidden;font-size:42px;line-height:44px}.dg{display:flex;flex-direction:column;transition:transform .7s cubic-bezier(.2,.9,.2,1)}.dg b{height:44px;font-weight:700}.cd u{text-decoration:none;font-size:11px;color:#6b6b80}",
   r'''const sw=document.querySelector('.sw'),pill=sw.querySelector('i'),B=[...sw.querySelectorAll('button')],C=[...document.querySelectorAll('.cd')];let yr=false;
C.forEach(c=>{const pr=c.querySelector('.pr');pr.innerHTML=[0,1].map(()=>'<span class="dg">'+Array.from({length:10},(_,i)=>`<b>${i}</b>`).join('')+'</span>').join('')});
function show(){B.forEach((b,i)=>b.classList.toggle('on',i===(yr?1:0)));const b=B[yr?1:0];pill.style.width=b.offsetWidth+'px';pill.style.transform=`translateX(${b.offsetLeft-4}px)`;
 C.forEach((c,ci)=>{const v=String(yr?c.dataset.y:c.dataset.m).padStart(2,'0');[...c.querySelectorAll('.dg')].forEach((g,i)=>{g.style.transitionDelay=(ci*.06+i*.05)+'s';g.style.transform=`translateY(${-v[i]*44}px)`});c.querySelector('u').textContent=yr?'Billed yearly':'Billed monthly'})}
B.forEach((b,i)=>b.addEventListener('click',()=>{clearInterval(it);yr=i===1;show()}));show();const it=RM?0:setInterval(()=>{yr=!yr;show()},2400);addEventListener('resize',show);''',
   tags=["pricing", "toggle", "digits", "ui", "js"],
   params=[("PLANS", "plan names with monthly and yearly prices"), ("44px", "digit height (keep .pr, .dg b and the JS equal)"), ("cubic-bezier(.3,1.3,.5,1)", "the pill's spring")])

BT("waitlist-signup-field", "Waitlist Signup Field",
   "An email field with a glowing gradient focus ring whose button morphs into a spinner, then a check, as the row turns into a you're-in confirmation.",
   '<form class="wl"><input type="email" placeholder="you@company.com" aria-label="Email"><button type="submit"><span>Join waitlist</span><i></i><svg viewBox="0 0 24 24"><path d="M5 12.5l4.5 4.5L19 7"/></svg></button><p>You&rsquo;re on the list. We&rsquo;ll be in touch soon.</p></form>',
   "@property --a{syntax:'<angle>';inherits:false;initial-value:0deg}.wl{position:relative;display:flex;gap:6px;padding:6px;width:min(90vw,440px);box-sizing:border-box;border-radius:14px;background:#0e0e17;isolation:isolate;transition:.5s cubic-bezier(.2,.8,.2,1)}"
   ".wl::before{content:'';position:absolute;inset:-1px;border-radius:15px;background:conic-gradient(from var(--a),#818cf8,#22d3ee,#f472b6,#818cf8);z-index:-1;opacity:.35;transition:opacity .3s;animation:sp 4s linear infinite}.wl::after{content:'';position:absolute;inset:0;border-radius:14px;background:#0e0e17;z-index:-1}"
   ".wl:focus-within::before,.wl.demo::before{opacity:1;filter:drop-shadow(0 0 10px #818cf8)}input{flex:1;min-width:0;border:0;outline:0;background:none;color:#fff;font:500 15px " + SANS + ";padding:0 12px}input::placeholder{color:#5f5f75}"
   "button{position:relative;display:grid;place-items:center;height:44px;min-width:44px;padding:0 18px;border:0;border-radius:10px;background:#ededf2;color:#000;font:600 14px " + SANS + ";cursor:pointer;transition:all .45s cubic-bezier(.6,0,.2,1)}button>*{grid-area:1/1;transition:opacity .25s,transform .35s}"
   "button i{width:18px;height:18px;border-radius:50%;border:2px solid #0003;border-top-color:#000;opacity:0;animation:r .7s linear infinite}button svg{width:20px;height:20px;fill:none;stroke:#fff;stroke-width:2.6;stroke-linecap:round;stroke-linejoin:round;stroke-dasharray:24;stroke-dashoffset:24;opacity:0}"
   ".wl.busy button{padding:0;width:44px}.wl.busy span{opacity:0;transform:scale(.6)}.wl.busy i{opacity:1}.wl.done button{padding:0;width:44px;background:#16a34a}.wl.done span,.wl.done i{opacity:0}.wl.done svg{opacity:1;stroke-dashoffset:0;transition:stroke-dashoffset .5s .1s,opacity .2s}"
   ".wl p{position:absolute;left:18px;top:50%;margin:0;transform:translateY(-50%);font:500 14px " + SANS + ";color:#bbf7d0;opacity:0;pointer-events:none;transition:opacity .4s .2s}.wl.done p{opacity:1}.wl.done input{opacity:0}"
   "@keyframes sp{to{--a:360deg}}@keyframes r{to{transform:rotate(1turn)}}",
   r'''const f=document.querySelector('.wl'),inp=f.querySelector('input'),sl=ms=>new Promise(r=>setTimeout(r,ms));let auto=true;
async function submit(){f.classList.add('busy');await sl(1400);f.classList.remove('busy');f.classList.add('done')}
f.addEventListener('submit',e=>{e.preventDefault();auto=false;f.classList.remove('demo');submit()});inp.addEventListener('focus',()=>auto=false);
async function demo(){while(auto){f.className='wl';inp.value='';await sl(700);if(!auto)break;f.classList.add('demo');for(const ch of 'maria@studio.dev'){if(!auto)return;inp.value+=ch;await sl(70)}await sl(500);if(!auto)break;await submit();await sl(2600)}}
if(!RM)demo();''',
   tags=["form", "input", "button", "state", "js"],
   params=[("conic-gradient", "focus ring colours"), ("1400 (ms)", "fake request time; replace with your fetch"), (".wl.done", "success state styles")])

NAV = ["Product", "Solutions", "Pricing", "Docs", "Changelog"]
BT("beam-nav-highlight", "Beam Nav Highlight",
   "A pill navigation bar where a soft glowing capsule glides under the hovered link, topped by a thin light beam that slides with it.",
   '<nav class="nv"><i class="hl"></i>' + ''.join(f'<a href="#">{n}</a>' for n in NAV) + '</nav>',
   ".nv{position:relative;display:flex;padding:6px;border-radius:99px;background:#0e0e17;box-shadow:inset 0 0 0 1px #ffffff14,0 20px 50px #0007}.nv a{position:relative;z-index:1;padding:10px 16px;font:500 14px " + SANS + ";color:#9a9ab0;text-decoration:none;transition:color .3s}.nv a.on{color:#fff}"
   ".hl{position:absolute;top:6px;bottom:6px;left:0;width:0;border-radius:99px;background:linear-gradient(#ffffff14,#ffffff08);box-shadow:inset 0 0 0 1px #ffffff1a;transition:transform .45s cubic-bezier(.3,1.2,.4,1),width .45s cubic-bezier(.3,1.2,.4,1),opacity .3s;opacity:0}"
   ".hl::before{content:'';position:absolute;left:20%;right:20%;top:-7px;height:1px;background:linear-gradient(90deg,transparent,#c7d2fe,transparent);box-shadow:0 0 12px 1px #818cf8}"
   ".hl::after{content:'';position:absolute;left:10%;right:10%;top:-6px;height:22px;background:radial-gradient(ellipse at 50% 0,#818cf855,transparent 70%);filter:blur(4px)}",
   r'''const nv=document.querySelector('.nv'),hl=nv.querySelector('.hl'),A=[...nv.querySelectorAll('a')];let it;
function go(a){A.forEach(b=>b.classList.toggle('on',b===a));if(!a){hl.style.opacity=0;return}hl.style.opacity=1;hl.style.width=a.offsetWidth+'px';hl.style.transform=`translateX(${a.offsetLeft}px)`}
A.forEach(a=>a.addEventListener('pointerenter',()=>{clearInterval(it);go(a)}));nv.addEventListener('pointerleave',()=>go(null));let k=0;go(A[0]);if(!RM)it=setInterval(()=>{k=(k+1)%A.length;go(A[k])},1200);''',
   tags=["nav", "hover", "glow", "pill", "js"],
   params=[("NAV", "link labels"), ("cubic-bezier(.3,1.2,.4,1)", "glide easing with a little overshoot"), (".hl::before", "the light beam on top")])

BT("stardust-cta", "Stardust CTA",
   "A deep violet button filled with twinkling star particles drifting slowly inside it, which rush and brighten when hovered as a glow swells beneath.",
   '<button class="sd"><canvas></canvas><span>Generate with AI</span></button>',
   ".sd{position:relative;padding:18px 34px;border:0;border-radius:14px;background:radial-gradient(120% 140% at 50% 120%,#7c3aed,#1e1b4b 60%,#0b0a1a);color:#fff;font:600 16px " + SANS + ";cursor:pointer;overflow:hidden;box-shadow:inset 0 0 0 1px #c4b5fd55,inset 0 1px 0 #ffffff44,0 10px 40px #7c3aed55;transition:box-shadow .4s,transform .3s}"
   ".sd canvas{position:absolute;inset:0;width:100%;height:100%}.sd span{position:relative;text-shadow:0 0 14px #c4b5fd}.sd:hover,.sd.demo{box-shadow:inset 0 0 0 1px #ddd6fe99,inset 0 1px 0 #ffffff66,0 14px 60px #8b5cf6aa;transform:translateY(-1px)}",
   r'''const b=document.querySelector('.sd'),c=b.querySelector('canvas'),x=c.getContext('2d'),d=Math.min(devicePixelRatio,2);let P=[],hov=0,tg=0;
function size(){c.width=b.offsetWidth*d;c.height=b.offsetHeight*d;P=Array.from({length:70},()=>({x:Math.random()*c.width,y:Math.random()*c.height,z:.3+Math.random()*.7,p:Math.random()*6}))}size();addEventListener('resize',size);
b.addEventListener('pointerenter',()=>tg=1);b.addEventListener('pointerleave',()=>tg=0);
const it=setInterval(()=>{tg=1-tg;b.classList.toggle('demo',tg===1)},1800);addEventListener('pointermove',()=>{clearInterval(it);b.classList.remove('demo')},{once:true});
(function l(t){hov+=(tg-hov)*.06;x.clearRect(0,0,c.width,c.height);for(const p of P){p.x+=(.15+hov*2.2)*p.z*d;if(p.x>c.width)p.x=0;const tw=.5+.5*Math.sin(t/400+p.p);x.globalAlpha=(.25+tw*.75)*p.z*(.6+hov*.4);x.fillStyle='#ede9fe';
 const s=(.6+p.z*1.1)*d*(1+hov*.4);x.fillRect(p.x,p.y,s,s);if(hov>.2&&p.z>.8){x.globalAlpha*=.4;x.fillRect(p.x-s*4*hov,p.y+s*.25,s*4*hov,s*.5)}}x.globalAlpha=1;if(!RM)requestAnimationFrame(l)})(0);''',
   tags=["button", "particles", "ai", "glow", "canvas"],
   params=[("70", "number of stars"), (".15 + hov*2.2", "drift speed at rest and on hover"), ("radial-gradient", "button colours")])

BT("integration-connect-card", "Integration Connect Card",
   "Hovering an integration card draws a dashed connection with a travelling pulse between two app tiles, and the status flips from Connect to Connected.",
   '<div class="ic"><div class="row"><i class="ap a1"><svg viewBox="0 0 24 24"><path d="M4 7l8-4 8 4-8 4zM4 12l8 4 8-4M4 17l8 4 8-4"/></svg></i><svg class="ln" viewBox="0 0 120 20" preserveAspectRatio="none"><path d="M2 10H118" pathLength="1"/><circle r="3" cy="10"/></svg>'
   '<i class="ap a2"><svg viewBox="0 0 24 24"><path d="M5 5h14v10H8l-3 3z"/></svg></i></div><b>Sync to team chat</b><span>Post deploy notes and alerts to a channel.</span><button><em>Connect</em><em>Connected</em></button></div>',
   ".ic{width:min(86vw,320px);padding:22px;border-radius:18px;background:#0e0e17;box-shadow:inset 0 0 0 1px #ffffff14;display:grid;gap:8px;transition:transform .4s cubic-bezier(.2,.8,.2,1),box-shadow .4s}.ic:hover,.ic.demo{transform:translateY(-3px);box-shadow:inset 0 0 0 1px #818cf866,0 20px 50px #0008}"
   ".row{display:flex;align-items:center;margin-bottom:10px}.ap{flex:none;width:48px;height:48px;display:grid;place-items:center;border-radius:13px;box-shadow:inset 0 0 0 1px #ffffff1f}.a1{background:linear-gradient(135deg,#4f46e5,#1e1b4b)}.a2{background:linear-gradient(135deg,#0891b2,#083344)}"
   ".ap svg{width:24px;height:24px;fill:none;stroke:#fff;stroke-width:1.7;stroke-linejoin:round}.ln{flex:1;height:20px;overflow:visible}.ln path{fill:none;stroke:#ffffff22;stroke-width:1.5;stroke-dasharray:.04 .03;vector-effect:non-scaling-stroke}"
   ".ln circle{fill:#67e8f9;opacity:0;filter:drop-shadow(0 0 4px #67e8f9)}.ic:hover .ln path,.ic.demo .ln path{stroke:#818cf8;animation:da 1s linear infinite}.ic:hover .ln circle,.ic.demo .ln circle{opacity:1;animation:mv 1.4s cubic-bezier(.6,0,.4,1) infinite}"
   ".ic b{font-size:15px}.ic span{font-size:13px;color:#8a8aa0;line-height:1.5}.ic button{justify-self:start;margin-top:8px;display:grid;border:0;padding:9px 14px;border-radius:9px;background:#ededf2;color:#000;font:600 13px " + SANS + ";cursor:pointer;transition:background .3s}"
   ".ic button em{grid-area:1/1;font-style:normal;transition:opacity .3s,transform .3s}.ic button em+em{opacity:0;transform:translateY(6px)}.ic:hover button,.ic.demo button{background:#16a34a;color:#fff}.ic:hover button em:first-child,.ic.demo button em:first-child{opacity:0;transform:translateY(-6px)}"
   ".ic:hover button em+em,.ic.demo button em+em{opacity:1;transform:none}@keyframes da{to{stroke-dashoffset:-.07}}@keyframes mv{from{transform:translateX(2px)}to{transform:translateX(116px)}}",
   TOG(".ic", 1800),
   tags=["card", "hover", "integration", "svg", "css"],
   params=[(".a1 / .a2", "the two app tiles"), ("mv keyframes", "pulse travel across the 120-unit line"), ("button em", "the two status labels")])

# ======================================================================== LOADERS (1-4)
def LD(slug, name, summary, html, style, js="", bg="#07070b", fg="#ededf2", tags=None, params=None):
    C(slug, name, "Loaders", summary, html, style, js, bg, fg, tags or ["loader", "css"], params)


LD("skeleton-to-content", "Skeleton to Content",
   "A dashboard card shimmers as a skeleton, then each block resolves into real content, a chart, avatars and figures, before reloading.",
   '<div class="sk"><header><i class="b av"></i><div><i class="b t1"></i><i class="b t2"></i></div></header><div class="b ch"><svg viewBox="0 0 200 60" preserveAspectRatio="none"><path d="M0 50 C30 44 40 20 70 26 S110 50 140 30 S180 8 200 14"/></svg></div>'
   '<div class="st"><div><i class="b n"></i><s>12.4k</s></div><div><i class="b n"></i><s>+18%</s></div><div><i class="b n"></i><s>3m 12s</s></div></div><p class="cap">Visitors &middot; Growth &middot; Avg. session</p></div>',
   ".sk{width:min(88vw,380px);padding:20px;border-radius:18px;background:#0e0e17;box-shadow:inset 0 0 0 1px #ffffff12;display:grid;gap:16px}.sk header{display:flex;gap:12px;align-items:center}.sk header div{flex:1;display:grid;gap:8px}"
   ".b{position:relative;display:block;border-radius:8px;background:#1a1a27;overflow:hidden}.b::after{content:'';position:absolute;inset:0;transform:translateX(-100%);background:linear-gradient(90deg,transparent,#ffffff12,transparent);animation:sh 1.3s infinite}"
   ".av{width:42px;height:42px;border-radius:50%}.t1{height:12px;width:60%}.t2{height:10px;width:35%}.ch{height:110px}.ch svg{position:absolute;inset:14px;width:calc(100% - 28px);height:calc(100% - 28px);opacity:0}.ch path{fill:none;stroke:#818cf8;stroke-width:2.2;vector-effect:non-scaling-stroke;stroke-dasharray:400;stroke-dashoffset:400}"
   ".st{display:grid;grid-template-columns:repeat(3,1fr);gap:10px}.st div{display:grid}.st div>*{grid-area:1/1}.n{height:28px}.st s{text-decoration:none;font-size:22px;font-weight:700;letter-spacing:-.03em;opacity:0;transform:translateY(6px);transition:.5s}.cap{margin:0;font-size:12px;color:#6b6b80;opacity:0;transition:.5s}"
   ".sk.on .b{background:transparent;transition:background .5s calc(var(--k,0)*.12s)}.sk.on .b::after{opacity:0}.sk.on .av{background:linear-gradient(135deg,#818cf8,#22d3ee)}.sk.on .t1{background:#ededf2;width:48%;transition:.5s}.sk.on .t2{background:#4b4b60;transition:.5s .1s}"
   ".sk.on .ch{background:#13131e}.sk.on .ch svg{opacity:1}.sk.on .ch path{stroke-dashoffset:0;transition:stroke-dashoffset 1.2s .3s cubic-bezier(.6,0,.2,1)}.sk.on .st s{opacity:1;transform:none}.sk.on .st div:nth-child(2) s{transition-delay:.1s;color:#4ade80}.sk.on .st div:nth-child(3) s{transition-delay:.2s}.sk.on .cap{opacity:1;transition-delay:.4s}"
   "@keyframes sh{to{transform:translateX(100%)}}",
   r'''const s=document.querySelector('.sk');if(RM)s.classList.add('on');else setInterval(()=>s.classList.toggle('on'),2800);''',
   tags=["loader", "skeleton", "shimmer", "dashboard", "css"],
   params=[(".b", "skeleton block colour and radius"), ("sh 1.3s", "shimmer speed"), (".sk.on", "the loaded state")])

LD("thinking-orb", "Thinking Orb",
   "A small iridescent orb wobbles and swirls like liquid while it works, above a Thinking label whose letters shimmer in a travelling wave.",
   '<div class="th"><div class="orb"><i></i><i></i><i></i></div><p>' + ''.join(f'<span style="--i:{i}">{ch}</span>' for i, ch in enumerate("Thinking")) + '</p></div>',
   ".th{display:grid;justify-items:center;gap:22px}.orb{position:relative;width:84px;height:84px;filter:saturate(1.3);animation:wb 6s ease-in-out infinite}.orb i{position:absolute;inset:0;border-radius:50%;mix-blend-mode:screen;filter:blur(6px);animation:sp 3.6s linear infinite}"
   ".orb i:nth-child(1){background:radial-gradient(circle at 30% 30%,#818cf8,transparent 60%)}.orb i:nth-child(2){background:radial-gradient(circle at 70% 40%,#22d3ee,transparent 60%);animation-duration:4.4s;animation-direction:reverse}"
   ".orb i:nth-child(3){background:radial-gradient(circle at 50% 75%,#f472b6,transparent 60%);animation-duration:5.2s}.orb::after{content:'';position:absolute;inset:12%;border-radius:50%;background:radial-gradient(circle at 35% 30%,#ffffffcc,transparent 30%);mix-blend-mode:overlay}"
   ".th p{margin:0;font:500 15px " + SANS + ";letter-spacing:.02em}.th span{display:inline-block;color:#6b6b80;animation:wv 1.8s ease-in-out infinite;animation-delay:calc(var(--i)*.09s)}"
   "@keyframes sp{to{transform:rotate(1turn)}}@keyframes wb{0%,100%{border-radius:50%;transform:scale(1)}33%{transform:scale(1.06,.95)}66%{transform:scale(.95,1.05)}}@keyframes wv{0%,60%,100%{color:#6b6b80;transform:none}25%{color:#e0e7ff;transform:translateY(-2px)}}",
   tags=["loader", "ai", "orb", "gradient", "css-only"],
   params=[(".orb i backgrounds", "the three swirling colours"), ("sp durations", "swirl speeds"), ("wv", "label shimmer timing")])

LD("voice-waveform", "Voice Waveform",
   "A mirrored voice waveform of rounded bars ripples with a speech-like rhythm inside a recording pill with a red dot and a running timer.",
   '<div class="vw"><i class="dot"></i><div class="bars"></div><time>0:00</time></div>',
   ".vw{display:flex;align-items:center;gap:16px;padding:14px 20px;border-radius:99px;background:#0e0e17;box-shadow:inset 0 0 0 1px #ffffff14,0 20px 50px #0008}.dot{width:10px;height:10px;border-radius:50%;background:#ef4444;box-shadow:0 0 12px #ef4444;animation:pu 1.2s ease-in-out infinite}"
   ".bars{display:flex;align-items:center;gap:3px;height:44px}.bars i{width:3px;height:100%;border-radius:3px;background:linear-gradient(#a5b4fc,#818cf8,#a5b4fc);transform:scaleY(.08);transition:transform .09s linear}time{font:500 13px " + MONO + ";color:#9a9ab0;min-width:4ch}@keyframes pu{50%{opacity:.35}}",
   r'''const B=document.querySelector('.bars'),tm=document.querySelector('time'),N=34;B.innerHTML='<i></i>'.repeat(N);const I=[...B.children];let lv=Array(N).fill(.08);
function env(t){const s=Math.max(0,Math.sin(t*6.1))*Math.max(0,Math.sin(t*1.7+.5))*(.6+.4*Math.sin(t*11.3));return Math.sin(t*.5)>-.4?s:0}
(function l(ms){const t=ms/1000,e=env(t);lv.pop();lv.unshift(.08+e*(.6+.4*Math.random()));I.forEach((b,i)=>{const j=Math.abs(i-N/2)/(N/2),v=lv[Math.round(j*(N-1)*.5)]*(1-j*.35);b.style.transform=`scaleY(${v.toFixed(3)})`});
 tm.textContent=`${Math.floor(t/60)}:${String(Math.floor(t%60)).padStart(2,'0')}`;if(!RM)requestAnimationFrame(l)})(0);''',
   tags=["loader", "audio", "voice", "waveform", "js"],
   params=[("N", "number of bars"), ("env()", "fake speech envelope; replace with an AnalyserNode level"), ("bar gradient", "bar colours")])

STG = ["Install", "Build", "Test", "Deploy"]
LD("pipeline-stages", "Pipeline Stages",
   "A four-stage CI pipeline where each node spins while running, connectors fill with a moving glow, and checks pop in until the whole run turns green.",
   '<div class="pp">' + '<i class="cn"></i>'.join(f'<div class="sg"><b><svg viewBox="0 0 24 24"><path d="M6 12.5l4 4 8-9"/></svg></b><span>{s}</span><em>0.0s</em></div>' for s in STG) + '</div>',
   ".pp{display:flex;align-items:flex-start;width:min(92vw,560px)}.sg{flex:none;display:grid;justify-items:center;gap:8px;width:76px}.sg b{position:relative;width:34px;height:34px;border-radius:50%;display:grid;place-items:center;background:#14141f;box-shadow:inset 0 0 0 1.5px #ffffff22;transition:background .3s,box-shadow .3s}"
   ".sg b::before{content:'';position:absolute;inset:-3px;border-radius:50%;border:2px solid transparent;border-top-color:#818cf8;opacity:0}.sg.run b::before{opacity:1;animation:r .8s linear infinite}.sg.run b{box-shadow:inset 0 0 0 1.5px #818cf8}"
   ".sg svg{width:18px;height:18px;fill:none;stroke:#fff;stroke-width:2.6;stroke-linecap:round;stroke-linejoin:round;stroke-dasharray:20;stroke-dashoffset:20}.sg.ok b{background:#16a34a;box-shadow:0 0 18px #16a34a88}.sg.ok svg{stroke-dashoffset:0;transition:stroke-dashoffset .4s .05s}"
   ".sg span{font:600 13px " + SANS + ";color:#8a8aa0}.sg.run span,.sg.ok span{color:#ededf2}.sg em{font:500 11px " + MONO + ";font-style:normal;color:#5b5b70}"
   ".cn{flex:1;height:2px;margin-top:16px;border-radius:2px;background:#ffffff14;position:relative;overflow:hidden}.cn::after{content:'';position:absolute;inset:0;background:linear-gradient(90deg,#16a34a,#4ade80);transform:scaleX(var(--p,0));transform-origin:left}"
   ".cn.go::before{content:'';position:absolute;top:0;bottom:0;width:30%;background:linear-gradient(90deg,transparent,#a5b4fc,transparent);animation:fl .9s linear infinite}@keyframes r{to{transform:rotate(1turn)}}@keyframes fl{from{left:-30%}to{left:100%}}",
   r'''const S=[...document.querySelectorAll('.sg')],L=[...document.querySelectorAll('.cn')],sl=ms=>new Promise(r=>setTimeout(r,ms));
async function run(){for(;;){S.forEach(s=>{s.className='sg';s.querySelector('em').textContent='0.0s'});L.forEach(l=>{l.className='cn';l.style.setProperty('--p',0)});await sl(600);
 for(let i=0;i<S.length;i++){const s=S[i],dur=700+Math.random()*900,t0=performance.now();s.classList.add('run');while(performance.now()-t0<dur){s.querySelector('em').textContent=((performance.now()-t0)/1000).toFixed(1)+'s';await sl(60)}
  s.classList.remove('run');s.classList.add('ok');if(L[i]){L[i].classList.add('go');for(let p=0;p<=1;p+=.08){L[i].style.setProperty('--p',p);await sl(25)}L[i].style.setProperty('--p',1);L[i].classList.remove('go')}}await sl(2200)}}
if(RM){S.forEach(s=>s.classList.add('ok'));L.forEach(l=>l.style.setProperty('--p',1))}else run();''',
   tags=["loader", "progress", "steps", "ci", "js"],
   params=[("STG", "stage names"), ("700 + rand*900 (ms)", "how long each stage runs"), (".sg.ok", "completed stage style")])

# ======================================================================== LOADERS (5-8)
LD("document-scan", "Document Scan",
   "A glowing scan beam sweeps down a document skeleton, lines turning indigo as it passes, while a percentage counts up and the beam resets.",
   '<div class="dc"><div class="pg">' + ''.join(f'<i style="width:{w}%"></i>' for w in (72, 94, 88, 60, 0, 90, 84, 96, 52, 0, 80, 70)) + '</div><div class="pg hi">' + ''.join(f'<i style="width:{w}%"></i>' for w in (72, 94, 88, 60, 0, 90, 84, 96, 52, 0, 80, 70)) + '</div><b class="bm"></b></div><p>Scanning document <span>0%</span></p>',
   "@property --p{syntax:'<number>';inherits:true;initial-value:0}.dc{position:relative;width:min(70vw,240px);aspect-ratio:3/4;padding:26px 22px;box-sizing:border-box;border-radius:12px;background:#0e0e17;box-shadow:inset 0 0 0 1px #ffffff14,0 30px 60px #0008;animation:sc 2.8s cubic-bezier(.45,0,.55,1) infinite}"
   ".pg{position:absolute;inset:26px 22px;display:grid;align-content:start;gap:10px}.pg i{display:block;height:7px;border-radius:4px;background:#ffffff14}.pg i[style*='width:0']{height:4px;background:none}"
   ".pg.hi i{background:linear-gradient(90deg,#818cf8,#67e8f9)}.pg.hi{clip-path:inset(0 0 calc((1 - var(--p))*100%) 0)}.bm{position:absolute;left:10px;right:10px;top:calc(26px + var(--p)*(100% - 52px));height:2px;border-radius:2px;background:#c7d2fe;box-shadow:0 0 14px 3px #818cf8,0 -18px 30px #818cf833}"
   "p{margin:18px 0 0;text-align:center;font:500 13px " + SANS + ";color:#9a9ab0}p span{display:inline-block;min-width:4ch;color:#e0e7ff;font-variant-numeric:tabular-nums}@keyframes sc{0%{--p:0}85%,100%{--p:1}}",
   r'''const dc=document.querySelector('.dc'),sp=document.querySelector('p span');if(!RM)(function l(){sp.textContent=Math.round(parseFloat(getComputedStyle(dc).getPropertyValue('--p'))*100||0)+'%';requestAnimationFrame(l)})();else sp.textContent='100%';''',
   tags=["loader", "scan", "document", "ai", "css"],
   params=[("sc 2.8s", "time per scan"), (".pg i widths", "skeleton line lengths (0 = paragraph gap)"), (".bm", "beam colour and glow")])

LD("cloud-sync", "Cloud Sync",
   "Two arrows chase each other inside a cloud outline as small file dots float up into it, then the status settles to Up to date with a check.",
   '<div class="cs"><svg class="cl" viewBox="0 0 120 80"><path d="M32 70h58a20 20 0 000-40 28 28 0 00-54-6A22 22 0 0032 70z" pathLength="1"/></svg><svg class="ar" viewBox="0 0 40 40"><path d="M30 14a12 12 0 00-21-3M10 26a12 12 0 0021 3"/><path d="M8 5v7h7M32 35v-7h-7"/></svg>'
   '<svg class="ck" viewBox="0 0 40 40"><path d="M12 21l5 5 11-12"/></svg><i></i><i></i><i></i></div><p><span class="a">Syncing 3 files&hellip;</span><span class="b">Up to date</span></p>',
   ".cs{position:relative;width:150px;height:100px}.cl{position:absolute;inset:0;width:100%;height:100%;fill:#0e0e17;stroke:#818cf8;stroke-width:2;filter:drop-shadow(0 0 12px #818cf855)}"
   ".ar,.ck{position:absolute;left:50%;top:56%;width:38px;height:38px;margin:-19px;fill:none;stroke:#c7d2fe;stroke-width:2.6;stroke-linecap:round;stroke-linejoin:round}.ar{animation:r 1.2s linear infinite}.ck{stroke:#4ade80;stroke-dasharray:30;stroke-dashoffset:30;opacity:0}"
   ".cs i{position:absolute;left:var(--x);bottom:-26px;width:6px;height:6px;border-radius:2px;background:#67e8f9;box-shadow:0 0 8px #67e8f9;opacity:0;animation:up 1.4s ease-in infinite}.cs i:nth-of-type(1){--x:42%}.cs i:nth-of-type(2){--x:56%;animation-delay:.45s}.cs i:nth-of-type(3){--x:49%;animation-delay:.9s}"
   "p{margin:22px 0 0;display:grid;justify-items:center;font:500 13px " + SANS + ";color:#9a9ab0}p span{grid-area:1/1;transition:opacity .4s}.b{opacity:0;color:#86efac}"
   ".cs.ok .ar{opacity:0;transition:opacity .3s}.cs.ok i{animation:none;opacity:0}.cs.ok .ck{opacity:1;stroke-dashoffset:0;transition:stroke-dashoffset .5s .2s,opacity .2s}.cs.ok .cl{stroke:#4ade80;transition:stroke .4s}.ok+p .a{opacity:0}.ok+p .b{opacity:1}"
   "@keyframes r{to{transform:rotate(1turn)}}@keyframes up{0%{opacity:0;transform:translateY(0)}20%{opacity:1}80%{opacity:1}100%{opacity:0;transform:translateY(-70px) scale(.6)}}",
   r'''const cs=document.querySelector('.cs');if(RM)cs.classList.add('ok');else{let ok=false;setInterval(()=>{ok=!ok;cs.classList.toggle('ok',ok)},2600)}''',
   tags=["loader", "sync", "cloud", "status", "css"],
   params=[("r 1.2s", "arrow spin speed"), ("2600 (ms)", "time between syncing and synced"), ("#818cf8 / #4ade80", "syncing and done colours")])

LD("braille-wave", "Braille Wave",
   "A line of braille characters forms a rolling sine wave of dots in a monospace status line, a text-only loader that fits anywhere a terminal does.",
   '<div class="bw"><b></b><span>Indexing repository</span><em>0 files</em></div>',
   ".bw{display:flex;align-items:center;gap:14px;padding:14px 18px;border-radius:12px;background:#0c0c13;box-shadow:inset 0 0 0 1px #ffffff14;font:500 clamp(13px,2.2vmin,16px) " + MONO + "}"
   ".bw b{font-weight:400;font-size:1.25em;letter-spacing:-.05em;background:linear-gradient(90deg,#818cf8,#22d3ee,#f472b6);-webkit-background-clip:text;background-clip:text;color:transparent;white-space:pre}.bw span{color:#d4d4de}.bw em{font-style:normal;color:#6b6b80;font-variant-numeric:tabular-nums}",
   r'''const b=document.querySelector('.bw b'),em=document.querySelector('.bw em'),W=14;
const bit=[[0x01,0x08],[0x02,0x10],[0x04,0x20],[0x40,0x80]];
function frame(t){let s='';for(let i=0;i<W;i++){let c=0;for(let k=0;k<2;k++){const col=i*2+k,y=Math.round(1.5+1.5*Math.sin(col*.45-t*.006));c|=bit[y][k];if(Math.sin(col*.45-t*.006)>.7)c|=bit[Math.max(0,y-1)][k]}s+=String.fromCharCode(0x2800+c)}
 b.textContent=s;em.textContent=Math.floor(t/7).toLocaleString()+' files'}
if(RM)frame(4000);else(function l(t){frame(t);requestAnimationFrame(l)})(0);''',
   tags=["loader", "text", "braille", "terminal", "js"],
   params=[("W", "number of braille cells"), (".45 / .006", "wave length and speed"), ("linear-gradient", "wave colours")])

LD("globe-ping", "Globe Ping",
   "A small dotted globe turns slowly while location pings ripple on its visible face, under a Finding the nearest region status line.",
   '<canvas id="g" width="200" height="200"></canvas><p>Finding the nearest region<span>.</span><span>.</span><span>.</span></p>',
   "canvas{width:120px;height:120px}p{margin:14px 0 0;font:500 13px " + SANS + ";color:#9a9ab0;text-align:center}p span{animation:dt 1.2s infinite}p span:nth-child(2){animation-delay:.2s}p span:nth-child(3){animation-delay:.4s}@keyframes dt{0%,60%,100%{opacity:.2}30%{opacity:1}}",
   r'''const c=document.getElementById('g'),x=c.getContext('2d'),d=Math.min(devicePixelRatio,2);c.width=c.height=120*d;const S=120*d,R0=S*.42,P=[],G=[];
for(let i=0;i<520;i++){const y=1-i/519*2,r=Math.sqrt(1-y*y),a=i*2.39996;P.push([Math.cos(a)*r,y,Math.sin(a)*r])}
function frame(t){t/=1000;x.clearRect(0,0,S,S);const ay=t*.5,ca=Math.cos(ay),sa=Math.sin(ay),tl=.35,cb=Math.cos(tl),sb=Math.sin(tl);
 const pr=p=>{const X=p[0]*ca-p[2]*sa,Z=p[0]*sa+p[2]*ca,Y=p[1]*cb-Z*sb,Z2=p[1]*sb+Z*cb;return[S/2+X*R0,S/2+Y*R0,Z2]};
 const g=x.createRadialGradient(S/2,S/2,R0*.6,S/2,S/2,R0*1.15);g.addColorStop(0,'rgba(99,102,241,0)');g.addColorStop(.85,'rgba(99,102,241,.25)');g.addColorStop(1,'rgba(99,102,241,0)');x.fillStyle=g;x.fillRect(0,0,S,S);
 for(const p of P){const[a,b,z]=pr(p);if(z<-.1)continue;x.fillStyle=`rgba(165,180,252,${.15+z*.6})`;x.beginPath();x.arc(a,b,(.6+z*.7)*d,0,7);x.fill()}
 if(Math.random()<.04)G.push({p:P[Math.random()*P.length|0],t});for(let i=G.length-1;i>=0;i--){const q=G[i],k=(t-q.t)/1.4;if(k>1){G.splice(i,1);continue}const[a,b,z]=pr(q.p);if(z<.1)continue;
  x.strokeStyle=`rgba(103,232,249,${(1-k)*z})`;x.lineWidth=1.2*d;x.beginPath();x.arc(a,b,(2+k*10)*d,0,7);x.stroke();x.fillStyle='#e0f2fe';x.beginPath();x.arc(a,b,1.6*d,0,7);x.fill()}}
if(RM)frame(3000);else(function l(t){frame(t);requestAnimationFrame(l)})(0);''',
   tags=["loader", "globe", "canvas", "network", "3d"],
   params=[("520", "dots on the globe"), (".04", "chance of a new ping each frame"), ("t*.5", "rotation speed")])

# ======================================================================== 3D
def TD(slug, name, summary, html, style, js="", tags=None, params=None, bg="#06060b"):
    D(slug, name, "3D", summary, html, style, js, bg, "#ededf2", tags or ["3d", "css", "perspective"], params)


LAYERS = [("Edge network", "#22d3ee"), ("Application", "#818cf8"), ("Data", "#f472b6")]
TD("layered-platform-stack", "Layered Platform Stack",
   "Three isometric platform slabs labelled Edge, Application and Data float apart and settle back together, glowing edges and connector beams lighting up between them.",
   '<div class="sc"><div class="st">' + ''.join(f'<div class="sl" style="--i:{i};--c:{c}"><span>{n}</span>' + '<em></em>' * 4 + '</div>' for i, (n, c) in enumerate(LAYERS)) + '<i class="bm b1"></i><i class="bm b2"></i><i class="bm b3"></i></div></div>',
   ".sc{position:fixed;inset:0;display:grid;place-items:center;perspective:1400px}.st{position:relative;width:min(44vmin,260px);aspect-ratio:1;transform-style:preserve-3d;transform:rotateX(58deg) rotateZ(-42deg);animation:gp 6s cubic-bezier(.65,0,.35,1) infinite}"
   ".sl{position:absolute;inset:0;border-radius:18px;background:linear-gradient(135deg,color-mix(in srgb,var(--c) 22%,#0c0c16),#0c0c16 70%);box-shadow:inset 0 0 0 1.5px color-mix(in srgb,var(--c) 70%,transparent),0 0 40px color-mix(in srgb,var(--c) 35%,transparent);"
   "transform:translateZ(calc((1 - var(--i))*var(--g,14px)));transform-style:preserve-3d;background-image:linear-gradient(color-mix(in srgb,var(--c) 18%,transparent) 1px,transparent 1px),linear-gradient(90deg,color-mix(in srgb,var(--c) 18%,transparent) 1px,transparent 1px);background-size:20% 20%}"
   ".sl span{position:absolute;left:10%;bottom:10%;font:600 clamp(11px,2.2vmin,15px) " + SANS + ";color:#fff;letter-spacing:-.01em}.sl em{position:absolute;width:12%;aspect-ratio:1;border-radius:4px;background:var(--c);opacity:.75;box-shadow:0 0 14px var(--c)}"
   ".sl em:nth-of-type(1){left:14%;top:14%}.sl em:nth-of-type(2){left:38%;top:14%}.sl em:nth-of-type(3){left:62%;top:38%;opacity:.4}.sl em:nth-of-type(4){left:74%;top:68%;opacity:.55}"
   ".bm{position:absolute;width:2px;height:calc(var(--g)*2);transform-origin:top;background:linear-gradient(#fff,#a5b4fc44);transform:translateZ(var(--g)) rotateX(-90deg);box-shadow:0 0 8px #a5b4fc;opacity:0;animation:bo 6s cubic-bezier(.65,0,.35,1) infinite}.b1{left:20%;top:20%}.b2{left:44%;top:20%}.b3{left:68%;top:44%}"
   "@property --g{syntax:'<length>';inherits:true;initial-value:14px}@keyframes gp{0%,15%,90%,100%{--g:14px}40%,70%{--g:min(13vmin,80px)}}@keyframes bo{0%,25%,85%,100%{opacity:0}45%,70%{opacity:.9}}",
   tags=["3d", "isometric", "layers", "architecture", "css-only"],
   params=[("LAYERS", "slab names and colours"), ("--g", "gap between slabs when exploded"), ("rotateX(58deg) rotateZ(-42deg)", "isometric viewing angle")])

TD("extruded-rotating-type", "Extruded Rotating Type",
   "A bold word extruded 28 layers deep in CSS 3D sways from side to side, its gradient faces darkening into the depth under a glossy highlight.",
   '<div class="sc"><div class="wd">' + ''.join(f'<span style="--i:{i}" aria-hidden="true">SHIP</span>' for i in range(28, 0, -1)) + '<span class="fr">SHIP</span></div></div>',
   ".sc{position:fixed;inset:0;display:grid;place-items:center;perspective:900px}.wd{position:relative;display:grid;transform-style:preserve-3d;animation:sw 7s ease-in-out infinite}.wd span{grid-area:1/1;font:900 clamp(60px,24vmin,220px)/1 " + SANS + ";letter-spacing:-.06em}"
   ".wd span[aria-hidden]{transform:translateZ(calc(var(--i)*-2.2px));color:hsl(calc(245 - var(--i)*1.5),70%,calc(42% - var(--i)*1.1%))}"
   ".fr{background:linear-gradient(170deg,#fff 10%,#c7d2fe 40%,#818cf8 70%,#22d3ee);-webkit-background-clip:text;background-clip:text;color:transparent;position:relative}"
   ".fr::after{content:'SHIP';position:absolute;inset:0;background:linear-gradient(110deg,transparent 40%,#ffffffcc 50%,transparent 60%) -150% 0/250% 100% no-repeat;-webkit-background-clip:text;background-clip:text;color:transparent;animation:gl 4s ease-in-out infinite}"
   "@keyframes sw{0%,100%{transform:rotateY(-28deg) rotateX(12deg)}50%{transform:rotateY(28deg) rotateX(-6deg)}}@keyframes gl{0%,30%{background-position:-150% 0}70%,100%{background-position:250% 0}}",
   tags=["3d", "text", "extrude", "css-only", "headline"],
   params=[("28 layers", "extrusion depth (number of copies)"), ("2.2px", "spacing between layers"), ("sw keyframes", "sway angles")])

fx("dot-globe-routes", "Dot Globe Routes", "3D",
   "A rotating globe of dotted pseudo-continents with elevated arcs flying between points, glowing heads tracing each route and pings landing at the ends.",
   ["3d", "canvas", "globe", "network", "data"],
   [("land()", "noise that decides which dots form land"), (".05", "chance of launching a new route each frame"), ("lift .35", "how high arcs rise above the surface")],
   cvr("#04040a", r'''
let P=[],A=[];const land=(x,y,z)=>Math.sin(x*3.1+1)*Math.cos(y*2.7)+Math.sin(z*3.7+x*1.3)*.8+Math.cos(y*5.1+z*2.)*.35>.35;
onsize=()=>{P=[];for(let i=0;i<4200;i++){const y=1-i/4199*2,r=Math.sqrt(1-y*y),a=i*2.39996,p=[Math.cos(a)*r,y,Math.sin(a)*r];if(land(...p))P.push(p)};A=[]};
const slerp=(a,b,t)=>{const dt=Math.max(-1,Math.min(1,a[0]*b[0]+a[1]*b[1]+a[2]*b[2])),om=Math.acos(dt)||1e-4,s=Math.sin(om),k1=Math.sin((1-t)*om)/s,k2=Math.sin(t*om)/s;return[a[0]*k1+b[0]*k2,a[1]*k1+b[1]*k2,a[2]*k1+b[2]*k2]};
function frame(){x.fillStyle='#04040a';x.fillRect(0,0,w,h);const S=Math.min(w,h)*.36,cx=w/2,cy=h/2,ay=T*.18,ca=Math.cos(ay),sa=Math.sin(ay),tl=.32,cb=Math.cos(tl),sb=Math.sin(tl);
 const pr=p=>{const X=p[0]*ca-p[2]*sa,Z=p[0]*sa+p[2]*ca,Y=p[1]*cb-Z*sb,Z2=p[1]*sb+Z*cb;const k=3/(3.6-Z2);return[cx+X*S*k,cy+Y*S*k,Z2]};
 const g=x.createRadialGradient(cx,cy,S*.9,cx,cy,S*1.35);g.addColorStop(0,'rgba(99,102,241,.28)');g.addColorStop(1,'rgba(99,102,241,0)');x.fillStyle=g;x.fillRect(0,0,w,h);
 x.fillStyle='#090914';x.beginPath();x.arc(cx,cy,S*3/3.6*1.0,0,7);x.fill();
 for(const p of P){const[a,b,z]=pr(p);if(z<-.05)continue;x.fillStyle=`rgba(165,180,252,${.12+z*.7})`;x.fillRect(a,b,(1+z)*d,(1+z)*d)}
 if(R()<.05&&A.length<14){const a=P[R()*P.length|0],b=P[R()*P.length|0];A.push({a,b,t0:T,du:1.6+R()*1.2,hue:R()<.5?190:300})}
 x.lineCap='round';for(let i=A.length-1;i>=0;i--){const q=A[i],k=(T-q.t0)/q.du;if(k>1.6){A.splice(i,1);continue}const head=Math.min(1,k),tail=Math.max(0,Math.min(1,k-.45)),N=40;
  const om=Math.acos(Math.max(-1,Math.min(1,q.a[0]*q.b[0]+q.a[1]*q.b[1]+q.a[2]*q.b[2]))),lift=.35*om/3;
  x.beginPath();let first=true;for(let j=0;j<=N;j++){const t=tail+(head-tail)*j/N,p=slerp(q.a,q.b,t),e=1+Math.sin(t*Math.PI)*lift,v=pr([p[0]*e,p[1]*e,p[2]*e]);first?x.moveTo(v[0],v[1]):x.lineTo(v[0],v[1]);first=false}
  x.strokeStyle=`hsla(${q.hue},95%,70%,.85)`;x.lineWidth=1.6*d;x.stroke();
  if(k<1){const p=slerp(q.a,q.b,head),e=1+Math.sin(head*Math.PI)*lift,v=pr([p[0]*e,p[1]*e,p[2]*e]);x.fillStyle='#fff';x.beginPath();x.arc(v[0],v[1],2.4*d,0,7);x.fill()}
  else{const v=pr(q.b),u=(k-1)/.6;if(v[2]>0){x.strokeStyle=`hsla(${q.hue},95%,75%,${1-u})`;x.lineWidth=1.2*d;x.beginPath();x.arc(v[0],v[1],(2+u*14)*d,0,7);x.stroke()}}}}
''', warm=90))

INT = [("CI", "#818cf8"), ("DB", "#22d3ee"), ("Mail", "#f472b6"), ("Pay", "#4ade80"), ("Chat", "#fb923c"), ("Auth", "#a78bfa"), ("Logs", "#facc15"), ("CDN", "#38bdf8")]
fx("integration-orbits", "Integration Orbits", "3D",
   "Eight integration tiles ride two tilted orbits around a glowing hub, scaling and dimming with depth as they pass in front of and behind it.",
   ["3d", "canvas", "orbit", "integrations", "hero"],
   [("INT", "tile labels and colours"), ("tilt .32 / -.5", "orbit tilts"), ("T*.25", "orbit speed")],
   cvr("#05050b", "const INT=" + json.dumps(INT) + r''';
function tile(px,py,s,lab,col,a){x.globalAlpha=a;x.save();x.shadowColor=col;x.shadowBlur=18*d*s;x.fillStyle='#11111c';x.beginPath();x.roundRect(px-22*d*s,py-22*d*s,44*d*s,44*d*s,11*d*s);x.fill();x.restore();x.globalAlpha=a;
 x.strokeStyle=col;x.lineWidth=1.2*d;x.beginPath();x.roundRect(px-22*d*s,py-22*d*s,44*d*s,44*d*s,11*d*s);x.stroke();x.fillStyle='#f2f2fa';x.font=`600 ${Math.round(11*d*s)}px -apple-system,system-ui,sans-serif`;x.textAlign='center';x.textBaseline='middle';x.fillText(lab,px,py);x.globalAlpha=1}
function frame(){x.fillStyle='#05050b';x.fillRect(0,0,w,h);const cx=w/2,cy=h/2,M=Math.min(w,h);const g=x.createRadialGradient(cx,cy,0,cx,cy,M*.5);g.addColorStop(0,'rgba(124,108,255,.25)');g.addColorStop(1,'rgba(124,108,255,0)');x.fillStyle=g;x.fillRect(0,0,w,h);
 const O=[{r:M*.25,tl:.32,sp:.25,ph:0},{r:M*.4,tl:-.5,sp:-.16,ph:1}],items=[];
 O.forEach((o,oi)=>{x.strokeStyle='rgba(165,160,255,.16)';x.lineWidth=d;x.beginPath();for(let a=0;a<=6.3;a+=.05){const X=Math.cos(a)*o.r,Z=Math.sin(a)*o.r;const y=Z*Math.sin(.95),z=Z*Math.cos(.95);const X2=X*Math.cos(o.tl)-y*Math.sin(o.tl),Y2=X*Math.sin(o.tl)+y*Math.cos(o.tl);a?x.lineTo(cx+X2,cy+Y2):x.moveTo(cx+X2,cy+Y2)}x.stroke();
  for(let k=0;k<4;k++){const a=T*o.sp+k*Math.PI/2+o.ph,X=Math.cos(a)*o.r,Z=Math.sin(a)*o.r,y=Z*Math.sin(.95),z=Z*Math.cos(.95),X2=X*Math.cos(o.tl)-y*Math.sin(o.tl),Y2=X*Math.sin(o.tl)+y*Math.cos(o.tl);items.push({x:cx+X2,y:cy+Y2,z:z/o.r,i:oi*4+k})}});
 const hub=()=>{x.save();x.shadowColor='#818cf8';x.shadowBlur=40*d;const hs=36*d;const hg=x.createLinearGradient(cx-hs,cy-hs,cx+hs,cy+hs);hg.addColorStop(0,'#6366f1');hg.addColorStop(1,'#22d3ee');x.fillStyle=hg;x.beginPath();x.roundRect(cx-hs,cy-hs,hs*2,hs*2,18*d);x.fill();x.restore();
  x.strokeStyle='rgba(255,255,255,.9)';x.lineWidth=2.4*d;x.beginPath();x.arc(cx,cy,12*d,0,7);x.stroke();x.beginPath();x.arc(cx,cy,4*d,0,7);x.fillStyle='#fff';x.fill()};
 items.sort((a,b)=>a.z-b.z);let drawn=false;for(const it of items){if(!drawn&&it.z>0){hub();drawn=true}const s=.75+(it.z+1)*.25;tile(it.x,it.y,s,INT[it.i][0],INT[it.i][1],.45+(it.z+1)*.275)}if(!drawn)hub()}
''', warm=1))

TD("floating-ui-layers", "Floating UI Layers",
   "A dashboard window tilted in 3D splits into floating layers, sidebar, chart and stat cards hovering at different depths and tilting with the pointer.",
   '<div class="sc"><div class="wn"><div class="ly base"></div><div class="ly side">' + '<i></i>' * 5 + '</div><div class="ly chart"><svg viewBox="0 0 200 80" preserveAspectRatio="none"><path d="M0 70 C25 62 40 30 70 38 S115 70 140 40 S180 12 200 18 V80 H0Z"/></svg></div>'
   '<div class="ly kpi k1"><small>MRR</small><b>$84.2k</b></div><div class="ly kpi k2"><small>Churn</small><b>1.8%</b></div><div class="ly tip">+12% this week</div></div></div>',
   ".sc{position:fixed;inset:0;display:grid;place-items:center;perspective:1200px}.wn{position:relative;width:min(80vw,520px);aspect-ratio:16/10;transform-style:preserve-3d;transform:rotateX(var(--rx,22deg)) rotateY(var(--ry,-24deg));transition:transform .25s}"
   ".ly{position:absolute;border-radius:12px;transform-style:preserve-3d}.base{inset:0;border-radius:16px;background:#0d0d16;box-shadow:inset 0 0 0 1px #ffffff17,0 60px 100px #000c}"
   ".side{left:3%;top:5%;bottom:5%;width:20%;background:#13131e;display:grid;align-content:start;gap:8%;padding:5% 3%;box-sizing:border-box;transform:translateZ(30px);box-shadow:0 0 0 1px #ffffff12}.side i{height:7px;border-radius:4px;background:#ffffff18}.side i:first-child{background:#818cf888}"
   ".chart{left:27%;right:3%;top:28%;bottom:5%;background:#13131e;box-shadow:0 0 0 1px #ffffff12,0 20px 40px #0008;transform:translateZ(60px);overflow:hidden}.chart svg{position:absolute;inset:10% 4% 0;width:92%;height:90%}.chart path{fill:#6366f133;stroke:#818cf8;stroke-width:2;vector-effect:non-scaling-stroke}"
   ".kpi{top:5%;height:19%;width:33%;padding:2% 3%;box-sizing:border-box;background:#171726;box-shadow:0 0 0 1px #ffffff14,0 18px 36px #0009;display:grid;align-content:center}.kpi small{font-size:clamp(9px,1.6vmin,12px);color:#8a8aa0}.kpi b{font-size:clamp(14px,3.2vmin,24px);letter-spacing:-.03em}"
   ".k1{left:27%;transform:translateZ(90px)}.k2{left:64%;transform:translateZ(120px)}.tip{right:-4%;top:44%;padding:8px 12px;font:600 12px " + SANS + ";background:#16a34a;color:#fff;border-radius:9px;box-shadow:0 10px 30px #16a34a66;transform:translateZ(170px);animation:bob 4s ease-in-out infinite}"
   ".k1,.k2,.chart{animation:fl 6s ease-in-out infinite}.k2{animation-delay:-2s}.chart{animation-delay:-4s}@keyframes bob{50%{transform:translateZ(190px) translateY(-6px)}}@keyframes fl{50%{translate:0 -5px}}",
   AUTO + r'''const wn=document.querySelector('.wn');(function l(t){pt(t);const px=mx/innerWidth-.5,py=my/innerHeight-.5;wn.style.setProperty('--ry',(-24+px*30).toFixed(2)+'deg');wn.style.setProperty('--rx',(22-py*24).toFixed(2)+'deg');requestAnimationFrame(l)})(0);''',
   tags=["3d", "ui", "layers", "dashboard", "interactive"],
   params=[("translateZ values", "depth of each layer (30 to 170px)"), ("--rx / --ry", "base tilt, offset by the pointer"), ("perspective:1200px", "camera depth")])

fx("slice-turn-cube", "Slice Turn Cube", "3D",
   "A 3 by 3 puzzle cube in product colours tumbles slowly while one slice at a time turns a quarter with an eased snap, drawn with a tiny 3D painter on canvas.",
   ["3d", "canvas", "cube", "puzzle", "loop"],
   [("COL", "the six face colours"), (".75 (s)", "duration of each quarter turn"), (".46", "sticker size inside each cubie face")],
   cvr("#07070d", r'''
const COL=['#818cf8','#22d3ee','#f472b6','#ededf2','#4ade80','#fb923c'],DIRS=[[1,0,0],[-1,0,0],[0,1,0],[0,-1,0],[0,0,1],[0,0,-1]];let Q=[],mv=null,mt=0;
const mul=(m,v)=>[m[0]*v[0]+m[1]*v[1]+m[2]*v[2],m[3]*v[0]+m[4]*v[1]+m[5]*v[2],m[6]*v[0]+m[7]*v[1]+m[8]*v[2]];
const mm=(a,b)=>{const r=[];for(let i=0;i<3;i++)for(let j=0;j<3;j++)r.push(a[i*3]*b[j]+a[i*3+1]*b[3+j]+a[i*3+2]*b[6+j]);return r};
const rot=(ax,a)=>{const c=Math.cos(a),s=Math.sin(a);return ax===0?[1,0,0,0,c,-s,0,s,c]:ax===1?[c,0,s,0,1,0,-s,0,c]:[c,-s,0,s,c,0,0,0,1]};
onsize=()=>{if(Q.length)return;for(let i=-1;i<=1;i++)for(let j=-1;j<=1;j++)for(let k=-1;k<=1;k++)Q.push({p:[i,j,k],o:[i,j,k],m:[1,0,0,0,1,0,0,0,1]})};
function frame(){x.fillStyle='#07070d';x.fillRect(0,0,w,h);
 if(!mv||T-mt>1.05){if(mv){const Rm=rot(mv.ax,mv.dir*Math.PI/2);for(const q of Q)if(Math.round(q.p[mv.ax])===mv.l){q.p=mul(Rm,q.p).map(Math.round);q.m=mm(Rm,q.m)}}mv={ax:R()*3|0,l:(R()*3|0)-1,dir:R()<.5?1:-1};mt=T}
 let e=Math.min(1,(T-mt)/.75);e=e<.5?4*e*e*e:1-Math.pow(-2*e+2,3)/2;const Ra=rot(mv.ax,mv.dir*Math.PI/2*e);
 const vy=T*.35,vx=.55+Math.sin(T*.3)*.15,V=mm(rot(0,vx),rot(1,vy)),S=Math.min(w,h)*.12,cx=w/2,cy=h/2,F=[];
 for(const q of Q){const inS=Math.round(q.p[mv.ax])===mv.l,M=inS?mm(Ra,q.m):q.m,P=inS?mul(Ra,q.p):q.p;
  DIRS.forEach((n,fi)=>{const outer=q.o[0]*n[0]+q.o[1]*n[1]+q.o[2]*n[2]===1,N=mul(V,mul(M,n));if(N[2]<=0)return;const u=[n[1],n[2],n[0]],v=[n[2],n[0],n[1]],pts=[],ss=outer?.46:.5;
   for(const [a,b] of [[-1,-1],[1,-1],[1,1],[-1,1]]){const l=[n[0]*.5+u[0]*a*ss+v[0]*b*ss,n[1]*.5+u[1]*a*ss+v[1]*b*ss,n[2]*.5+u[2]*a*ss+v[2]*b*ss],wv=mul(V,[P[0]+mul(M,l)[0],P[1]+mul(M,l)[1],P[2]+mul(M,l)[2]]);const k=6/(8-wv[2]);pts.push([cx+wv[0]*S*k,cy-wv[1]*S*k,wv[2]])}
   F.push({pts,z:(pts[0][2]+pts[2][2])/2,c:outer?COL[fi]:'#15151f',l:N[2]})})}
 F.sort((a,b)=>a.z-b.z);for(const f of F){x.fillStyle=f.c;x.globalAlpha=1;x.beginPath();f.pts.forEach((p,i)=>i?x.lineTo(p[0],p[1]):x.moveTo(p[0],p[1]));x.closePath();x.fill();x.fillStyle=`rgba(0,0,0,${(1-f.l)*.55})`;x.fill();x.strokeStyle='#07070d';x.lineWidth=1.5*d;x.stroke()}}
''', warm=1))

fx("surface-plot", "Surface Plot", "3D",
   "A rotating 3D surface chart of a rippling function, filled in an indigo-to-amber height ramp inside a wireframe axis box with tick labels.",
   ["3d", "canvas", "chart", "data", "surface"],
   [("N = 34", "grid resolution"), ("f()", "the plotted function of x, y and time"), ("ramp()", "height colour ramp")],
   cvr("#06060c", r'''
const N=34;const f=(u,v,t)=>Math.sin(Math.hypot(u,v)*4.2-t*1.6)*Math.exp(-Math.hypot(u,v)*1.1)*.55+Math.sin(u*2.3+t*.6)*Math.cos(v*2.1-t*.4)*.12;
const ramp=z=>{const k=Math.max(0,Math.min(1,(z+.45)/.9));return`hsl(${250-k*215},${80}%,${28+k*42}%)`};
function frame(){x.fillStyle='#06060c';x.fillRect(0,0,w,h);const ay=T*.2+.6,ax=.62,ca=Math.cos(ay),sa=Math.sin(ay),cb=Math.cos(ax),sb=Math.sin(ax),S=Math.min(w,h)*.3,cx=w/2,cy=h*.52;
 const pr=(X,Y,Z)=>{const X1=X*ca-Z*sa,Z1=X*sa+Z*ca,Y1=Y*cb-Z1*sb,Z2=Y*sb+Z1*cb;const k=4/(5.2-Z2);return[cx+X1*S*k,cy-Y1*S*k,Z2]};
 const G=[];for(let j=0;j<=N;j++){G.push([]);for(let i=0;i<=N;i++){const u=i/N*2-1,v=j/N*2-1,z=f(u,v,T);G[j].push([u,z,v,z])}}
 x.strokeStyle='rgba(165,170,220,.22)';x.lineWidth=d;const box=[[-1,-.6,-1],[1,-.6,-1],[1,-.6,1],[-1,-.6,1]];x.beginPath();box.forEach((p,i)=>{const q=pr(...p);i?x.lineTo(q[0],q[1]):x.moveTo(q[0],q[1])});x.closePath();x.stroke();
 for(const p of box){const a=pr(...p),b=pr(p[0],.7,p[2]);x.beginPath();x.moveTo(a[0],a[1]);x.lineTo(b[0],b[1]);x.stroke()}
 x.fillStyle='rgba(170,170,200,.6)';x.font=`500 ${Math.round(10*d)}px ui-monospace,Menlo,monospace`;x.textAlign='center';for(let k=-1;k<=1;k+=.5){const a=pr(k,-.6,1.12);x.fillText(k.toFixed(1),a[0],a[1]);const b=pr(1.12,-.6,k);x.fillText(k.toFixed(1),b[0],b[1])}
 const Qd=[];for(let j=0;j<N;j++)for(let i=0;i<N;i++){const c=[G[j][i],G[j][i+1],G[j+1][i+1],G[j+1][i]],P=c.map(p=>pr(p[0],p[1],p[2]));Qd.push({P,z:(P[0][2]+P[1][2]+P[2][2]+P[3][2])/4,h:(c[0][3]+c[2][3])/2})}
 Qd.sort((a,b)=>a.z-b.z);for(const q of Qd){x.fillStyle=ramp(q.h);x.beginPath();q.P.forEach((p,i)=>i?x.lineTo(p[0],p[1]):x.moveTo(p[0],p[1]));x.closePath();x.fill();x.strokeStyle='rgba(6,6,12,.35)';x.lineWidth=.6*d;x.stroke()}}
''', warm=1))

TD("device-turntable", "Device Turntable",
   "A phone built from CSS 3D faces turns slowly on a glowing turntable, showing its app screen, rounded sides and a camera bump on the back.",
   '<div class="sc"><div class="ph"><div class="f fr"><div class="scr"><header><b>Today</b><i></i></header><div class="cd"><small>Balance</small><b>$12,480</b><svg viewBox="0 0 100 30" preserveAspectRatio="none"><path d="M0 24 C15 20 25 8 40 12 S65 26 80 14 S95 4 100 6"/></svg></div>'
   + '<div class="rw"></div>' * 3 + '</div></div><div class="f bk"><i class="cam"></i></div><div class="f sd l"></div><div class="f sd r"></div><div class="f tp t"></div><div class="f tp b"></div></div><i class="tt"></i></div>',
   ".sc{position:fixed;inset:0;display:grid;place-items:center;perspective:1300px}.ph{--w:min(34vmin,200px);--h:calc(var(--w)*2.05);--dp:16px;position:relative;width:var(--w);height:var(--h);transform-style:preserve-3d;animation:sp 12s cubic-bezier(.45,0,.55,1) infinite}"
   ".f{position:absolute;left:50%;top:50%;backface-visibility:hidden}.fr,.bk{width:var(--w);height:var(--h);margin:calc(var(--h)/-2) 0 0 calc(var(--w)/-2);border-radius:calc(var(--w)*.16)}"
   ".fr{transform:translateZ(calc(var(--dp)/2));background:#111;padding:6%;box-sizing:border-box;box-shadow:inset 0 0 0 2px #2b2b38}.bk{transform:rotateY(180deg) translateZ(calc(var(--dp)/2));background:linear-gradient(150deg,#2a2a40,#15151f);box-shadow:inset 0 0 0 2px #3a3a52}"
   ".cam{position:absolute;left:10%;top:6%;width:34%;aspect-ratio:1;border-radius:28%;background:#0c0c14;box-shadow:inset 0 0 0 2px #444460,0 4px 10px #0008}.cam::before,.cam::after{content:'';position:absolute;width:38%;aspect-ratio:1;border-radius:50%;background:radial-gradient(circle at 35% 35%,#4b5bff,#05050a 60%);box-shadow:0 0 0 2px #2a2a3a}.cam::before{left:8%;top:8%}.cam::after{right:8%;bottom:8%}"
   ".sd{width:var(--dp);height:calc(var(--h) - var(--w)*.2);margin:calc((var(--h) - var(--w)*.2)/-2) 0 0 calc(var(--dp)/-2);background:linear-gradient(#3a3a52,#22222f)}.l{transform:rotateY(-90deg) translateZ(calc(var(--w)/2 - 1px))}.r{transform:rotateY(90deg) translateZ(calc(var(--w)/2 - 1px))}"
   ".tp{width:calc(var(--w)*.8);height:var(--dp);margin:calc(var(--dp)/-2) 0 0 calc(var(--w)*-.4);background:#2e2e44}.t{transform:rotateX(90deg) translateZ(calc(var(--h)/2 - 1px))}.b{transform:rotateX(-90deg) translateZ(calc(var(--h)/2 - 1px))}"
   ".scr{height:100%;border-radius:calc(var(--w)*.11);background:linear-gradient(#14142a,#0b0b14);padding:12% 8%;box-sizing:border-box;display:grid;align-content:start;gap:8%;overflow:hidden}.scr header{display:flex;justify-content:space-between;align-items:center}"
   ".scr header b{font-size:calc(var(--w)*.09)}.scr header i{width:16%;aspect-ratio:1;border-radius:50%;background:linear-gradient(135deg,#f472b6,#818cf8)}.cd{padding:8%;border-radius:12%;background:linear-gradient(135deg,#4f46e5,#0891b2);display:grid;gap:4px}.cd small{font-size:calc(var(--w)*.05);opacity:.8}"
   ".cd b{font-size:calc(var(--w)*.1);letter-spacing:-.03em}.cd svg{height:calc(var(--w)*.16);width:100%}.cd path{fill:none;stroke:#fff;stroke-width:2;vector-effect:non-scaling-stroke}.rw{height:calc(var(--w)*.13);border-radius:10px;background:#ffffff10}"
   ".tt{position:absolute;left:50%;top:calc(50% + min(34vmin,200px)*1.12);width:min(60vmin,360px);height:46px;margin-left:max(-30vmin,-180px);border-radius:50%;background:radial-gradient(closest-side,#818cf888,#6366f122 60%,transparent);filter:blur(4px)}"
   "@keyframes sp{0%{transform:rotateX(8deg) rotateY(-25deg)}45%{transform:rotateX(8deg) rotateY(205deg)}55%{transform:rotateX(8deg) rotateY(205deg)}100%{transform:rotateX(8deg) rotateY(335deg)}}",
   tags=["3d", "css-only", "device", "mockup", "product"],
   params=[("--w / --dp", "phone width and thickness"), ("sp keyframes", "turntable rotation and pauses"), (".scr", "the app screen content")])

# ======================================================================== SCROLL
SST = (".hd{min-height:80vh;display:grid;place-content:center;justify-items:center;gap:14px;text-align:center;padding:0 6vw}.hd small{font:500 11px " + MONO + ";letter-spacing:.2em;text-transform:uppercase;color:#a5b4fc}"
       ".hd h1{margin:0;font-size:clamp(30px,8vmin,72px);line-height:1;letter-spacing:-.05em;font-weight:650}.hd span{font-size:12px;color:#6b6b80}.ft{min-height:60vh;display:grid;place-items:center;color:#6b6b80;font-size:14px}")


def hd(k, t):
    return f'<header class="hd"><small>{k}</small><h1>{t}</h1><span>Scroll &darr;</span></header>'


def SC(slug, name, summary, html, style, js, params=None, tags=None):
    S(slug, name, summary, html, "body{background:#07070b;color:#ededf2}" + SST + style, RM + CL + js, params=params, tags=tags or ["scroll", "js", "css"])


SF = [("Collaborate live", "Comments, cursors and presence on every page.", "#818cf8"), ("Automate releases", "Pipelines that test, tag and ship without babysitting.", "#22d3ee"),
      ("Watch performance", "Real-user metrics with alerts before customers notice.", "#f472b6"), ("Control access", "Roles, audit logs and single sign-on out of the box.", "#4ade80")]
SC("sticky-feature-panel", "Sticky Feature Panel",
   "Feature descriptions scroll past on the left while a sticky panel on the right crossfades to the matching product visual and fills a step indicator.",
   hd("Platform", "One tool, four jobs") + '<div class="wr"><div class="tx">' + ''.join(f'<section data-i="{i}"><em>0{i+1}</em><h2>{t}</h2><p>{s}</p></section>' for i, (t, s, c) in enumerate(SF)) + '</div><div class="pn"><div class="bx">'
   + ''.join(f'<div class="vs" style="--c:{c}"><i></i><i></i><i></i><b>{t}</b></div>' for t, s, c in SF) + '<nav>' + '<u></u>' * 4 + '</nav></div></div></div><footer class="ft">That&rsquo;s the tour.</footer>',
   ".wr{display:grid;grid-template-columns:1fr 1fr;gap:6vw;padding:0 6vw}.tx section{min-height:80vh;display:grid;align-content:center;gap:10px;opacity:.3;transition:opacity .5s}.tx section.on{opacity:1}.tx em{font:500 12px " + MONO + ";color:#a5b4fc;font-style:normal}"
   ".tx h2{margin:0;font-size:clamp(24px,5vmin,44px);letter-spacing:-.04em;line-height:1.05}.tx p{margin:0;color:#9a9ab0;max-width:32ch;line-height:1.5}.pn{position:sticky;top:15vh;height:70vh;display:grid;align-items:center}"
   ".bx{position:relative;aspect-ratio:1;max-height:70vh;border-radius:22px;background:#0e0e17;box-shadow:inset 0 0 0 1px #ffffff14;overflow:hidden}.vs{position:absolute;inset:0;opacity:0;transform:scale(.96);transition:opacity .6s,transform .8s cubic-bezier(.2,.8,.2,1);background:radial-gradient(circle at 70% 25%,color-mix(in srgb,var(--c) 40%,transparent),transparent 60%)}"
   ".vs.on{opacity:1;transform:none}.vs i{position:absolute;border-radius:14px;background:color-mix(in srgb,var(--c) 18%,#14141f);box-shadow:inset 0 0 0 1px color-mix(in srgb,var(--c) 40%,transparent)}.vs i:nth-child(1){left:10%;top:14%;width:55%;height:26%}.vs i:nth-child(2){left:30%;top:46%;width:60%;height:22%}.vs i:nth-child(3){left:10%;top:74%;width:40%;height:12%}"
   ".vs b{position:absolute;left:10%;bottom:4%;font-size:13px;color:var(--c)}nav{position:absolute;right:16px;top:16px;display:flex;gap:6px}nav u{width:22px;height:3px;border-radius:2px;background:#ffffff1f;overflow:hidden;position:relative}nav u::after{content:'';position:absolute;inset:0;background:#ededf2;transform:scaleX(var(--p,0));transform-origin:left}"
   "@media (max-width:640px){.wr{grid-template-columns:1fr}.pn{display:none}}",
   r'''const S=[...document.querySelectorAll('.tx section')],V=[...document.querySelectorAll('.vs')],U=[...document.querySelectorAll('nav u')];
function u(){const mid=innerHeight/2;let k=0;S.forEach((s,i)=>{const r=s.getBoundingClientRect();if(r.top<mid)k=i;U[i].style.setProperty('--p',cl((mid-r.top)/r.height).toFixed(3))});S.forEach((s,i)=>s.classList.toggle('on',i===k));V.forEach((v,i)=>v.classList.toggle('on',i===k))}''' + ON,
   params=[("SF", "feature title, text and accent colour"), ("top:15vh / 70vh", "sticky panel position and height"), ("80vh", "scroll length of each feature")],
   tags=["scroll", "sticky", "features", "crossfade", "js"])

CARDS = [("Plan", "Write specs together with live comments.", "#818cf8"), ("Build", "Branch previews for every change.", "#22d3ee"), ("Review", "Visual diffs and approvals in one place.", "#f472b6"), ("Ship", "One click to production, instant rollback.", "#4ade80")]
SC("stacking-tilt-cards", "Stacking Tilt Cards",
   "Large feature cards pin and pile up as you scroll, each earlier card shrinking, tipping back in 3D and dimming as the next one slides over it.",
   hd("Workflow", "From idea to production") + '<div class="sw">' + ''.join(f'<div class="cw" style="--i:{i}"><article style="--c:{c}"><em>0{i+1}</em><h2>{t}</h2><p>{s}</p><div class="ui"><i></i><i></i><i></i></div></article></div>' for i, (t, s, c) in enumerate(CARDS)) + '</div><footer class="ft">Every step, one workspace.</footer>',
   ".sw{padding:0 6vw 20vh;perspective:1200px}.cw{position:sticky;top:calc(12vh + var(--i)*18px);height:72vh;margin-bottom:12vh}.cw article{height:100%;box-sizing:border-box;padding:5vmin;border-radius:24px;background:linear-gradient(160deg,color-mix(in srgb,var(--c) 22%,#11111b),#0d0d15 60%);"
   "box-shadow:inset 0 0 0 1px color-mix(in srgb,var(--c) 40%,transparent),0 -20px 60px #000a;display:grid;grid-template-rows:auto auto auto 1fr;gap:12px;transform-origin:50% 0;will-change:transform,filter}"
   ".cw em{font:500 12px " + MONO + ";color:var(--c);font-style:normal}.cw h2{margin:0;font-size:clamp(28px,7vmin,64px);letter-spacing:-.05em;line-height:1}.cw p{margin:0;color:#a0a0b5;max-width:36ch}"
   ".ui{display:grid;grid-template-columns:2fr 1fr;grid-template-rows:1fr 1fr;gap:12px;align-self:stretch}.ui i{border-radius:14px;background:#ffffff08;box-shadow:inset 0 0 0 1px #ffffff12}.ui i:first-child{grid-row:span 2;background:linear-gradient(160deg,color-mix(in srgb,var(--c) 25%,transparent),#ffffff05)}",
   r'''const W=[...document.querySelectorAll('.cw')],A=W.map(w=>w.firstElementChild);
function u(){W.forEach((w,i)=>{const nx=W[i+1];let k=0;if(nx){const r=nx.getBoundingClientRect(),top=w.getBoundingClientRect().top;k=cl(1-(r.top-top)/(innerHeight*.8))}const depth=W.length-1-i;
 A[i].style.transform=`scale(${(1-k*.08).toFixed(4)}) rotateX(${(k*10).toFixed(2)}deg)`;A[i].style.filter=`brightness(${(1-k*.45).toFixed(3)})`})}''' + ON,
   params=[("CARDS", "card titles, text and colours"), ("12vh + i*18px", "sticky offset so the stack shows edges"), (".08 / 10deg / .45", "shrink, tilt and dimming of covered cards")],
   tags=["scroll", "sticky", "cards", "3d", "stack"])

BG8 = [("Global edge", "c2 r2", "#818cf8"), ("Realtime sync", "", "#22d3ee"), ("Audit log", "", "#f472b6"), ("Branching", "c2", "#4ade80"), ("Webhooks", "", "#fb923c"), ("Usage-based billing", "c2", "#a78bfa"), ("SSO", "", "#38bdf8")]
SC("bento-grid-reveal", "Bento Grid Reveal",
   "Bento feature tiles fly in out of depth as they enter the viewport, each tipping forward from a 3D tilt with a staggered delay and a glowing top edge.",
   hd("Everything included", "Built for scale") + '<div class="bg">' + ''.join(f'<div class="tl {cl_} rv" style="--i:{i};--c:{c}"><i></i><b>{t}</b><span>Ready on day one.</span></div>' for i, (t, cl_, c) in enumerate(BG8 * 2)) + '</div><footer class="ft">And it keeps going.</footer>',
   ".bg{display:grid;grid-template-columns:repeat(4,1fr);grid-auto-rows:min(26vh,180px);gap:12px;padding:0 6vw;perspective:1000px}.c2{grid-column:span 2}.r2{grid-row:span 2}"
   ".tl{position:relative;padding:18px;border-radius:18px;background:linear-gradient(170deg,color-mix(in srgb,var(--c) 15%,#10101a),#0c0c14);box-shadow:inset 0 0 0 1px #ffffff12;display:flex;flex-direction:column;justify-content:flex-end;gap:4px;overflow:hidden;"
   "opacity:0;transform:translateZ(-240px) rotateX(24deg) translateY(40px);transition:opacity .7s,transform 1s cubic-bezier(.2,.8,.2,1);transition-delay:calc(mod(var(--i),4)*.08s)}.tl.in{opacity:1;transform:none}"
   ".tl::before{content:'';position:absolute;left:15%;right:15%;top:0;height:1px;background:linear-gradient(90deg,transparent,var(--c),transparent);box-shadow:0 0 14px var(--c)}.tl i{position:absolute;right:16px;top:16px;width:34px;height:34px;border-radius:10px;background:color-mix(in srgb,var(--c) 30%,transparent);box-shadow:inset 0 0 0 1px var(--c)}"
   ".tl b{font-size:16px;letter-spacing:-.02em}.tl span{font-size:12px;color:#8a8aa0}@media (max-width:600px){.bg{grid-template-columns:repeat(2,1fr)}}",
   r'''const io=new IntersectionObserver(es=>es.forEach(e=>e.target.classList.toggle('in',e.isIntersecting)),{threshold:.2});document.querySelectorAll('.rv').forEach(el=>{if(RM)el.classList.add('in');else io.observe(el)});''',
   params=[("BG8", "tile titles, spans and colours"), ("translateZ(-240px) rotateX(24deg)", "where tiles fly in from"), ("mod(var(--i),4)*.08s", "stagger across each row")],
   tags=["scroll", "bento", "reveal", "3d", "grid"])

WM = ["Halcyo", "Brixa", "Quorra", "Lumen&Co", "Ferrovia", "Orbitly", "Kestrel Labs", "Nimbusly", "Voxa", "Parallel", "Tessel", "Arcwise"]
SC("wordmark-marquee-rows", "Wordmark Marquee Rows",
   "Three rows of placeholder customer wordmarks drift in alternating directions with soft fade masks, speeding up and skewing slightly with scroll velocity.",
   hd("Trusted by teams", "Loved by builders") + '<section class="mq">' + ''.join(f'<div class="rw" data-d="{dd}"><div class="tr">' + ''.join(f'<span class="w{(i + r) % 4}">{n}</span>' for i, n in enumerate(WM * 2)) + '</div></div>' for r, dd in enumerate((1, -1, 1))) + '</section><footer class="ft">Join them.</footer>',
   ".mq{padding:10vh 0;display:grid;gap:3vh;-webkit-mask:linear-gradient(90deg,transparent,#000 18%,#000 82%,transparent);mask:linear-gradient(90deg,transparent,#000 18%,#000 82%,transparent)}.rw{overflow:hidden}"
   ".tr{display:flex;gap:6vw;width:max-content;will-change:transform}.tr span{font-size:clamp(22px,5vmin,40px);color:#5f5f75;white-space:nowrap;letter-spacing:-.03em;transition:color .3s}.tr span:hover{color:#ededf2}"
   ".w0{font-weight:800}.w1{font-weight:300;font-style:italic;font-family:Georgia,serif}.w2{font-weight:600;letter-spacing:.12em!important;text-transform:uppercase;font-size:clamp(16px,3.4vmin,28px)!important}.w3{font-weight:500;font-family:" + MONO + "}",
   r'''const R=[...document.querySelectorAll('.rw')].map(r=>({t:r.firstElementChild,d:+r.dataset.d,o:0}));let ly=scrollY,v=0,lt=0;
(function l(t){const dt=Math.min(50,t-lt)/16.7;lt=t;const dy=scrollY-ly;ly=scrollY;v+=(dy-v)*.1;R.forEach(r=>{const half=r.t.scrollWidth/2;r.o-=r.d*(RM?0:(.6+Math.abs(v)*.5))*dt;if(r.o<-half)r.o+=half;if(r.o>0)r.o-=half;
 r.t.style.transform=`translateX(${r.o.toFixed(1)}px) skewX(${RM?0:(-v*r.d*.4).toFixed(2)}deg)`});requestAnimationFrame(l)})(0);''',
   params=[("WM", "the made-up wordmarks (replace with your customers)"), (".6 + |v|*.5", "base speed and scroll-velocity boost"), ("mask gradient", "edge fade width")],
   tags=["scroll", "marquee", "logos", "velocity", "js"])

ACODE = ["import { createClient } from './sdk'", "", "const client = createClient({", "  region: 'eu-west',", "  retries: 3,", "})", "", "export async function getUser(id) {",
         "  const res = await client.get(`/users/${id}`)", "  if (!res.ok) throw new Error(res.status)", "  return res.json()", "}", "", "client.on('error', report)"]
ANN = [(0, 1, "Import", "Pull in the client factory from the SDK."), (2, 6, "Configure", "Pick a region and how many times to retry."), (7, 12, "Request", "Typed helpers wrap every endpoint."), (13, 14, "Observe", "Route errors to your reporter.")]
SC("annotated-code-scroll", "Annotated Code Scroll",
   "Scrolling through explanatory steps highlights the matching lines in a sticky code panel, dimming the rest and sliding a gradient marker beside them.",
   hd("Quickstart", "Read the code, step by step") + '<div class="ac"><div class="nt">' + ''.join(f'<section data-a="{a}" data-b="{b}"><em>Step {i+1}</em><h2>{t}</h2><p>{s}</p></section>' for i, (a, b, t, s) in enumerate(ANN)) + '</div>'
   '<div class="cp"><pre><i class="mk"></i>' + ''.join(f'<span class="cl"><b>{n+1}</b>{l.replace("<", "&lt;") or " "}</span>' for n, l in enumerate(ACODE)) + '</pre></div></div><footer class="ft">You&rsquo;re ready to ship.</footer>',
   ".ac{display:grid;grid-template-columns:1fr 1.3fr;gap:5vw;padding:0 6vw}.nt section{min-height:75vh;display:grid;align-content:center;gap:8px;opacity:.3;transition:opacity .4s}.nt section.on{opacity:1}.nt em{font:500 12px " + MONO + ";font-style:normal;color:#67e8f9}.nt h2{margin:0;font-size:clamp(22px,4.4vmin,38px);letter-spacing:-.04em}.nt p{margin:0;color:#9a9ab0;max-width:30ch}"
   ".cp{position:sticky;top:18vh;height:fit-content;border-radius:16px;background:#0c0c13;box-shadow:inset 0 0 0 1px #ffffff14}.cp pre{position:relative;margin:0;padding:18px 0;font:500 clamp(11px,1.8vmin,14px)/1.9 " + MONO + ";overflow:hidden}"
   ".cl{display:block;padding:0 18px 0 54px;position:relative;white-space:pre;color:#c9c9d6;opacity:.25;transition:opacity .35s,color .35s}.cl.on{opacity:1;color:#f2f2fa}.cl b{position:absolute;left:14px;width:26px;text-align:right;font-weight:400;color:#4a4a5c}"
   ".mk{position:absolute;left:0;width:3px;border-radius:0 3px 3px 0;background:linear-gradient(#818cf8,#22d3ee);box-shadow:0 0 14px #818cf8;transition:top .45s cubic-bezier(.2,.8,.2,1),height .45s cubic-bezier(.2,.8,.2,1)}@media (max-width:640px){.ac{grid-template-columns:1fr}.cp{top:8vh}}",
   r'''const S=[...document.querySelectorAll('.nt section')],L=[...document.querySelectorAll('.cl')],mk=document.querySelector('.mk');let cur=-1;
function u(){const mid=innerHeight*.55;let k=0;S.forEach((s,i)=>{if(s.getBoundingClientRect().top<mid)k=i});if(k===cur)return;cur=k;S.forEach((s,i)=>s.classList.toggle('on',i===k));const a=+S[k].dataset.a,b=+S[k].dataset.b;
 if(!L[a]||!L[b-1])return;L.forEach((l,i)=>l.classList.toggle('on',i>=a&&i<b));mk.style.top=L[a].offsetTop+'px';mk.style.height=(L[b-1].offsetTop+L[b-1].offsetHeight-L[a].offsetTop)+'px'}''' + ON,
   params=[("ACODE", "lines of code in the panel"), ("ANN", "steps as (first line, end line, title, text)"), ("top:18vh", "sticky position of the code panel")],
   tags=["scroll", "code", "sticky", "docs", "js"])

SC("tilted-dashboard-unfold", "Tilted Dashboard Unfold",
   "A product screenshot starts tipped back in steep 3D perspective beneath the hero and flattens, grows and brightens into place as you scroll down.",
   '<div class="w" id="w"><div class="pin"><div class="ht"><small>New</small><h1>Your data, finally clear.</h1><p>Dashboards that build themselves from your events.</p></div><div class="st"><div class="db" id="db"><aside>' + '<i></i>' * 6 + '</aside><main><div class="k">' + '<i></i>' * 3 + '</div><div class="g"><svg viewBox="0 0 300 100" preserveAspectRatio="none"><path d="M0 85 C40 80 60 40 100 50 S160 90 200 55 S260 15 300 20"/><path class="b" d="M0 92 C50 88 80 70 120 74 S190 86 230 68 S280 50 300 48"/></svg></div></main></div><i class="gw"></i></div></div></div><footer class="ft">Unfolded.</footer>',
   ".w{height:260vh}.pin{position:sticky;top:0;height:100vh;overflow:hidden;display:grid;grid-template-rows:auto 1fr;justify-items:center;padding-top:9vh;box-sizing:border-box}.ht{text-align:center;display:grid;gap:10px;justify-items:center;will-change:transform,opacity}"
   ".ht small{font:600 11px " + SANS + ";padding:4px 10px;border-radius:99px;background:#6366f126;color:#a5b4fc}.ht h1{margin:0;font-size:clamp(28px,7vmin,64px);letter-spacing:-.05em;line-height:1}.ht p{margin:0;color:#9a9ab0}.st{perspective:1100px;width:100%;display:grid;justify-items:center;position:relative}"
   ".db{width:min(88vw,900px);aspect-ratio:16/9;margin-top:5vh;border-radius:16px;background:#0e0e17;box-shadow:inset 0 0 0 1px #ffffff1a,0 50px 100px #000c;display:grid;grid-template-columns:18% 1fr;gap:2%;padding:2%;box-sizing:border-box;transform-origin:50% 0;will-change:transform}"
   ".db aside{border-radius:10px;background:#13131e;display:grid;align-content:start;gap:12%;padding:12% 10%}.db aside i{height:6px;border-radius:3px;background:#ffffff16}.db aside i:first-child{background:#818cf888}.db main{display:grid;grid-template-rows:28% 1fr;gap:4%}"
   ".k{display:grid;grid-template-columns:repeat(3,1fr);gap:4%}.k i{border-radius:10px;background:#13131e;box-shadow:inset 0 0 0 1px #ffffff0f}.g{border-radius:10px;background:#13131e;padding:3%}.g svg{width:100%;height:100%}.g path{fill:none;stroke:#818cf8;stroke-width:2.5;vector-effect:non-scaling-stroke}.g .b{stroke:#22d3ee88}"
   ".gw{position:absolute;left:50%;top:30%;width:80vw;height:40vh;margin-left:-40vw;background:radial-gradient(closest-side,#6366f155,transparent);filter:blur(30px);z-index:-1}",
   r'''const w=document.getElementById('w'),db=document.getElementById('db'),ht=document.querySelector('.ht');
function u(){const k=cl(scrollY/(w.offsetHeight-innerHeight)),e=1-Math.pow(1-cl(k*1.4),3);db.style.transform=`rotateX(${(48*(1-e)).toFixed(2)}deg) scale(${(.82+.18*e).toFixed(4)}) translateY(${(-e*12).toFixed(1)}vh)`;db.style.filter=`brightness(${(.55+.45*e).toFixed(3)})`;
 ht.style.opacity=(1-cl(k*2.2)).toFixed(3);ht.style.transform=`translateY(${(-k*60).toFixed(1)}px)`}''' + ON,
   params=[("48deg", "starting tilt"), (".82", "starting scale"), ("260vh", "scroll length of the unfold")],
   tags=["scroll", "3d", "hero", "dashboard", "perspective"])

SECS = ["Overview", "Install", "Configure", "Deploy", "Monitor"]
SC("section-progress-rail", "Section Progress Rail",
   "A sticky side rail lists the page's sections with a filling progress line, a dot that glides to the active label and a ring counting overall progress.",
   '<div class="lay"><nav class="rl"><svg class="rg" viewBox="0 0 40 40"><circle cx="20" cy="20" r="16"/><circle class="v" cx="20" cy="20" r="16" pathLength="100"/></svg><b class="pc">0%</b><ol>' + ''.join(f'<li><a href="#s{i}">{s}</a></li>' for i, s in enumerate(SECS)) + '</ol><i class="tk"><i class="fl"></i></i><i class="dt"></i></nav>'
   '<main>' + ''.join(f'<section id="s{i}"><small>0{i+1}</small><h2>{s}</h2>' + ''.join('<p></p>' for _ in range(4)) + '</section>' for i, s in enumerate(SECS)) + '</main></div>',
   ".lay{display:grid;grid-template-columns:220px 1fr;gap:5vw;padding:0 6vw}.rl{position:sticky;top:12vh;height:fit-content;padding-left:22px}.rg{width:40px;height:40px;transform:rotate(-90deg);fill:none;stroke-width:3}.rg circle{stroke:#ffffff14}.rg .v{stroke:#818cf8;stroke-dasharray:100;stroke-dashoffset:100;stroke-linecap:round}"
   ".pc{position:absolute;left:22px;top:0;width:40px;height:40px;display:grid;place-items:center;font:600 10px " + MONO + "}.rl ol{margin:22px 0 0;padding:0;list-style:none;display:grid;gap:20px}.rl a{font-size:14px;color:#6b6b80;text-decoration:none;transition:color .3s}.rl li.on a{color:#ededf2;font-weight:600}"
   ".tk{position:absolute;left:0;top:62px;bottom:0;width:2px;background:#ffffff12;border-radius:2px}.fl{position:absolute;left:0;top:0;width:100%;height:100%;background:linear-gradient(#818cf8,#22d3ee);transform-origin:top;transform:scaleY(var(--p,0));border-radius:2px}"
   ".dt{position:absolute;left:-4px;top:0;width:10px;height:10px;border-radius:50%;background:#fff;box-shadow:0 0 0 3px #818cf855,0 0 14px #818cf8;transition:transform .4s cubic-bezier(.3,1.3,.5,1)}"
   "main section{min-height:90vh;padding-top:12vh;box-sizing:border-box}main small{font:500 12px " + MONO + ";color:#a5b4fc}main h2{margin:8px 0 24px;font-size:clamp(28px,6vmin,52px);letter-spacing:-.05em}main p{height:12px;margin:0 0 14px;border-radius:6px;background:#ffffff0d}main p:nth-of-type(2){width:85%}main p:nth-of-type(4){width:60%}"
   "@media (max-width:640px){.lay{grid-template-columns:90px 1fr}.rl a{font-size:11px}}",
   r'''const S=[...document.querySelectorAll('main section')],L=[...document.querySelectorAll('.rl li')],fl=document.querySelector('.fl'),dt=document.querySelector('.dt'),v=document.querySelector('.rg .v'),pc=document.querySelector('.pc'),tk=document.querySelector('.tk');
function u(){const tot=cl(scrollY/(document.body.scrollHeight-innerHeight));let k=0;S.forEach((s,i)=>{if(s.getBoundingClientRect().top<innerHeight*.45)k=i});L.forEach((l,i)=>l.classList.toggle('on',i===k));
 const a=L[k].offsetTop+L[k].offsetHeight/2-tk.offsetTop;fl.style.setProperty('--p',(a/tk.offsetHeight).toFixed(4));dt.style.transform=`translateY(${(L[k].offsetTop+L[k].offsetHeight/2-5).toFixed(1)}px)`;
 v.style.strokeDashoffset=(100-tot*100).toFixed(2);pc.textContent=Math.round(tot*100)+'%'}''' + ON,
   params=[("SECS", "section names"), ("top:12vh", "sticky rail position"), ("innerHeight*.45", "line where a section becomes active")],
   tags=["scroll", "navigation", "progress", "sticky", "js"])

ROWS = [("Connect your repo", "Pick a repository and we detect the framework.", "#818cf8"), ("Preview every change", "Each pull request gets a live URL.", "#22d3ee"), ("Ship with confidence", "Checks pass, traffic shifts gradually.", "#f472b6"), ("Watch it run", "Logs, traces and alerts in one view.", "#4ade80")]
SC("connector-path-scroll", "Connector Path Scroll",
   "A glowing path snakes down between alternating feature rows, drawing itself as you scroll and lighting each step's node as the line reaches it.",
   hd("How it works", "Four steps to live") + '<div class="cp" id="cp"><svg class="pa" id="pa" preserveAspectRatio="none"><path class="bg"/><path class="fg" pathLength="1"/></svg>' + ''.join(f'<div class="rw {"r" if i % 2 else ""}" style="--c:{c}"><i class="nd"></i><div class="cd"><em>Step {i+1}</em><h2>{t}</h2><p>{s}</p></div></div>' for i, (t, s, c) in enumerate(ROWS)) + '</div><footer class="ft">Live.</footer>',
   ".cp{position:relative;padding:0 8vw}.pa{position:absolute;inset:0;width:100%;height:100%;overflow:visible;pointer-events:none}.pa path{fill:none;stroke-width:2}.pa .bg{stroke:#ffffff12}.pa .fg{stroke:#818cf8;stroke-dasharray:1;stroke-dashoffset:1;filter:drop-shadow(0 0 6px #818cf8)}"
   ".rw{position:relative;min-height:60vh;display:flex;align-items:center}.rw.r{justify-content:flex-end}.cd{width:min(40vw,360px);padding:24px;border-radius:18px;background:#0e0e17;box-shadow:inset 0 0 0 1px #ffffff12;opacity:.35;transform:translateY(20px);transition:opacity .5s,transform .6s cubic-bezier(.2,.8,.2,1)}"
   ".cd em{font:500 12px " + MONO + ";font-style:normal;color:var(--c)}.cd h2{margin:6px 0;font-size:clamp(20px,4vmin,32px);letter-spacing:-.04em}.cd p{margin:0;color:#9a9ab0}.nd{position:absolute;left:50%;top:50%;width:16px;height:16px;margin:-8px;border-radius:50%;background:#0e0e17;box-shadow:inset 0 0 0 2px #ffffff26;transition:.4s}"
   ".rw.on .nd{background:var(--c);box-shadow:0 0 0 5px color-mix(in srgb,var(--c) 25%,transparent),0 0 20px var(--c)}.rw.on .cd{opacity:1;transform:none;box-shadow:inset 0 0 0 1px color-mix(in srgb,var(--c) 45%,transparent)}",
   r'''const cp=document.getElementById('cp'),sv=document.getElementById('pa'),bg=sv.querySelector('.bg'),fg=sv.querySelector('.fg'),Rw=[...document.querySelectorAll('.rw')];let len=1,ys=[];
function build(){const W=cp.offsetWidth,H=cp.offsetHeight;sv.setAttribute('viewBox',`0 0 ${W} ${H}`);const pts=Rw.map(r=>[W/2,r.offsetTop+r.offsetHeight/2]);let d=`M${W/2} 0`;let py=0;
 pts.forEach(([px,y],i)=>{const sw=(i%2?-1:1)*W*.18,my=(py+y)/2;d+=` C${W/2+sw} ${my} ${W/2+sw} ${my} ${px} ${y}`;py=y});d+=` L${W/2} ${H}`;bg.setAttribute('d',d);fg.setAttribute('d',d);ys=pts.map(p=>p[1]/H)}
function u(){const r=cp.getBoundingClientRect(),k=cl((innerHeight*.55-r.top)/r.height);fg.style.strokeDashoffset=(1-k).toFixed(4);Rw.forEach((w,i)=>w.classList.toggle('on',k>=ys[i]-.005))}
build();addEventListener('resize',build);''' + ON,
   params=[("ROWS", "step titles, text and colours"), ("W*.18", "how far the path swings between rows"), ("innerHeight*.55", "where on screen the line's tip sits")],
   tags=["scroll", "svg", "path", "steps", "js"])
