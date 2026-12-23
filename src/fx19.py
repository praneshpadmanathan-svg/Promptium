# Batch 19: nature, organic and artistic effects in the spirit of award-winning
# portfolio and studio sites: watercolor, ink, paper, wind, water, light, growth.
# 80 effects across all ten categories. All original work: no brands, no external
# libraries, no network requests except Google Fonts (every family used is SIL OFL).
import math, random, json, urllib.parse
from fx1 import fx, FX
from fx3 import shader
from fx5 import css
from fx6 import btn, JS
from fx8 import page

_START = len(FX)


def svg_url(s):
    return 'url("data:image/svg+xml,' + urllib.parse.quote(s) + '")'


GRAIN = svg_url("<svg xmlns='http://www.w3.org/2000/svg' width='240' height='240'><filter id='n'><feTurbulence type='fractalNoise' baseFrequency='.8' numOctaves='3' stitchTiles='stitch'/><feColorMatrix type='saturate' values='0'/></filter><rect width='100%' height='100%' filter='url(#n)'/></svg>")
FIBRE = svg_url("<svg xmlns='http://www.w3.org/2000/svg' width='400' height='400'><filter id='f'><feTurbulence type='fractalNoise' baseFrequency='.012 .09' numOctaves='3' seed='4' stitchTiles='stitch'/><feColorMatrix type='saturate' values='0'/></filter><rect width='100%' height='100%' filter='url(#f)'/></svg>")
PAPER_CSS = (".grain{position:fixed;inset:0;pointer-events:none;background:" + GRAIN + ";opacity:.32;mix-blend-mode:multiply}"
             ".grain::after{content:'';position:absolute;inset:0;background:" + FIBRE + ";opacity:.35;mix-blend-mode:multiply}")
PAPER = '<i class="grain" aria-hidden="true"></i>'

# ---------------------------------------------------------------- canvas engine
CV_HEAD = r'''const c=document.getElementById('c'),x=c.getContext('2d'),R=Math.random,RM=matchMedia('(prefers-reduced-motion: reduce)').matches;
let d=Math.min(devicePixelRatio||1,2),w=0,h=0,T=0,DT=1/60,onsize=()=>{};
const m={x:0,y:0,px:0,py:0,vx:0,vy:0,auto:true,down:false};
function size(){d=Math.min(devicePixelRatio||1,2);w=c.width=Math.round(innerWidth*d);h=c.height=Math.round(innerHeight*d);onsize()}
addEventListener('pointermove',e=>{m.auto=false;m.x=e.clientX*d;m.y=e.clientY*d});
addEventListener('pointerdown',e=>{m.auto=false;m.down=true;m.x=e.clientX*d;m.y=e.clientY*d});
addEventListener('pointerup',()=>m.down=false);
function autoPath(t){if(!m.auto)return;m.x=w/2+Math.sin(t*1.1)*w*.32+Math.sin(t*2.9)*w*.05;m.y=h/2+Math.sin(t*1.7+1)*h*.28}
const clamp=(v,a,b)=>v<a?a:v>b?b:v,lerp=(a,b,k)=>a+(b-a)*k,TAU=Math.PI*2;
function hs(i,j){let n=(Math.imul(i,374761393)+Math.imul(j,668265263))|0;n=Math.imul(n^(n>>>13),1274126177);return((n^(n>>>16))>>>0)/4294967296}
function vn(px,py){const i=Math.floor(px),j=Math.floor(py),fx=px-i,fy=py-j,u=fx*fx*(3-2*fx),v=fy*fy*(3-2*fy),a=hs(i,j),b=hs(i+1,j),e=hs(i,j+1),f=hs(i+1,j+1);return a+(b-a)*u+(e-a)*v+(a-b-e+f)*u*v}
function fb(px,py){return vn(px,py)*.5+vn(px*2.03+5.1,py*2.03+1.7)*.3+vn(px*4.1+9.2,py*4.1+3.3)*.2}
'''

CV_TAIL = r'''
function step(t){T=t;autoPath(t);m.vx=m.x-m.px;m.vy=m.y-m.py;frame();m.px=m.x;m.py=m.y}
function still(){for(let i=0;i<WARM;i++)step(4+i/60)}
addEventListener('resize',()=>{size();if(RM)still()});
size();m.x=m.px=w/2;m.y=m.py=h/2;
if(RM){still();addEventListener('pointermove',()=>requestAnimationFrame(()=>step(T+1/60)))}
else{let l=0;(function L(ms){DT=Math.min(.05,l?(ms-l)/1000:1/60);l=ms;step(ms/1000);requestAnimationFrame(L)})(performance.now())}
'''


def cv(bg, js, html="", style="", warm=1):
    return ('<canvas id="c"></canvas>' + html + '\n<style>html,body{margin:0;height:100%;overflow:hidden;background:' + bg +
            '}canvas{display:block;width:100vw;height:100vh;touch-action:none}' + style + '</style>\n<script>\n' + CV_HEAD + js.strip() +
            CV_TAIL.replace("WARM", str(warm)) + '</script>\n')


def KV(slug, name, cat, summary, tags, params, bg, js, html="", style="", warm=1):
    fx(slug, name, cat, summary, tags, params, cv(bg, js, html, style, warm))


def SH(slug, name, summary, tags, params, body, cat="Shaders"):
    fx(slug, name, cat, summary, ["webgl", "shader"] + tags, params + [("t multiplier", "overall drift speed")], shader(body))


def DOM(slug, name, cat, summary, tags, params, style, html="", js=""):
    fx(slug, name, cat, summary, tags, params, page(style, html, js))


RMJ = "const RM=matchMedia('(prefers-reduced-motion: reduce)').matches;\n"

# ============================================================================ BACKGROUNDS
KV("watercolor-bleed", "Watercolor Bleed", "Backgrounds",
   "Pigment blooms open on cold-press paper one after another, their ragged edges creeping outward and pooling darker at the rim before slowly drying away.",
   ["canvas", "watercolor", "organic", "paper", "art"],
   [("PAL", "pigment colours as RGB triples"), ("1.4 (s)", "time between new blooms"), ("16 (s)", "bloom lifetime"), ("click", "drops a bloom where you press")],
   "#f4efe4", r'''
const PAL=[[38,62,120],[176,58,72],[78,120,66],[198,140,52],[92,60,120],[40,110,128]];let B=[],next=0;
function add(px,py,age){const k=Math.max(.6,Math.min(w,h)/(900*d));B.push({x:px,y:py,R:(70+R()*150)*d*k,c:PAL[R()*PAL.length|0],s:R()*99,a0:T-(age||0)})}
onsize=()=>{B=[];for(let i=0;i<7;i++)add(R()*w,R()*h,R()*9)};
addEventListener('pointerdown',e=>add(e.clientX*d,e.clientY*d));
function poly(b,r,k,age){x.beginPath();for(let i=0;i<=72;i++){const a=i/72*TAU,ca=Math.cos(a),sa=Math.sin(a);
 const n=vn(ca*1.6+b.s,sa*1.6+k*3.1+age*.05)*.55+vn(ca*4.2+b.s*2,sa*4.2+k+age*.03)*.22,rr=r*(.68+n);
 i?x.lineTo(b.x+ca*rr,b.y+sa*rr):x.moveTo(b.x+ca*rr,b.y+sa*rr)}x.closePath()}
function frame(){if(T>next){next=T+1.4;if(B.length<14)add(R()*w,R()*h)}
 x.globalCompositeOperation='source-over';x.fillStyle='#f4efe4';x.fillRect(0,0,w,h);x.globalCompositeOperation='multiply';
 B=B.filter(b=>T-b.a0<16);
 for(const b of B){const age=T-b.a0,r=b.R*(1-Math.exp(-age*.55)),al=Math.min(1,age/1.5)*Math.min(1,(16-age)/4),[cr,cg,cb]=b.c;
  for(let k=0;k<4;k++){poly(b,r*(1-k*.14),k,age);x.fillStyle=`rgba(${cr},${cg},${cb},${.1*al})`;x.fill()}
  poly(b,r,0,age);x.lineWidth=2.4*d;x.strokeStyle=`rgba(${cr*.7|0},${cg*.7|0},${cb*.7|0},${.3*al})`;x.stroke()}
 x.globalCompositeOperation='source-over'}''', PAPER, PAPER_CSS, warm=1)


def ridge(seed, base, amp, n=12, W=1200):
    rnd = random.Random(seed)
    ph = [rnd.uniform(0, 6.28) for _ in range(4)]
    pts = []
    for i in range(n + 1):
        X = W * i / n
        y = base - amp * (0.55 * math.sin(X / W * 6.28 * 1.1 + ph[0]) + 0.3 * math.sin(X / W * 6.28 * 2.7 + ph[1]) + 0.15 * math.sin(X / W * 6.28 * 5.3 + ph[2])) - rnd.uniform(0, amp * .25)
        pts.append((X, y))
    return pts


def smooth_path(pts, bottom, W=1200):
    p = f"M{-20} {bottom} L{pts[0][0]:.0f} {pts[0][1]:.0f} "
    for i in range(1, len(pts)):
        (x0, y0), (x1, y1) = pts[i - 1], pts[i]
        mx = (x0 + x1) / 2
        p += f"C{mx:.0f} {y0:.0f} {mx:.0f} {y1:.0f} {x1:.0f} {y1:.0f} "
    return p + f"L{W + 20} {bottom} Z"


def y_at(pts, X):
    for i in range(1, len(pts)):
        if pts[i][0] >= X:
            (x0, y0), (x1, y1) = pts[i - 1], pts[i]
            t = (X - x0) / (x1 - x0)
            t = t * t * (3 - 2 * t)
            return y0 + (y1 - y0) * t
    return pts[-1][1]


HILLS = [("#cfe0d0", 300, 60), ("#a9cbb4", 360, 70), ("#7fb096", 420, 70), ("#5a9179", 480, 60), ("#3f735f", 540, 50), ("#284f43", 600, 40)]
layers = []
for k, (col, base, amp) in enumerate(HILLS):
    pts = ridge(19 + k * 7, base, amp)
    trees = ""
    if k in (2, 4, 5):
        rnd = random.Random(k)
        for _ in range(7 + k):
            X = rnd.uniform(30, 1170)
            Y = y_at(pts, X) + 6
            s = (0.5 + k * 0.18) * rnd.uniform(.8, 1.2)
            trees += f'<path d="M{X - 12 * s:.0f} {Y:.0f}L{X:.0f} {Y - 50 * s:.0f}L{X + 12 * s:.0f} {Y:.0f}Z"/>'
    layers.append(f'<svg class="ly" style="--k:{k};--d:{9 + k * 2}s" viewBox="0 0 1200 700" preserveAspectRatio="xMidYMax slice"><g fill="{col}"><path d="{smooth_path(pts, 720)}"/>{trees}</g></svg>')
DOM("paper-cutout-valley", "Paper Cutout Valley", "Backgrounds",
    "Six layers of cut paper hills in sage and forest green stack into a valley, each casting a soft shadow, bobbing gently and shifting in parallax with the pointer.",
    ["svg", "paper", "parallax", "illustration", "nature"],
    [("HILLS", "colour, height and roughness of each paper layer"), ("drop-shadow", "the cut-paper shadow"), ("--d", "bobbing period per layer"), ("k*10", "parallax strength")],
    "body{background:linear-gradient(#f6ead7,#f2d9c2 55%,#e9c9b0)}.sun{position:fixed;left:62%;top:14%;width:20vmin;height:20vmin;border-radius:50%;background:#f7b58a;box-shadow:0 6px 16px #0002}"
    ".ly{position:fixed;left:-4%;bottom:-2%;width:108%;height:92%;filter:drop-shadow(0 -6px 9px #1c2e2433);animation:bob var(--d) ease-in-out infinite alternate}"
    ".ly g{transform:translate(var(--px,0),0);transition:transform .6s cubic-bezier(.2,.8,.2,1)}"
    ".cl{position:fixed;height:5vmin;border-radius:5vmin;background:#fbf5ec;box-shadow:0 4px 8px #0001;animation:dr 60s linear infinite}.cl::before{content:'';position:absolute;left:22%;top:-55%;width:42%;height:120%;border-radius:50%;background:inherit}"
    "@keyframes bob{to{transform:translateY(calc(var(--k)*-2px - 4px))}}@keyframes dr{from{transform:translateX(-30vw)}to{transform:translateX(130vw)}}" + PAPER_CSS,
    '<i class="sun"></i><i class="cl" style="top:12%;width:16vmin;animation-delay:-20s"></i><i class="cl" style="top:24%;width:11vmin;animation-delay:-48s;animation-duration:80s"></i>' + ''.join(layers) + PAPER,
    RMJ + r'''const L=[...document.querySelectorAll('.ly g')];let auto=true;function mv(px){L.forEach((g,k)=>g.style.setProperty('--px',(-px*(k+1)*10).toFixed(1)+'px'))}
addEventListener('pointermove',e=>{auto=false;mv(e.clientX/innerWidth-.5)});if(!RM)(function l(t){if(auto){mv(Math.sin(t/2400)*.5);requestAnimationFrame(l)}})(0);''')

KV("tide-line", "Tide Line", "Backgrounds",
   "A top-down shoreline where each swash slides up the sand in a ruffle of foam, leaves a band of darkened wet sand and lace, then drains back to the sea.",
   ["canvas", "ocean", "beach", "aerial", "nature"],
   [("base / reach", "resting waterline and how far each swash climbs"), ("period 7.5s", "time for one swash"), ("lace", "foam density left on the sand")],
   "#e8d5b0", r'''
let N=0,E=[],Wt=[],peb=[],grain;
onsize=()=>{N=Math.ceil(w/(6*d))+2;E=new Float32Array(N);Wt=new Float32Array(N).fill(0);peb=Array.from({length:60},()=>({x:R()*w,y:h*(.45+R()*.55),r:(1.5+R()*4)*d,c:`hsl(${25+R()*20},${15+R()*20}%,${45+R()*30}%)`}));
 grain=document.createElement('canvas');grain.width=256;grain.height=256;const g=grain.getContext('2d');for(let i=0;i<5000;i++){g.fillStyle=`rgba(${R()<.5?90:255},${R()<.5?70:240},${R()<.5?40:210},${R()*.25})`;g.fillRect(R()*256,R()*256,1,1)}};
function edge(i,t){const X=i/N;const cyc=(t/7.5+X*.08)%1,s=cyc<.42?Math.sin(cyc/.42*Math.PI/2):Math.cos((cyc-.42)/.58*Math.PI/2);
 return h*(.3+.17*Math.pow(s,1.3))+(vn(X*6,t*.25)-.5)*h*.07+(vn(X*19,t*.6)-.5)*h*.015}
function frame(){const sx=6*d;
 x.fillStyle='#e8d5b0';x.fillRect(0,0,w,h);x.fillStyle=x.createPattern(grain,'repeat');x.fillRect(0,0,w,h);
 for(const p of peb){x.fillStyle=p.c;x.beginPath();x.ellipse(p.x,p.y,p.r,p.r*.7,p.x,0,TAU);x.fill()}
 for(let i=0;i<N;i++){E[i]=edge(i,T);Wt[i]=Math.max(Wt[i]-h*.0006,E[i])}
 const band=(arr,off)=>{x.beginPath();x.moveTo(0,0);for(let i=0;i<N;i++)x.lineTo(i*sx,arr[i]+off);x.lineTo(w,0);x.closePath()};
 band(Wt,0);x.fillStyle='rgba(120,88,52,.28)';x.fill();band(Wt,-4*d);x.fillStyle='rgba(110,80,48,.12)';x.fill();
 x.fillStyle='rgba(255,255,255,.55)';x.beginPath();for(let i=0;i<N;i+=1)for(let k=0;k<5;k++){const yy=E[i]+(k+1)*7*d;if(yy<Wt[i]&&vn(i*.45,yy*.03/d+T*.1)>.62)x.rect(i*sx+R()*sx,yy,1.6*d,1.6*d)}x.fill();
 band(E,0);const g=x.createLinearGradient(0,0,0,h*.55);g.addColorStop(0,'#1f5c6e');g.addColorStop(.6,'#2f8c96');g.addColorStop(1,'#7cc9c0');x.fillStyle=g;x.globalAlpha=.92;x.fill();x.globalAlpha=1;
 x.lineCap='round';for(let L=0;L<4;L++){x.beginPath();for(let i=0;i<N;i++){const yy=E[i]-L*h*.05-(vn(i*.1,T*.3+L)*h*.02);i?x.lineTo(i*sx,yy):x.moveTo(0,yy)}x.strokeStyle=`rgba(255,255,255,${.1-L*.02})`;x.lineWidth=(2.5-L*.4)*d;x.stroke()}
 for(let L=0;L<3;L++){x.beginPath();for(let i=0;i<N;i++){const yy=E[i]-L*3*d+(vn(i*.3+L*7,T*.8)-.5)*5*d;i?x.lineTo(i*sx,yy):x.moveTo(0,yy)}x.strokeStyle=`rgba(255,255,255,${.85-L*.25})`;x.lineWidth=(5-L*1.3)*d;x.stroke()}}''',
   warm=240)

KV("dune-sea-dusk", "Dune Sea at Dusk", "Backgrounds",
   "Crescent dunes stack toward a low sun, each with a lit face and a sharp shadowed lee, while fine sand streams off the nearest crests in the evening wind.",
   ["canvas", "desert", "parallax", "landscape", "warm"],
   [("LAY", "colour pairs (lit, shadow) and scale for each dune row"), ("speed", "parallax drift of each row"), ("SPRAY", "sand particles blown from the crests")],
   "#f0b48a", r'''
const LAY=[['#e9b48f','#c98a72',.16,.48,3],['#e4a57c','#b8735f',.22,.56,5],['#dc9468','#a65f4c',.3,.66,8],['#d4834f','#8f4b3a',.4,.78,12],['#c9723f','#7a3b2c',.55,.92,18]];let D=[],S=[];
onsize=()=>{D=LAY.map((L,k)=>{const n=4+(4-k);return Array.from({length:n},(_,i)=>({x:(i+R()*.6)/n,H:(.5+R()*.5),W:(.7+R()*.5)}))});S=[]};
function dune(X,base,H,W,lit,sh){x.beginPath();x.moveTo(X-W,base);x.bezierCurveTo(X-W*.5,base,X-W*.28,base-H,X,base-H);x.bezierCurveTo(X+W*.16,base-H*.72,X+W*.42,base,X+W*.85,base);x.closePath();x.fillStyle=lit;x.fill();
 x.beginPath();x.moveTo(X,base-H);x.bezierCurveTo(X+W*.16,base-H*.72,X+W*.42,base,X+W*.85,base);x.lineTo(X+W*.12,base);x.bezierCurveTo(X+W*.08,base-H*.45,X+W*.02,base-H*.82,X,base-H);x.fillStyle=sh;x.fill()}
function frame(){const g=x.createLinearGradient(0,0,0,h*.6);g.addColorStop(0,'#5a4a78');g.addColorStop(.55,'#e98a6e');g.addColorStop(1,'#f7c79a');x.fillStyle=g;x.fillRect(0,0,w,h);
 const sg=x.createRadialGradient(w*.7,h*.42,0,w*.7,h*.42,h*.35);sg.addColorStop(0,'#fff1c9');sg.addColorStop(.12,'#ffd99a');sg.addColorStop(.13,'#ffd99a88');sg.addColorStop(1,'#ffd99a00');x.fillStyle=sg;x.fillRect(0,0,w,h);
 LAY.forEach((L,k)=>{const [lit,sh,sc,by,sp]=L,base=h*by,Hs=h*sc*.55,Ws=w*.32*(sc+.3),off=T*sp*d;
  for(const p of D[k]){const span=w+Ws*2,X=((p.x*span+off)%span+span)%span-Ws;dune(X,base,Hs*p.H,Ws*p.W,lit,sh);
   if(k>=3&&!RM&&R()<.5){S.push({x:X,y:base-Hs*p.H,vx:(1+R()*2)*d,vy:(-.3+R()*.5)*d,l:1,k})}}
  x.fillStyle=lit;x.fillRect(0,base-1,w,h-base+1)});
 S=S.filter(s=>(s.l-=.012)>0);x.fillStyle='#fde3c0';for(const s of S){s.x+=s.vx;s.y+=s.vy;s.vy+=.01*d;x.globalAlpha=s.l*.5;x.fillRect(s.x,s.y,1.4*d,1.4*d)}x.globalAlpha=1;if(S.length>900)S.splice(0,S.length-900)}''')

KV("boreal-morning-fog", "Boreal Morning Fog", "Backgrounds",
   "Ridges of spruce recede into a pale morning, with banks of fog sliding between each row at its own pace and a soft shaft of sunlight from above.",
   ["canvas", "forest", "fog", "atmosphere", "landscape"],
   [("ROWS", "tree colour, size and density per row"), ("fog speed", "drift rate of each fog bank"), ("pointer", "gentle parallax between rows")],
   "#dfe6e6", r'''
const ROWS=[['#b7c6ca',.42,.1,60],['#94aab0',.52,.13,46],['#6f8a8f',.63,.17,34],['#46625f',.76,.22,24],['#22352f',.92,.3,16]];let L=[],F=[];
function spruce(g,X,base,H){g.beginPath();g.moveTo(X,base-H);const n=9;for(let i=1;i<=n;i++){const y=base-H+H*i/n*.92,wd=H*.2*Math.pow(i/n,.9);g.lineTo(X-wd,y);g.lineTo(X-wd*.45,y-H*.035)}g.lineTo(X-H*.02,base);g.lineTo(X+H*.02,base);for(let i=n;i>=1;i--){const y=base-H+H*i/n*.92,wd=H*.2*Math.pow(i/n,.9);g.lineTo(X+wd*.45,y-H*.035);g.lineTo(X+wd,y)}g.closePath();g.fill()}
onsize=()=>{L=ROWS.map(([col,by,sc,gap])=>{const o=document.createElement('canvas');o.width=w*1.1|0;o.height=h;const g=o.getContext('2d');g.fillStyle=col;const base=h*by,Hs=h*sc;
  g.beginPath();g.moveTo(0,h);for(let X=0;X<=o.width;X+=8*d)g.lineTo(X,base-Hs*.12*vn(X*.003/d,by*9));g.lineTo(o.width,h);g.fill();
  for(let X=-20;X<o.width+20;X+=gap*d*(.6+R()*.8))spruce(g,X,base-Hs*.1*vn(X*.003/d,by*9)+4*d,Hs*(.55+R()*.6));return o});
 F=ROWS.map((_,k)=>{const o=document.createElement('canvas'),W=320,H=90;o.width=W;o.height=H;const g=o.getContext('2d'),im=g.createImageData(W,H);
  for(let j=0;j<H;j++)for(let i=0;i<W;i++){const u=i/W,a=fb(u*6+k*13,j/H*2+k)*0.9+0.1*Math.sin(u*TAU),v=Math.sin(j/H*Math.PI);const al=Math.max(0,a-.38)*1.9*v;const o4=(j*W+i)*4;im.data[o4]=im.data[o4+1]=im.data[o4+2]=246;im.data[o4+3]=Math.min(255,al*255)}
  g.putImageData(im,0,0);return o})};
function frame(){const g=x.createLinearGradient(0,0,0,h);g.addColorStop(0,'#e9eef0');g.addColorStop(.6,'#d6dfe0');g.addColorStop(1,'#c9d3d2');x.fillStyle=g;x.fillRect(0,0,w,h);
 const sg=x.createRadialGradient(w*.78,-h*.1,0,w*.78,-h*.1,h*.9);sg.addColorStop(0,'#fff8e6');sg.addColorStop(1,'#fff8e600');x.fillStyle=sg;x.fillRect(0,0,w,h);
 const px=(m.x/w-.5);
 L.forEach((o,k)=>{x.drawImage(o,-w*.05-px*(k+1)*8*d,0);
  const f=F[k],fw=w*1.6,fh=h*(.18+k*.05),fy=h*ROWS[k][1]-fh*.75,off=((T*(6+k*5)*d)%fw);x.globalAlpha=.75-k*.08;
  x.drawImage(f,off-fw,fy,fw,fh);x.drawImage(f,off,fy,fw,fh);x.globalAlpha=1});
 x.save();x.globalCompositeOperation='screen';x.translate(w*.7,0);x.rotate(.38);const bg=x.createLinearGradient(-w*.08,0,w*.08,0);bg.addColorStop(0,'#fff0');bg.addColorStop(.5,`rgba(255,246,220,${.16+.05*Math.sin(T*.3)})`);bg.addColorStop(1,'#fff0');x.fillStyle=bg;x.fillRect(-w*.08,-h*.2,w*.16,h*1.6);x.restore()}''')

RISO_F = ('<svg width="0" height="0" style="position:absolute"><filter id="ink"><feTurbulence type="fractalNoise" baseFrequency=".9" numOctaves="2" seed="3" result="n"/>'
          '<feColorMatrix in="n" type="matrix" values="0 0 0 0 0  0 0 0 0 0  0 0 0 0 0  0 0 0 -2.4 2.05" result="k"/><feComposite in="SourceGraphic" in2="k" operator="in" result="g"/>'
          '<feTurbulence type="fractalNoise" baseFrequency=".035" numOctaves="2" seed="8" result="wv"/><feDisplacementMap in="g" in2="wv" scale="6"/></filter></svg>')
LEAF = "M0 -90 C 55 -60 60 40 0 95 C -60 40 -55 -60 0 -90Z M0 -80 L0 90"
DOM("risograph-bloom", "Risograph Bloom", "Backgrounds",
    "A two-ink risograph print of a sun, leaves and tide lines in fluorescent pink and blue, overprinting where they cross, with speckled ink, soft edges and a gentle misregistration shift.",
    ["svg", "risograph", "print", "grain", "art"],
    [("#ff4fa3 / #1b6fd1", "the two ink colours"), ("feColorMatrix -2.4 2.05", "ink coverage (speckle)"), ("mis keyframes", "registration shift per ink")],
    "body{background:#f3eee2}svg.ly{position:fixed;inset:0;width:100%;height:100%;mix-blend-mode:multiply;filter:url(#ink)}"
    ".pk{animation:mis 6s steps(1) infinite}.bl{animation:mis 6s steps(1) infinite -3s}"
    ".pk .s{animation:spin 80s linear infinite;transform-origin:520px 330px}.sw{animation:sw 9s ease-in-out infinite alternate;transform-box:fill-box;transform-origin:50% 100%}"
    ".tl{animation:tl 12s linear infinite}"
    "@keyframes mis{0%{transform:translate(0,0)}33%{transform:translate(2px,-1px)}66%{transform:translate(-1px,2px)}}@keyframes spin{to{transform:rotate(1turn)}}"
    "@keyframes sw{to{transform:rotate(7deg)}}@keyframes tl{to{transform:translateX(-200px)}}" + PAPER_CSS,
    RISO_F +
    '<svg class="ly pk" viewBox="0 0 1000 700" preserveAspectRatio="xMidYMid slice"><g fill="#ff4fa3"><g class="s"><circle cx="520" cy="330" r="170"/>'
    + ''.join(f'<rect x="512" y="110" width="16" height="44" rx="8" transform="rotate({a} 520 330)"/>' for a in range(0, 360, 30)) +
    '</g><g class="sw"><path transform="translate(300 470) rotate(-20) scale(1.6)" d="' + LEAF + '" stroke="#f3eee2" stroke-width="5"/></g>'
    '<circle cx="830" cy="560" r="40"/><circle cx="160" cy="160" r="22"/></g></svg>'
    '<svg class="ly bl" viewBox="0 0 1000 700" preserveAspectRatio="xMidYMid slice"><g fill="#1b6fd1"><g class="sw" style="animation-delay:-4s"><path transform="translate(720 450) rotate(25) scale(1.9)" d="' + LEAF + '" stroke="#f3eee2" stroke-width="4"/></g>'
    '<g class="tl" fill="none" stroke="#1b6fd1" stroke-width="16" stroke-linecap="round">'
    + ''.join(f'<path d="M-200 {560 + i * 36} ' + ' '.join(f'q 50 -26 100 0 t 100 0' for _ in range(7)) + '"/>' for i in range(4)) +
    '</g><circle cx="440" cy="250" r="90" opacity=".85"/></g></svg>' + PAPER)

KV("halftone-sunset", "Halftone Sunset", "Backgrounds",
   "A sunset over the sea printed in two rotated halftone screens, orange and magenta overprinting on cream stock, with the sun's glitter path shimmering in the dots.",
   ["canvas", "halftone", "print", "sunset", "retro"],
   [("S", "screen pitch in px"), ("15deg / 75deg", "screen angles of the two inks"), ("scene()", "the tone map: sky, sun, sea")],
   "#f5ecd9", r'''
const S=11;
function scene(u,v){const hz=.58;if(v<hz){const dy=(hz-v)/hz,ds=Math.hypot(u-.62,v-.42);return [.25+.55*dy+.6*Math.exp(-ds*ds*40),.15+.35*(1-dy)+.5*Math.exp(-ds*ds*25)]}
 const dv=v-hz,col=Math.exp(-Math.pow((u-.62)/(.05+dv*.6),2)),gl=Math.max(0,Math.sin(u*80+Math.sin(v*90-T*1.5)*2+T)*.5+.5);
 return [.75-dv*.6+col*gl*.6,.55+dv*.4-col*gl*.4]}
function screen(ang,ch,color){const ca=Math.cos(ang),sa=Math.sin(ang),s=S*d,n=Math.ceil(Math.hypot(w,h)/s/2)+1;x.beginPath();
 for(let i=-n;i<=n;i++)for(let j=-n;j<=n;j++){const px=w/2+(i*ca-j*sa)*s,py=h/2+(i*sa+j*ca)*s;if(px<-s||py<-s||px>w+s||py>h+s)continue;
  const val=clamp(scene(px/w,py/h)[ch],0,1),r=s*.62*Math.sqrt(val);if(r<.3)continue;x.moveTo(px+r,py);x.arc(px,py,r,0,TAU)}
 x.fillStyle=color;x.fill()}
function frame(){x.globalCompositeOperation='source-over';x.fillStyle='#f5ecd9';x.fillRect(0,0,w,h);x.globalCompositeOperation='multiply';
 screen(.2618,0,'#f28c38');screen(1.309,1,'#d6407a');x.globalCompositeOperation='source-over'}''', PAPER, PAPER_CSS)

KV("ink-wash-mountains", "Ink Wash Mountains", "Backgrounds",
   "Sumi-e mountains in graded ink washes rise out of drifting mist on rice paper, while a few distant birds cross the sky and a small vermilion seal marks the corner.",
   ["canvas", "ink", "sumi-e", "landscape", "calm"],
   [("RANGES", "base height, peak height and ink darkness per range"), ("mist", "number and speed of mist banks"), ("birds", "flock size")],
   "#efe9dc", r'''
const RANGES=[[.5,.22,.25],[.62,.28,.45],[.74,.3,.7],[.9,.26,.92]];let M=[],mist=[],birds=[];
function ridgeY(X,k){let y=0,a=1,f=.0022/d;for(let o=0;o<5;o++){y+=a*(1-Math.abs(vn(X*f+k*31,k*7+o)*2-1));a*=.5;f*=2.1}return y/1.9}
onsize=()=>{M=RANGES.map(([by,hh,ink],k)=>{const o=document.createElement('canvas');o.width=w;o.height=h;const g=o.getContext('2d'),base=h*by,H=h*hh;
  g.beginPath();g.moveTo(0,h);let top=h;for(let X=0;X<=w;X+=3*d){const y=base-H*Math.pow(ridgeY(X,k),1.6);top=Math.min(top,y);g.lineTo(X,y)}g.lineTo(w,h);g.closePath();
  const gr=g.createLinearGradient(0,top,0,base+h*.05);gr.addColorStop(0,`rgba(28,30,34,${ink})`);gr.addColorStop(.55,`rgba(40,42,46,${ink*.45})`);gr.addColorStop(1,'rgba(40,42,46,0)');g.fillStyle=gr;g.fill();
  g.beginPath();for(let X=0;X<=w;X+=3*d){const y=base-H*Math.pow(ridgeY(X,k),1.6);X?g.lineTo(X,y):g.moveTo(X,y)}g.strokeStyle=`rgba(20,22,24,${ink*.5})`;g.lineWidth=1.2*d;g.stroke();return o});
 mist=Array.from({length:9},(_,i)=>({x:R()*w,y:h*(.45+i*.055),rw:w*(.25+R()*.3),rh:h*(.04+R()*.04),s:(4+R()*8)*d,k:Math.min(3,i/2|0)}));
 birds=Array.from({length:5},(_,i)=>({x:w*(.2+i*.04),y:h*(.22+R()*.08),ph:R()*6}))};
function frame(){x.fillStyle='#efe9dc';x.fillRect(0,0,w,h);const sg=x.createRadialGradient(w*.3,h*.26,0,w*.3,h*.26,h*.12);sg.addColorStop(0,'rgba(240,226,200,.9)');sg.addColorStop(1,'rgba(240,226,200,0)');x.fillStyle=sg;x.fillRect(0,0,w,h);
 M.forEach((o,k)=>{x.drawImage(o,0,0);for(const s of mist){if(s.k!==k)continue;s.x+=s.s*DT;if(s.x-s.rw>w)s.x=-s.rw;const g=x.createRadialGradient(s.x,s.y,0,s.x,s.y,s.rw);g.addColorStop(0,'rgba(239,233,220,.85)');g.addColorStop(1,'rgba(239,233,220,0)');x.save();x.translate(s.x,s.y);x.scale(1,s.rh/s.rw);x.translate(-s.x,-s.y);x.fillStyle=g;x.fillRect(s.x-s.rw,s.y-s.rw,s.rw*2,s.rw*2);x.restore()}});
 x.strokeStyle='rgba(30,30,32,.75)';x.lineWidth=1.3*d;x.lineCap='round';for(const b of birds){b.x+=6*d*DT;if(b.x>w*1.1)b.x=-w*.1;const f=Math.sin(T*5+b.ph)*4*d,s=6*d;x.beginPath();x.moveTo(b.x-s,b.y-f);x.quadraticCurveTo(b.x-s*.4,b.y-f*.3-2*d,b.x,b.y);x.quadraticCurveTo(b.x+s*.4,b.y-f*.3-2*d,b.x+s,b.y-f);x.stroke()}
 const s=Math.min(w,h)*.05,sx=w-s*2.2,sy=h-s*2.4;x.fillStyle='rgba(178,42,32,.85)';x.fillRect(sx,sy,s,s*1.25);x.strokeStyle='#efe9dc';x.lineWidth=2*d;x.strokeRect(sx+s*.18,sy+s*.18,s*.64,s*.89);x.beginPath();x.moveTo(sx+s*.5,sy+s*.3);x.lineTo(sx+s*.5,sy+s*.95);x.moveTo(sx+s*.3,sy+s*.6);x.lineTo(sx+s*.7,sy+s*.6);x.stroke()}''',
   PAPER, PAPER_CSS)

# ============================================================================ SHADERS
SH("suminagashi-rings", "Suminagashi Rings",
   "Floating-ink marbling: concentric rings of indigo and rust drift on still water, slowly pulled into swirls and ripples by a current you cannot see.",
   ["ink", "marbling", "organic", "art"],
   [("rings*7.", "ring density"), ("vec3(.12,.16,.3) / vec3(.62,.24,.17)", "the two ink colours"), ("q*.9", "strength of the current")],
r"""
vec2 p=uv*1.2;vec2 q=vec2(fbm(p*1.3+vec2(0.,t*.03)),fbm(p*1.3+vec2(5.2,1.3)-t*.025));p+=(q-.5)*.9;
float a=.35*sin(t*.07);p=mat2(cos(a),-sin(a),sin(a),cos(a))*p;
vec2 c1=vec2(-.35,.15),c2=vec2(.45,-.2);float d1=length(p-c1),d2=length(p-c2)*1.1;float rings=min(d1,d2);
float band=fract(rings*7.-t*.05);float fade=smoothstep(2.2,.2,rings);
float ink=smoothstep(.0,.08,band)*smoothstep(.55,.42,band)*fade;float ink2=smoothstep(.6,.66,band)*smoothstep(.82,.74,band)*fade;
vec3 paper=vec3(.95,.92,.86)*(.95+.05*n(uv*180.));vec3 indigo=vec3(.12,.16,.3),rust=vec3(.62,.24,.17);
col=paper;col=mix(col,indigo,ink*.85);float sel=step(d2,d1);col=mix(col,mix(indigo*.7,rust,sel),ink2*.6);
col*=.97+.03*n(uv*500.);
""")

SH("koi-pond", "Koi Pond",
   "Looking down into a still pond: orange and white koi glide over a pebbled floor while raindrop rings spread, refract the fish and catch the light, beside floating lily pads.",
   ["water", "ripples", "fish", "nature"],
   [("drop loop (4)", "how many raindrop rings at once"), ("koi loop (3)", "number of fish and their paths"), ("pad positions", "lily pad layout")],
r"""
vec2 p=uv;float wv=0.;vec2 g=vec2(0.);
for(int i=0;i<4;i++){float fi=float(i);float per=5.+fi*1.3;float tt=mod(t+fi*2.1,per);float id=floor((t+fi*2.1)/per);
 vec2 c=vec2(h(vec2(id,fi))*2.4-1.2,h(vec2(fi,id+3.))*1.6-.8);float dd=length(p-c);
 float ring=sin(dd*40.-tt*9.)*exp(-dd*2.5)*exp(-tt*.5)*smoothstep(tt*.9+.05,tt*.9-.3,dd);wv+=ring;g+=(p-c)/(dd+1e-3)*ring;}
vec2 rp=p+g*.012;float fl=fbm(rp*3.);vec3 bed=mix(vec3(.04,.13,.14),vec3(.13,.27,.24),fl);
float peb=n(rp*9.);bed=mix(bed,vec3(.2,.3,.26),smoothstep(.6,.75,peb)*.6);
vec3 k=vec3(0.);float km=0.;float ks=0.;
for(int j=0;j<3;j++){float fj=float(j);float sp=.16+fj*.05;float ang=t*sp+fj*2.1;float ax=.55+fj*.18,ay=.35+fj*.08;
 vec2 kc=vec2(cos(ang)*ax,sin(ang*1.3)*ay);vec2 dir=normalize(vec2(-sin(ang)*ax,cos(ang*1.3)*1.3*ay)+1e-4);
 vec2 rel=rp-kc;vec2 loc=vec2(dot(rel,dir),dot(rel,vec2(-dir.y,dir.x)));loc.y+=sin(loc.x*9.-t*6.)*.025*smoothstep(0.,-.25,loc.x);
 float body=length(loc*vec2(1.,2.6))-.12;float tail=length((loc-vec2(-.17,0.))*vec2(1.6,1.1))-.05;float fin=length((loc-vec2(.02,0.))*vec2(2.6,.9))-.07;
 float sdf=min(min(body,tail),fin+.02);float mask=smoothstep(.008,-.008,sdf);
 vec2 sl=loc+vec2(.03,.04);float sh=smoothstep(.06,-.04,length(sl*vec2(1.,2.6))-.12);ks=max(ks,sh);
 float pv=n(loc*16.+fj*7.);vec3 kcol=mix(vec3(.96,.42,.12),vec3(.97,.95,.9),step(.55,pv));if(j==1)kcol=mix(vec3(.97,.94,.88),vec3(.9,.25,.1),step(.6,pv));if(j==2)kcol=mix(vec3(.98,.72,.2),vec3(.15,.12,.1),step(.68,pv));
 kcol*=.8+.25*smoothstep(.1,-.1,loc.y*3.);k=mix(k,kcol,mask);km=max(km,mask);}
col=bed*(1.-ks*.35);col=mix(col,k,km*.92);
col=mix(col,vec3(.55,.7,.75),.07+.08*wv);col+=vec3(.9,.97,1.)*pow(max(0.,g.x*.6+g.y*.4),2.)*.8;
for(int q=0;q<3;q++){float fq=float(q);vec2 pc=vec2(.95-fq*.9,.5-fq*.55+sin(t*.3+fq)*.01);vec2 pq=p-pc;float pr=length(pq);float pa=atan(pq.y,pq.x);
 float sz=.2-fq*.03;float cut=step(.22,abs(mod(pa-.6-fq+3.1416,6.2832)-3.1416));float pad=smoothstep(sz,sz-.01,pr)*cut;
 vec3 pcol=vec3(.16,.34,.17)*(.85+.15*sin(pa*14.))*(.8+.4*pr/sz);pcol=mix(pcol,vec3(.1,.22,.1),smoothstep(sz-.025,sz-.01,pr));col=mix(col*(1.-.35*smoothstep(sz+.04,sz,length(pq-vec2(.02,-.02)))),pcol,pad);}
""")

SH("bioluminescent-surf", "Bioluminescent Surf",
   "A night beach where every breaking wave lights up in electric cyan plankton, the glow racing along the crest and washing up the dark sand under a field of stars.",
   ["ocean", "night", "glow", "nature"],
   [("hz", "horizon height"), ("vec3(.05,.75,.95)", "plankton glow colour"), ("pow(…,18.)", "crest sharpness")],
r"""
float hz=.35;vec3 sky=mix(vec3(.01,.02,.05),vec3(.03,.05,.12),smoothstep(1.,hz,uv.y));col=sky;
vec2 sg=floor(uv*90.);float st=h(sg);col+=vec3(.8,.9,1.)*smoothstep(.994,1.,st)*smoothstep(hz,hz+.3,uv.y)*(.6+.4*sin(t*1.5+st*50.));
if(uv.y<hz){float z=1./(hz-uv.y+.05);vec2 sp=vec2(uv.x*z*.6,z);
 float shore=-.55+.06*sin(uv.x*2.3+t*.4)+.04*n(vec2(uv.x*3.,t*.2));
 float ph=z*1.8+fbm(sp*vec2(.8,.25))*1.2-t*.6;float cr=pow(.5+.5*sin(ph),18.);float near=smoothstep(hz,shore,uv.y);
 vec3 water=mix(vec3(.005,.015,.035),vec3(.01,.04,.07),near);float foam=cr*(.2+1.6*near*near);
 vec2 cell=floor(sp*vec2(40.,12.));float spark=smoothstep(.975,1.,h(cell))*(.5+.5*sin(t*2.+h(cell+3.)*40.))*cr*near;
 col=water+vec3(.05,.75,.95)*foam+vec3(.6,1.,1.)*spark*.7+vec3(.03,.06,.1)*fbm(sp*vec2(1.,.4)+t*.05)*.5;
 if(uv.y<shore){float wet=smoothstep(shore-.3,shore,uv.y);vec3 sand=vec3(.035,.032,.03)+vec3(.02)*n(uv*60.);
  float wash=pow(.5+.5*sin(t*.6+uv.x*1.5),6.);col=sand+vec3(.05,.5,.6)*wash*.5*wet;
  col+=vec3(.05,.65,.85)*smoothstep(.025,.0,abs(uv.y-shore+wash*.08))*.9*wash;}}
""")

SH("open-ocean-swell", "Open Ocean Swell",
   "A low view across open ocean at golden hour: long swells roll toward you under a warm sky, their faces catching the sunset while a glitter path runs out to the sun.",
   ["ocean", "sunset", "landscape", "water"],
   [("hz", "horizon height"), ("sun", "sun position"), ("swell terms", "wavelengths and amplitudes of the three swells")],
r"""
float hz=.12;vec2 sun=vec2(.35,hz+.2);float sd=length(uv-sun);
vec3 sky=mix(vec3(.99,.72,.5),vec3(.3,.4,.62),smoothstep(hz,1.1,uv.y));sky+=vec3(1.,.72,.42)*exp(-sd*4.)*.45+vec3(1.,.93,.75)*smoothstep(.065,.055,sd);
sky=mix(sky,vec3(1.,.8,.68),smoothstep(.55,.8,fbm(vec2(uv.x*1.4+t*.01,uv.y*5.)))*smoothstep(hz+.05,.7,uv.y)*.45);col=sky;
if(uv.y<hz){float z=.6/(hz-uv.y);vec2 P=vec2(uv.x*z,z+t*.7);float e=.03;
 vec2 Q=P;float h0=sin(Q.y*1.1+Q.x*.3)*.5+sin(Q.y*2.3-Q.x*.9+t*.4)*.25+n(Q*vec2(1.3,.9))*.45;
 Q=P+vec2(e,0.);float hx=sin(Q.y*1.1+Q.x*.3)*.5+sin(Q.y*2.3-Q.x*.9+t*.4)*.25+n(Q*vec2(1.3,.9))*.45;
 Q=P+vec2(0.,e);float hy=sin(Q.y*1.1+Q.x*.3)*.5+sin(Q.y*2.3-Q.x*.9+t*.4)*.25+n(Q*vec2(1.3,.9))*.45;
 float fade=exp(-z*.08);float slope=(hy-h0)/e*fade,sx=(hx-h0)/e*fade;
 float fr=clamp(.35+slope*.3,0.,1.);vec3 wc=mix(vec3(.03,.11,.18),vec3(.1,.3,.36),clamp(h0*.5+.4,0.,1.)*fade);
 col=mix(wc,vec3(.95,.68,.5),fr*.75);
 float gl=exp(-abs(uv.x-sun.x+sx*.02)*(5.+z*.4))*pow(clamp(.5+.5*sin(P.x*6.+h0*5.)+slope*.25,0.,1.),6.);col+=vec3(1.,.82,.56)*gl;
 col=mix(col,sky*.95,exp(-(hz-uv.y)*12.)*.7);}
""")

SH("watercolor-wash", "Watercolor Wash",
   "Layered washes of ultramarine, rose and ochre spread and recede across textured paper, darkening at their drying edges and granulating where the pigment settles.",
   ["watercolor", "paper", "organic", "art"],
   [("c1 / c2 / c3", "pigment colours"), ("smoothstep thresholds", "how much of the sheet each wash covers"), ("uv*220.", "paper grain scale")],
r"""
vec2 p=uv*.9;vec2 w1=vec2(fbm(p*1.2+t*.02),fbm(p*1.2+vec2(3.1,7.)-t*.015));
float f1=fbm(p*1.4+w1*1.5+vec2(t*.01,0.)),f2=fbm(p*1.1-w1*1.2+vec2(4.,-t*.012)),f3=fbm(p*.9+w1*.8+vec2(-2.,t*.008)+vec2(0.,uv.y*.6));
vec3 paper=vec3(.97,.95,.9);float gr=n(uv*220.)*.5+n(uv*90.)*.5;
vec3 c1=vec3(.25,.42,.68),c2=vec3(.86,.45,.42),c3=vec3(.92,.74,.38);
float a1=smoothstep(.45,.5,f1),e1=a1-smoothstep(.5,.6,f1),a2=smoothstep(.52,.56,f2),e2=a2-smoothstep(.56,.66,f2),a3=smoothstep(.5,.55,f3),e3=a3-smoothstep(.55,.64,f3);
col=paper;col*=mix(vec3(1.),mix(vec3(1.),c3,.5+.25*gr),a3*.8);col*=mix(vec3(1.),c3*.85,e3*.5);
col*=mix(vec3(1.),mix(vec3(1.),c1,.55+.25*gr),a1);col*=mix(vec3(1.),c1*.8+.1,e1*.6);
col*=mix(vec3(1.),mix(vec3(1.),c2,.5+.25*gr),a2);col*=mix(vec3(1.),c2*.8+.1,e2*.6);
col*=.95+.05*n(uv*420.);
""")

SH("agate-slice", "Agate Slice",
   "A polished agate slab with wavering bands of rose, honey and smoke circling a sparkling quartz core, the bands slowly creeping outward and a soft sheen following the pointer.",
   ["mineral", "bands", "organic", "interactive"],
   [("rr*14.", "band count"), ("pal()", "band colours"), ("core", "size of the crystal centre")],
r"""
vec2 p=uv;float rr=length(p*vec2(1.,1.15))+fbm(p*2.5+t*.02)*.35;float bands=rr*14.+fbm(p*6.)*1.5-t*.15;float b=fract(bands);float id=floor(bands);
vec3 c=pal(id*.13+.55,vec3(.55,.45,.5),vec3(.35,.3,.3),vec3(1.),vec3(.0,.15,.25));float line=smoothstep(.0,.06,b)*smoothstep(1.,.88,b);
col=mix(c*.55,c,line)+vec3(1.)*smoothstep(.96,1.,b)*.22;
float core=smoothstep(.34,.22,rr);float crys=pow(n(p*70.),3.)+pow(n(p*140.+7.),6.);col=mix(col,vec3(.9,.93,.98)*(.55+.7*crys),core);
col=mix(col,vec3(.36,.3,.28)*(.7+.3*n(p*30.)),smoothstep(1.,1.06,rr));
vec2 mp=(m-.5)*2.*r/min(r.x,r.y);col+=vec3(1.)*pow(max(0.,1.-length(uv-mp*.7)*.9),5.)*.25;
col=mix(col,vec3(.06,.055,.06)+.02*n(uv*40.),smoothstep(1.1,1.14,rr));
""")

SH("dappled-canopy", "Dappled Canopy Light",
   "Afternoon sun falls through a canopy onto mossy ground and stones, the bright coins of light swaying and blurring as the leaves overhead move in the breeze.",
   ["light", "forest", "calm", "nature"],
   [("sway", "wind motion of the canopy"), ("q*6.", "size of the light spots"), ("vec3(1.,.92,.68)", "sunlight colour")],
r"""
vec2 sway=vec2(sin(t*.7)*.04+sin(t*1.9)*.015,cos(t*.5)*.02);float lv=fbm(uv*3.+sway*3.+vec2(t*.05,0.));
float holes=smoothstep(.56,.64,fbm(uv*4.5+sway*6.+vec2(0.,t*.03)));
vec2 q=(uv+sway*2.)*6.;vec2 i=floor(q),f=fract(q);float spot=0.;
for(int y=-1;y<=1;y++)for(int x=-1;x<=1;x++){vec2 o=vec2(x,y);vec2 rnd=vec2(h(i+o),h(i+o+11.));float on=step(.45,h(i+o+5.));
 vec2 cp=o+.5+.35*sin(t*.6+rnd*6.28)-f;float rad=.16+.15*rnd.x;spot+=on*smoothstep(rad,rad-.09,length(cp*vec2(1.,1.25)));}
vec3 gnd=mix(vec3(.15,.19,.09),vec3(.26,.29,.14),fbm(uv*8.));gnd=mix(gnd,vec3(.34,.32,.28)*(.8+.3*n(uv*20.)),smoothstep(.56,.6,n(uv*4.+3.))*.8);
float light=clamp(spot*.85+holes*.35,0.,1.);col=gnd*(.42+1.5*light*vec3(1.,.92,.68));col*=.85+.15*lv;col+=vec3(.05,.04,0.)*light;
col*=1.-.35*length(uv)*.4;
""")

SH("glacier-ice", "Glacier Ice",
   "Peering into a block of glacier ice: layers of fine fractures at different depths shift in parallax with the pointer, over deep blue cold light and trapped air bubbles.",
   ["ice", "parallax", "crystal", "interactive"],
   [("layer loop (4)", "number of crack layers"), ("uv*(2.+fl*1.3)", "crack scale per depth"), ("mp", "pointer parallax amount")],
r"""
vec2 mp=(m-.5)*.3;vec3 acc=vec3(0.);
for(int L=0;L<4;L++){float fl=float(L);vec2 q=uv*(2.+fl*1.3)+mp*(1.+fl)+fl*7.3+vec2(0.,t*.01*(fl+1.));vec2 i=floor(q),f=fract(q);float d1=8.,d2=8.;
 for(int y=-1;y<=1;y++)for(int x=-1;x<=1;x++){vec2 o=vec2(x,y);vec2 pp=o+vec2(h(i+o),h(i+o+3.7))-f;float dd=dot(pp,pp);if(dd<d1){d2=d1;d1=dd;}else if(dd<d2)d2=dd;}
 float edge=smoothstep(.05,.0,sqrt(d2)-sqrt(d1));acc+=vec3(.75,.9,1.)*edge*(.5/(1.+fl*.9));}
vec3 deep=mix(vec3(.02,.12,.25),vec3(.1,.45,.65),smoothstep(-1.,1.,uv.y+fbm(uv*2.)*.6));col=deep+acc*.6;
vec2 bq=uv*14.+mp*2.;vec2 bi=floor(bq);vec2 bf=fract(bq)-.5;float br=.06+.1*h(bi+2.);col+=vec3(.8,.95,1.)*step(.9,h(bi))*smoothstep(br,br-.03,length(bf))*.35;
col+=vec3(.4,.7,.9)*pow(max(0.,1.-abs(uv.x+uv.y*.4-.3+sin(t*.1)*.2)),6.)*.25;
""")

# ============================================================================ PARTICLES (1-4)
KV("cherry-blossom-drift", "Cherry Blossom Drift", "Particles",
   "Notched cherry petals tumble in three dimensions from a flowering branch through a dusky pink sky, riding slow gusts and swirling away from the pointer.",
   ["canvas", "petals", "spring", "nature", "interactive"],
   [("N", "number of petals (default 150)"), ("gust", "wind strength over time"), ("hue 335-355", "petal colour range"), ("pointer", "petals swirl around it")],
   "#f6dfe4", r'''
const N=150;let P=[],br;
function sp(p,top){p.z=.35+R()*.65;p.x=top?R()*w*1.2-w*.1:R()*w;p.y=top?-20*d:R()*h;p.s=(5+p.z*7)*d;p.vx=0;p.vy=(.4+p.z*.8)*d;p.rot=R()*6;p.vr=(R()-.5)*.04;p.fl=R()*6;p.vf=.02+R()*.05;p.hu=335+R()*20;p.l=84+R()*10}
function petal(){x.beginPath();x.moveTo(0,1);x.bezierCurveTo(.95,.55,.85,-.6,.26,-1);x.lineTo(0,-.76);x.lineTo(-.26,-1);x.bezierCurveTo(-.85,-.6,-.95,.55,0,1);x.closePath()}
function branch(g,X,Y,a,len,wd,dp){const X2=X+Math.cos(a)*len,Y2=Y+Math.sin(a)*len;g.strokeStyle='#3d2a2e';g.lineWidth=wd;g.lineCap='round';g.beginPath();g.moveTo(X,Y);g.quadraticCurveTo((X+X2)/2+(R()-.5)*len*.3,(Y+Y2)/2+(R()-.5)*len*.3,X2,Y2);g.stroke();
 if(dp<=0||len<8*d){for(let k=0;k<3;k++){const fx=X2+(R()-.5)*14*d,fy=Y2+(R()-.5)*14*d,r=(4+R()*3)*d;g.fillStyle=`hsl(${340+R()*12},70%,${82+R()*8}%)`;for(let q=0;q<5;q++){const qa=q/5*TAU;g.beginPath();g.arc(fx+Math.cos(qa)*r*.7,fy+Math.sin(qa)*r*.7,r*.62,0,TAU);g.fill()}g.fillStyle='#d9667e';g.beginPath();g.arc(fx,fy,r*.3,0,TAU);g.fill()}return}
 const n=2+(R()<.4);for(let i=0;i<n;i++)branch(g,X2,Y2,a+(R()-.5)*1.1,len*(.62+R()*.2),wd*.65,dp-1)}
onsize=()=>{P=Array.from({length:N},()=>{const p={};sp(p,false);return p});br=document.createElement('canvas');br.width=w;br.height=h;const g=br.getContext('2d');branch(g,-10*d,h*.12,.35,Math.min(w,h)*.22,10*d,5);branch(g,-10*d,h*.02,.15,Math.min(w,h)*.16,7*d,4)};
function frame(){const g=x.createLinearGradient(0,0,0,h);g.addColorStop(0,'#c9c6e0');g.addColorStop(.55,'#f2d4dc');g.addColorStop(1,'#fbe9df');x.fillStyle=g;x.fillRect(0,0,w,h);x.drawImage(br,0,0);
 const gust=(Math.sin(T*.23)*.6+Math.sin(T*.61+1)*.4)*1.2*d+.5*d;
 for(const p of P){const dx=p.x-m.x,dy=p.y-m.y,dd=Math.hypot(dx,dy)+1,inf=Math.max(0,1-dd/(160*d));p.vx+=(-dy/dd*1.6+dx/dd*.6)*inf*d*.6;p.vx*=.95;
  p.x+=(gust+Math.sin(T*1.3+p.fl)*.4*d)*p.z+p.vx;p.y+=p.vy+(dx/dd*0+dy/dd*.8)*inf*d;p.rot+=p.vr;p.fl+=p.vf;if(p.y>h+20*d||p.x>w+40*d||p.x<-60*d)sp(p,true);
  x.save();x.translate(p.x,p.y);x.rotate(p.rot);x.scale(p.s*Math.cos(p.fl),p.s*(.75+.25*Math.sin(p.fl*.7)));x.globalAlpha=.55+p.z*.45;petal();x.fillStyle=`hsl(${p.hu},75%,${p.l}%)`;x.fill();
  x.beginPath();x.ellipse(0,.55,.22,.4,0,0,TAU);x.fillStyle=`hsla(${p.hu},70%,70%,.5)`;x.fill();x.restore()}x.globalAlpha=1}''', warm=90)

KV("meadow-in-the-wind", "Meadow in the Wind", "Particles",
   "Thousands of grass blades and wildflowers lean as gusts roll across a golden-hour meadow in visible waves, parting softly around the pointer.",
   ["canvas", "grass", "wind", "nature", "interactive"],
   [("density", "blades per pixel of width"), ("gust field", "speed and scale of the travelling wind waves"), ("flower chance", "share of blades topped with a flower")],
   "#f2c98d", r'''
let G=[];
onsize=()=>{G=[];const n=Math.min(2600,innerWidth*2.2|0);for(let i=0;i<n;i++){const z=Math.pow(R(),.7);const by=h*(.55+z*.47);G.push({x:R()*w*1.06-w*.03,y:by,z,H:(18+z*80)*d*(.7+R()*.6),W:(1+z*2.6)*d,c:`hsl(${70+R()*40},${35+R()*25}%,${18+z*24+R()*10}%)`,ph:R()*6,f:R()<.06?(R()<.5?'#fff6e6':'#e2553f'):0,bend:0})}G.sort((a,b)=>a.y-b.y)};
function frame(){const g=x.createLinearGradient(0,0,0,h*.62);g.addColorStop(0,'#8fb3d9');g.addColorStop(.6,'#f6d7a3');g.addColorStop(1,'#f2b77a');x.fillStyle=g;x.fillRect(0,0,w,h);
 x.fillStyle='#7a8a64';x.beginPath();x.moveTo(0,h*.58);for(let X=0;X<=w;X+=12*d)x.lineTo(X,h*.56-vn(X*.004/d,1)*h*.08);x.lineTo(w,h);x.lineTo(0,h);x.fill();
 x.fillStyle='#b5a46a';x.fillRect(0,h*.6,w,h*.4);
 for(const b of G){const wind=(vn(b.x*.0018/d-T*.5,b.z*3)-.45)*1.5+Math.sin(T*1.7+b.ph)*.12;const dx=b.x-m.x,dy=b.y-b.H*.5-m.y,dd=Math.hypot(dx,dy),pu=Math.max(0,1-dd/(130*d))*Math.sign(dx)*1.1;
  b.bend+=(wind*(.5+b.z*.6)+pu-b.bend)*.12;const a=clamp(b.bend,-1.3,1.3),tx=b.x+Math.sin(a)*b.H,ty=b.y-Math.cos(a)*b.H,cx=b.x+Math.sin(a)*b.H*.3,cy=b.y-b.H*.62;
  x.beginPath();x.moveTo(b.x-b.W,b.y);x.quadraticCurveTo(cx-b.W*.4,cy,tx,ty);x.quadraticCurveTo(cx+b.W*.4,cy,b.x+b.W,b.y);x.fillStyle=b.c;x.fill();
  if(b.f){x.fillStyle=b.f;const r=(1.5+b.z*3)*d;for(let q=0;q<5;q++){x.beginPath();x.arc(tx+Math.cos(q*1.256)*r,ty+Math.sin(q*1.256)*r,r*.7,0,TAU);x.fill()}x.fillStyle='#f3c03a';x.beginPath();x.arc(tx,ty,r*.55,0,TAU);x.fill()}}
 const v=x.createLinearGradient(0,h*.5,0,h);v.addColorStop(0,'rgba(255,214,150,.18)');v.addColorStop(1,'rgba(60,40,20,.18)');x.fillStyle=v;x.fillRect(0,h*.5,w,h*.5)}''')

KV("firefly-hollow", "Firefly Hollow", "Particles",
   "A blue-green summer night over a still pond: fireflies wander through tall grass, each glowing up slowly and dimming again, mirrored in the water and drawn gently toward the pointer.",
   ["canvas", "fireflies", "night", "glow", "interactive"],
   [("N", "number of fireflies (default 70)"), ("blink cycle", "glow length and dark pause per firefly"), ("pond", "reflection strip height")],
   "#05110f", r'''
const N=70;let F=[],spr,grass;
onsize=()=>{spr=document.createElement('canvas');spr.width=spr.height=64;const s=spr.getContext('2d'),g=s.createRadialGradient(32,32,0,32,32,32);g.addColorStop(0,'rgba(255,255,210,1)');g.addColorStop(.12,'rgba(230,255,120,.9)');g.addColorStop(.4,'rgba(190,255,80,.25)');g.addColorStop(1,'rgba(150,255,60,0)');s.fillStyle=g;s.fillRect(0,0,64,64);
 F=Array.from({length:N},()=>({x:R()*w,y:h*(.2+R()*.55),a:R()*TAU,sp:(.2+R()*.4)*d,ph:R()*10,per:3+R()*4,s:(.6+R()*.8)}));
 grass=document.createElement('canvas');grass.width=w;grass.height=h;const g2=grass.getContext('2d');g2.fillStyle='#020806';
 for(let i=0;i<w/(2*d);i++){const X=R()*w,H=(30+R()*120)*d,b=h*.78,lean=(R()-.5)*H*.4;g2.beginPath();g2.moveTo(X-2*d,b);g2.quadraticCurveTo(X+lean*.3,b-H*.6,X+lean,b-H);g2.quadraticCurveTo(X+lean*.3+1*d,b-H*.6,X+2*d,b);g2.fill()}
 g2.fillRect(0,h*.78,w,h*.02);for(const[X,Wd]of[[w*.05,w*.12],[w*.93,w*.1]]){g2.beginPath();g2.ellipse(X,h*.2,Wd,h*.5,0,0,TAU);g2.fill()}};
function glow(f){const c=((T+f.ph)%f.per)/f.per;return c<.35?Math.sin(c/.35*Math.PI):0}
function frame(){const g=x.createLinearGradient(0,0,0,h);g.addColorStop(0,'#041016');g.addColorStop(.75,'#0a2a2a');g.addColorStop(.8,'#06181a');g.addColorStop(1,'#020a0c');x.fillStyle=g;x.fillRect(0,0,w,h);
 x.fillStyle='rgba(200,230,220,.5)';for(let i=0;i<40;i++){const sx=hs(i,1)*w,sy=hs(i,2)*h*.4;x.fillRect(sx,sy,d,d)}
 x.globalCompositeOperation='lighter';
 for(const f of F){f.a+=(vn(f.ph+T*.3,f.x*.001)-.5)*.12;const dx=m.x-f.x,dy=m.y-f.y,dd=Math.hypot(dx,dy);if(dd<220*d&&!m.auto)f.a+=Math.atan2(dy,dx)-f.a>0?.02:-.02;
  f.x+=Math.cos(f.a)*f.sp;f.y+=Math.sin(f.a)*f.sp*.6;if(f.y<h*.15)f.a=Math.PI/2;if(f.y>h*.76)f.a=-Math.PI/2;if(f.x<-20)f.x=w+20;if(f.x>w+20)f.x=-20;
  const gl=glow(f),sz=(18+gl*26)*d*f.s;x.globalAlpha=.15+gl*.85;x.drawImage(spr,f.x-sz/2,f.y-sz/2,sz,sz);
  const ry=h*.8+(h*.8-f.y)*.6;if(ry<h){x.globalAlpha=(.1+gl*.4)*.6;x.drawImage(spr,f.x-sz/2,ry-sz/2,sz,sz*.7)}}
 x.globalAlpha=1;x.globalCompositeOperation='source-over';x.drawImage(grass,0,0);x.fillStyle='rgba(120,200,170,.05)';for(let i=0;i<6;i++){x.fillRect(0,h*.82+i*h*.025+Math.sin(T+i)*2*d,w,1*d)}}''')

KV("autumn-leaf-fall", "Autumn Leaf Fall", "Particles",
   "Maple, oak and birch leaves in ember reds and ochres flutter down like pendulums through a misty wood and settle into a growing drift; sweeping the pointer kicks up a gust.",
   ["canvas", "leaves", "autumn", "nature", "interactive"],
   [("N", "leaves in the air (default 60)"), ("PILE", "how many settled leaves are kept"), ("COLORS", "autumn palette"), ("pointer speed", "gust strength")],
   "#e9d8bf", r'''
const N=60,PILE=170,COLORS=['#b8321f','#d4561f','#e08a2c','#e9b23f','#9a5a24','#c7472a','#7d3b1e'];let A=[],Pl=[],SH=[];
function shape(k){const pts=[];for(let i=0;i<64;i++){const a=i/64*TAU,ca=Math.cos(a),sa=Math.sin(a);let r;
 if(k==0)r=(.48+.52*Math.pow(Math.abs(Math.cos(a*2.5+Math.PI/2)),.7))*(1-.3*Math.max(0,sa));
 else if(k==1)r=(.62+.12*Math.cos(a*7))/Math.sqrt(ca*ca/.3+sa*sa);
 else r=(1+.05*Math.sin(a*22))/Math.sqrt(ca*ca/.42+sa*sa*1.02)*(1-.15*sa);pts.push([ca*r,sa*r])}return pts}
SH=[shape(0),shape(1),shape(2)];
function sp(p,top){p.k=R()*3|0;p.c=COLORS[R()*COLORS.length|0];p.s=(9+R()*12)*d;p.x=R()*w;p.y=top?-30*d:R()*h*.8;p.ph=R()*6;p.amp=(20+R()*40)*d;p.vy=(.5+R()*.6)*d;p.vx=0;p.fl=R()*6;p.cx=p.x}
function leaf(p,a,flip,al){x.save();x.translate(p.x,p.y);x.rotate(a);x.scale(p.s*flip,p.s);x.globalAlpha=al;x.beginPath();SH[p.k].forEach(([u,v],i)=>i?x.lineTo(u,v):x.moveTo(u,v));x.closePath();x.fillStyle=p.c;x.fill();
 x.strokeStyle='rgba(60,25,10,.45)';x.lineWidth=.06;x.beginPath();x.moveTo(0,1.25);x.lineTo(0,-.8);x.moveTo(0,.2);x.lineTo(.45,-.3);x.moveTo(0,.2);x.lineTo(-.45,-.3);x.stroke();x.restore()}
onsize=()=>{A=Array.from({length:N},()=>{const p={};sp(p,false);return p});Pl=[]};
function frame(){const g=x.createLinearGradient(0,0,0,h);g.addColorStop(0,'#cfd3c6');g.addColorStop(.7,'#ead7b8');g.addColorStop(1,'#d9b98c');x.fillStyle=g;x.fillRect(0,0,w,h);
 x.fillStyle='rgba(90,70,55,.18)';for(let i=0;i<7;i++){const tx=hs(i,4)*w,tw=(10+hs(i,5)*30)*d;x.fillRect(tx,0,tw,h*.9)}
 const ground=h*.93,sp2=Math.hypot(m.vx,m.vy);
 for(const p of A){p.ph+=.018;const sw=Math.sin(p.ph);const dx=p.x-m.x,dy=p.y-m.y,dd=Math.hypot(dx,dy)+1;if(dd<150*d&&sp2>2*d){p.vx+=m.vx*.04*(1-dd/(150*d));p.vy-=Math.min(1.5*d,sp2*.01)}
  p.vx*=.96;p.cx+=p.vx;p.x=p.cx+sw*p.amp;p.y+=p.vy*(1+.6*Math.abs(Math.cos(p.ph)));p.vy+=(.7*d-p.vy)*.01;
  leaf(p,sw*.8+Math.PI,Math.cos(p.ph*1.3+p.fl),1);
  if(p.y>ground-R()*h*.05){Pl.push({x:p.x,y:p.y,k:p.k,c:p.c,s:p.s,a:R()*6,f:R()<.5?-1:1});if(Pl.length>PILE)Pl.shift();sp(p,true)}}
 Pl.forEach((q,i)=>leaf(q,q.a,q.f*.9,Math.min(1,(i+20)/40)));x.globalAlpha=1}''', warm=200)


# ============================================================================ PARTICLES (5-8)
KV("pollen-in-a-sunbeam", "Pollen in a Sunbeam", "Particles",
   "A slanting shaft of afternoon light crosses a dim greenhouse and reveals drifting pollen and dust that glitter only inside the beam; moving the pointer stirs the air.",
   ["canvas", "light", "dust", "atmosphere", "interactive"],
   [("N", "number of motes (default 420)"), ("beam()", "beam origin, angle and spread"), ("pointer", "stirs the motes with its velocity")],
   "#17120d", r'''
const N=420;let P=[];const ax=()=>w*.82,ay=()=>-h*.15,DX=-.55,DY=.835;
onsize=()=>{P=Array.from({length:N},()=>({x:R()*w,y:R()*h,z:.3+R()*.7,ph:R()*99,vx:0,vy:0}))};
function beam(px,py){const rx=px-ax(),ry=py-ay(),al=rx*DX+ry*DY,pe=Math.abs(rx*DY-ry*DX),wd=h*.1+al*.32;return al<0?0:Math.max(0,1-pe/wd)*clamp(al/(h*.35),0,1)}
function frame(){const g=x.createLinearGradient(0,0,w,h);g.addColorStop(0,'#2a1f14');g.addColorStop(1,'#0e0b08');x.fillStyle=g;x.fillRect(0,0,w,h);
 x.strokeStyle='rgba(255,230,190,.05)';x.lineWidth=3*d;for(let i=1;i<6;i++){x.beginPath();x.moveTo(w*i/6,0);x.lineTo(w*i/6-h*.2,h);x.stroke()}
 const A=[ax(),ay()],L=h*1.9,w0=h*.1,w1=w0+L*.32,px=DY,py=-DX;x.globalCompositeOperation='screen';
 for(const k of[1,1.35]){x.beginPath();x.moveTo(A[0]+px*w0*k,A[1]+py*w0*k);x.lineTo(A[0]-px*w0*k,A[1]-py*w0*k);x.lineTo(A[0]+DX*L-px*w1*k,A[1]+DY*L-py*w1*k);x.lineTo(A[0]+DX*L+px*w1*k,A[1]+DY*L+py*w1*k);x.closePath();
  const bg=x.createLinearGradient(A[0],A[1],A[0]+DX*L,A[1]+DY*L);bg.addColorStop(0,`rgba(255,226,170,${.16/k})`);bg.addColorStop(.7,`rgba(255,210,150,${.05/k})`);bg.addColorStop(1,'rgba(255,200,140,0)');x.fillStyle=bg;x.fill()}
 for(const p of P){p.vx+=(vn(p.ph+T*.2,p.y*.002/d)-.5)*.04*d;p.vy+=(vn(p.ph+40,T*.2)-.5)*.04*d-.0015*d;const dx=p.x-m.x,dy=p.y-m.y,dd=Math.hypot(dx,dy);if(dd<130*d){const f=1-dd/(130*d);p.vx+=m.vx*.015*f;p.vy+=m.vy*.015*f}
  p.vx*=.97;p.vy*=.97;p.x+=p.vx*p.z;p.y+=p.vy*p.z;if(p.x<0)p.x+=w;if(p.x>w)p.x-=w;if(p.y<0)p.y+=h;if(p.y>h)p.y-=h;
  const b=beam(p.x,p.y),tw=.55+.45*Math.sin(T*2+p.ph);const a=.04+b*tw*.95;x.fillStyle=`rgba(255,${226+p.z*20|0},${180+p.z*40|0},${a})`;const r=(.5+p.z*1.4)*d*(1+b*.6);x.beginPath();x.arc(p.x,p.y,r,0,TAU);x.fill()}
 x.globalCompositeOperation='source-over'}''')

BFLY = r'''
function bwing(c0,c1){x.beginPath();x.moveTo(0,-2);x.bezierCurveTo(7,-15,22,-15,21,-4);x.bezierCurveTo(20,2,8,3,0,1);x.closePath();x.fillStyle=c0;x.fill();x.lineWidth=1.6;x.strokeStyle=c1;x.stroke();
 x.beginPath();x.moveTo(0,1);x.bezierCurveTo(11,3,17,13,9,19);x.bezierCurveTo(5,21,1,12,0,4);x.closePath();x.fillStyle=c0;x.globalAlpha*=.9;x.fill();x.stroke();x.globalAlpha/=.9;
 x.fillStyle=c1;x.beginPath();x.arc(17,-8,2.3,0,TAU);x.arc(10,14,1.8,0,TAU);x.fill();x.fillStyle='#fff';x.beginPath();x.arc(19,-4,1.1,0,TAU);x.arc(14,-11,1,0,TAU);x.fill()}
function bfly(X,Y,ang,s,flap,c){x.save();x.translate(X,Y);x.rotate(ang);x.scale(s,s);x.save();x.scale(flap,1);bwing(c[0],c[1]);x.restore();x.save();x.scale(-flap,1);bwing(c[0],c[1]);x.restore();
 x.fillStyle=c[1];x.beginPath();x.ellipse(0,3,1.8,9,0,0,TAU);x.fill();x.strokeStyle=c[1];x.lineWidth=.8;x.beginPath();x.moveTo(0,-5);x.quadraticCurveTo(-3,-12,-5,-14);x.moveTo(0,-5);x.quadraticCurveTo(3,-12,5,-14);x.stroke();x.restore()}
const BCOL=[['#f29f3a','#2b1b12'],['#5aa9e6','#14233a'],['#f4e04d','#2a2410'],['#e86a92','#2b1420'],['#fbfaf5','#3a3a3a'],['#9b6bd6','#1e1430']];
'''

KV("butterfly-garden", "Butterfly Garden", "Particles",
   "Painted butterflies flutter on wandering paths over a cottage-garden border, settle on flowers to rest with slow wingbeats, and veer away when the pointer comes close.",
   ["canvas", "butterflies", "garden", "nature", "interactive"],
   [("N", "number of butterflies (default 9)"), ("BCOL", "wing colour and edge colour pairs"), ("rest", "seconds spent on a flower"), ("100 (px)", "pointer shyness radius")],
   "#dfeedd", BFLY + r'''
const N=9;let B=[],FL=[];
onsize=()=>{FL=Array.from({length:Math.ceil(w/(64*d))},(_,i)=>({x:(i+.5)*64*d+(R()-.5)*30*d,y:h*(.74+R()*.18),c:['#f26b5b','#f7c948','#fbfaf5','#c86bd6','#ef8fb0'][R()*5|0],s:(6+R()*6)*d}));
 B=Array.from({length:N},(_,i)=>({x:R()*w,y:R()*h*.6,a:R()*TAU,sp:(1+R()*.8)*d,ph:R()*6,c:BCOL[i%BCOL.length],s:(1.1+R()*.6)*d,rest:0,tg:null}))};
function frame(){const g=x.createLinearGradient(0,0,0,h);g.addColorStop(0,'#e6f0f2');g.addColorStop(.6,'#e3eedb');g.addColorStop(1,'#9fbf8a');x.fillStyle=g;x.fillRect(0,0,w,h);
 x.fillStyle='rgba(120,160,110,.25)';for(let i=0;i<14;i++){x.beginPath();x.arc(hs(i,3)*w,h*(.45+hs(i,4)*.2),(20+hs(i,5)*60)*d,0,TAU);x.fill()}
 for(const f of FL){x.strokeStyle='#4f7a3a';x.lineWidth=2*d;x.beginPath();x.moveTo(f.x,h);x.quadraticCurveTo(f.x-8*d,(f.y+h)/2,f.x,f.y);x.stroke();x.fillStyle=f.c;for(let q=0;q<6;q++){x.beginPath();x.ellipse(f.x+Math.cos(q*1.047)*f.s*.7,f.y+Math.sin(q*1.047)*f.s*.7,f.s*.6,f.s*.35,q*1.047,0,TAU);x.fill()}x.fillStyle='#e0a72e';x.beginPath();x.arc(f.x,f.y,f.s*.35,0,TAU);x.fill()}
 for(const b of B){const dx=b.x-m.x,dy=b.y-m.y,dd=Math.hypot(dx,dy);let flap;
  if(dd<100*d){b.rest=0;b.tg=null;b.a=Math.atan2(dy,dx)}
  if(b.rest>0){b.rest-=DT;flap=.35+.4*Math.abs(Math.cos(T*2+b.ph))}else{
   if(!b.tg&&R()<.003)b.tg=FL[R()*FL.length|0];
   if(b.tg){const ta=Math.atan2(b.tg.y-b.y,b.tg.x-b.x);let da=ta-b.a;da=Math.atan2(Math.sin(da),Math.cos(da));b.a+=da*.08;if(Math.hypot(b.tg.x-b.x,b.tg.y-b.y)<6*d){b.x=b.tg.x;b.y=b.tg.y;b.rest=2+R()*3;b.tg=null;b.a=-Math.PI/2+(R()-.5)}}
   else b.a+=(vn(b.ph+T*.5,0)-.5)*.3;
   if(b.x<40*d)b.a=0;if(b.x>w-40*d)b.a=Math.PI;if(b.y<30*d)b.a=Math.PI/2;if(b.y>h*.85)b.a=-Math.PI/2;
   b.x+=Math.cos(b.a)*b.sp*(dd<100*d?2.5:1);b.y+=Math.sin(b.a)*b.sp+Math.sin(T*9+b.ph)*.6*d;flap=.12+.88*Math.abs(Math.cos(T*13+b.ph))}
  bfly(b.x,b.y,b.a+Math.PI/2,b.s,flap,b.c)}}''')

KV("starling-murmuration", "Starling Murmuration", "Particles",
   "Hundreds of starlings wheel above a reed bed at dusk, the flock folding and stretching into shifting ribbons as it follows a wandering lead and splits around the pointer like a hawk.",
   ["canvas", "flocking", "birds", "dusk", "interactive"],
   [("N", "flock size (default 420)"), ("coh / ali / sep", "the three flocking weights"), ("140 (px)", "hawk (pointer) fear radius")],
   "#e8a07a", r'''
const N=420;let B=[],reeds;
onsize=()=>{B=Array.from({length:N},()=>({x:w/2+(R()-.5)*w*.3,y:h*.4+(R()-.5)*h*.2,vx:(R()-.5)*4*d,vy:(R()-.5)*4*d}));reeds=document.createElement('canvas');reeds.width=w;reeds.height=h;const g=reeds.getContext('2d');g.strokeStyle='#1d1a22';
 for(let i=0;i<w/(3*d);i++){const X=R()*w,H=(40+R()*110)*d,l=(R()-.4)*H*.3;g.lineWidth=(1+R()*1.5)*d;g.beginPath();g.moveTo(X,h);g.quadraticCurveTo(X+l*.2,h-H*.6,X+l,h-H);g.stroke();if(R()<.3){g.fillStyle='#2a2328';g.beginPath();g.ellipse(X+l,h-H,2*d,7*d,l*.01,0,TAU);g.fill()}}};
function frame(){const g=x.createLinearGradient(0,0,0,h);g.addColorStop(0,'#2d3a5c');g.addColorStop(.55,'#c98a86');g.addColorStop(.85,'#f0b48a');g.addColorStop(1,'#f6cfa0');x.fillStyle=g;x.fillRect(0,0,w,h);
 const sg=x.createRadialGradient(w*.3,h*.86,0,w*.3,h*.86,h*.4);sg.addColorStop(0,'rgba(255,230,180,.8)');sg.addColorStop(1,'rgba(255,230,180,0)');x.fillStyle=sg;x.fillRect(0,0,w,h);
 const Ax=w*(.5+.3*Math.sin(T*.13)+.08*Math.sin(T*.41)),Ay=h*(.38+.14*Math.sin(T*.21+1)),cell=46*d,G=new Map();
 for(const b of B){const k=(b.x/cell|0)*4096+(b.y/cell|0);let a=G.get(k);if(!a)G.set(k,a=[]);a.push(b)}
 const r2=(40*d)**2,mn=2*d,mx=4.2*d;
 for(const b of B){let cx=0,cy=0,ax=0,ay=0,sx=0,sy=0,n=0;const gx=b.x/cell|0,gy=b.y/cell|0;
  for(let i=-1;i<=1;i++)for(let j=-1;j<=1;j++){const a=G.get((gx+i)*4096+gy+j);if(!a)continue;for(const o of a){if(o===b)continue;const dx=o.x-b.x,dy=o.y-b.y,dd=dx*dx+dy*dy;if(dd>r2)continue;n++;cx+=o.x;cy+=o.y;ax+=o.vx;ay+=o.vy;if(dd<(12*d)**2){sx-=dx/(dd+1);sy-=dy/(dd+1)}}}
  if(n){b.vx+=(cx/n-b.x)*.003+(ax/n-b.vx)*.06+sx*12*d;b.vy+=(cy/n-b.y)*.003+(ay/n-b.vy)*.06+sy*12*d}
  b.vx+=(Ax-b.x)*.00025;b.vy+=(Ay-b.y)*.00025;const hx=b.x-m.x,hy=b.y-m.y,hd=Math.hypot(hx,hy);if(hd<140*d){b.vx+=hx/hd*.6*d;b.vy+=hy/hd*.6*d}
  if(b.y>h*.78)b.vy-=.3*d;const s=Math.hypot(b.vx,b.vy)||1,cl=clamp(s,mn,mx);b.vx*=cl/s;b.vy*=cl/s;b.x+=b.vx;b.y+=b.vy}
 x.strokeStyle='#1c1820';x.lineWidth=1.7*d;x.lineCap='round';x.beginPath();for(const b of B){x.moveTo(b.x-b.vx*.9,b.y-b.vy*.9);x.lineTo(b.x+b.vx*.9,b.y+b.vy*.9)}x.stroke();x.drawImage(reeds,0,0)}''', warm=120)

KV("moon-jellyfish", "Moon Jellyfish", "Particles",
   "Translucent moon jellies pulse slowly up through deep blue water, their scalloped bells contracting to push them along while trailing tentacles sway behind and marine snow drifts past.",
   ["canvas", "ocean", "jellyfish", "glow", "calm"],
   [("N", "number of jellies (default 8)"), ("pulse period", "bell contraction speed"), ("hue 185-285", "bell tint range"), ("snow", "marine snow particle count")],
   "#03101f", r'''
const N=8;let J=[],S=[];
function mk(j,bottom){j.s=(22+R()*36)*d;j.x=R()*w;j.y=bottom?h+j.s*3:R()*h;j.ph=R();j.hue=185+R()*100;j.vx=0;j.vy=0;j.rot=0;j.t=Array.from({length:7},()=>Array.from({length:12},()=>({x:j.x,y:j.y})))}
onsize=()=>{J=Array.from({length:N},()=>{const j={};mk(j,false);return j}).sort((a,b)=>a.s-b.s);S=Array.from({length:140},()=>({x:R()*w,y:R()*h,r:(.4+R()*1.3)*d,v:(.1+R()*.3)*d}))};
function frame(){const g=x.createLinearGradient(0,0,0,h);g.addColorStop(0,'#0b3352');g.addColorStop(.5,'#06203a');g.addColorStop(1,'#020a16');x.fillStyle=g;x.fillRect(0,0,w,h);
 x.fillStyle='rgba(190,220,240,.35)';for(const s of S){s.y+=s.v;s.x+=Math.sin(T*.3+s.y*.01)*.1*d;if(s.y>h)s.y=0;x.fillRect(s.x,s.y,s.r,s.r)}
 x.globalCompositeOperation='lighter';
 for(const j of J){const p=(T*.55+j.ph)%1,c=p<.3?Math.sin(p/.3*Math.PI/2):Math.cos((p-.3)/.7*Math.PI/2);
  j.vy-=.05*d*(p<.3?1:0)*(j.s/(40*d));j.vy*=.97;j.vy+=.004*d;j.vx+=Math.sin(T*.2+j.ph*9)*.004*d;const dx=j.x-m.x,dy=j.y-m.y,dd=Math.hypot(dx,dy);if(dd<160*d){j.vx+=dx/dd*.03*d;j.vy+=dy/dd*.02*d}j.vx*=.98;
  j.x+=j.vx;j.y+=j.vy;j.rot=clamp(j.vx*.25/d,-.4,.4);if(j.y<-j.s*4)mk(j,true);if(j.x<-j.s*2)j.x=w+j.s;if(j.x>w+j.s*2)j.x=-j.s;
  const bw=j.s*(1-.2*c),bh=j.s*.72*(1+.14*c),ca=Math.cos(j.rot),sa=Math.sin(j.rot);
  j.t.forEach((t,k)=>{const ox=(k/(j.t.length-1)-.5)*bw*1.7;t[0].x=j.x+ox*ca;t[0].y=j.y+ox*sa;for(let i=1;i<t.length;i++){const a=t[i],b=t[i-1],sw=Math.sin(T*1.4+i*.5+k)*1.4*d;a.x+=(b.x+sw-a.x)*.25;a.y+=(b.y+j.s*.18-a.y)*.25}
   x.beginPath();x.moveTo(t[0].x,t[0].y);for(let i=1;i<t.length;i++)x.lineTo(t[i].x,t[i].y);x.strokeStyle=`hsla(${j.hue},70%,75%,.22)`;x.lineWidth=(k%3?0.8:1.6)*d;x.stroke()});
  x.save();x.translate(j.x,j.y);x.rotate(j.rot);
  for(let k=0;k<4;k++){x.beginPath();x.moveTo((k-1.5)*bw*.22,0);for(let i=1;i<9;i++)x.lineTo((k-1.5)*bw*.22+Math.sin(T*1.1+i*.8+k)*bw*.08,i*bh*.28);x.strokeStyle=`hsla(${j.hue+20},70%,80%,.2)`;x.lineWidth=4*d;x.stroke()}
  x.beginPath();x.moveTo(-bw,0);x.bezierCurveTo(-bw,-bh*1.35,bw,-bh*1.35,bw,0);for(let i=8;i>=0;i--){const xx=-bw+bw*2*i/8;x.quadraticCurveTo(xx+bw/8,bh*.12,xx,0)}x.closePath();
  const bg=x.createRadialGradient(0,-bh*.5,0,0,-bh*.4,bw*1.2);bg.addColorStop(0,`hsla(${j.hue},80%,85%,.35)`);bg.addColorStop(.7,`hsla(${j.hue},70%,60%,.14)`);bg.addColorStop(1,`hsla(${j.hue},70%,60%,.3)`);x.fillStyle=bg;x.fill();x.strokeStyle=`hsla(${j.hue},80%,85%,.45)`;x.lineWidth=1.2*d;x.stroke();
  x.strokeStyle=`hsla(${j.hue+30},80%,85%,.45)`;x.lineWidth=2*d;for(let k=0;k<4;k++){const a=k/4*TAU+.4;x.beginPath();x.arc(Math.cos(a)*bw*.28,-bh*.45+Math.sin(a)*bh*.2,bw*.13,0,TAU);x.stroke()}x.restore()}
 x.globalCompositeOperation='source-over'}''', warm=60)

# ============================================================================ CURSOR & TRAILS
LEAFJS = r'''
function lshape(k){const pts=[];for(let i=0;i<48;i++){const a=i/48*TAU,ca=Math.cos(a),sa=Math.sin(a);let r;
 if(k==0)r=(.48+.52*Math.pow(Math.abs(Math.cos(a*2.5+Math.PI/2)),.7))*(1-.3*Math.max(0,sa));else if(k==1)r=(.62+.12*Math.cos(a*7))/Math.sqrt(ca*ca/.3+sa*sa);else r=(1+.05*Math.sin(a*22))/Math.sqrt(ca*ca/.42+sa*sa*1.02)*(1-.15*sa);pts.push([ca*r,sa*r])}return pts}
const LS=[lshape(0),lshape(1),lshape(2)];
function leafAt(X,Y,s,a,flip,k,col,al){x.save();x.translate(X,Y);x.rotate(a);x.scale(s*flip,s);x.globalAlpha=al;x.beginPath();LS[k].forEach(([u,v],i)=>i?x.lineTo(u,v):x.moveTo(u,v));x.closePath();x.fillStyle=col;x.fill();
 x.strokeStyle='rgba(60,25,10,.4)';x.lineWidth=.07;x.beginPath();x.moveTo(0,1.25);x.lineTo(0,-.8);x.moveTo(0,.2);x.lineTo(.45,-.3);x.moveTo(0,.2);x.lineTo(-.45,-.3);x.stroke();x.restore();x.globalAlpha=1}
'''

KV("falling-leaf-trail", "Falling Leaf Trail", "Cursor & Trails",
   "The pointer sheds autumn leaves as it moves; each one tumbles and swings down like a pendulum, lands on the forest floor and slowly fades into the drift.",
   ["canvas", "cursor", "leaves", "autumn", "nature"],
   [("14 (px)", "travel between new leaves"), ("COLS", "leaf palette"), ("MAX", "leaves alive at once (default 240)")],
   "#efe4d0", LEAFJS + r'''
const COLS=['#b8321f','#d4561f','#e08a2c','#e9b23f','#9a5a24','#6f8a3a'],MAX=240;let L=[],acc=0;
function frame(){const g=x.createLinearGradient(0,0,0,h);g.addColorStop(0,'#efe6d6');g.addColorStop(1,'#dcc6a3');x.fillStyle=g;x.fillRect(0,0,w,h);x.fillStyle='rgba(120,90,60,.08)';for(let i=0;i<6;i++)x.fillRect(hs(i,7)*w,0,(14+hs(i,8)*30)*d,h);
 acc+=Math.hypot(m.vx,m.vy);while(acc>14*d){acc-=14*d;L.push({x:m.x,y:m.y,cx:m.x,vx:m.vx*.15,vy:m.vy*.1,ph:R()*6,amp:(8+R()*22)*d,k:R()*3|0,c:COLS[R()*COLS.length|0],s:(7+R()*8)*d,fl:R()*6,land:0});if(L.length>MAX)L.shift()}
 const gr=h-14*d;for(const l of L){if(!l.land){l.ph+=.03;l.vx*=.95;l.cx+=l.vx;l.vy+=(1.1*d-l.vy)*.03;l.y+=l.vy*(.6+.6*Math.abs(Math.cos(l.ph)));l.x=l.cx+Math.sin(l.ph)*l.amp*Math.min(1,l.y/(h*.1)+.3);if(l.y>gr-R()*20*d){l.land=T;l.a=R()*6}}
  const al=l.land?clamp(1-(T-l.land-4)/3,0,1):1;leafAt(l.x,l.y,l.s,l.land?l.a:Math.sin(l.ph)*.9+Math.PI,l.land?.9:Math.cos(l.ph*1.4+l.fl),l.k,l.c,al)}
 L=L.filter(l=>!l.land||T-l.land<7);x.strokeStyle='rgba(80,50,30,.6)';x.lineWidth=1.5*d;x.beginPath();x.arc(m.x,m.y,9*d,0,TAU);x.stroke()}''', warm=120)

KV("pollen-puff-cursor", "Pollen Puff Cursor", "Cursor & Trails",
   "Golden pollen pours off the pointer in soft puffs that curl upward on warm air currents and fade, brighter and denser the faster you move, over a dark meadow at dusk.",
   ["canvas", "cursor", "particles", "glow", "nature"],
   [("rate", "grains released per pixel of travel"), ("curl noise", "the warm-air swirl"), ("hue 38-52", "pollen colour")],
   "#0d140c", r'''
let P=[],acc=0,spr;
onsize=()=>{spr=document.createElement('canvas');spr.width=spr.height=32;const s=spr.getContext('2d'),g=s.createRadialGradient(16,16,0,16,16,16);g.addColorStop(0,'rgba(255,236,160,1)');g.addColorStop(.3,'rgba(255,200,80,.6)');g.addColorStop(1,'rgba(255,180,60,0)');s.fillStyle=g;s.fillRect(0,0,32,32)};
function frame(){x.fillStyle='rgba(13,20,12,.35)';x.fillRect(0,0,w,h);
 x.fillStyle='rgba(120,150,80,.06)';for(let i=0;i<10;i++){x.beginPath();x.arc(hs(i,9)*w,hs(i,10)*h,(30+hs(i,11)*90)*d,0,TAU);x.fill()}
 const sp=Math.hypot(m.vx,m.vy);acc+=sp*.6+.3;while(acc>1){acc--;const a=R()*TAU,r=R()*6*d;P.push({x:m.x+Math.cos(a)*r,y:m.y+Math.sin(a)*r,vx:m.vx*.12+(R()-.5)*.8*d,vy:m.vy*.12+(R()-.5)*.8*d,l:1,s:(.6+R()*1.6),dl:.005+R()*.01})}
 if(P.length>1400)P.splice(0,P.length-1400);x.globalCompositeOperation='lighter';
 for(const p of P){p.vx+=(vn(p.x*.004/d,T*.3)-.5)*.12*d;p.vy+=(vn(p.y*.004/d+50,T*.3+9)-.5)*.12*d-.02*d;p.vx*=.96;p.vy*=.96;p.x+=p.vx;p.y+=p.vy;p.l-=p.dl;
  const z=(6+p.s*6)*d*(.5+p.l*.6);x.globalAlpha=Math.max(0,p.l)*.7;x.drawImage(spr,p.x-z/2,p.y-z/2,z,z)}
 P=P.filter(p=>p.l>0);x.globalAlpha=1;x.globalCompositeOperation='source-over';x.fillStyle='#fff3c4';x.beginPath();x.arc(m.x,m.y,3*d,0,TAU);x.fill()}''')

KV("sumi-brush-cursor", "Sumi Brush Cursor", "Cursor & Trails",
   "A loaded ink brush follows the pointer: slow strokes swell wide and wet, fast flicks thin out into dry, broken bristle marks with the odd splatter, and the paper slowly reclaims old strokes.",
   ["canvas", "cursor", "ink", "calligraphy", "art"],
   [("26 (px)", "maximum brush width"), ("BR", "number of bristles"), ("fade .012", "how quickly old strokes fade"), ("40 (px/frame)", "flick speed that splatters ink")],
   "#f1ebdf", r'''
const BR=14;let bx=0,by=0,wd=10,pts=null,init=false,lift=false;
onsize=()=>{x.fillStyle='#f1ebdf';x.fillRect(0,0,w,h);pts=null;init=false};
function frame(){x.fillStyle='rgba(241,235,223,.012)';x.fillRect(0,0,w,h);
 if(!init){bx=m.x;by=m.y;init=true}const nx=bx+(m.x-bx)*.4,ny=by+(m.y-by)*.4,dx=nx-bx,dy=ny-by,sp=Math.hypot(dx,dy);
 const down=m.auto?Math.sin(T*.9)>-.35:true;if(!down){lift=true;bx=nx;by=ny;pts=null;return}
 wd+=(clamp(26*d-sp*1.1,2.5*d,26*d)-wd)*.25;const nxp=sp?-dy/sp:0,nyp=sp?dx/sp:1;
 const np=[];for(let k=0;k<BR;k++){const o=(k/(BR-1)-.5)*wd;np.push([nx+nxp*o,ny+nyp*o])}
 if(pts&&sp>.3){x.lineCap='round';for(let k=0;k<BR;k++){const dry=sp>18*d&&hs(k,(T*30)|0)<.35;if(dry)continue;const a=(.35+.5*hs(k,3))*(lift?1:.9);x.strokeStyle=`rgba(18,18,24,${a})`;x.lineWidth=Math.max(1,wd/BR*1.9);x.beginPath();x.moveTo(pts[k][0],pts[k][1]);x.lineTo(np[k][0],np[k][1]);x.stroke()}
  if(sp>40*d){x.fillStyle='rgba(18,18,24,.8)';for(let i=0;i<4;i++){const r=(1+R()*3)*d,f=1+R()*2;x.beginPath();x.arc(nx+dx*f+(R()-.5)*20*d,ny+dy*f+(R()-.5)*20*d,r,0,TAU);x.fill()}}}
 lift=false;pts=np;bx=nx;by=ny}''', warm=200)

KV("growing-vine-cursor", "Growing Vine Cursor", "Cursor & Trails",
   "A green vine grows along the path the pointer has taken, unfurling alternate leaves, curling tendrils and the occasional small flower, then slowly fades back into the paper.",
   ["canvas", "cursor", "growth", "botanical", "nature"],
   [("22 (px)", "stem length between leaves"), ("3 segments/frame", "growth speed behind the pointer"), ("fade .005", "how fast old growth fades")],
   "#f4f0e4", r'''
let path=[],gi=0,stem,sg,leaves=[],dist=0,side=1,lx=null,ly=null;
onsize=()=>{stem=document.createElement('canvas');stem.width=w;stem.height=h;sg=stem.getContext('2d');path=[];gi=0;lx=null};
function leaf(g,l,s){g.save();g.translate(l.x,l.y);g.rotate(l.a);g.scale(s,s);g.beginPath();g.moveTo(0,0);g.quadraticCurveTo(l.s*.5,-l.s*.45,l.s,0);g.quadraticCurveTo(l.s*.5,l.s*.45,0,0);g.fillStyle=l.c;g.fill();g.strokeStyle='rgba(30,60,30,.5)';g.lineWidth=.8*d/Math.max(s,.2);g.beginPath();g.moveTo(0,0);g.lineTo(l.s*.85,0);g.stroke();
 if(l.fl){g.fillStyle='#f2a6b8';for(let q=0;q<5;q++){g.beginPath();g.arc(l.s+Math.cos(q*1.256)*l.s*.3,Math.sin(q*1.256)*l.s*.3,l.s*.22,0,TAU);g.fill()}g.fillStyle='#f3c03a';g.beginPath();g.arc(l.s,0,l.s*.14,0,TAU);g.fill()}g.restore()}
function curl(X,Y,a,dir){sg.strokeStyle='#4d7a3c';sg.lineWidth=1.1*d;sg.beginPath();let r=14*d,px=X,py=Y;sg.moveTo(px,py);for(let i=0;i<40;i++){a+=dir*.28;r*=.94;px+=Math.cos(a)*r*.3;py+=Math.sin(a)*r*.3;sg.lineTo(px,py)}sg.stroke()}
function frame(){const last=path[path.length-1];if(!last||Math.hypot(m.x-last.x,m.y-last.y)>4*d)path.push({x:m.x,y:m.y});if(path.length>3000){path.splice(0,1000);gi=Math.max(0,gi-1000)}
 sg.globalCompositeOperation='destination-out';sg.fillStyle='rgba(0,0,0,.005)';sg.fillRect(0,0,w,h);sg.globalCompositeOperation='source-over';
 for(let k=0;k<3&&gi<path.length-1;k++){const a=path[gi],b=path[gi+1];gi++;const sl=Math.hypot(b.x-a.x,b.y-a.y)||1,ang=Math.atan2(b.y-a.y,b.x-a.x),wob=Math.sin(gi*.22)*4*d,px=b.x-(b.y-a.y)/sl*wob,py=b.y+(b.x-a.x)/sl*wob;
  if(lx!==null){sg.strokeStyle='#3f6b33';sg.lineWidth=2.6*d;sg.lineCap='round';sg.beginPath();sg.moveTo(lx,ly);sg.lineTo(px,py);sg.stroke()}lx=px;ly=py;dist+=sl;
  if(dist>22*d){dist=0;side*=-1;leaves.push({x:px,y:py,a:ang+side*(.8+R()*.5),g:0,s:(9+R()*8)*d,c:`hsl(${95+R()*40},${40+R()*20}%,${32+R()*16}%)`,fl:R()<.08});if(R()<.18)curl(px,py,ang-side*1.2,side)}}
 x.fillStyle='#f4f0e4';x.fillRect(0,0,w,h);x.drawImage(stem,0,0);
 leaves=leaves.filter(l=>{l.g=Math.min(1,l.g+DT*2.2);const e=1-Math.pow(1-l.g,3);if(l.g>=1){leaf(sg,l,1);return false}leaf(x,l,e);return true});
 if(lx!==null){x.fillStyle='#6b9a4a';x.beginPath();x.arc(lx,ly,3.2*d,0,TAU);x.fill()}}''', warm=300)

KV("koi-follower", "Koi Follower", "Cursor & Trails",
   "A koi made of a flexible spine chases the pointer around a dark pond, its body undulating, fins fluttering and tail sweeping, leaving soft rings spreading in its wake.",
   ["canvas", "cursor", "fish", "water", "procedural"],
   [("N / SEG", "spine segments and their length"), ("WIDTH", "body thickness profile"), (".06", "how eagerly the head chases the pointer")],
   "#0a2a2e", r'''
const N=16;let S=[],rings=[],rt=0;const WIDTH=[.5,.8,.95,1,.98,.92,.84,.74,.63,.52,.42,.33,.25,.18,.12,.08];
onsize=()=>{S=Array.from({length:N},(_,i)=>({x:w/2-i*10*d,y:h/2}))};
function frame(){const SEG=Math.min(w,h)*.018,BW=SEG*1.5;const g=x.createRadialGradient(w/2,h/2,0,w/2,h/2,Math.max(w,h)*.7);g.addColorStop(0,'#0f3b3f');g.addColorStop(1,'#061a1d');x.fillStyle=g;x.fillRect(0,0,w,h);
 x.strokeStyle='rgba(160,220,210,.04)';x.lineWidth=2*d;for(let i=0;i<8;i++){x.beginPath();for(let X=0;X<=w;X+=20*d){const Y=h*(i+.5)/8+Math.sin(X*.004/d+T*.5+i)*12*d;X?x.lineTo(X,Y):x.moveTo(X,Y)}x.stroke()}
 const hd=S[0],tx=m.x,ty=m.y,dx=tx-hd.x,dy=ty-hd.y,dd=Math.hypot(dx,dy);const sp=Math.min(dd*.06,6*d),a0=Math.atan2(dy,dx);if(dd>2*d){hd.x+=Math.cos(a0)*sp+Math.cos(a0+1.57)*Math.sin(T*7)*sp*.25;hd.y+=Math.sin(a0)*sp+Math.sin(a0+1.57)*Math.sin(T*7)*sp*.25}
 for(let i=1;i<N;i++){const a=S[i-1],b=S[i],ax=b.x-a.x,ay=b.y-a.y,l=Math.hypot(ax,ay)||1;b.x=a.x+ax/l*SEG;b.y=a.y+ay/l*SEG}
 rt-=DT;if(rt<0&&sp>.8*d){rt=.35;rings.push({x:hd.x,y:hd.y,r:4*d,a:.35})}rings=rings.filter(r=>(r.a-=.004)>0);for(const r of rings){r.r+=.7*d;x.strokeStyle=`rgba(200,240,235,${r.a})`;x.lineWidth=1.2*d;x.beginPath();x.arc(r.x,r.y,r.r,0,TAU);x.stroke()}
 const L=[],Rr=[];for(let i=0;i<N;i++){const a=S[Math.max(0,i-1)],b=S[Math.min(N-1,i+1)],an=Math.atan2(b.y-a.y,b.x-a.x)+1.5708,wv=WIDTH[i]*BW;L.push([S[i].x+Math.cos(an)*wv,S[i].y+Math.sin(an)*wv]);Rr.push([S[i].x-Math.cos(an)*wv,S[i].y-Math.sin(an)*wv])}
 const ang=i=>Math.atan2(S[i].y-S[i+1].y,S[i].x-S[i+1].x);
 x.fillStyle='rgba(0,0,0,.25)';x.beginPath();for(const[i,s]of[[3,1],[3,-1]]){const a=ang(3)+s*(2.1+Math.sin(T*6)*.25);x.ellipse(S[3].x+Math.cos(a)*BW*1.1+6*d,S[3].y+Math.sin(a)*BW*1.1+8*d,BW*.9,BW*.35,a,0,TAU)}x.fill();
 for(const s of[1,-1]){const a=ang(3)+s*(2.1+Math.sin(T*6+s)*.25);x.fillStyle='rgba(245,190,150,.75)';x.beginPath();x.ellipse(S[3].x+Math.cos(a)*BW*1.1,S[3].y+Math.sin(a)*BW*1.1,BW*.95,BW*.38,a,0,TAU);x.fill()}
 const ta=ang(N-2),sw=Math.sin(T*5)*.5;x.fillStyle='rgba(245,170,120,.8)';for(const s of[1,-1]){x.beginPath();x.moveTo(S[N-1].x,S[N-1].y);const a=ta+Math.PI+s*.5+sw;x.quadraticCurveTo(S[N-1].x+Math.cos(a)*BW*2.6,S[N-1].y+Math.sin(a)*BW*2.6,S[N-1].x+Math.cos(a+s*.5)*BW*2.2,S[N-1].y+Math.sin(a+s*.5)*BW*2.2);x.closePath();x.fill()}
 x.beginPath();L.forEach((p,i)=>i?x.lineTo(p[0],p[1]):x.moveTo(p[0],p[1]));for(let i=N-1;i>=0;i--)x.lineTo(Rr[i][0],Rr[i][1]);x.closePath();x.fillStyle='#f06a24';x.fill();
 x.save();x.clip();x.fillStyle='#fbf4ea';for(const[i,s,r]of[[2,.3,1.3],[7,-.4,1.1],[11,.5,.9]]){x.beginPath();x.arc(S[i].x+s*BW,S[i].y-s*BW*.5,BW*r,0,TAU);x.fill()}x.restore();
 const ha=ang(0);x.fillStyle='#111';for(const s of[1,-1]){x.beginPath();x.arc(S[0].x+Math.cos(ha+s*1.2)*BW*.38,S[0].y+Math.sin(ha+s*1.2)*BW*.38,1.6*d,0,TAU);x.fill()}}''', warm=90)

KV("dandelion-wish-cursor", "Dandelion Wish Cursor", "Cursor & Trails",
   "The pointer carries a dandelion clock on a long stem; quick movements blow seeds off its head and they parachute away on the breeze, while the head slowly grows new ones.",
   ["canvas", "cursor", "seeds", "wind", "nature"],
   [("SEEDS", "seeds on the head (default 90)"), ("blow threshold", "pointer speed that releases seeds"), ("regrow 6s", "time before a seed grows back")],
   "#cfd9e6", r'''
const SEEDS=90;let H=[],F=[],hx=0,hy=0;
onsize=()=>{H=Array.from({length:SEEDS},(_,i)=>{const z=1-2*(i+.5)/SEEDS,r=Math.sqrt(1-z*z),a=i*2.39996;return{u:Math.cos(a)*r,v:Math.sin(a)*r,z,on:1,t:0}});hx=m.x;hy=m.y};
function seed(X,Y,a,s,al){x.save();x.translate(X,Y);x.rotate(a);x.globalAlpha=al;x.strokeStyle='rgba(255,255,255,.9)';x.lineWidth=.8*d;x.beginPath();x.moveTo(0,0);x.lineTo(0,-s);x.stroke();x.beginPath();for(let k=-4;k<=4;k++){const b=k*.28;x.moveTo(0,-s);x.lineTo(Math.sin(b)*s*.45,-s-Math.cos(b)*s*.45)}x.stroke();x.fillStyle='#6b5a3e';x.beginPath();x.ellipse(0,0,1*d,2.2*d,0,0,TAU);x.fill();x.restore();x.globalAlpha=1}
function frame(){const g=x.createLinearGradient(0,0,0,h);g.addColorStop(0,'#9fb4d0');g.addColorStop(.6,'#e8d6c8');g.addColorStop(1,'#cfc08a');x.fillStyle=g;x.fillRect(0,0,w,h);
 x.fillStyle='rgba(110,130,70,.5)';x.beginPath();x.moveTo(0,h);for(let X=0;X<=w;X+=10*d)x.lineTo(X,h*.86-vn(X*.01/d,3)*h*.06);x.lineTo(w,h);x.fill();
 hx+=(m.x-hx)*.25;hy+=(m.y-hy)*.25;const sp=Math.hypot(m.vx,m.vy),Rh=Math.min(w,h)*.06;
 x.strokeStyle='#5d7a3e';x.lineWidth=3*d;x.beginPath();x.moveTo(hx,hy);x.bezierCurveTo(hx-m.vx*2,hy+h*.3,hx+Rh,h-h*.2,hx-Rh*.5,h+10*d);x.stroke();
 for(const s of H){if(!s.on){s.t-=DT;if(s.t<0){s.on=.01}}else if(s.on<1)s.on=Math.min(1,s.on+DT*.6);
  if(s.on>=1&&sp>9*d&&R()<sp*.002/d){s.on=0;s.t=6;F.push({x:hx+s.u*Rh,y:hy+s.v*Rh,vx:m.vx*.25+s.u*2*d,vy:m.vy*.25+s.v*2*d-1*d,a:Math.atan2(s.v,s.u)+1.57,va:(R()-.5)*.04,l:1})}}
 x.fillStyle='#7d6b4a';x.beginPath();x.arc(hx,hy,Rh*.16,0,TAU);x.fill();
 for(const s of H){if(!s.on)continue;const k=s.on,al=.4+.6*(s.z*.5+.5);x.strokeStyle=`rgba(255,255,255,${al*.6*k})`;x.lineWidth=.7*d;x.beginPath();x.moveTo(hx+s.u*Rh*.16,hy+s.v*Rh*.16);x.lineTo(hx+s.u*Rh*k,hy+s.v*Rh*k);x.stroke();x.fillStyle=`rgba(255,255,255,${al*.55*k})`;x.beginPath();x.arc(hx+s.u*Rh*k,hy+s.v*Rh*k,Rh*.07*k,0,TAU);x.fill()}
 for(const f of F){f.vx+=(.25*d-f.vx)*.01+(vn(f.y*.004/d,T*.3)-.5)*.06*d;f.vy+=(-.15*d-f.vy)*.01+(vn(f.x*.004/d+20,T*.3)-.5)*.06*d;f.x+=f.vx;f.y+=f.vy;f.a+=f.va+(f.vx*.01);f.l-=.0018;seed(f.x,f.y,f.a*.3,Rh*.6,Math.min(1,f.l*3))}
 F=F.filter(f=>f.l>0&&f.y>-50*d&&f.x<w+50*d&&f.x>-50*d)}''')

KV("butterfly-escort", "Butterfly Escort", "Cursor & Trails",
   "Three painted butterflies flutter in loose orbits around the pointer, overshooting and circling back as it moves, and one settles on it to rest whenever the pointer is still.",
   ["canvas", "cursor", "butterflies", "playful", "nature"],
   [("BCOL", "wing palettes"), ("orbit radii", "how far each butterfly roams from the pointer"), ("1.5 s", "stillness before one lands")],
   "#eef3e6", BFLY + r'''
let E=[],idle=0;
onsize=()=>{E=[0,1,3].map((k,i)=>({x:m.x,y:m.y,vx:0,vy:0,c:BCOL[k],ph:i*2.1,r1:(60+i*30)*d,r2:(40+i*20)*d,a:0}))};
function frame(){const g=x.createLinearGradient(0,0,0,h);g.addColorStop(0,'#f3f6ea');g.addColorStop(1,'#dfe9d2');x.fillStyle=g;x.fillRect(0,0,w,h);
 for(let i=0;i<18;i++){x.fillStyle=`rgba(${[[244,190,200],[200,225,170],[250,225,150]][i%3].join(',')},.35)`;x.beginPath();x.arc(hs(i,12)*w,hs(i,13)*h,(20+hs(i,14)*70)*d,0,TAU);x.fill()}
 idle=Math.hypot(m.vx,m.vy)<.3*d?idle+DT:0;
 E.forEach((b,i)=>{let tx=m.x+Math.cos(T*(.9+i*.3)+b.ph)*b.r1+Math.sin(T*2.3+i)*15*d,ty=m.y+Math.sin(T*(1.2+i*.2)+b.ph)*b.r2-20*d;const land=i==0&&idle>1.5&&!m.auto;if(land){tx=m.x;ty=m.y-4*d}
  b.vx+=(tx-b.x)*(land?.05:.012);b.vy+=(ty-b.y)*(land?.05:.012);b.vx*=land?.8:.94;b.vy*=land?.8:.94;b.x+=b.vx;b.y+=b.vy+(land?0:Math.sin(T*9+b.ph)*.7*d);
  const sp=Math.hypot(b.vx,b.vy);if(sp>.3*d){let da=Math.atan2(b.vy,b.vx)+Math.PI/2-b.a;da=Math.atan2(Math.sin(da),Math.cos(da));b.a+=da*.15}
  if(land&&sp<.5*d)b.a+=(0-b.a)*.1;const flap=land&&sp<.5*d?.35+.45*Math.abs(Math.cos(T*1.8)):.12+.88*Math.abs(Math.cos(T*14+b.ph));bfly(b.x,b.y,b.a,1.3*d,flap,b.c)});
 x.fillStyle='rgba(70,90,60,.7)';x.beginPath();x.arc(m.x,m.y,3*d,0,TAU);x.fill()}''')

KV("watercolor-trail", "Watercolor Trail", "Cursor & Trails",
   "The pointer paints with a wet brush: soft blooms of watercolor spread along its path with darker drying edges, cycling through a harmonious palette and fading back to paper.",
   ["canvas", "cursor", "watercolor", "paint", "art"],
   [("12 (px)", "travel between blooms"), ("PAL", "the colour cycle"), ("fade .004", "drying and fading speed")],
   "#f4efe4", r'''
const PAL=[[52,92,160],[186,72,96],[214,150,60],[86,140,98],[120,82,160]];let A=[],dry,dg,acc=0,pi=0;
onsize=()=>{dry=document.createElement('canvas');dry.width=w;dry.height=h;dg=dry.getContext('2d')};
function blob(g,b,r,al){const n=40;for(let k=0;k<3;k++){g.beginPath();for(let i=0;i<=n;i++){const a=i/n*TAU,ca=Math.cos(a),sa=Math.sin(a),rr=r*(1-k*.18)*(.7+vn(ca*1.5+b.s,sa*1.5+k*2)*.5+vn(ca*4+b.s,sa*4)*.15);i?g.lineTo(b.x+ca*rr,b.y+sa*rr):g.moveTo(b.x+ca*rr,b.y+sa*rr)}g.closePath();g.fillStyle=`rgba(${b.c[0]},${b.c[1]},${b.c[2]},${.11*al})`;g.fill()}
 g.lineWidth=1.8*d;g.strokeStyle=`rgba(${b.c[0]*.7|0},${b.c[1]*.7|0},${b.c[2]*.7|0},${.22*al})`;g.stroke()}
function frame(){acc+=Math.hypot(m.vx,m.vy);while(acc>12*d){acc-=12*d;pi+=.04;const i=Math.floor(pi)%PAL.length,j=(i+1)%PAL.length,f=pi%1,c=PAL[i].map((v,k)=>v+(PAL[j][k]-v)*f|0);A.push({x:m.x+(R()-.5)*8*d,y:m.y+(R()-.5)*8*d,R:(16+R()*22)*d,c,s:R()*99,t:0})}
 dg.globalCompositeOperation='destination-out';dg.fillStyle='rgba(0,0,0,.004)';dg.fillRect(0,0,w,h);dg.globalCompositeOperation='source-over';
 x.globalCompositeOperation='source-over';x.fillStyle='#f4efe4';x.fillRect(0,0,w,h);x.globalCompositeOperation='multiply';x.drawImage(dry,0,0);
 A=A.filter(b=>{b.t+=DT;const r=b.R*(1-Math.exp(-b.t*2.2));if(b.t>1.6){dg.globalCompositeOperation='multiply';blob(dg,b,r,1);dg.globalCompositeOperation='source-over';return false}blob(x,b,r,1);return true});
 x.globalCompositeOperation='source-over'}''', PAPER, PAPER_CSS, warm=200)

# ============================================================================ TEXT
def GF(*fams):
    q = "&".join("family=" + f.replace(" ", "+") for f in fams)
    return ('<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>'
            f'<link href="https://fonts.googleapis.com/css2?{q}&display=swap" rel="stylesheet">\n')


def TX(slug, name, summary, fonts, html, style, bg, fg, js="", params=None, tags=None):
    code = GF(*fonts) + css(html, style, bg, fg) + (f"<script>\n{RMJ}{js.strip()}\n</script>\n" if js else "")
    fx(slug, name, "Text", summary, tags, params, code)


def letters(word, cls="l"):
    return "".join(f'<span class="{cls}" style="--i:{i}">{"&nbsp;" if ch == " " else ch}</span>' for i, ch in enumerate(word))


TX("brush-stroke-reveal", "Brush Stroke Reveal",
   "A loaded terracotta brush sweeps a ragged, streaky stroke across cream paper and the headline is revealed on top of the wet paint, followed by a dry second swipe.",
   ["Young Serif", "Karla:wght@400"],
   '<div class="w"><svg class="br" viewBox="0 0 1000 300" preserveAspectRatio="none" aria-hidden="true"><defs><filter id="bf" x="-10%" y="-40%" width="120%" height="180%">'
   '<feTurbulence type="fractalNoise" baseFrequency=".006 .32" numOctaves="2" seed="4" result="s"/><feColorMatrix in="s" type="matrix" values="0 0 0 0 0  0 0 0 0 0  0 0 0 0 0  0 0 0 -1.7 1.55" result="sa"/>'
   '<feComposite in="SourceGraphic" in2="sa" operator="in" result="st"/><feTurbulence type="fractalNoise" baseFrequency=".025" numOctaves="2" seed="9" result="n"/><feDisplacementMap in="st" in2="n" scale="28" xChannelSelector="R" yChannelSelector="G"/></filter></defs>'
   '<path class="p1" pathLength="1" d="M40 165 C 260 120, 560 190, 960 130"/><path class="p2" pathLength="1" d="M120 250 C 380 228, 640 262, 880 236"/></svg>'
   '<h1>Grown, not made.</h1><p>Studio for landscape &amp; slow design</p></div>',
   r'''.w{position:relative;display:grid;justify-items:center;gap:2vmin;padding:6vmin 4vmin}
.br{position:absolute;left:-8%;top:-14%;width:116%;height:128%;overflow:visible}
.br path{fill:none;stroke-linecap:round;filter:url(#bf);stroke-dasharray:1 1;stroke-dashoffset:1;animation:sw 7s cubic-bezier(.6,.05,.3,1) infinite}
.p1{stroke:#d9734e;stroke-width:150}.p2{stroke:#3f6b5a;stroke-width:34;opacity:.8;animation-delay:.55s!important}
h1{position:relative;margin:0;font:400 11vmin/1 'Young Serif',serif;letter-spacing:-.02em;color:#1f1a14;animation:tx 7s cubic-bezier(.6,.05,.3,1) infinite}
p{position:relative;margin:0;font:400 1.9vmin 'Karla',sans-serif;letter-spacing:.32em;text-transform:uppercase;color:#f4ecdf;animation:tx 7s cubic-bezier(.6,.05,.3,1) infinite .35s}
@keyframes sw{0%{stroke-dashoffset:1;opacity:1}22%,84%{stroke-dashoffset:0;opacity:1}96%,100%{stroke-dashoffset:0;opacity:0}}
@keyframes tx{0%,10%{clip-path:inset(0 100% 0 0);opacity:1}30%,84%{clip-path:inset(0 0 0 0);opacity:1}96%,100%{clip-path:inset(0 0 0 0);opacity:0}}''',
   "#f4ecdf", "#1f1a14",
   params=[("#d9734e / #3f6b5a", "paint colours of the two strokes"), ("feTurbulence .006 .32", "bristle streak texture"), ("scale=\"28\"", "raggedness of the stroke edge"), ("7s", "loop length")],
   tags=["text", "svg", "brush", "reveal", "art"])

TX("hand-drawn-underline", "Hand-drawn Underline",
   "A calm serif sentence gets marked up by hand: a double scribble underlines one word, a loose loop circles another, and an arrow points to a pencilled note.",
   ["Fraunces:ital,opsz,wght@0,9..144,400;1,9..144,400", "Caveat:wght@600"],
   '<svg width="0" height="0" style="position:absolute"><filter id="rough"><feTurbulence type="fractalNoise" baseFrequency=".04" numOctaves="2" seed="2"/><feDisplacementMap in="SourceGraphic" scale="3.5"/></filter></svg>'
   '<div class="w"><h1>We plant <span class="k">gardens<svg class="ul" viewBox="0 0 300 40" preserveAspectRatio="none" aria-hidden="true"><path pathLength="1" d="M6 18 C 70 8, 160 26, 294 12"/><path pathLength="1" d="M24 30 C 110 22, 200 34, 282 24"/></svg></span><br>for people who <span class="k">listen<svg class="ci" viewBox="0 0 300 130" preserveAspectRatio="none" aria-hidden="true"><path pathLength="1" d="M160 10 C 50 4, 4 44, 16 78 C 30 120, 252 124, 288 74 C 308 36, 226 2, 112 18"/></svg></span>.</h1>'
   '<svg class="ar" viewBox="0 0 160 110" aria-hidden="true"><path pathLength="1" d="M150 100 C 120 60, 80 30, 18 22"/><path pathLength="1" d="M34 8 L 16 22 L 36 36"/></svg><span class="note">to the soil, mostly</span></div>',
   r'''.w{position:relative;padding:6vmin}
h1{margin:0;font:400 8.6vmin/1.18 'Fraunces',serif;letter-spacing:-.02em;color:#24302a}
.k{position:relative;display:inline-block;font-style:italic}
.k svg{position:absolute;overflow:visible;pointer-events:none;filter:url(#rough)}
.ul{left:-2%;bottom:-.18em;width:104%;height:.4em}.ci{left:-12%;top:-.2em;width:124%;height:1.4em}
svg path{fill:none;stroke:#e2553f;stroke-width:5;stroke-linecap:round;stroke-linejoin:round;stroke-dasharray:1 1;stroke-dashoffset:1;vector-effect:non-scaling-stroke}
.ul path:nth-child(1){animation:dr 8s ease-in-out infinite .4s}.ul path:nth-child(2){animation:dr 8s ease-in-out infinite .75s}
.ci path{animation:dr 8s ease-in-out infinite 1.3s}
.ar{position:absolute;right:-4vmin;bottom:-10vmin;width:16vmin;filter:url(#rough)}.ar path{stroke-width:3.5}.ar path:nth-child(1){animation:dr 8s ease-in-out infinite 2.2s}.ar path:nth-child(2){animation:dr 8s ease-in-out infinite 2.6s}
.note{position:absolute;right:-26vmin;bottom:-14vmin;font:600 5vmin 'Caveat',cursive;color:#e2553f;transform:rotate(-6deg);animation:nt 8s ease infinite 2.8s backwards}
@keyframes dr{0%{stroke-dashoffset:1;opacity:1}12%,72%{stroke-dashoffset:0;opacity:1}84%,100%{stroke-dashoffset:0;opacity:0}}
@keyframes nt{0%{opacity:0;transform:rotate(-6deg) translateY(6px)}8%,62%{opacity:1;transform:rotate(-6deg)}74%,100%{opacity:0}}
@media (max-aspect-ratio:1/1){.note{right:0;bottom:-18vmin}.ar{right:20vmin}}''',
   "#f6f1e4", "#24302a",
   params=[("#e2553f", "marker colour"), ("scale=\"3.5\"", "how shaky the hand is"), ("animation-delay", "order of underline, circle, arrow and note")],
   tags=["text", "svg", "hand-drawn", "underline", "sketch"])

TX("stop-motion-boil", "Stop-motion Boil",
   "Hand-lettered words wobble at eight frames a second like a stop-motion title card: the outlines boil, letters shift a hair each frame and little doodled sparks twitch around them.",
   ["Patrick Hand"],
   '<svg width="0" height="0" style="position:absolute">' + ''.join(f'<filter id="b{i}"><feTurbulence type="turbulence" baseFrequency=".035" numOctaves="2" seed="{i * 7 + 1}"/><feDisplacementMap in="SourceGraphic" scale="5"/></filter>' for i in range(3)) + '</svg>'
   '<div class="w" id="w"><h1>' + letters("Handmade") + '<br>' + letters("frame by frame") + '</h1>'
   '<svg class="sp" viewBox="0 0 400 200" aria-hidden="true"><g fill="none" stroke="#e2553f" stroke-width="4" stroke-linecap="round"><path d="M30 40l12 12M42 40L30 52M36 30v32M20 46h32"/><path d="M360 150l10-10M370 150l-10-10M365 132v26M352 145h26"/><path d="M350 30q10 10 0 20t0 20"/><circle cx="60" cy="160" r="8"/></g></svg></div>',
   r'''.w{position:relative;padding:6vmin;filter:url(#b0)}
h1{margin:0;text-align:center;font:400 13vmin/1 'Patrick Hand',cursive;color:#2b2118;text-shadow:.04em .05em 0 #f2b04a}
h1 .l{display:inline-block}
.sp{position:absolute;inset:-6%;width:112%;height:112%;pointer-events:none}''',
   "#f1e6d0", "#2b2118",
   js=r'''const w=document.getElementById('w'),L=[...document.querySelectorAll('.l')];let f=0;
function tick(){f=(f+1)%3;w.style.filter=`url(#b${f})`;L.forEach(l=>{l.style.transform=`translate(${(Math.random()-.5)*2.4}px,${(Math.random()-.5)*2.4}px) rotate(${(Math.random()-.5)*3.5}deg)`})}
if(!RM)setInterval(tick,125);''',
   params=[("125 (ms)", "frame time; 125 is eight frames a second"), ("scale=\"5\"", "outline boil strength"), ("2.4 / 3.5", "per-frame letter jitter in px and degrees")],
   tags=["text", "svg-filter", "stop-motion", "hand-drawn", "playful"])

TX("meadow-sway-letters", "Meadow Sway Letters",
   "A word that grows from the grass: every letter bends from its base like a stem, gusts of wind ripple through it from left to right, and letters near the pointer lean away.",
   ["Alegreya:ital,wght@1,800", "Alegreya Sans:wght@500"],
   '<div class="w"><h1 id="h">' + letters("wildflower") + '</h1><div class="gr" aria-hidden="true">' + ''.join(f'<i style="left:{i * 2.6:.1f}%;height:{random.Random(i).uniform(1.2, 3.6):.1f}vmin;--r:{random.Random(i + 99).uniform(-14, 14):.0f}deg"></i>' for i in range(39)) + '</div><p>Meadow seed mixes, sown by hand</p>'
   + ''.join(f'<b class="pt" style="--y:{20 + k * 14}%;--dl:{-k * 2.3:.1f}s;--c:{c}"></b>' for k, c in enumerate(["#f2a6b8", "#fff4e0", "#f7c948", "#e2553f"])) + '</div>',
   r'''.w{position:relative;text-align:center;padding:6vmin 4vmin}
h1{margin:0;font:800 italic 15vmin/1 'Alegreya',serif;letter-spacing:-.01em}
h1 .l{display:inline-block;transform-origin:50% 92%;color:hsl(calc(95 + var(--i)*5),38%,calc(26% + var(--i)*1.6%))}
.gr{position:relative;height:3vmin;margin-top:-1.5vmin}.gr i{position:absolute;bottom:0;width:.45vmin;border-radius:1vmin 1vmin 0 0;background:#5d8a45;transform:rotate(var(--r));transform-origin:bottom}
p{margin:3vmin 0 0;font:500 1.9vmin 'Alegreya Sans',sans-serif;letter-spacing:.3em;text-transform:uppercase;color:#6a7a58}
.pt{position:fixed;left:0;top:var(--y);width:1.6vmin;height:1vmin;border-radius:100% 0;background:var(--c);animation:fl 9s linear infinite var(--dl)}
@keyframes fl{0%{transform:translate(-5vw,0) rotate(0)}50%{transform:translate(50vw,-6vh) rotate(380deg)}100%{transform:translate(105vw,4vh) rotate(720deg)}}''',
   "#f3efe0", "#2f4a2a",
   js=r'''const L=[...document.querySelectorAll('#h .l')];let mx=-1e4,my=-1e4;addEventListener('pointermove',e=>{mx=e.clientX;my=e.clientY});
function f(t){t/=1000;const pos=((t*.28)%1.6-.3)*L.length;L.forEach((l,i)=>{const r=l.getBoundingClientRect(),cx=r.left+r.width/2,cy=r.top+r.height/2,dx=cx-mx,dd=Math.hypot(dx,cy-my);
 const gust=Math.exp(-Math.pow(i-pos,2)/3)*16,base=Math.sin(t*1.6+i*.5)*3.5,push=dd<220?(1-dd/220)*Math.sign(dx)*18:0,a=base+gust+push;l.style.transform=`rotate(${a.toFixed(2)}deg) skewX(${(a*.4).toFixed(2)}deg)`});requestAnimationFrame(f)}
if(!RM)requestAnimationFrame(f);''',
   params=[("16 (deg)", "how far a gust bends a letter"), (".28", "gust frequency"), ("220 (px)", "pointer reach"), ("hsl(95…)", "the green ramp across the word")],
   tags=["text", "js", "wind", "nature", "interactive"])

TX("paper-cut-letters", "Paper Cut Letters",
   "A chunky word built from five layers of cut coloured paper, each casting its own soft shadow, the stack shifting in parallax as the pointer moves like a handmade diorama.",
   ["Fredoka:wght@700", "Karla:wght@500"],
   '<div class="w"><div class="st" id="st">' + ''.join(f'<span style="--k:{k};--c:{c}" aria-hidden="{"false" if k == 0 else "true"}">Folklore</span>' for k, c in reversed(list(enumerate(["#f7efe3", "#f2b8a0", "#e98d6b", "#c6573f", "#7b2f2a"])))) + '</div><p>A paper theatre for small stories</p></div>' + PAPER,
   r'''.w{text-align:center}
.st{position:relative;display:grid;font:700 17vmin/1 'Fredoka',sans-serif;letter-spacing:-.01em}
.st span{grid-area:1/1;color:var(--c);transform:translate(calc(var(--k)*var(--ox,4px)),calc(var(--k)*var(--oy,5px)));filter:drop-shadow(0 2px 3px #4a1e1440);transition:transform .5s cubic-bezier(.2,.8,.2,1)}
p{margin:5vmin 0 0;font:500 1.9vmin 'Karla',sans-serif;letter-spacing:.3em;text-transform:uppercase;color:#7b2f2a}''' + PAPER_CSS,
   "#f5e9d6", "#7b2f2a",
   js=r'''const st=document.getElementById('st');let auto=true;function mv(a,b){st.style.setProperty('--ox',(a*9).toFixed(2)+'px');st.style.setProperty('--oy',(b*9).toFixed(2)+'px')}
addEventListener('pointermove',e=>{auto=false;mv((e.clientX/innerWidth-.5)*2,(e.clientY/innerHeight-.5)*2)});mv(.45,.55);
if(!RM)(function l(t){if(auto){mv(Math.sin(t/1700)*.7,.45+Math.cos(t/2300)*.4);requestAnimationFrame(l)}})(0);''',
   params=[("--c per layer", "paper colours, front to back"), ("*9 (px)", "maximum offset between layers"), ("drop-shadow", "shadow under each paper layer")],
   tags=["text", "paper", "parallax", "layered", "interactive"])

TX("risograph-misprint", "Risograph Misprint",
   "A zine headline printed in fluorescent pink and blue risograph inks: halftone-graded letters overprint into purple, the speckled ink sits slightly off register and the plates drift a hair now and then.",
   ["Bricolage Grotesque:opsz,wght@12..96,800", "Karla:wght@500"],
   RISO_F + '<div class="w"><small>Issue 07 &middot; Wild Edges</small><div class="hd"><h1 class="a">Field<br>Notes</h1><h1 class="b" aria-hidden="true">Field<br>Notes</h1></div><small>Printed in two inks on recycled stock</small></div>' + PAPER,
   r'''.w{text-align:center;display:grid;gap:3vmin;justify-items:center}
small{font:500 1.8vmin 'Karla',sans-serif;letter-spacing:.3em;text-transform:uppercase;color:#1b6fd1;mix-blend-mode:multiply}
.hd{display:grid}
h1{grid-area:1/1;margin:0;font:800 19vmin/.86 'Bricolage Grotesque',sans-serif;letter-spacing:-.04em;mix-blend-mode:multiply;filter:url(#ink);-webkit-background-clip:text;background-clip:text;color:transparent}
.a{background-image:linear-gradient(#ff4fa3 45%,#0000 45%),radial-gradient(circle,#ff4fa3 0 42%,#0000 46%);background-size:100% 100%,7px 7px;animation:ma 5s steps(1) infinite}
.b{background-image:linear-gradient(#0000 40%,#1b6fd1 40%),radial-gradient(circle,#1b6fd1 0 40%,#0000 44%);background-size:100% 100%,6px 6px;background-position:0 0,3px 3px;transform:translate(.06em,.04em);animation:mb 5s steps(1) infinite}
@keyframes ma{0%{transform:translate(0,0)}40%{transform:translate(-2px,1px)}75%{transform:translate(1px,-1px)}}
@keyframes mb{0%{transform:translate(.06em,.04em)}30%{transform:translate(calc(.06em + 2px),.04em)}65%{transform:translate(calc(.06em - 1px),calc(.04em + 2px))}}''' + PAPER_CSS,
   "#f3eee2", "#1b6fd1",
   params=[("#ff4fa3 / #1b6fd1", "the two ink colours"), ("background-size 7px / 6px", "halftone dot pitch per ink"), ("translate(.06em,.04em)", "registration offset of the blue plate")],
   tags=["text", "risograph", "print", "halftone", "css"])

SPR = [("G", "#e2553f", 1.3), ("A", "#f7c948", 1.0), ("R", "#f2a6b8", 1.5), ("D", "#fbfaf5", 1.1), ("E", "#c86bd6", 1.4), ("N", "#f7c948", 1.0)]
TX("sprouting-letters", "Sprouting Letters",
   "Green stems push up out of the tops of each capital, unfurl a pair of leaves and open a small flower, holding for a moment before wilting back down to start again.",
   ["Young Serif", "Karla:wght@500"],
   '<div class="w"><h1>' + ''.join(f'<span class="l" style="--i:{i};--h:{hh};--c:{c}">{ch}<i class="st"></i><b class="lf"></b><b class="lf r"></b><em class="fl"></em></span>' for i, (ch, c, hh) in enumerate(SPR)) + '</h1><p>Seasonal planting &middot; est. in the potting shed</p></div>',
   r'''.w{text-align:center;padding-top:12vmin}
h1{margin:0;font:400 16vmin/1 'Young Serif',serif;color:#2a3b26;letter-spacing:.02em}
.l{position:relative;display:inline-block}
.st{position:absolute;left:50%;bottom:78%;width:.05em;height:calc(var(--h)*.45em);margin-left:-.025em;border-radius:.05em;background:#4f7a3a;transform-origin:50% 100%;transform:scaleY(0);animation:gr 7s cubic-bezier(.3,.7,.3,1) infinite;animation-delay:calc(var(--i)*.14s)}
.lf{position:absolute;left:50%;bottom:calc(78% + var(--h)*.18em);width:.2em;height:.1em;border-radius:0 100% 0 100%;background:#6b9a4a;transform-origin:0 100%;transform:scale(0) rotate(-20deg);animation:lf 7s ease-out infinite;animation-delay:calc(var(--i)*.14s + .35s)}
.lf.r{transform-origin:0 100%;margin-left:0;border-radius:100% 0 100% 0;animation-name:lr}
.fl{position:absolute;left:50%;bottom:calc(78% + var(--h)*.45em - .06em);width:.12em;height:.12em;margin-left:-.06em;border-radius:50%;background:#f3c03a;box-shadow:0 -.09em 0 .02em var(--c),.085em -.03em 0 .02em var(--c),.055em .07em 0 .02em var(--c),-.055em .07em 0 .02em var(--c),-.085em -.03em 0 .02em var(--c);transform:scale(0);animation:fl 7s cubic-bezier(.3,1.6,.5,1) infinite;animation-delay:calc(var(--i)*.14s + .6s)}
p{margin:4vmin 0 0;font:500 1.8vmin 'Karla',sans-serif;letter-spacing:.3em;text-transform:uppercase;color:#6a7a58}
@keyframes gr{0%{transform:scaleY(0)}18%,78%{transform:scaleY(1)}90%,100%{transform:scaleY(0)}}
@keyframes lf{0%{transform:scale(0) rotate(-20deg)}14%,72%{transform:scale(1) rotate(-20deg)}84%,100%{transform:scale(0) rotate(-20deg)}}
@keyframes lr{0%{transform:scaleX(-1) scale(0) rotate(-20deg)}14%,72%{transform:scaleX(-1) scale(1) rotate(-20deg)}84%,100%{transform:scaleX(-1) scale(0) rotate(-20deg)}}
@keyframes fl{0%,4%{transform:scale(0)}16%,70%{transform:scale(1) rotate(30deg)}80%,100%{transform:scale(0)}}''',
   "#f5f1e4", "#2a3b26",
   params=[("SPR", "letter, flower colour and stem height for each capital"), (".14s", "stagger between letters"), ("7s", "grow, hold and wilt cycle")],
   tags=["text", "css", "botanical", "growth", "playful"])

TX("sand-written-tide", "Sand Written Tide",
   "Letters are drawn into wet sand one by one, a wave rolls in and washes them away, the sand darkens and dries, and the word is written again.",
   ["Kalam:wght@400"],
   '<div class="sand"><div class="wet"></div><h1 class="wr" id="wr">' + letters("low tide") + '</h1><div class="wave"><i></i></div></div>',
   r'''.sand{position:fixed;inset:0;display:grid;place-items:center;background:radial-gradient(ellipse at 50% 40%,#e9d3ab,#d6b88a 70%),#d9bd90;overflow:hidden}
.sand::before{content:'';position:absolute;inset:0;background:''' + GRAIN + r''';opacity:.4;mix-blend-mode:multiply}
.wr{position:relative;margin:0;font:400 17vmin/1 'Kalam',cursive;color:#b8955f;text-shadow:-.012em -.016em 0 #8a6a3eb0,.01em .014em 0 #fff4dc;animation:wa 9s linear infinite}
.wr .l{display:inline-block;animation:wl 9s ease-out infinite;animation-delay:calc(var(--i)*.13s)}
.wave{position:absolute;left:-10%;right:-10%;bottom:0;height:120%;transform:translateY(100%);animation:wv 9s cubic-bezier(.45,0,.4,1) infinite}
.wave{background:linear-gradient(#ffffffd0,#e8f3ef80 4%,#7fc3c0c0 18%,#3f8f96e0 60%)}
.wave i{position:absolute;left:0;right:0;top:-3vmin;height:6vmin;background:radial-gradient(3vmin 2.4vmin at 25% 100%,#fff 60%,#0000 64%) 0 0/9vmin 6vmin repeat-x;opacity:.9}
.wet{position:absolute;inset:0;background:#8d6b44;opacity:0;animation:we 9s linear infinite}
@keyframes wl{0%{opacity:0;clip-path:inset(0 100% 0 0)}5%{opacity:1;clip-path:inset(0 0 0 0)}86%{opacity:1}87%,100%{opacity:0}}
@keyframes wa{0%,64%{opacity:1;filter:none}70%{opacity:0;filter:blur(6px)}100%{opacity:0}}
@keyframes wv{0%,58%{transform:translateY(100%)}68%{transform:translateY(30%)}80%,100%{transform:translateY(100%)}}
@keyframes we{0%,66%{opacity:0}76%{opacity:.35}100%{opacity:0}}''',
   "#d9bd90", "#b8955f",
   params=[("9s", "full write, wash and dry cycle"), (".13s", "time between letters being drawn"), ("translateY(30%)", "how far up the wave reaches"), ("text-shadow", "the carved-in-sand look")],
   tags=["text", "css", "beach", "water", "handwriting"])

# ============================================================================ FONTS
FSP = [("<link> tag", "Google Fonts import; both families are SIL Open Font License"), ("--bg / --fg / --acc / --mute", "palette on .sp"), ("font-family", "display face on h1 and .g, text face on p and labels")]

MOTIF = {
 "sprig": ('<svg class="mo" viewBox="0 0 120 220" aria-hidden="true"><g fill="none" stroke="var(--acc)" stroke-width="2" stroke-linecap="round"><path d="M60 215 C 58 150, 66 90, 60 10"/></g><g fill="var(--acc)" opacity=".85">'
           + ''.join(f'<path transform="translate(60 {200 - i * 26}) rotate({(-1) ** i * 55})" d="M0 0 C 10 -8, 30 -8, 40 0 C 30 8, 10 8, 0 0Z"/>' for i in range(7)) + '</g></svg>',
           ".mo{position:absolute;right:5vmin;bottom:9vmin;height:46vmin;transform-origin:50% 100%;animation:mo 6s ease-in-out infinite alternate}@keyframes mo{from{transform:rotate(-4deg)}to{transform:rotate(5deg)}}"),
 "fern": ('<svg class="mo" viewBox="0 0 200 200" aria-hidden="true"><g fill="none" stroke="var(--acc)" stroke-width="1.6" stroke-linecap="round"><path pathLength="1" d="M20 190 C 60 140, 120 90, 180 20"/>'
          + ''.join(f'<path pathLength="1" d="M{20 + i * 16} {190 - i * 17} q {-14 + i} {-18 + i} {-22 + i} {-30 + i}"/><path pathLength="1" d="M{20 + i * 16} {190 - i * 17} q {16 - i} {6 - i} {30 - i * 1.5} {4 - i}"/>' for i in range(9)) + '</g></svg>',
          ".mo{position:absolute;right:4vmin;bottom:8vmin;height:40vmin}.mo path{stroke-dasharray:1 1;stroke-dashoffset:1;animation:mo 9s ease-in-out infinite}@keyframes mo{0%{stroke-dashoffset:1}35%,80%{stroke-dashoffset:0;opacity:1}100%{stroke-dashoffset:0;opacity:0}}"),
 "sun": ('<svg class="mo" viewBox="0 0 200 200" aria-hidden="true"><g fill="none" stroke="var(--acc)" stroke-width="1.4">' + ''.join(f'<circle cx="100" cy="100" r="{18 + i * 13}" stroke-dasharray="{2 + i} {4 + i * 2}"/>' for i in range(6)) + '</g><circle cx="100" cy="100" r="12" fill="var(--acc)"/></svg>',
         ".mo{position:absolute;right:4vmin;top:9vmin;height:34vmin;animation:mo 60s linear infinite}@keyframes mo{to{transform:rotate(1turn)}}"),
 "seeds": ('<svg class="mo" viewBox="-100 -100 200 200" aria-hidden="true"><g fill="var(--acc)">' + ''.join(f'<circle cx="{math.cos(i * 2.39996) * 6 * math.sqrt(i):.1f}" cy="{math.sin(i * 2.39996) * 6 * math.sqrt(i):.1f}" r="{1.2 + i * .022:.2f}"/>' for i in range(1, 220)) + '</g></svg>',
           ".mo{position:absolute;right:3vmin;bottom:6vmin;height:42vmin;opacity:.8;animation:mo 40s linear infinite}@keyframes mo{to{transform:rotate(-1turn)}}"),
 "pebbles": ('<div class="mo" aria-hidden="true"><i></i><i></i><i></i></div>',
             ".mo{position:absolute;right:5vmin;bottom:8vmin;display:grid;justify-items:center;gap:1vmin}.mo i{display:block;background:var(--acc);box-shadow:inset -1vmin -1.4vmin 2vmin #0003,inset 1vmin 1vmin 1.5vmin #fff3;animation:mo 8s ease-in-out infinite alternate}"
             ".mo i:nth-child(1){width:9vmin;height:6vmin}.mo i:nth-child(2){width:14vmin;height:8vmin;animation-delay:-3s}.mo i:nth-child(3){width:19vmin;height:10vmin;animation-delay:-5s}"
             "@keyframes mo{0%{border-radius:58% 42% 50% 50%/60% 55% 45% 40%}50%{border-radius:45% 55% 40% 60%/50% 60% 40% 50%}100%{border-radius:52% 48% 58% 42%/42% 50% 50% 58%}}"),
 "bloom": ('<svg class="mo" viewBox="-100 -100 200 200" aria-hidden="true"><g fill="var(--acc)" opacity=".75">' + ''.join(f'<ellipse rx="16" ry="44" cy="-46" transform="rotate({a})"/>' for a in range(0, 360, 45)) + '</g><circle r="14" fill="var(--fg)" opacity=".6"/></svg>',
           ".mo{position:absolute;right:3vmin;top:7vmin;height:30vmin;animation:mo 30s linear infinite}@keyframes mo{to{transform:rotate(1turn)}}"),
 "ribbon": ('<svg class="mo" viewBox="0 0 400 120" preserveAspectRatio="none" aria-hidden="true"><path pathLength="1" d="M0 70 C 60 10, 110 110, 170 60 S 280 10, 330 60 S 390 90, 400 50" fill="none" stroke="var(--acc)" stroke-width="2"/></svg>',
            ".mo{position:absolute;left:0;right:0;bottom:16vmin;width:100%;height:12vmin}.mo path{stroke-dasharray:1 1;animation:mo 8s ease-in-out infinite}@keyframes mo{0%{stroke-dashoffset:1}45%,70%{stroke-dashoffset:0}100%{stroke-dashoffset:-1}}"),
 "tide": ('<div class="mo" aria-hidden="true">' + ''.join(f'<i style="--k:{k}"></i>' for k in range(4)) + '</div>',
          ".mo{position:absolute;left:0;right:0;bottom:0;height:22vmin;overflow:hidden;pointer-events:none}.mo i{position:absolute;left:-50%;width:200%;bottom:calc(var(--k)*4vmin - 4vmin);height:12vmin;border-radius:45%;border-top:1.5px solid var(--acc);opacity:calc(.7 - var(--k)*.14);animation:mo calc(9s + var(--k)*3s) ease-in-out infinite alternate}"
          "@keyframes mo{from{transform:translateX(-6%) rotate(-1deg)}to{transform:translateX(6%) rotate(1deg)}}"),
}


def SPEC(slug, name, summary, dname, dspec, dfam, dw, bname, bspec, bfam, bw, pal, motif, head, para, glyph, label, extra="", weights=("Regular", "Italic", "Bold")):
    bg, fg, acc, mute = pal
    fonts = [f"{dname}:{dspec}" if dspec else dname] + ([f"{bname}:{bspec}" if bspec else bname] if bname != dname else [])
    mhtml, mcss = MOTIF[motif]
    body = (f'<header><span>{dname}</span><span>Open Font License &middot; Specimen</span></header>'
            f'<section class="mid"><div class="g">{glyph}</div><div class="tx"><small>{label}</small><h1>{head}</h1><p>{para}</p>'
            f'<ul class="wt">' + ''.join(f'<li>{wv}</li>' for wv in weights) + '</ul></div></section>'
            f'<footer><span class="set">Aa Bb Cc Dd Ee Ff Gg &mdash; 0123456789 &amp; ?!</span><span>Display &middot; {dname}<br>Text &middot; {bname}</span></footer>{mhtml}')
    style = (r'''html,body{margin:0;height:100%;overflow:hidden;background:var(--bg)}
:root{--bg:BG;--fg:FG;--acc:ACC;--mute:MUTE;--df:DF;--bf:BF}
.sp{position:fixed;inset:0;box-sizing:border-box;padding:6vmin 7vmin;display:grid;grid-template-rows:auto 1fr auto;gap:3vmin;background:var(--bg);color:var(--fg);overflow:hidden}
header,footer{position:relative;z-index:1;display:flex;justify-content:space-between;gap:4vmin;font:400 1.5vmin/1.5 var(--bf);letter-spacing:.24em;text-transform:uppercase;color:var(--mute)}
header{border-bottom:1px solid color-mix(in srgb,var(--acc) 40%,transparent);padding-bottom:1.6vmin}
footer{border-top:1px solid color-mix(in srgb,var(--acc) 40%,transparent);padding-top:1.6vmin;letter-spacing:.08em;text-transform:none;align-items:flex-end}footer span:last-child{text-align:right}
.set{font-family:var(--df);font-size:2.3vmin;color:var(--fg);opacity:.75}
.mid{position:relative;z-index:1;display:grid;grid-template-columns:auto minmax(0,1fr);gap:6vmin;align-items:center;animation:in 1.2s cubic-bezier(.2,.8,.2,1) backwards .1s}
.g{font:DW 30vmin/.9 var(--df);color:var(--acc)}
small{display:block;font:400 1.6vmin var(--bf);letter-spacing:.38em;text-transform:uppercase;color:var(--acc);margin-bottom:2vmin}
h1{margin:0;font:DW 8.4vmin/1.04 var(--df);letter-spacing:-.005em;max-width:15ch}
p{margin:2.4vmin 0 0;max-width:44ch;font:BW 2.1vmin/1.65 var(--bf);opacity:.8}
.wt{display:flex;gap:3vmin;margin:2.6vmin 0 0;padding:0;list-style:none;font:400 1.5vmin var(--bf);letter-spacing:.18em;text-transform:uppercase;color:var(--mute)}
.wt li:nth-child(2){font-style:italic}.wt li:nth-child(3){font-weight:700}
@keyframes in{from{opacity:0;transform:translateY(14px)}}
''' + mcss + "\n" + extra + "\n@media (prefers-reduced-motion:reduce){*,*::before,*::after{animation:none!important;transition:none!important}}")
    for k, v in (("BG", bg), ("FG", fg), ("ACC", acc), ("MUTE", mute), ("DF", dfam), ("BF", bfam), ("DW", dw), ("BW", bw)):
        style = style.replace(k, v)
    code = GF(*fonts) + f'<main class="sp">{body}</main>\n<style>\n{style}\n</style>\n'
    fx(slug, name, "Fonts", summary, ["typography", "google-fonts", "pairing", "specimen", "organic"], FSP + [("motif", {"sprig": "leafy sprig swaying from its base", "fern": "fern frond drawing itself in line", "sun": "dashed sun rings turning", "seeds": "phyllotaxis seed head rotating", "pebbles": "three river pebbles slowly reshaping", "bloom": "eight-petal bloom turning", "ribbon": "a ribbon line drawing across the card", "tide": "tide lines rocking along the bottom"}[motif])], code)


def fam(n, g): return f"'{n}',{g}"


SPEC("font-alegreya-herbarium", "Herbarium Alegreya",
     "Calligraphic Alegreya italics over Alegreya Sans notes on an herbarium-sheet cream, with a leafy sprig swaying gently at the edge of the card.",
     "Alegreya", "ital,wght@0,500;0,700;1,500", fam("Alegreya", "serif"), "500", "Alegreya Sans", "wght@400", fam("Alegreya Sans", "sans-serif"), "400",
     ("#f3eedf", "#22301f", "#5d7a45", "#7b7d68"), "sprig", "Collected on the <em>north slope.</em>",
     "A calligraphic serif with a lively, pen-made rhythm and its matching sans for labels, ideal for botanical journals and garden studios.", "Ag", "Specimen no. 214")
SPEC("font-caveat-field-journal", "Field Journal Caveat",
     "Brisk Caveat handwriting heads a pencil-grid field journal page set in Lora, while a fern frond draws itself in fine line beside the notes.",
     "Caveat", "wght@500;700", fam("Caveat", "cursive"), "700", "Lora", "ital,wght@0,400;1,400", fam("Lora", "serif"), "400",
     ("#f7f4ea", "#2b2a24", "#3f6b5a", "#8a8676"), "fern", "Saw three herons at the far bank",
     "A natural, quick handwriting for headings and margin notes, grounded by a calm, well-built text serif.", "Fk", "Day 12 &middot; Wetlands",
     extra=".sp{background:linear-gradient(#3f6b5a14 1px,transparent 1px) 0 0/100% 3.2vmin,linear-gradient(90deg,#3f6b5a14 1px,transparent 1px) 0 0/3.2vmin 100%,var(--bg)}h1{font-size:9.4vmin;transform:rotate(-1.5deg)}")
SPEC("font-young-serif-greenhouse", "Greenhouse Young Serif",
     "Soft, sturdy Young Serif headlines on sage green with crisp Instrument Sans text, warmed by slowly turning dashed sun rings in the corner.",
     "Young Serif", "", fam("Young Serif", "serif"), "400", "Instrument Sans", "wght@400", fam("Instrument Sans", "sans-serif"), "400",
     ("#dfe6d3", "#1f2b1c", "#a2643c", "#6c7563"), "sun", "Tomatoes, ripening in glass",
     "A heavy, friendly old-style serif with rounded details, paired with a neat grotesk for prices, labels and timetables.", "Rt", "Glasshouse no. 3",
     weights=("Regular", "Display", "Text"))
SPEC("font-amatic-market-garden", "Market Garden Amatic",
     "Tall, hand-drawn Amatic SC capitals chalked on a dark green board with rounded Nunito text, beside a slowly turning sunflower seed spiral.",
     "Amatic SC", "wght@700", fam("Amatic SC", "cursive"), "700", "Nunito", "wght@400;700", fam("Nunito", "sans-serif"), "400",
     ("#1e3326", "#f1eee2", "#e9c46a", "#9fb2a0"), "seeds", "FRESH FROM THE PLOT TODAY",
     "Narrow, sketched capitals that read like a chalkboard sign, softened by a round, friendly sans for the small print.", "Kh", "Saturday market",
     extra="h1{font-size:11vmin;letter-spacing:.04em}.sp::after{content:'';position:absolute;inset:0;background:" + GRAIN + ";opacity:.18;mix-blend-mode:screen;pointer-events:none}")
SPEC("font-gloock-clay-studio", "Clay Studio Gloock",
     "Sculptural, high-contrast Gloock on terracotta with clean Figtree text and three river pebbles that slowly reshape like wet clay.",
     "Gloock", "", fam("Gloock", "serif"), "400", "Figtree", "wght@400", fam("Figtree", "sans-serif"), "400",
     ("#c9765a", "#2a1712", "#f3dccb", "#5a2f22"), "pebbles", "Thrown, trimmed and <em>fired twice.</em>",
     "A dramatic display serif with sculpted curves, paired with an even geometric sans for a ceramics studio or craft shop.", "Qe", "Stoneware &middot; Kiln 4",
     extra="h1 em{color:var(--acc)}.g{color:#f3dccb}")
SPEC("font-goudy-pressed-flowers", "Pressed Flower Goudy",
     "An old-world Sorts Mill Goudy specimen on blush paper with Karla captions and a slowly turning eight-petal bloom, like a page from a flower press.",
     "Sorts Mill Goudy", "ital@0;1", fam("Sorts Mill Goudy", "serif"), "400", "Karla", "wght@400", fam("Karla", "sans-serif"), "400",
     ("#f4e4df", "#3a2128", "#b15c6c", "#8d6f72"), "bloom", "<em>Violets,</em> kept between pages",
     "A revival of a classic old-style face with warm italics, balanced by a compact grotesk for captions and dates.", "Vf", "Pressed May 1931",
     weights=("Roman", "Italic", "Small caps"))
SPEC("font-pinyon-meadow-letter", "Meadow Letter Pinyon",
     "Flowing Pinyon Script greets you over Spectral body text on warm linen, with a fine ribbon line drawing itself across the card like a pen stroke.",
     "Pinyon Script", "", fam("Pinyon Script", "cursive"), "400", "Spectral", "ital,wght@0,300;1,300", fam("Spectral", "serif"), "300",
     ("#f2ece0", "#2c2620", "#8a6f4e", "#8a8070"), "ribbon", "Dearest, the wildflowers came back",
     "A formal copperplate script for greetings and names, paired with a light, literary text serif for the letter itself.", "Lm", "From the cottage",
     extra="h1{font-size:9.6vmin;line-height:1.15}")
SPEC("font-bricolage-tidepool", "Tidepool Bricolage",
     "Expressive, ink-trapped Bricolage Grotesque in deep sea blue over a Newsreader text column, with tide lines gently rocking along the foot of the card.",
     "Bricolage Grotesque", "opsz,wght@12..96,700", fam("Bricolage Grotesque", "sans-serif"), "700", "Newsreader", "ital,opsz,wght@0,6..72,400;1,6..72,400", fam("Newsreader", "serif"), "400",
     ("#0f2c3a", "#e9f1ee", "#7cc9c0", "#8fb0b2"), "tide", "What the tide leaves behind",
     "A quirky contemporary grotesk with optical sizes and ink traps for headlines, set over a calm editorial serif for long reads.", "Sw", "Coastal survey",
     weights=("Bold", "Italic", "Display"))

# ============================================================================ BUTTONS & HOVER
BPAR = [("colours", "hex values in the CSS"), (":hover,.demo", "hover state; the .demo class only drives the preview"), ("transition / animation", "timing and easing")]

ROUGH = '<svg width="0" height="0" style="position:absolute"><filter id="rgh"><feTurbulence type="fractalNoise" baseFrequency=".05" numOctaves="2" seed="3"/><feDisplacementMap in="SourceGraphic" scale="2.5"/></filter></svg>'
fx("sketchy-pencil-button", "Sketchy Pencil Button", "Buttons & Hover",
   "A button drawn in pencil on paper: a double, wobbly outline that redraws itself on hover while diagonal graphite hatching scribbles in to fill it.",
   ["button", "svg", "hand-drawn", "sketch", "paper"],
   BPAR + [("hatch angle", "repeating-linear-gradient(-55deg,…)"), ("steps(7)", "jerky hand-drawn fill timing")],
   GF("Patrick Hand") + btn(ROUGH + '<button class="fx"><svg class="ol" viewBox="0 0 220 64" preserveAspectRatio="none" aria-hidden="true"><path pathLength="1" d="M5 7 C 70 2, 150 9, 215 4 C 218 22, 214 44, 216 59 C 150 62, 80 57, 4 60 C 6 42, 2 24, 5 7"/><path pathLength="1" d="M8 4 C 80 8, 140 2, 212 8 C 214 26, 217 40, 213 62 C 140 58, 70 63, 7 57 C 3 40, 9 20, 8 4"/></svg><i class="ht"></i><span>Start sketching</span></button>',
   ".fx{font:400 24px/1 'Patrick Hand',cursive;color:#2b2a24;background:none;padding:18px 40px;border-radius:0}.fx span{position:relative}"
   ".ol{position:absolute;inset:-4px;width:calc(100% + 8px);height:calc(100% + 8px);overflow:visible;filter:url(#rgh)}.ol path{fill:none;stroke:#2b2a24;stroke-width:2;stroke-linecap:round;stroke-dasharray:1 1;stroke-dashoffset:0;vector-effect:non-scaling-stroke}.ol path+path{opacity:.55}"
   ".ht{position:absolute;inset:5px;background:repeating-linear-gradient(-55deg,#2b2a2455 0 1.5px,#0000 1.5px 6px);clip-path:inset(0 100% 0 0);transition:clip-path .55s steps(7);filter:url(#rgh)}"
   ".fx:hover .ht,.fx.demo .ht{clip-path:inset(0 0 0 0)}.fx:hover .ol path,.fx.demo .ol path{animation:rd .6s ease-out both}.fx:hover .ol path+path,.fx.demo .ol path+path{animation-delay:.15s}"
   "@keyframes rd{from{stroke-dashoffset:1}to{stroke-dashoffset:0}}", "#f4f0e4", "#2b2a24"))

LEAVES = ''.join(f'<b class="lv" style="--x:{x}%;--r:{r}deg;--dl:{dl}s"></b>' for x, r, dl in [(14, -40, 0), (30, 25, .08), (52, -20, .16), (70, 35, .24), (86, -30, .32)])
fx("sprouting-button", "Sprouting Button", "Buttons & Hover",
   "A moss-green pill that comes alive on hover: small leaves sprout from its top edge one after another and a fresh green fill grows up from the soil line.",
   ["button", "css", "botanical", "growth", "nature"],
   BPAR + [("--x / --r", "position and angle of each leaf"), ("--dl", "sprout stagger")],
   btn('<button class="fx">' + LEAVES + '<span>Plant a seed</span></button>',
   ".fx{color:#2f4a2a;background:#eef3e2;box-shadow:inset 0 0 0 2px #4f7a3a;overflow:visible;isolation:isolate}.fx span{position:relative;z-index:1;transition:color .4s}"
   ".fx::before{content:'';position:absolute;inset:0;border-radius:inherit;background:linear-gradient(#6b9a4a,#4f7a3a);clip-path:inset(100% 0 0 0 round 980px);transition:clip-path .55s cubic-bezier(.3,.7,.3,1)}"
   ".lv{position:absolute;left:var(--x);top:2px;width:14px;height:9px;border-radius:0 100% 0 100%;background:#6b9a4a;transform-origin:0 100%;transform:rotate(var(--r)) scale(0);transition:transform .45s cubic-bezier(.3,1.6,.5,1);transition-delay:var(--dl)}"
   ".lv:nth-child(even){border-radius:100% 0 100% 0;background:#8bb562}"
   ".fx:hover::before,.fx.demo::before{clip-path:inset(0 0 0 0 round 980px)}.fx:hover span,.fx.demo span{color:#f4f7ec}.fx:hover .lv,.fx.demo .lv{transform:rotate(var(--r)) translateY(-10px) scale(1)}", "#f5f1e4", "#2f4a2a"))

fx("watercolor-fill-button", "Watercolor Fill Button", "Buttons & Hover",
   "Hovering drops a wet wash of ultramarine into a paper button: the pigment spreads out from the left with ragged, darker drying edges and soft granulation.",
   ["button", "svg-filter", "watercolor", "paint", "art"],
   BPAR + [("#3c64a8", "pigment colour"), ("scale=\"14\"", "raggedness of the wash edge"), ("inset box-shadow", "the darker drying rim")],
   btn('<svg width="0" height="0" style="position:absolute"><filter id="wc" x="-20%" y="-40%" width="140%" height="180%"><feTurbulence type="fractalNoise" baseFrequency=".035" numOctaves="3" seed="5"/><feDisplacementMap in="SourceGraphic" scale="14"/></filter></svg>'
       '<button class="fx"><i class="wa"></i><span>View the series</span></button>' + PAPER,
   ".fx{color:#1e2a44;background:#fbf8f1;border-radius:6px;padding:18px 36px;box-shadow:0 1px 0 #0001,0 8px 20px #1e2a4414;overflow:hidden;isolation:isolate;font-family:Georgia,serif;font-weight:400;letter-spacing:.02em}.fx span{position:relative;transition:color .6s .1s}"
   ".wa{position:absolute;left:-30%;top:-40%;width:70%;height:180%;border-radius:50%;background:radial-gradient(closest-side,#3c64a8cc,#3c64a8aa 70%,#2a4a88 100%);box-shadow:inset 0 0 10px 4px #1f3a74aa;filter:url(#wc);transform:scale(0);transform-origin:20% 50%;opacity:.9;mix-blend-mode:multiply;transition:transform .9s cubic-bezier(.2,.7,.2,1)}"
   ".fx:hover .wa,.fx.demo .wa{transform:scale(3.4)}.fx:hover span,.fx.demo span{color:#fbf8f1}" + PAPER_CSS, "#efe9dc", "#1e2a44"))

fx("clay-press-button", "Clay Press Button", "Buttons & Hover",
   "A soft, puffy claymorphism button in apricot clay that squishes like modelling dough on hover and presses into a deep, rounded dent when clicked.",
   ["button", "css", "clay", "soft", "playful"],
   BPAR + [("inset shadows", "the moulded highlight and shade"), ("scale(1.06,.92)", "the squish on hover"), (":active", "pressed dent")],
   GF("Fredoka:wght@600") + btn('<button class="fx">Make something</button>',
   ".fx{font:600 19px/1 'Fredoka',sans-serif;color:#7a3a1e;background:#f6b48a;padding:22px 42px;border-radius:32px;box-shadow:inset 6px 6px 12px #ffd9c0,inset -8px -10px 16px #d9805a,0 14px 24px #c46a4450,0 4px 8px #c46a4430;transition:transform .35s cubic-bezier(.3,1.6,.5,1),box-shadow .3s}"
   ".fx:hover,.fx.demo{animation:sq .6s cubic-bezier(.3,1.4,.5,1)}.fx:active{transform:scale(.96);box-shadow:inset 10px 12px 18px #c9704a,inset -6px -6px 12px #ffd2b6,0 4px 8px #c46a4430}"
   "@keyframes sq{30%{transform:scale(1.06,.92)}55%{transform:scale(.97,1.04)}75%{transform:scale(1.02,.98)}100%{transform:none}}", "#fbe4d2", "#7a3a1e"))

fx("origami-fold-button", "Origami Fold Button", "Buttons & Hover",
   "A crisp paper button whose right half folds over along a centre crease on hover like an origami flap, revealing a second colour with soft shading in the fold.",
   ["button", "3d", "paper", "origami", "css"],
   BPAR + [("perspective(600px)", "depth of the fold"), ("rotateY(-180deg)", "how far the flap folds"), ("crease gradients", "shading of each paper face")],
   btn('<button class="fx"><span class="a">Fold here</span><i class="fl"><b>Unfold</b></i></button>',
   ".fx{color:#2a2420;background:linear-gradient(90deg,#f6f0e4 50%,#ece4d4 50%);border-radius:4px;padding:20px 44px;box-shadow:0 10px 24px #3a2a1a22,0 2px 4px #3a2a1a22;perspective:600px;font-family:Georgia,serif;font-weight:400;letter-spacing:.06em}"
   ".fx .a{position:relative}.fl{position:absolute;top:0;bottom:0;left:50%;right:0;transform-origin:0 50%;transform-style:preserve-3d;transition:transform .7s cubic-bezier(.6,0,.2,1)}"
   ".fl::before,.fl::after{content:'';position:absolute;inset:0;border-radius:0 4px 4px 0;backface-visibility:hidden}.fl::before{background:linear-gradient(90deg,#e2d8c4,#f4ede0)}"
   ".fl::after{background:linear-gradient(270deg,#d9603f,#c24f33);transform:rotateY(180deg);border-radius:4px 0 0 4px}"
   ".fl b{position:absolute;inset:0;display:grid;place-items:center;transform:rotateY(180deg);backface-visibility:hidden;color:#fff4ea;font-weight:400;z-index:1}"
   ".fx:hover .fl,.fx.demo .fl{transform:rotateY(-180deg)}", "#e9e1d2", "#2a2420"))

fx("ink-drop-button", "Ink Drop Button", "Buttons & Hover",
   "On hover a bead of black ink drips down from the top edge into a pale button and spreads into a gooey pool that floods it, turning the label white.",
   ["button", "svg-filter", "gooey", "ink", "css"],
   BPAR + [("feColorMatrix 18 -8", "how strongly the drop and pool merge"), ("dr / sp", "drip then spread timing")],
   btn('<svg width="0" height="0" style="position:absolute"><filter id="goo"><feGaussianBlur in="SourceGraphic" stdDeviation="5" result="b"/><feColorMatrix in="b" mode="matrix" values="1 0 0 0 0  0 1 0 0 0  0 0 1 0 0  0 0 0 18 -8"/></filter></svg>'
       '<button class="fx"><i class="ink"><b class="dp"></b><b class="pl"></b></i><span>Read the essay</span></button>',
   ".fx{color:#141414;background:#f2efe8;border-radius:14px;padding:20px 40px;box-shadow:inset 0 0 0 1.5px #141414;overflow:hidden;font-family:Georgia,serif;font-weight:400}.fx span{position:relative;transition:color .3s .5s}"
   ".ink{position:absolute;inset:-12px;filter:url(#goo)}.ink b{position:absolute;background:#141414;border-radius:50%}"
   ".dp{left:50%;top:-10px;width:16px;height:22px;margin-left:-8px;border-radius:50% 50% 50% 50%/60% 60% 40% 40%;transform:translateY(-30px)}"
   ".pl{left:50%;top:50%;width:30px;height:30px;margin:-15px;transform:scale(0)}"
   ".fx:hover .dp,.fx.demo .dp{animation:dr .55s cubic-bezier(.5,0,.8,.4) forwards}.fx:hover .pl,.fx.demo .pl{animation:sp .8s cubic-bezier(.2,.8,.2,1) .42s forwards}.fx:hover span,.fx.demo span{color:#f2efe8}"
   "@keyframes dr{0%{transform:translateY(-30px)}60%{transform:translateY(10px) scaleY(1.3)}100%{transform:translateY(44px) scale(.6)}}@keyframes sp{to{transform:scale(9)}}", "#e7e2d6", "#141414"))

fx("pebble-ripple-button", "Pebble Ripple Button", "Buttons & Hover",
   "A smooth river-stone button resting on still water; hovering makes it dip slightly and sends three soft rings rippling outward across the surface.",
   ["button", "css", "water", "ripple", "nature"],
   BPAR + [("border-radius", "the organic pebble outline"), ("rp 2.4s", "ripple speed"), ("scale(2.6)", "how far each ring travels")],
   btn('<div class="pond"><button class="fx"><i class="rg"></i><i class="rg"></i><i class="rg"></i><span>Dive in</span></button></div>',
   ".pond{position:fixed;inset:0;display:grid;place-items:center;background:radial-gradient(ellipse at 50% 45%,#5f8f8c,#2f5654 70%)}"
   ".fx{color:#eef2ec;background:radial-gradient(circle at 35% 30%,#8e9a8e,#5e6b62 70%);border-radius:58% 42% 52% 48%/56% 52% 48% 44%;padding:22px 46px;box-shadow:inset -6px -8px 14px #0005,inset 5px 5px 10px #fff3,0 10px 14px #0003;transition:transform .5s cubic-bezier(.3,1.4,.5,1);font-weight:500;letter-spacing:.06em}.fx span{position:relative}"
   ".rg{position:absolute;inset:-4px;border-radius:inherit;border:2px solid #e6f2ee;opacity:0;pointer-events:none}"
   ".fx:hover,.fx.demo{transform:translateY(3px) scale(.98)}.fx:hover .rg,.fx.demo .rg{animation:rp 2.4s cubic-bezier(.2,.6,.3,1) infinite}.fx .rg:nth-child(2){animation-delay:.8s}.fx .rg:nth-child(3){animation-delay:1.6s}"
   "@keyframes rp{0%{transform:scale(1);opacity:.7}100%{transform:scale(2.6,2.3);opacity:0}}", "#2f5654", "#eef2ec"))

VINE = '<svg class="vn" viewBox="0 0 120 20" preserveAspectRatio="none" aria-hidden="true"><path pathLength="1" d="M2 12 C 20 4, 30 18, 48 10 S 80 4, 96 12 S 112 14, 118 8"/></svg>' + ''.join(f'<b class="lf" style="--x:{x}%;--r:{r}deg;--dl:{dl}s"></b>' for x, r, dl in [(18, -50, .15), (42, 40, .25), (66, -45, .35), (88, 35, .45)])
fx("vine-underline-links", "Vine Underline Links", "Buttons & Hover",
   "Navigation links for a garden studio where hovering grows a wavy green vine beneath the word, its leaves popping open one by one along the stem.",
   ["links", "svg", "underline", "botanical", "nav"],
   BPAR + [("vine path", "shape of the underline"), ("--x / --r / --dl", "position, angle and timing of each leaf")],
   GF("Alegreya:ital,wght@1,500") + btn('<nav>' + ''.join(f'<a class="fx" href="#">{t}{VINE}</a>' for t in ["Gardens", "Journal", "Visit"]) + '</nav>',
   "nav{display:flex;gap:44px}.fx{font:500 italic 28px/1 'Alegreya',serif;color:#2f4a2a;padding:6px 2px;border-radius:0;text-decoration:none}"
   ".vn{position:absolute;left:0;right:0;bottom:-10px;width:100%;height:14px;overflow:visible}.vn path{fill:none;stroke:#4f7a3a;stroke-width:2;stroke-linecap:round;stroke-dasharray:1 1;stroke-dashoffset:1;vector-effect:non-scaling-stroke;transition:stroke-dashoffset .6s cubic-bezier(.4,0,.2,1)}"
   ".lf{position:absolute;left:var(--x);bottom:-6px;width:10px;height:7px;border-radius:0 100% 0 100%;background:#6b9a4a;transform-origin:0 100%;transform:rotate(var(--r)) scale(0);transition:transform .35s cubic-bezier(.3,1.6,.5,1) 0s}"
   ".fx:hover .vn path,.fx.demo .vn path{stroke-dashoffset:0}.fx:hover .lf,.fx.demo .lf{transform:rotate(var(--r)) scale(1);transition-delay:var(--dl)}", "#f3efe2", "#2f4a2a"))

# ============================================================================ LOADERS (1-4)
LPAR = [("--s", "overall size"), ("colours", "hex values in the CSS"), ("animation duration", "loop length")]


def LD(slug, name, summary, html, style, bg, fg="#f5f5f7", tags=None, params=None):
    fx(slug, name, "Loaders", summary, tags or ["loader", "css", "nature"], params or LPAR, css(html, style, bg, fg))


LD("seed-sprout-loader", "Seed Sprout Loader",
   "A seed in a little mound of soil splits open, pushes up a stem and unfolds two leaves, then the shoot settles back and the cycle starts again.",
   '<div class="l"><i class="stm"></i><i class="lf a"></i><i class="lf b"></i><i class="sd"></i><i class="so"></i></div><p>Germinating</p>',
   ".l{--s:110px;position:relative;width:var(--s);height:var(--s)}"
   ".so{position:absolute;left:5%;right:5%;bottom:0;height:24%;border-radius:50% 50% 8px 8px/100% 100% 8px 8px;background:radial-gradient(circle at 30% 30%,#8a6a4a,#5e4330)}"
   ".sd{position:absolute;left:50%;bottom:17%;width:16%;height:11%;margin-left:-8%;border-radius:50%;background:#c9a46a;animation:sd 3.2s ease-in-out infinite}"
   ".stm{position:absolute;left:50%;bottom:20%;width:5%;height:46%;margin-left:-2.5%;border-radius:4px;background:#6b9a4a;transform-origin:50% 100%;animation:st 3.2s cubic-bezier(.3,.7,.3,1) infinite}"
   ".lf{position:absolute;left:50%;bottom:62%;width:26%;height:14%;background:#8bb562;transform-origin:0 100%;animation:lf 3.2s cubic-bezier(.3,1.5,.5,1) infinite}"
   ".lf.a{border-radius:0 100% 0 100%;--r:-30deg}.lf.b{border-radius:100% 0 100% 0;--r:-150deg;background:#6b9a4a}"
   "p{margin:22px 0 0;font:500 12px system-ui;letter-spacing:.3em;text-transform:uppercase;color:#6a7a58;text-align:center}"
   "@keyframes st{0%,10%{transform:scaleY(0)}40%,82%{transform:scaleY(1)}95%,100%{transform:scaleY(0)}}"
   "@keyframes lf{0%,32%{transform:rotate(var(--r)) scale(0)}52%,80%{transform:rotate(var(--r)) scale(1)}92%,100%{transform:rotate(var(--r)) scale(0)}}"
   "@keyframes sd{0%,8%{transform:none}14%{transform:scale(1.15,.85)}20%,100%{transform:scale(.9) translateY(2px)}}",
   "#f3efe2", "#2f4a2a", params=LPAR + [("3.2s", "sprout cycle"), ("lf delays", "when the leaves open")])

LD("moon-tide-loader", "Moon Tide Loader",
   "A pale moon waxes and wanes above a little bay while the water below rises and falls with it, a slow lunar clock for longer waits.",
   '<div class="l"><i class="mn"></i><div class="bay"><i class="wv"></i><i class="wv b"></i></div></div>',
   ".l{--s:120px;position:relative;width:var(--s);height:var(--s);border-radius:50%;overflow:hidden;background:radial-gradient(circle at 50% 30%,#1f3352,#0b1424 75%);box-shadow:0 0 0 2px #ffffff14}"
   ".mn{position:absolute;left:50%;top:16%;width:30%;height:30%;margin-left:-15%;border-radius:50%;background:#f1ead4;box-shadow:0 0 18px #f1ead455;overflow:hidden}"
   ".mn::after{content:'';position:absolute;inset:0;border-radius:50%;background:#1a2b47;animation:ph 6s linear infinite}"
   ".bay{position:absolute;left:0;right:0;bottom:0;height:46%;animation:td 6s ease-in-out infinite}"
   ".wv{position:absolute;left:-50%;width:200%;top:0;bottom:-20px;border-radius:42%;background:#3d6f8a;animation:rl 4s linear infinite}.wv.b{top:8px;background:#2a5470;animation-duration:6.5s;animation-direction:reverse}"
   "@keyframes ph{0%{transform:translateX(0)}50%{transform:translateX(110%)}50.01%{transform:translateX(-110%)}100%{transform:translateX(0)}}"
   "@keyframes td{0%,100%{transform:translateY(30%)}50%{transform:translateY(-4%)}}@keyframes rl{to{transform:translateX(25%) rotate(1turn)}}",
   "#0a0f1a", params=LPAR + [("6s", "one lunar and tidal cycle"), ("translateY(30% / -4%)", "low and high tide levels")], tags=["loader", "css", "moon", "water"])

LD("leaf-spinner", "Leaf Spinner",
   "Eight leaves arranged in a wreath brighten and fade in turn like a classic activity spinner, shading from spring green to deep fern as they go round.",
   '<div class="l">' + ''.join(f'<i style="--i:{i}"></i>' for i in range(8)) + '</div>',
   ".l{--s:72px;position:relative;width:var(--s);height:var(--s)}"
   ".l i{position:absolute;left:50%;top:0;width:24%;height:36%;margin-left:-12%;border-radius:0 100% 0 100%;background:linear-gradient(135deg,#a6d36b,#3f6b33);transform-origin:50% 139%;transform:rotate(calc(var(--i)*45deg)) rotate(45deg);animation:f 1.2s linear infinite;animation-delay:calc(var(--i)*.15s - 1.2s)}"
   "@keyframes f{0%{opacity:1;filter:brightness(1.15)}100%{opacity:.18;filter:brightness(.8)}}",
   "#10180e", params=LPAR + [("8 leaves", "wreath count (change the 45deg step to match)"), ("1.2s", "one revolution")], tags=["loader", "css", "spinner", "leaves"])

LD("pigment-drop-loader", "Pigment Drop Loader",
   "A drop of rose pigment falls into a bowl of clear water, splashes, sends out rings and blooms into a soft cloud of colour that clears before the next drop.",
   '<div class="l"><i class="dp"></i><i class="cl"></i><i class="rg"></i><i class="rg b"></i></div>',
   ".l{--s:110px;position:relative;width:var(--s);height:var(--s);border-radius:50%;background:radial-gradient(circle at 50% 45%,#f4f8f8,#d7e6e8 70%);box-shadow:inset 0 -6px 14px #9fb8bd66,0 10px 24px #0002;overflow:hidden}"
   ".dp{position:absolute;left:50%;top:-14%;width:10%;height:14%;margin-left:-5%;border-radius:50% 50% 50% 50%/60% 60% 40% 40%;background:#c4456c;animation:dp 2.6s cubic-bezier(.5,0,.9,.5) infinite}"
   ".cl{position:absolute;left:50%;top:50%;width:60%;height:60%;margin:-30%;border-radius:50%;background:radial-gradient(closest-side,#c4456caa,#c4456c55 60%,#c4456c00);filter:blur(4px);transform:scale(0);animation:cl 2.6s ease-out infinite}"
   ".rg{position:absolute;left:50%;top:50%;width:30%;height:30%;margin:-15%;border-radius:50%;border:1.5px solid #ffffffcc;opacity:0;animation:rg 2.6s ease-out infinite}.rg.b{animation-delay:.18s}"
   "@keyframes dp{0%{transform:translateY(0)}34%{transform:translateY(470%)}35%,100%{transform:translateY(470%) scale(0)}}"
   "@keyframes cl{0%,34%{transform:scale(0);opacity:1}70%{transform:scale(1.3) rotate(40deg);opacity:.9}100%{transform:scale(1.6) rotate(70deg);opacity:0}}"
   "@keyframes rg{0%,34%{transform:scale(.2);opacity:0}36%{opacity:.9}80%,100%{transform:scale(3);opacity:0}}",
   "#e9eef0", params=LPAR + [("#c4456c", "pigment colour"), ("2.6s", "drop cycle")], tags=["loader", "css", "water", "watercolor"])

# ============================================================================ LOADERS (5-8)
LD("sun-arc-loader", "Sun Arc Loader",
   "A small sun rises from behind rolling hills, arcs across the sky and sets on the other side while the sky warms from dawn pink to gold and back.",
   '<div class="l"><div class="sky"></div><div class="arm"><i class="sun"></i></div><svg class="hl" viewBox="0 0 120 40" preserveAspectRatio="none" aria-hidden="true"><path d="M0 22 C 20 8, 40 30, 60 18 S 100 6, 120 20 V40 H0Z" fill="#6f8f5a"/><path d="M0 30 C 30 18, 50 36, 80 26 S 110 22, 120 28 V40 H0Z" fill="#4f7340"/></svg></div>',
   ".l{--s:130px;position:relative;width:var(--s);height:calc(var(--s)*.7);border-radius:14px;overflow:hidden;box-shadow:0 10px 24px #0003}"
   ".sky{position:absolute;inset:0;background:linear-gradient(#f6b99a,#fbe2c2);animation:sk 4s ease-in-out infinite}"
   ".arm{position:absolute;left:50%;bottom:-22%;width:0;height:0;animation:ar 4s linear infinite}"
   ".sun{position:absolute;left:calc(var(--s)*-.075);top:calc(var(--s)*-.62);width:calc(var(--s)*.15);height:calc(var(--s)*.15);border-radius:50%;background:#ffd46b;box-shadow:0 0 14px #ffc94a}"
   ".hl{position:absolute;left:0;right:0;bottom:0;width:100%;height:45%}"
   "@keyframes ar{from{transform:rotate(-75deg)}to{transform:rotate(75deg)}}"
   "@keyframes sk{0%,100%{background:linear-gradient(#e7a0a0,#f8d2b8)}50%{background:linear-gradient(#8fc3ea,#fbe9c6)}}",
   "#f3ede2", params=LPAR + [("4s", "sunrise to sunset"), ("rotate(-75deg / 75deg)", "arc span"), ("sky stops", "dawn and noon colours")], tags=["loader", "css", "sun", "landscape"])

LD("enso-loader", "Enso Brush Loader",
   "A zen ensō circle is painted in one breath of sumi ink with a ragged dry-brush edge, rests a moment and dissolves, the opening shifting a little each round.",
   '<svg class="l" viewBox="0 0 120 120" aria-hidden="true"><defs><filter id="en" x="-20%" y="-20%" width="140%" height="140%"><feTurbulence type="fractalNoise" baseFrequency=".09" numOctaves="2" seed="6"/><feDisplacementMap in="SourceGraphic" scale="5"/></filter></defs>'
   '<g filter="url(#en)"><circle class="a" cx="60" cy="60" r="44" pathLength="1"/><circle class="b" cx="60" cy="60" r="42" pathLength="1"/></g></svg>',
   ".l{--s:120px;width:var(--s);height:var(--s);animation:rt 9s linear infinite}"
   ".l circle{fill:none;stroke:#1b1a1e;stroke-linecap:round;stroke-dasharray:1 1;transform:rotate(-80deg);transform-origin:60px 60px}"
   ".a{stroke-width:9;animation:dw 3s cubic-bezier(.6,.1,.3,1) infinite}.b{stroke-width:4;opacity:.55;animation:dw 3s cubic-bezier(.6,.1,.3,1) infinite .08s}"
   "@keyframes dw{0%{stroke-dashoffset:1;opacity:1}45%{stroke-dashoffset:.08;opacity:1}75%{stroke-dashoffset:.08;opacity:1}100%{stroke-dashoffset:.08;opacity:0}}@keyframes rt{to{transform:rotate(1turn)}}",
   "#efe9dc", params=LPAR + [("stroke-width 9 / 4", "body and dry edge of the brush"), (".08", "size of the gap left open"), ("scale=\"5\"", "brush roughness")], tags=["loader", "svg", "ink", "zen"])

LD("blooming-petal-loader", "Blooming Petal Loader",
   "Six blush petals open around a golden centre like a flower greeting the morning, close again and turn a little further each time.",
   '<div class="l">' + ''.join(f'<i style="--i:{i}"></i>' for i in range(6)) + '<b></b></div>',
   ".l{--s:96px;position:relative;width:var(--s);height:var(--s);animation:rt 6s linear infinite}"
   ".l i{position:absolute;left:50%;top:50%;width:30%;height:46%;margin-left:-15%;border-radius:50% 50% 50% 50%/70% 70% 30% 30%;background:linear-gradient(#f7c2cf,#e07a96);transform-origin:50% 0;transform:rotate(calc(var(--i)*60deg)) translateY(0) scaleY(.2);animation:op 2s cubic-bezier(.4,0,.2,1) infinite alternate;opacity:.92}"
   ".l b{position:absolute;left:50%;top:50%;width:22%;height:22%;margin:-11%;border-radius:50%;background:radial-gradient(circle at 35% 35%,#fbe08a,#e0a72e);box-shadow:0 0 0 3px #f3c03a44}"
   "@keyframes op{from{transform:rotate(calc(var(--i)*60deg + 180deg)) scaleY(.25) scaleX(.6)}to{transform:rotate(calc(var(--i)*60deg + 180deg)) scaleY(1) scaleX(1)}}@keyframes rt{to{transform:rotate(1turn)}}",
   "#2a1a22", params=LPAR + [("6 petals", "petal count (60deg step)"), ("2s", "open and close time")], tags=["loader", "css", "flower", "bloom"])

LD("wheat-sway-loader", "Wheat Sway Loader",
   "Five ears of wheat sway one after another in a soft breeze, a gentle wave travelling across the little field while you wait.",
   '<div class="l">' + ''.join(f'<i style="--i:{i}"><b></b></i>' for i in range(5)) + '</div>',
   ".l{--s:110px;display:flex;gap:calc(var(--s)*.1);align-items:flex-end;height:var(--s)}"
   ".l i{position:relative;width:2px;height:70%;background:#c9a24e;transform-origin:50% 100%;animation:sw 1.8s ease-in-out infinite;animation-delay:calc(var(--i)*.14s)}"
   ".l i:nth-child(odd){height:82%}"
   ".l b{position:absolute;left:50%;top:-30%;width:9px;height:34%;margin-left:-4.5px;border-radius:50%;background:radial-gradient(ellipse 30% 14% at 30% 20%,#f1d58a 90%,#0000),radial-gradient(ellipse 30% 14% at 70% 35%,#f1d58a 90%,#0000),radial-gradient(ellipse 30% 14% at 30% 50%,#e8c46a 90%,#0000),radial-gradient(ellipse 30% 14% at 70% 65%,#e8c46a 90%,#0000),radial-gradient(ellipse 30% 14% at 30% 80%,#d9ae4f 90%,#0000),linear-gradient(#c9a24e,#c9a24e) 50% 0/1.5px 100% no-repeat}"
   ".l b::before{content:'';position:absolute;left:50%;top:-40%;width:1px;height:50%;background:#e8c46a;transform:rotate(-12deg)}"
   "@keyframes sw{0%,100%{transform:rotate(-10deg)}50%{transform:rotate(10deg)}}",
   "#2e2416", params=LPAR + [(".14s", "wave delay between stalks"), ("rotate(±10deg)", "sway amplitude")], tags=["loader", "css", "wheat", "wind"])

# ============================================================================ 3D
E3 = r'''
function X3(p,yaw,pit){let c=Math.cos(yaw),s=Math.sin(yaw);const x1=p[0]*c+p[2]*s,z1=-p[0]*s+p[2]*c;c=Math.cos(pit);s=Math.sin(pit);return[x1,p[1]*c-z1*s,p[1]*s+z1*c]}
function render3(F,yaw,pit,cx,cy,S,D,L,amb){const out=[];
 for(const f of F){const o=f.o||[0,0,0],q=f.p.map(p=>X3([p[0]+o[0],p[1]+o[1],p[2]+o[2]],yaw,pit));let z=0;for(const v of q)z+=v[2];z/=q.length;
  const a=[q[1][0]-q[0][0],q[1][1]-q[0][1],q[1][2]-q[0][2]],b=[q[2][0]-q[0][0],q[2][1]-q[0][1],q[2][2]-q[0][2]];let n=[a[1]*b[2]-a[2]*b[1],a[2]*b[0]-a[0]*b[2],a[0]*b[1]-a[1]*b[0]];const l=Math.hypot(n[0],n[1],n[2])||1;n=[n[0]/l,n[1]/l,n[2]/l];if(n[2]>0)n=[-n[0],-n[1],-n[2]];
  const df=Math.max(0,n[0]*L[0]+n[1]*L[1]+n[2]*L[2]),k=amb+df*(1-amb);out.push({z,q,col:`rgb(${f.c[0]*k|0},${f.c[1]*k|0},${f.c[2]*k|0})`})}
 out.sort((u,v)=>v.z-u.z);x.lineJoin='round';
 for(const f of out){x.beginPath();f.q.forEach((v,i)=>{const kk=S*D/(D+v[2]),X=cx+v[0]*kk,Y=cy-v[1]*kk;i?x.lineTo(X,Y):x.moveTo(X,Y)});x.closePath();x.fillStyle=f.col;x.fill();x.strokeStyle=f.col;x.lineWidth=.8*d;x.stroke()}}
function ring(n,r,y,j,sd){const a=[];for(let i=0;i<n;i++){const t=i/n*TAU,rr=r*(1+(hs(i,sd)-.5)*j);a.push([Math.cos(t)*rr,y+(hs(i,sd+9)-.5)*j*r*.3,Math.sin(t)*rr])}return a}
function band(F,A,B,c,o){const n=A.length;for(let i=0;i<n;i++){const k=(i+1)%n;F.push({p:[A[i],A[k],B[k],B[i]],c:typeof c=='function'?c(i):c,o})}}
function fan(F,A,P,c,o){const n=A.length;for(let i=0;i<n;i++)F.push({p:[A[i],A[(i+1)%n],P],c:typeof c=='function'?c(i):c,o})}
'''

KV("floating-islands", "Floating Islands", "3D",
   "Low-poly floating islands drift and bob in a pastel sky: grassy tops with pine trees, jagged rock roots hanging below and a thin waterfall spilling off the edge, turning slowly in the light.",
   ["canvas", "3d", "low-poly", "fantasy", "landscape"],
   [("island()", "radius, rock depth and tree count of each island"), ("L", "light direction"), ("yaw speed", "turntable rotation"), ("pointer", "tilts the view")],
   "#cfe3f0", E3 + r'''
let F=[],I=[],W=[];
function island(o,R,sd,trees){const top=ring(12,R,0,.18,sd),side=ring(12,R*.96,-.14*R,.18,sd),r1=ring(12,R*.78,-.45*R,.35,sd+3),r2=ring(12,R*.45,-.85*R,.4,sd+5);
 fan(F,top,[0,.07*R,0],i=>hs(i,sd)<.5?[128,182,104]:[112,168,92],o);band(F,top,side,[86,138,72],o);band(F,side,r1,i=>hs(i,sd+1)<.5?[150,128,108]:[128,108,92],o);band(F,r1,r2,i=>hs(i,sd+2)<.5?[118,100,88]:[100,86,78],o);fan(F,r2,[0,-1.35*R,0],[84,72,66],o);
 for(let t=0;t<trees;t++){const a=hs(t,sd+7)*TAU,rr=R*(.15+hs(t,sd+8)*.5),tx=Math.cos(a)*rr,tz=Math.sin(a)*rr,s=R*(.5+hs(t,sd+4)*.35);
  const tr=ring(5,.05*s,.03*R,0,1).map(p=>[p[0]+tx,p[1],p[2]+tz]),tt=ring(5,.04*s,.3*s,0,1).map(p=>[p[0]+tx,p[1],p[2]+tz]);band(F,tr,tt,[110,80,60],o);
  for(let k=0;k<3;k++){const b=ring(7,s*(.3-k*.07),.25*s+k*.22*s,0,1).map(p=>[p[0]+tx,p[1],p[2]+tz]);fan(F,b,[tx,.25*s+k*.22*s+.42*s,tz],k%2?[64,118,74]:[52,104,66],o)}}}
onsize=()=>{F=[];I=[{o:[0,0,0],R:1,ph:0},{o:[0,0,0],R:.42,ph:2,a:0},{o:[0,0,0],R:.3,ph:4,a:3}];island(I[0].o,1,3,4);island(I[1].o,.42,11,1);island(I[2].o,.3,17,1);W=[]};
function frame(){const g=x.createLinearGradient(0,0,0,h);g.addColorStop(0,'#a9cbe8');g.addColorStop(.6,'#f3d9d0');g.addColorStop(1,'#f8e7d4');x.fillStyle=g;x.fillRect(0,0,w,h);
 const cl=(cx,cy,s,a)=>{x.fillStyle=`rgba(255,255,255,${a})`;for(let k=0;k<4;k++){x.beginPath();x.ellipse(cx+(k-1.5)*s*.6,cy-(k%2)*s*.2,s*.55,s*.3,0,0,TAU);x.fill()}};
 for(let i=0;i<4;i++)cl(((hs(i,1)*w+T*8*d*(1+i*.3))%(w*1.3))-w*.15,h*(.15+hs(i,2)*.6),(40+hs(i,3)*50)*d,.55);
 I[0].o[1]=Math.sin(T*.8)*.05;I[1].a+=DT*.15;I[2].a+=DT*.11;I[1].o[0]=Math.cos(I[1].a)*1.9;I[1].o[2]=Math.sin(I[1].a)*1.9;I[1].o[1]=.55+Math.sin(T*.9+2)*.06;I[2].o[0]=Math.cos(I[2].a)*2.2;I[2].o[2]=Math.sin(I[2].a)*2.2;I[2].o[1]=-.4+Math.sin(T*.7+4)*.06;
 const yaw=T*.12+(m.x/w-.5)*.8,pit=.28+(m.y/h-.5)*.25,S=Math.min(w,h)*.3,L=[-.45,.75,-.5];render3(F,yaw,pit,w/2,h*.47,S,6,L,.45);
 if(!RM)for(let k=0;k<3;k++)W.push({p:[.98,-.02,0],v:[.01,0,0],l:1});W=W.filter(q=>(q.l-=.012)>0);x.fillStyle='rgba(225,242,255,.8)';
 for(const q of W){q.v[1]-=.0016;q.p[0]+=q.v[0];q.p[1]+=q.v[1];const o=I[0].o,v=X3([q.p[0]+o[0],q.p[1]+o[1],q.p[2]+o[2]],yaw,pit),kk=S*6/(6+v[2]);x.globalAlpha=q.l;x.fillRect(w/2+v[0]*kk,h*.47-v[1]*kk,1.6*d,3*d)}x.globalAlpha=1;
 cl(w*.18,h*.82,70*d,.7);cl(w*.86,h*.72,55*d,.6)}''')

KV("low-poly-valley", "Low-poly Valley", "3D",
   "A faceted low-poly landscape turns on a slow turntable: a river winds through a green valley between forested slopes, rocky ridges and snow-capped peaks, its water gently shimmering.",
   ["canvas", "3d", "low-poly", "terrain", "landscape"],
   [("G", "grid resolution (default 26)"), ("heights", "noise scale and valley shape"), ("BANDS", "colour by altitude: water, sand, grass, forest, rock, snow")],
   "#e9e3d6", E3 + r'''
const G=26;let F=[],P=[],WV=[];
function band2(y){return y<.001?[70,140,170]:y<.04?[214,196,150]:y<.25?[120,170,90]:y<.48?[70,120,72]:y<.7?[130,120,112]:[240,242,246]}
onsize=()=>{P=[];WV=[];for(let j=0;j<=G;j++){P.push([]);for(let i=0;i<=G;i++){const u=i/G*2-1,v=j/G*2-1,rv=Math.abs(v-.25*Math.sin(u*3.2));let y=Math.pow(fb(u*1.6+4,v*1.6+2),1.8)*1.9*Math.min(1,Math.pow(rv/.55,1.6))-.06;const edge=Math.max(Math.abs(u),Math.abs(v));y*=1-Math.pow(edge,8)*.2;const p=[u*1.7,Math.max(0,y),v*1.7];if(y<=0)WV.push([p,i,j]);P[j].push(p)}}
 F=[];for(let j=0;j<G;j++)for(let i=0;i<G;i++){const a=P[j][i],b=P[j][i+1],c2=P[j+1][i+1],e=P[j+1][i];for(const tri of(hs(i,j)<.5?[[a,b,c2],[a,c2,e]]:[[a,b,e],[b,c2,e]])){const y=(tri[0][1]+tri[1][1]+tri[2][1])/3,c=band2(y),jt=.92+hs(i*7+j,tri.length+i)*.16;F.push({p:tri,c:c.map(v=>Math.min(255,v*jt))})}}
 const S=1.7,bot=-.25,sides=[];for(let i=0;i<G;i++){sides.push([P[0][i],P[0][i+1],[P[0][i+1][0],bot,-S],[P[0][i][0],bot,-S]],[P[G][i+1],P[G][i],[P[G][i][0],bot,S],[P[G][i+1][0],bot,S]],[P[i+1][0],P[i][0],[-S,bot,P[i][0][2]],[-S,bot,P[i+1][0][2]]],[P[i][G],P[i+1][G],[S,bot,P[i+1][G][2]],[S,bot,P[i][G][2]]])}
 for(const s of sides)F.push({p:s,c:[120,96,74]})};
function frame(){const g=x.createLinearGradient(0,0,0,h);g.addColorStop(0,'#d6e6ee');g.addColorStop(1,'#f1e9da');x.fillStyle=g;x.fillRect(0,0,w,h);
 for(const[p,i,j]of WV)p[1]=Math.sin(T*1.6+i*.8+j*.6)*.012;
 x.fillStyle='rgba(60,50,40,.12)';x.beginPath();x.ellipse(w/2,h*.72,Math.min(w,h)*.5,Math.min(w,h)*.12,0,0,TAU);x.fill();
 render3(F,T*.12+(m.x/w-.5)*.6,.6+(m.y/h-.5)*.2,w/2,h*.52,Math.min(w,h)*.27,5,[-.4,.8,-.45],.5)}''')

SH("cloudy-planet", "Cloudy Planet",
   "A small blue-green world turns in space with oceans, continents and white ice caps, while its own weather layer of clouds drifts at a different speed and a thin atmosphere glows at the edge.",
   ["planet", "space", "sphere", "procedural"],
   [("rot / crot", "spin of the surface and the cloud layer"), ("L", "sun direction"), ("land threshold .52", "ocean to land ratio")],
r"""
vec2 mp=(m-.5)*.6;float R=.72;vec3 L=normalize(vec3(-.7+mp.x,.35+mp.y,.6));
vec2 sg=floor(gl_FragCoord.xy/2.);col=vec3(.01,.012,.03)+vec3(.8,.85,1.)*smoothstep(.996,1.,h(sg))*.8;
float rr=length(uv);
if(rr<R){vec3 nn=vec3(uv/R,sqrt(1.-dot(uv,uv)/(R*R)));
 float a=t*.08,ca=cos(a),sa=sin(a);vec3 q=vec3(nn.x*ca+nn.z*sa,nn.y,-nn.x*sa+nn.z*ca);vec3 bw=abs(q)/(abs(q.x)+abs(q.y)+abs(q.z));
 float land=fbm(q.yz*2.2+3.)*bw.x+fbm(q.zx*2.2+7.)*bw.y+fbm(q.xy*2.2+11.)*bw.z;
 vec3 sea=mix(vec3(.02,.12,.32),vec3(.06,.32,.5),smoothstep(.3,.52,land));vec3 grd=mix(vec3(.28,.48,.2),vec3(.58,.5,.32),smoothstep(.56,.72,land));
 vec3 surf=land>.52?grd:sea;surf=mix(surf,vec3(.92,.95,.98),smoothstep(.72,.82,abs(q.y)+land*.12));
 float b2=t*.13,cb=cos(b2),sb=sin(b2);vec3 cq=vec3(nn.x*cb+nn.z*sb,nn.y,-nn.x*sb+nn.z*cb);vec3 cw=abs(cq)/(abs(cq.x)+abs(cq.y)+abs(cq.z));
 float cl=fbm(cq.yz*3.+vec2(t*.02,1.))*cw.x+fbm(cq.zx*3.+5.)*cw.y+fbm(cq.xy*3.+9.)*cw.z;cl=smoothstep(.5,.75,cl);
 float dif=max(dot(nn,L),0.);float spec=pow(max(dot(reflect(-L,nn),vec3(0,0,1)),0.),30.)*(land>.52?0.:.5);
 col=surf*(.05+dif)+vec3(1.,.95,.85)*spec*dif;col=mix(col,vec3(1.)*(.08+dif*1.05),cl*.9);
 float rim=pow(1.-nn.z,3.);col+=vec3(.3,.55,1.)*rim*(.25+dif)*.9;}
col+=vec3(.3,.55,1.)*smoothstep(R+.06,R,rr)*step(R,rr)*.6*max(.15,dot(normalize(vec3(uv,.2)),L));
""", cat="3D")

FLAPS = [("0 0,50% 0,0 50%", "25% 25%", "1,-1,0", "1,1,0", "0 0"), ("100% 0,100% 50%,50% 0", "75% 25%", "1,1,0", "1,-1,0", "100% 0"), ("100% 100%,50% 100%,100% 50%", "75% 75%", "-1,1,0", "1,1,0", "100% 100%"), ("0 100%,0 50%,50% 100%", "25% 75%", "-1,-1,0", "1,-1,0", "0 100%")]
DOM("origami-blossom", "Origami Blossom", "3D",
    "A square of patterned washi paper floats in 3D and folds its four corners into the centre one by one along crisp creases, holds the finished envelope, then unfolds again.",
    ["css", "3d", "origami", "paper", "loop"],
    [("FLAPS", "clip-path, hinge point and fold axis for each corner"), ("8s", "fold and unfold cycle"), ("rotateX(55deg)", "viewing tilt of the sheet")],
    "body{background:radial-gradient(circle at 50% 40%,#f4ede2,#e3d6c2);display:grid;place-items:center;perspective:1100px}"
    ".sh{position:relative;width:min(56vmin,330px);aspect-ratio:1;transform-style:preserve-3d;transform:rotateX(55deg) rotateZ(-30deg);animation:tu 16s ease-in-out infinite alternate}"
    ".base,.fl{position:absolute;inset:0}.base{background:#f7efe2;box-shadow:0 30px 50px #3a2a1a40;background-image:linear-gradient(45deg,#0000 49.6%,#d9c8ae 49.8% 50.2%,#0000 50.4%),linear-gradient(-45deg,#0000 49.6%,#d9c8ae 49.8% 50.2%,#0000 50.4%)}"
    ".fl{transform-style:preserve-3d;animation:fo 8s cubic-bezier(.6,0,.25,1) infinite}"
    ".fl i{position:absolute;inset:0;backface-visibility:hidden;clip-path:polygon(var(--cp))}"
    ".fl .f{background:linear-gradient(135deg,#f7efe2,#efe3cf)}"
    ".fl .b{transform:rotate3d(var(--sy),180deg);background:radial-gradient(circle at 25% 25%,#d9603f 0 6%,#0000 6.5%) 0 0/14% 14%,radial-gradient(circle at 75% 75%,#e9b23f 0 4%,#0000 4.5%) 0 0/14% 14%,#2f5c6e}"
    ".fl:nth-child(3){animation-delay:.35s}.fl:nth-child(4){animation-delay:.7s}.fl:nth-child(5){animation-delay:1.05s}"
    "@keyframes fo{0%,6%{transform:rotate3d(var(--ax),0deg)}30%,62%{transform:rotate3d(var(--ax),-179.5deg)}86%,100%{transform:rotate3d(var(--ax),0deg)}}"
    "@keyframes tu{from{transform:rotateX(55deg) rotateZ(-30deg)}to{transform:rotateX(40deg) rotateZ(25deg)}}",
    '<div class="sh"><div class="base"></div>' + ''.join(f'<div class="fl" style="--cp:{cp};--ax:{ax};--sy:{sy};transform-origin:{o}"><i class="f"></i><i class="b" style="transform-origin:{co}"></i></div>' for cp, o, ax, sy, co in FLAPS) + '</div>')

DLAY = []
for k, (col, base, amp) in enumerate([("#f6c9a8", 330, 50), ("#b7cdb5", 390, 60), ("#8fb59a", 440, 55), ("#5f8f74", 500, 45), ("#365f4c", 560, 35)]):
    pts = ridge(41 + k * 5, base, amp)
    extra = ""
    if k == 0:
        extra = '<circle cx="760" cy="230" r="70" fill="#fbe3c4"/>'
        col = "#f1b892"
    if k in (3, 4):
        rnd = random.Random(k * 3)
        for _ in range(9):
            X = rnd.uniform(20, 1180); Y = y_at(pts, X) + 8; s = .7 + k * .2
            extra += f'<path d="M{X - 14 * s:.0f} {Y:.0f}L{X:.0f} {Y - 58 * s:.0f}L{X + 14 * s:.0f} {Y:.0f}Z"/>'
    DLAY.append(f'<svg class="pl" style="--k:{k}" viewBox="0 0 1200 700" preserveAspectRatio="xMidYMax slice"><g fill="{col}">{extra}<path d="{smooth_path(pts, 720)}"/></g></svg>')
DOM("paper-diorama-box", "Paper Diorama Box", "3D",
    "A shadow-box diorama of cut paper: sky, sun, hills and pine trees sit on separate planes inside a deep frame and the whole box tilts toward the pointer to show its layered depth.",
    ["css", "3d", "paper", "parallax", "interactive"],
    [("translateZ(calc(var(--k)*34px))", "spacing between paper planes"), ("rotateX / rotateY limits", "how far the box tilts"), ("layer colours", "fill of each paper plane")],
    "body{background:#2a2622;display:grid;place-items:center;perspective:1200px}"
    ".bx{position:relative;width:min(82vw,720px);aspect-ratio:3/2;transform-style:preserve-3d;transform:rotateX(var(--rx,0deg)) rotateY(var(--ry,0deg));transition:transform .4s cubic-bezier(.2,.8,.2,1)}"
    ".bx::before{content:'';position:absolute;inset:0;background:linear-gradient(#f4dccb,#f2e6da);transform:translateZ(0)}"
    ".pl{position:absolute;inset:0;width:100%;height:100%;transform:translateZ(calc(var(--k)*34px + 20px));filter:drop-shadow(0 -4px 6px #0003);overflow:hidden}"
    ".fr{position:absolute;inset:-18px;border:18px solid #efe6d8;transform:translateZ(200px);box-shadow:inset 0 0 0 1px #0002,inset 0 10px 24px #0004,0 30px 60px #0007}"
    ".wl{position:absolute;background:#d9cfbf;transform-origin:0 0}.wl.t{left:0;top:0;width:100%;height:200px;transform:rotateX(90deg)}.wl.b{left:0;bottom:0;width:100%;height:200px;transform-origin:0 100%;transform:rotateX(-90deg);background:#c9bfaf}.wl.l{left:0;top:0;width:200px;height:100%;transform:rotateY(-90deg);background:#e0d6c6}.wl.r{right:0;top:0;width:200px;height:100%;transform-origin:100% 0;transform:rotateY(90deg);background:#d1c7b7}" + PAPER_CSS,
    '<div class="bx" id="bx"><i class="wl t"></i><i class="wl b"></i><i class="wl l"></i><i class="wl r"></i>' + ''.join(DLAY) + '<div class="fr"></div></div>' + PAPER,
    RMJ + r'''const b=document.getElementById('bx');let auto=true;function mv(a,c){b.style.setProperty('--ry',(a*16).toFixed(2)+'deg');b.style.setProperty('--rx',(-c*12).toFixed(2)+'deg')}
addEventListener('pointermove',e=>{auto=false;mv(e.clientX/innerWidth-.5,e.clientY/innerHeight-.5)});mv(.25,-.15);
if(!RM)(function l(t){if(auto){mv(Math.sin(t/2200)*.45,Math.cos(t/3100)*.35);requestAnimationFrame(l)}})(0);''')


def cairn_sdf(pv, out, idv=None):
    s = f"float {out}={pv}.y;"
    if idv:
        s += f"{idv}=-1.;"
    s += (f"if(length({pv}-vec3(0.,1.1,0.))<1.6){{float yb=0.;for(int k=0;k<5;k++){{float fk=float(k);vec3 rr=vec3(.62-fk*.09,.21-fk*.014,.5-fk*.07);"
          f"vec3 cc=vec3(sin(fk*2.3)*.06,yb+rr.y,cos(fk*1.7)*.05);yb+=2.*rr.y*.93;float an=fk*1.1;vec3 q={pv}-cc;q.xz=mat2(cos(an),-sin(an),sin(an),cos(an))*q.xz;"
          f"float e=(length(q/rr)-1.)*min(rr.x,min(rr.y,rr.z));")
    s += (f"if(e<{out}){{{out}=e;{idv}=fk;}}" if idv else f"{out}=min({out},e);")
    return s + "}}"


SH("balanced-cairn", "Balanced Cairn",
   "A cairn of five smooth river stones balances on pale sand, softly lit and shadowed, while the camera circles it slowly like a quiet turntable.",
   ["raymarch", "stones", "zen", "nature"],
   [("rr", "radii of each stone"), ("orbit speed (t*.15)", "camera turntable speed"), ("L", "light direction")],
   "vec3 ro=vec3(sin(t*.15)*3.6,1.5,cos(t*.15)*3.6);vec3 ta=vec3(0.,.75,0.);vec3 fw=normalize(ta-ro),rt=normalize(cross(fw,vec3(0.,1.,0.))),up=cross(rt,fw);vec3 rd=normalize(fw*1.9+rt*uv.x+up*uv.y);"
   "float tt=0.;float id=-1.;bool hit=false;vec3 p=ro;"
   "for(int i=0;i<72;i++){p=ro+rd*tt;" + cairn_sdf("p", "dd", "id") + "if(dd<.0015){hit=true;break;}tt+=dd*.9;if(tt>14.)break;}"
   "vec3 sky=mix(vec3(.93,.9,.84),vec3(.75,.8,.84),uv.y*.5+.5);col=sky;"
   "if(hit){vec2 e=vec2(.002,0.);vec3 pa=p+e.xyy,pb=p+e.yxy,pc=p+e.yyx;" + cairn_sdf("pa", "na") + cairn_sdf("pb", "nb") + cairn_sdf("pc", "nc") + cairn_sdf("p", "n0") +
   "vec3 N=normalize(vec3(na-n0,nb-n0,nc-n0));vec3 L=normalize(vec3(.6,.9,.4));float dif=max(dot(N,L),0.);"
   "float sh=1.;float st=.03;for(int j=0;j<20;j++){vec3 sp=p+N*.004+L*st;" + cairn_sdf("sp", "sd") + "sh=min(sh,10.*sd/st);st+=clamp(sd,.03,.25);if(sh<.01||st>3.)break;}sh=clamp(sh,0.,1.);"
   "vec3 alb=id<0.?vec3(.86,.8,.7)*(.92+.08*n(p.xz*30.)):mix(vec3(.42,.43,.42),vec3(.64,.6,.55),h(vec2(id,3.)))*(.9+.1*n(p.xz*40.+p.y*20.));"
   "float ao=clamp(.5+.5*N.y,0.,1.);col=alb*(.28*ao+.9*dif*sh)+vec3(.05,.06,.08)*(1.-ao);col+=vec3(1.)*pow(max(dot(reflect(-L,N),-rd),0.),24.)*.15*sh*step(0.,id);"
   "col=mix(col,sky,smoothstep(5.,13.,tt));}", cat="3D")

LEAFSVG = {
 "oak": "M50 8 C 62 18, 70 22, 66 32 C 78 30, 82 42, 70 48 C 82 52, 80 66, 66 64 C 72 76, 62 84, 54 78 L 52 96 L 48 96 L 46 78 C 38 84, 28 76, 34 64 C 20 66, 18 52, 30 48 C 18 42, 22 30, 34 32 C 30 22, 38 18, 50 8Z",
 "ginkgo": "M50 96 L 50 58 C 34 58, 14 42, 10 22 C 30 14, 42 26, 48 18 C 50 26, 52 26, 54 18 C 60 26, 72 14, 90 22 C 86 42, 66 58, 50 58",
 "fern": "M50 96 L50 8" + "".join(f" M50 {90 - i * 9} q {-22 + i * 2} -6 {-30 + i * 2.5} -16 M50 {90 - i * 9} q {22 - i * 2} -6 {30 - i * 2.5} -16" for i in range(9)),
 "maple": "M50 96 L50 70 L28 78 L32 66 L12 54 L24 50 L18 32 L34 38 L38 20 L46 30 L50 6 L54 30 L62 20 L66 38 L82 32 L76 50 L88 54 L68 66 L72 78 L50 70",
 "eucalyptus": "M50 96 C 48 70, 52 40, 50 8" + "".join(f" M50 {84 - i * 18} c {(-1) ** i * 6} -2, {(-1) ** i * 20} -4, {(-1) ** i * 22} -12 c {(-1) ** i * -4} 6, {(-1) ** i * -16} 10, {(-1) ** i * -22} 12" for i in range(4)),
 "willow": "M50 96 C 50 60, 50 30, 50 6 M50 30 C 30 40, 24 60, 26 80 M50 30 C 70 40, 76 60, 74 80 M50 50 C 40 56, 36 70, 38 86 M50 50 C 60 56, 64 70, 62 86",
 "heart": "M50 92 C 20 70, 8 50, 18 30 C 26 14, 44 16, 50 30 C 56 16, 74 14, 82 30 C 92 50, 80 70, 50 92Z M50 92 L50 30",
 "lobed": "M50 96 L50 80 C 30 82, 14 70, 18 54 C 8 46, 12 30, 26 30 C 26 16, 42 10, 50 18 C 58 10, 74 16, 74 30 C 88 30, 92 46, 82 54 C 86 70, 70 82, 50 80",
}
LN = [("oak", "Quercus", "#7a5a2e"), ("ginkgo", "Ginkgo", "#c9a23a"), ("fern", "Filix", "#4f7a3a"), ("maple", "Acer", "#b8432a"), ("eucalyptus", "Eucalyptus", "#6f8f86"), ("willow", "Salix", "#7c9a4a"), ("heart", "Tilia", "#8aa04a"), ("lobed", "Ficus", "#3f6b5a")]
cards = ''.join(f'<figure style="--i:{i}"><svg viewBox="0 0 100 100" aria-hidden="true"><path d="{LEAFSVG[k]}" fill="{c}" fill-opacity="{0 if k in ("fern", "willow", "eucalyptus") else .85}" stroke="{c}" stroke-width="{2.2 if k in ("fern", "willow", "eucalyptus") else 1}" stroke-linecap="round"/></svg><figcaption><b>{nm}</b><small>Plate {i + 1:02d}</small></figcaption></figure>' for i, (k, nm, c) in enumerate(LN))
DOM("pressed-leaf-carousel", "Pressed Leaf Carousel", "3D",
    "Eight herbarium cards with pressed leaf illustrations stand in a ring and turn slowly in 3D like a museum display; the pointer tilts the ring and changes its speed.",
    ["css", "3d", "carousel", "botanical", "interactive"],
    [("translateZ(var(--rad))", "ring radius"), ("LEAFSVG", "the leaf drawings"), ("speed", "base rotation speed in degrees per second")],
    "body{background:radial-gradient(circle at 50% 30%,#3d4a3a,#1a2119);display:grid;place-items:center;perspective:1300px;font-family:Georgia,serif}"
    ".rg{--rad:min(42vmin,300px);position:relative;width:min(20vmin,150px);aspect-ratio:3/4;transform-style:preserve-3d;transform:rotateX(var(--rx,-8deg)) rotateY(var(--ry,0deg))}"
    "figure{position:absolute;inset:0;margin:0;display:grid;grid-template-rows:1fr auto;padding:9%;box-sizing:border-box;background:#f3ecdd;border-radius:3px;box-shadow:0 18px 30px #0006;transform:rotateY(calc(var(--i)*45deg)) translateZ(var(--rad));backface-visibility:hidden}"
    "figure::after{content:'';position:absolute;inset:5%;border:1px solid #c9b99a}svg{width:100%;height:100%}figcaption{display:flex;justify-content:space-between;align-items:baseline;font-size:min(1.8vmin,12px);color:#4a3f2e}figcaption b{font-style:italic;font-weight:400}small{font-size:.8em;letter-spacing:.12em;text-transform:uppercase;opacity:.6}"
    ".fl{position:fixed;left:0;right:0;bottom:12%;height:18%;background:radial-gradient(ellipse at 50% 0,#0007,transparent 70%);pointer-events:none}",
    '<div class="fl"></div><div class="rg" id="rg">' + cards + '</div>',
    RMJ + r'''const r=document.getElementById('rg');let a=0,v=12,tv=12,rx=-8,auto=true,last=performance.now();addEventListener('pointermove',e=>{auto=false;const u=e.clientX/innerWidth-.5;tv=12+u*60;rx=-8-(e.clientY/innerHeight-.5)*14});
function l(t){const dt=Math.min(.05,(t-last)/1000);last=t;if(auto){tv=12+Math.sin(t/3000)*20;rx=-8+Math.sin(t/2700)*5}v+=(tv-v)*.05;a+=v*dt;r.style.setProperty('--ry',a.toFixed(2)+'deg');r.style.setProperty('--rx',rx.toFixed(2)+'deg');requestAnimationFrame(l)}
r.style.setProperty('--ry','-20deg');if(!RM)requestAnimationFrame(l);''')

KV("moonlit-swell-mesh", "Moonlit Swell Mesh", "3D",
   "An ocean drawn as a perspective mesh of fine lines rolls under a full moon; swells travel toward the viewer and the moon's path of light glitters along the crests.",
   ["canvas", "3d", "ocean", "mesh", "night"],
   [("NX / NZ", "mesh resolution"), ("waves()", "swell directions, lengths and heights"), ("moonX", "horizontal position of the moon and its path")],
   "#050913", r'''
const NX=72,NZ=48;
function wv(X,Z,t){return Math.sin(Z*1.3-t*1.4+X*.3)*.14+Math.sin(Z*2.7+X*1.1-t*2.1)*.05+Math.sin(X*2.3-Z*.6+t*.9)*.035}
function frame(){const g=x.createLinearGradient(0,0,0,h);g.addColorStop(0,'#03060f');g.addColorStop(.45,'#0d1a34');g.addColorStop(.46,'#081024');g.addColorStop(1,'#03060c');x.fillStyle=g;x.fillRect(0,0,w,h);
 const hz=h*.45,mxp=.62,mx=w*mxp,my=h*.2,mr=Math.min(w,h)*.05;const hg=x.createRadialGradient(mx,my,0,mx,my,mr*6);hg.addColorStop(0,'rgba(220,230,255,.35)');hg.addColorStop(1,'rgba(220,230,255,0)');x.fillStyle=hg;x.fillRect(0,0,w,hz);
 x.fillStyle='#eef1f6';x.beginPath();x.arc(mx,my,mr,0,TAU);x.fill();x.fillStyle='rgba(190,198,215,.5)';for(const[a,b,r]of[[-.3,-.2,.22],[.25,.15,.16],[.1,-.35,.1]]){x.beginPath();x.arc(mx+a*mr,my+b*mr,r*mr,0,TAU);x.fill()}
 x.fillStyle='rgba(230,235,255,.6)';for(let i=0;i<70;i++){x.fillRect(hs(i,21)*w,hs(i,22)*hz*.9,d,d)}
 const F=w*.55,camH=1.1,bob=Math.sin(T*.7)*.04;const prj=(X,Z,Y)=>[w/2+X/Z*F,hz-(Y-camH-bob)/Z*F];
 for(let j=NZ-1;j>=0;j--){const Z=1.2+Math.pow(j/(NZ-1),1.6)*24,al=Math.max(0,1-Z/26);x.beginPath();let prev=null;
  for(let i=0;i<NX;i++){const X=(i/(NX-1)-.5)*Z*2.4,Y=wv(X,Z,T),[sx,sy]=prj(X,Z,Y);i?x.lineTo(sx,sy):x.moveTo(sx,sy);
   const sl=wv(X,Z+.15,T)-Y,gl=Math.exp(-Math.pow((sx-mx)/(w*(.03+.12/Z*2)),2))*Math.max(0,-sl*9);if(gl>.08){x.fillStyle=`rgba(240,236,214,${Math.min(1,gl)*al})`;x.fillRect(sx-1.5*d,sy-1*d,3*d,1.6*d)}}
  x.strokeStyle=`rgba(110,150,210,${.12+al*.4})`;x.lineWidth=Math.max(.5,1.4*al)*d;x.stroke()}}''')

# ============================================================================ SCROLL
AS = ("let au=!RM;['wheel','touchstart','keydown','pointerdown'].forEach(e=>addEventListener(e,()=>au=false,{once:true}));let dir=1;"
      "(function as(){if(!au)return;scrollBy(0,dir*2);if(innerHeight+scrollY>=document.documentElement.scrollHeight-2)dir=-1;if(scrollY<=0)dir=1;requestAnimationFrame(as)})();")
SCB = "html,body{overflow:auto!important;height:auto!important}body{margin:0}"
SCP = [("section heights", "scroll distance for each stage"), ("progress()", "0..1 progress through the pinned section"), ("auto-scroll", "demo only; it stops on wheel, touch or key and can be deleted")]
PROG = "const cl=(v,a,b)=>v<a?a:v>b?b:v;function progress(el){const r=el.getBoundingClientRect();return cl(-r.top/Math.max(1,r.height-innerHeight),0,1)}\n"


def SC(slug, name, summary, tags, params, style, html, js):
    DOM(slug, name, "Scroll", summary, tags, SCP + params, SCB + style, html, RMJ + PROG + js + "\n" + AS)


SC("scroll-grown-tree", "Scroll-grown Tree",
   "Scrolling grows a tree from a seed: the trunk rises, branches split and reach outward, leaves fill the crown and blossoms open at the very end, with each stage named alongside.",
   ["scroll", "canvas", "growth", "botanical", "generative"],
   [("depth 9", "branching depth of the tree"), ("leaf / bloom thresholds", "when foliage and flowers appear")],
   ".w{height:420vh;background:linear-gradient(#f4efe2,#e9e1cc)}.pin{position:sticky;top:0;height:100vh}canvas{display:block;width:100%;height:100%}"
   ".lb{position:absolute;left:6vw;font:400 italic 4.4vmin Georgia,serif;color:#3d4a32;opacity:0;transform:translateY(10px);transition:opacity .6s,transform .6s}.lb.on{opacity:1;transform:none}.lb small{display:block;font:500 1.4vmin system-ui;letter-spacing:.3em;text-transform:uppercase;font-style:normal;color:#8a8a70}"
   ".ft{height:60vh;display:grid;place-items:center;font:400 3vmin Georgia,serif;color:#3d4a32;background:#e9e1cc}",
   '<div class="w" id="w"><div class="pin"><canvas id="c"></canvas>' + ''.join(f'<p class="lb" data-at="{a}" style="top:{t}vh"><small>Stage {i + 1}</small>{n}</p>' for i, (a, t, n) in enumerate([(0, 18, "Seed"), (.22, 32, "Sapling"), (.5, 46, "Branching"), (.75, 60, "Canopy"), (.92, 74, "In bloom")])) + '</div></div><div class="ft">Planted with patience.</div>',
   r'''const c=document.getElementById('c'),x=c.getContext('2d'),W=document.getElementById('w'),LB=[...document.querySelectorAll('.lb')];let d=1,w=0,h=0,B=[],pend=false;
function hs(i,j){let n=(Math.imul(i,374761393)+Math.imul(j,668265263))|0;n=Math.imul(n^(n>>>13),1274126177);return((n^(n>>>16))>>>0)/4294967296}
function build(){B=[];let id=0;(function br(x0,y0,a,len,wd,dp,t0){const x1=x0+Math.cos(a)*len,y1=y0+Math.sin(a)*len,t1=t0+.09+dp*.004,me={x0,y0,x1,y1,wd,t0,t1,dp,leaf:dp<=2,id:id++};B.push(me);
 if(dp<=0)return;const n=dp>6?2:2+(hs(id,dp)<.35?1:0);for(let i=0;i<n;i++){const sp=(i/(n-1||1)-.5)*(dp>6?.7:1.1)+(hs(id,i)-.5)*.5;br(x1,y1,a+sp,len*(.7+hs(id+i,7)*.12),wd*.68,dp-1,t1-.02)}})(0,0,-Math.PI/2,1,1,9,.02)}
function size(){d=Math.min(devicePixelRatio||1,2);w=c.width=innerWidth*d;h=c.height=innerHeight*d;draw()}
function draw(){pend=false;const p=progress(W),S=Math.min(w,h)*.16,ox=w*.58,oy=h*.9;x.clearRect(0,0,w,h);
 x.fillStyle='#d8cfb4';x.beginPath();x.ellipse(ox,oy+8*d,w*.4,h*.05,0,0,6.3);x.fill();x.fillStyle='#8a6a48';x.beginPath();x.ellipse(ox,oy,Math.min(w,h)*.05,Math.min(w,h)*.012,0,0,6.3);x.fill();
 if(p<.03){x.fillStyle='#a8834e';x.beginPath();x.ellipse(ox,oy-3*d,6*d,4*d,0,0,6.3);x.fill()}
 x.lineCap='round';const tp=p*1.05;
 for(const b of B){const f=cl((tp-b.t0)/(b.t1-b.t0),0,1);if(f<=0)continue;const X1=b.x0+(b.x1-b.x0)*f,Y1=b.y0+(b.y1-b.y0)*f;x.strokeStyle=b.dp>3?'#5a4231':'#6e5a3a';x.lineWidth=Math.max(1,b.wd*S*.11*Math.min(1,tp*3));x.beginPath();x.moveTo(ox+b.x0*S,oy+b.y0*S);x.lineTo(ox+X1*S,oy+Y1*S);x.stroke()}
 const lf=cl((p-.62)/.25,0,1),bl=cl((p-.9)/.1,0,1);
 if(lf>0)for(const b of B){if(!b.leaf||tp<b.t1)continue;const k=hs(b.id,3);x.fillStyle=`hsla(${95+k*40},${40+k*20}%,${30+k*18}%,.85)`;const r=S*.05*lf*(.6+k*.8);x.beginPath();x.ellipse(ox+b.x1*S,oy+b.y1*S,r,r*.6,k*6,0,6.3);x.fill();
  if(bl>0&&k>.62){x.fillStyle=`rgba(244,176,192,${bl})`;const q=S*.025*bl;for(let i=0;i<5;i++){x.beginPath();x.arc(ox+b.x1*S+Math.cos(i*1.256)*q,oy+b.y1*S-r*.4+Math.sin(i*1.256)*q,q*.7,0,6.3);x.fill()}}}
 LB.forEach(l=>l.classList.toggle('on',p>=+l.dataset.at-.001&&p>0.001||(+l.dataset.at===0&&p<.2)))}
addEventListener('scroll',()=>{if(!pend){pend=true;requestAnimationFrame(draw)}});addEventListener('resize',size);build();size();''')

SKY = [(0, "#0b1430", "#1d2a52", "#2a3550"), (.18, "#f2a07b", "#f9d3a6", "#5b4a5e"), (.4, "#7fb6e6", "#d8ecf7", "#6d8f6a"), (.62, "#8fbbe0", "#f6e2b8", "#7a8f5f"), (.8, "#3b2a5c", "#f08a5d", "#3d3048"), (1, "#060a1c", "#141c3a", "#151826")]
SC("scroll-sunrise-to-night", "Sunrise to Night Sky",
   "A single landscape lives through a whole day as you scroll: the sun rises at dawn, crosses a bright noon sky and sets in a blaze, then the moon and stars take over, with the time of day shown in the corner.",
   ["scroll", "sky", "day-night", "landscape", "js"],
   [("SKY", "sky top, sky bottom and land colour at each point of the day"), ("sun / moon arcs", "paths of the sun and moon across the sky")],
   ".w{height:500vh}.pin{position:sticky;top:0;height:100vh;overflow:hidden;background:linear-gradient(var(--t),var(--b))}"
   ".sun,.moon{position:absolute;left:0;top:0;width:12vmin;height:12vmin;margin:-6vmin;border-radius:50%}.sun{background:radial-gradient(#fff6d8,#ffd46b 60%);box-shadow:0 0 60px #ffd46baa}.moon{background:#eef1f6;box-shadow:0 0 40px #dfe6ff66,inset -2vmin -1vmin 0 #c9d0dd}"
   ".st{position:absolute;inset:0 0 40% 0;background-image:" + ",".join(f"radial-gradient(1.5px 1.5px at {random.Random(i).uniform(0, 100):.1f}% {random.Random(i + 50).uniform(0, 100):.1f}%,#fff,transparent)" for i in range(40)) + ";opacity:var(--so)}"
   ".ld{position:absolute;left:0;right:0;bottom:0;width:100%;height:42%}.ld path{fill:var(--l)}.ld .f{fill:color-mix(in srgb,var(--l) 70%,#000)}"
   ".tm{position:absolute;right:5vmin;top:5vmin;font:300 5vmin/1 Georgia,serif;color:#fff;text-shadow:0 2px 10px #0004}.tm small{display:block;font:500 1.3vmin system-ui;letter-spacing:.3em;text-transform:uppercase;opacity:.8;margin-top:1vmin}",
   '<div class="w" id="w"><div class="pin" id="pin"><div class="st"></div><i class="sun" id="sun"></i><i class="moon" id="moon"></i>'
   '<svg class="ld" viewBox="0 0 1200 400" preserveAspectRatio="none" aria-hidden="true"><path d="' + smooth_path(ridge(7, 150, 60), 420) + '"/><path class="f" d="' + smooth_path(ridge(9, 260, 50), 420) + '"/></svg>'
   '<div class="tm"><span id="tm">05:00</span><small id="ph">Before dawn</small></div></div></div>',
   "const SKY=" + json.dumps(SKY) + r''';const W=document.getElementById('w'),pin=document.getElementById('pin'),sun=document.getElementById('sun'),moon=document.getElementById('moon'),tm=document.getElementById('tm'),ph=document.getElementById('ph');
const hx=s=>[1,3,5].map(i=>parseInt(s.slice(i,i+2),16)),mix=(a,b,k)=>'rgb('+hx(a).map((v,i)=>Math.round(v+(hx(b)[i]-v)*k)).join(',')+')';
function upd(){const p=progress(W);let i=0;while(i<SKY.length-2&&p>SKY[i+1][0])i++;const A=SKY[i],B=SKY[i+1],k=cl((p-A[0])/(B[0]-A[0]),0,1);
 pin.style.setProperty('--t',mix(A[1],B[1],k));pin.style.setProperty('--b',mix(A[2],B[2],k));pin.style.setProperty('--l',mix(A[3],B[3],k));
 const W2=innerWidth,H=innerHeight,sp=cl((p-.1)/.72,0,1),sa=Math.PI*(1-sp);sun.style.transform=`translate(${W2/2+Math.cos(sa)*W2*.42}px,${H*.62-Math.sin(sa)*H*.5}px)`;sun.style.opacity=sp>0&&sp<1?1:0;
 const mp=cl((p-.72)/.28,0,1),ma=Math.PI*(1-mp*.6);moon.style.transform=`translate(${W2/2+Math.cos(ma)*W2*.4}px,${H*.62-Math.sin(ma)*H*.48}px)`;moon.style.opacity=mp>0?1:0;
 pin.style.setProperty('--so',(cl(1-p/.14,0,1)+cl((p-.82)/.12,0,1)).toFixed(2));const hr=5+p*18,hh=Math.floor(hr)%24,mm=Math.floor((hr%1)*60);tm.textContent=String(hh).padStart(2,'0')+':'+String(mm).padStart(2,'0');
 ph.textContent=p<.12?'Before dawn':p<.26?'Sunrise':p<.55?'Morning light':p<.7?'Afternoon':p<.84?'Sunset':'Night'}
addEventListener('scroll',upd);addEventListener('resize',upd);upd();''')

STOPS = [("The Spring", "Where the water first comes up through moss and stone."), ("Mill Bridge", "Three stone arches and a heron who never moves."), ("Willow Bend", "The river slows and the banks go soft and green."), ("Old Ferry", "A rope, a raft and a bell to call across."), ("The Estuary", "Salt on the air; the river opens into the sea.")]
RIVER = "M50 0 C 50 60, 80 90, 78 160 S 20 240, 24 320 S 82 420, 76 500 S 18 590, 26 680 S 78 780, 72 860 S 40 960, 50 1000"
SC("scroll-river-path", "River Path Scroll",
   "A winding river is drawn down the page as you scroll, with a little leaf boat riding its leading edge and stops along the bank appearing as the water reaches them.",
   ["scroll", "svg", "path", "map", "storytelling"],
   [("RIVER", "the river path in a 100 x 1000 box"), ("STOPS", "names and notes along the way"), ("stroke-width", "river width")],
   ".w{position:relative;height:520vh;background:#efe8d6}.w::before{content:'';position:absolute;inset:0;background:" + GRAIN + ";opacity:.25;mix-blend-mode:multiply}"
   "svg.rv{position:absolute;left:0;top:0;width:100%;height:100%}.rv .bank{fill:none;stroke:#cfd9b8;stroke-width:46;stroke-linecap:round}.rv .wt{fill:none;stroke:#5f9fb4;stroke-width:16;stroke-linecap:round}.rv .gl{fill:none;stroke:#bfe3ea;stroke-width:3;stroke-dasharray:6 18;stroke-linecap:round;opacity:.8}"
   ".boat{position:fixed;left:0;top:0;width:28px;height:16px;margin:-8px -14px;border-radius:0 100% 0 100%;background:#c9762e;box-shadow:0 2px 4px #0003;transform:translate(var(--bx,-99px),var(--by,-99px)) rotate(var(--ba,0deg));pointer-events:none}"
   ".stop{position:absolute;width:min(38vw,320px);font:400 2.2vmin/1.5 Georgia,serif;color:#3b3a2c;opacity:0;transform:translateY(16px);transition:opacity .7s,transform .7s}.stop.on{opacity:1;transform:none}.stop h3{margin:0 0 .6vmin;font:italic 400 3.8vmin Georgia,serif;color:#2f5c6e}"
   ".stop::before{content:'';position:absolute;top:1.6vmin;width:10px;height:10px;border-radius:50%;background:#2f5c6e}.stop.L{left:6vw;text-align:right}.stop.L::before{right:-18px}.stop.R{right:6vw}.stop.R::before{left:-18px}"
   ".hd{position:absolute;top:4vh;left:0;right:0;text-align:center;font:italic 400 6vmin Georgia,serif;color:#2f5c6e}",
   '<div class="w" id="w"><p class="hd">Down the river</p><svg class="rv" viewBox="0 0 100 1000" preserveAspectRatio="none" aria-hidden="true"><path class="bank" d="' + RIVER + '" vector-effect="non-scaling-stroke"/><path class="wt" id="rp" d="' + RIVER + '" vector-effect="non-scaling-stroke"/><path class="gl" id="gp" d="' + RIVER + '" vector-effect="non-scaling-stroke"/></svg>'
   + ''.join(f'<div class="stop {"LR"[i % 2]}" style="top:{14 + i * 17}%" data-at="{(14 + i * 17) / 100:.2f}"><h3>{n}</h3>{t}</div>' for i, (n, t) in enumerate(STOPS)) + '<i class="boat" id="bt"></i></div>',
   r'''const W=document.getElementById('w'),rp=document.getElementById('rp'),gp=document.getElementById('gp'),bt=document.getElementById('bt'),SP=[...document.querySelectorAll('.stop')],L=rp.getTotalLength();
rp.style.strokeDasharray=L+' '+L;gp.style.opacity=0;
function upd(){const r=W.getBoundingClientRect(),p=cl((innerHeight*.6-r.top)/r.height,0,1);rp.style.strokeDashoffset=(L*(1-p)).toFixed(1);gp.style.opacity=p>.02?.8:0;gp.style.strokeDasharray=`6 18`;gp.style.clipPath=`inset(0 0 ${(100-p*100).toFixed(1)}% 0)`;
 const pt=rp.getPointAtLength(L*p),p2=rp.getPointAtLength(Math.min(L,L*p+2)),sx=r.width/100,sy=r.height/1000;bt.style.setProperty('--bx',(r.left+pt.x*sx)+'px');bt.style.setProperty('--by',(r.top+pt.y*sy)+'px');bt.style.setProperty('--ba',(Math.atan2((p2.y-pt.y)*sy,(p2.x-pt.x)*sx)*57.3)+'deg');
 SP.forEach(s=>s.classList.toggle('on',p>=+s.dataset.at))}
addEventListener('scroll',upd);addEventListener('resize',upd);upd();''')

MLAY = []
for k, (col, base, amp) in enumerate([("#c7cfe0", 260, 90), ("#9aa8c4", 330, 90), ("#6f7fa3", 400, 80), ("#4a587c", 470, 70), ("#2b3552", 540, 55), ("#161d30", 610, 40)]):
    MLAY.append(f'<svg class="ml" style="--k:{k}" viewBox="0 0 1200 700" preserveAspectRatio="xMidYMax slice"><path fill="{col}" d="{smooth_path(ridge(61 + k * 9, base, amp, n=16), 720)}"/></svg>')
SC("scroll-mountain-parallax", "Mountain Parallax Scroll",
   "Six ranges of blue mountains slide apart at different speeds as you scroll, the title sinking behind the nearer peaks before the page opens onto the valley below.",
   ["scroll", "parallax", "mountains", "hero", "svg"],
   [("speed per layer", "(5 - k) * 0.12 of the scroll distance"), ("layer colours", "far to near"), ("title depth", "which layers pass in front of the headline")],
   "body{background:#161d30;color:#e9ecf5;font-family:Georgia,serif}.hero{position:relative;height:150vh;overflow:hidden;background:linear-gradient(#f3c9a6,#e9b6a6 30%,#c7cfe0 60%)}"
   ".ml{position:absolute;left:-5%;bottom:0;width:110%;height:100vh;will-change:transform}.ml[style*='--k:0']{z-index:1}.ml[style*='--k:1']{z-index:2}.ml[style*='--k:2']{z-index:3}.ml[style*='--k:3']{z-index:5}.ml[style*='--k:4']{z-index:6}.ml[style*='--k:5']{z-index:7}"
   ".tt{position:absolute;left:0;right:0;top:28vh;z-index:4;text-align:center;will-change:transform}.tt h1{margin:0;font:400 13vmin/1 Georgia,serif;letter-spacing:-.02em;color:#fff7ee;text-shadow:0 4px 30px #0003}.tt p{margin:2vmin 0 0;font:500 1.6vmin system-ui;letter-spacing:.4em;text-transform:uppercase;color:#fff7eecc}"
   ".sun{position:absolute;left:62%;top:22vh;width:16vmin;height:16vmin;border-radius:50%;background:#fff1d6;box-shadow:0 0 80px #ffe3b8;z-index:0}"
   ".ct{position:relative;z-index:8;padding:14vh 10vw 30vh;background:#161d30;columns:2 260px;column-gap:6vw;font-size:2.2vmin;line-height:1.7;color:#c9d0e2}.ct h2{column-span:all;font:400 6vmin Georgia,serif;color:#fff;margin:0 0 4vh}",
   '<section class="hero" id="hero"><i class="sun"></i>' + ''.join(MLAY[:3]) + '<div class="tt" id="tt"><h1>Above the Clouds</h1><p>A walking guide to the high ranges</p></div>' + ''.join(MLAY[3:]) + '</section>'
   '<section class="ct"><h2>Into the valley</h2>' + "<p>The path drops through larch and juniper, crossing the stream twice before the first farmhouse. Walk early and you will have the meadows to yourself, the light still low across the grass.</p>" * 3 + '</section>',
   r'''const L=[...document.querySelectorAll('.ml')],tt=document.getElementById('tt'),sun=document.querySelector('.sun');
function upd(){const y=scrollY;L.forEach(l=>{const k=+l.style.getPropertyValue('--k');l.style.transform=`translateY(${(y*(5-k)*.12).toFixed(1)}px)`});tt.style.transform=`translateY(${(y*.45).toFixed(1)}px)`;tt.style.opacity=cl(1-y/(innerHeight*.9),0,1);sun.style.transform=`translateY(${(y*.7).toFixed(1)}px)`}
addEventListener('scroll',upd);upd();''')

PET = ''.join(f'<path class="pt" style="--i:{i};--a:{i * 30}deg" d="M0 0 C -26 -40, -18 -110, 0 -130 C 18 -110, 26 -40, 0 0Z"/>' for i in range(12))
SC("scroll-bloom", "Scroll Bloom",
   "A pinned flower comes to life as you scroll: the stem rises, leaves unfurl, twelve petals open in a spiral from bud to full bloom and the pollen-dusted centre appears last.",
   ["scroll", "svg", "flower", "growth", "botanical"],
   [("12 petals", "petal count and spiral stagger"), ("stage ranges", "stem 0-0.25, leaves 0.2-0.45, petals 0.35-0.9, centre 0.8-1")],
   ".w{height:420vh;background:linear-gradient(#f6ede8,#f0dcd8)}.pin{position:sticky;top:0;height:100vh;display:grid;place-items:center}svg{width:min(80vw,70vh);height:90vh;overflow:visible}"
   ".stm{fill:none;stroke:#4f7a3a;stroke-width:7;stroke-linecap:round}.lf{fill:#6b9a4a;transform-box:fill-box}.pt{fill:url(#pg);stroke:#d77a92;stroke-width:1.2;transform-origin:0 0}.ce{fill:#e0a72e}.po{fill:#f6d27a}"
   ".cap{position:absolute;left:8vw;bottom:10vh;font:italic 400 4.6vmin Georgia,serif;color:#7a3646}.cap small{display:block;font:500 1.4vmin system-ui;letter-spacing:.3em;text-transform:uppercase;font-style:normal;color:#b07a86}",
   '<div class="w" id="w"><div class="pin"><svg viewBox="-200 -260 400 620" aria-hidden="true"><defs><linearGradient id="pg" x1="0" y1="0" x2="0" y2="-1" gradientUnits="objectBoundingBox"><stop offset="0" stop-color="#e98aa3"/><stop offset="1" stop-color="#fbe3ea"/></linearGradient></defs>'
   '<path class="stm" id="stm" pathLength="1" d="M0 360 C -20 260, 24 160, 0 0"/><path class="lf" id="l1" d="M0 220 C -60 200, -110 150, -120 120 C -70 120, -20 160, 0 220Z" style="transform-origin:100% 100%"/><path class="lf" id="l2" d="M4 140 C 60 120, 104 80, 112 52 C 64 54, 20 90, 4 140Z" style="transform-origin:0 100%"/>'
   '<g id="fl">' + PET + '<circle class="ce" id="ce" r="34"/><g id="po">' + ''.join(f'<circle class="po" cx="{math.cos(i * 2.39996) * 2.2 * math.sqrt(i):.1f}" cy="{math.sin(i * 2.39996) * 2.2 * math.sqrt(i):.1f}" r="2.2"/>' for i in range(1, 70)) + '</g></g></svg>'
   '<p class="cap"><small id="st">Stage</small><span id="nm">A bud</span></p></div></div>',
   r'''const W=document.getElementById('w'),stm=document.getElementById('stm'),l1=document.getElementById('l1'),l2=document.getElementById('l2'),P=[...document.querySelectorAll('.pt')],ce=document.getElementById('ce'),po=document.getElementById('po'),nm=document.getElementById('nm'),st=document.getElementById('st');
stm.style.strokeDasharray='1 1';const ez=k=>1-Math.pow(1-k,3);
function upd(){const p=progress(W),s=ez(cl(p/.25,0,1)),lf=ez(cl((p-.2)/.25,0,1)),op=cl((p-.35)/.55,0,1),cc=ez(cl((p-.8)/.2,0,1));stm.style.strokeDashoffset=(1-s).toFixed(3);
 l1.style.transform=`scale(${lf})`;l2.style.transform=`scale(${lf})`;
 P.forEach((e,i)=>{const k=ez(cl(op*1.6-i/12*.6,0,1)),sp=.25+.75*k;e.style.transform=`rotate(${i*30+(1-k)*60}deg) rotate(${(1-k)*-((i%2)?8:-8)}deg) scale(${(.3+.7*k)*sp},${sp}) translateY(${(-k*6).toFixed(1)}px)`;e.style.opacity=s>.95?1:0});
 ce.style.transform=`scale(${.4+.6*cc})`;po.style.opacity=cc;
 st.textContent='Stage '+(1+Math.min(4,Math.floor(p*5)));nm.textContent=p<.22?'A green shoot':p<.4?'Leaves unfold':p<.65?'The bud loosens':p<.88?'Petals open':'Full bloom'}
addEventListener('scroll',upd);upd();''')

ZONES = [("0 m", "Sunlight zone", "Light reaches everything here; kelp, shoals and warm colour."), ("200 m", "Twilight zone", "The blue thins to dusk. Eyes grow large; some animals glow."), ("1000 m", "Midnight zone", "No sunlight at all. The only light is made by living things."), ("4000 m", "The abyss", "Near freezing, crushing pressure, and soft, slow lights drifting by.")]
SC("scroll-ocean-descent", "Ocean Descent",
   "Scrolling dives from the sunlit surface into the deep: the water darkens from turquoise to black, light shafts fade, a depth gauge counts down and bioluminescent sparks appear in the dark.",
   ["scroll", "canvas", "ocean", "depth", "storytelling"],
   [("ZONES", "depth labels and notes"), ("COLS", "water colour from surface to abyss"), ("glow count", "number of bioluminescent sparks")],
   "body{background:#06111d;color:#e8f3f5;font-family:Georgia,serif}#c{position:fixed;inset:0;width:100%;height:100%;display:block}.w{position:relative;z-index:1}"
   ".z{min-height:110vh;display:grid;align-content:center;padding:0 10vw;max-width:560px}.z small{font:500 1.4vmin system-ui;letter-spacing:.35em;text-transform:uppercase;opacity:.7}.z h2{margin:1vmin 0;font:400 7vmin/1 Georgia,serif}.z p{font-size:2.3vmin;line-height:1.6;opacity:.85}"
   ".gauge{position:fixed;right:5vmin;top:50%;transform:translateY(-50%);z-index:2;text-align:right;font:300 4.4vmin Georgia,serif}.gauge small{display:block;font:500 1.2vmin system-ui;letter-spacing:.3em;text-transform:uppercase;opacity:.6}.gauge i{display:block;width:2px;height:30vh;margin:2vmin 0 2vmin auto;background:linear-gradient(#ffffff55,#ffffff11);position:relative}.gauge i b{position:absolute;right:-4px;width:10px;height:10px;border-radius:50%;background:#7cf2e6;top:var(--g,0%);box-shadow:0 0 12px #7cf2e6}",
   '<canvas id="c"></canvas><div class="gauge"><small>Depth</small><i><b></b></i><span id="dp">0 m</span></div><div class="w" id="w">' + ''.join(f'<section class="z"><small>{a}</small><h2>{b}</h2><p>{t}</p></section>' for a, b, t in ZONES) + '</div>',
   r'''const c=document.getElementById('c'),x=c.getContext('2d'),dp=document.getElementById('dp'),gb=document.querySelector('.gauge i');let d=1,w=0,h=0,G=[],B=[];
const COLS=[[64,190,200],[24,110,150],[8,40,80],[3,12,30],[1,3,10]];
function size(){d=Math.min(devicePixelRatio||1,2);w=c.width=innerWidth*d;h=c.height=innerHeight*d;G=Array.from({length:90},()=>({x:Math.random()*w,y:Math.random()*h,ph:Math.random()*9,s:.5+Math.random(),hue:Math.random()<.7?175:300}));B=Array.from({length:40},()=>({x:Math.random()*w,y:Math.random()*h,r:(1+Math.random()*3)*d,v:(.3+Math.random())*d}))}
function col(p){const f=p*(COLS.length-1),i=Math.min(COLS.length-2,Math.floor(f)),k=f-i;return COLS[i].map((v,j)=>Math.round(v+(COLS[i+1][j]-v)*k))}
function frame(t){t/=1000;const p=cl(scrollY/Math.max(1,document.documentElement.scrollHeight-innerHeight),0,1),[r,g,b]=col(p),[r2,g2,b2]=col(Math.min(1,p+.12));
 const gr=x.createLinearGradient(0,0,0,h);gr.addColorStop(0,`rgb(${r},${g},${b})`);gr.addColorStop(1,`rgb(${r2},${g2},${b2})`);x.fillStyle=gr;x.fillRect(0,0,w,h);
 const sh=cl(1-p*3.5,0,1);if(sh>0){x.save();x.globalCompositeOperation='screen';for(let i=0;i<6;i++){const X=w*(.1+i*.17)+Math.sin(t*.3+i)*30*d;x.fillStyle=`rgba(200,250,255,${.06*sh})`;x.beginPath();x.moveTo(X,0);x.lineTo(X+60*d,0);x.lineTo(X+220*d,h);x.lineTo(X+80*d,h);x.fill()}x.restore()}
 const bb=cl(1-p*2.2,0,1);x.strokeStyle=`rgba(220,250,255,${.4*bb})`;x.lineWidth=d;for(const q of B){q.y-=q.v;if(q.y<-10)q.y=h+10;x.beginPath();x.arc(q.x+Math.sin(t+q.y*.01)*4*d,q.y,q.r,0,6.3);x.stroke()}
 const gl=cl((p-.45)/.4,0,1);if(gl>0){x.save();x.globalCompositeOperation='lighter';for(const q of G){q.x+=Math.sin(t*.2+q.ph)*.2*d;q.y+=Math.cos(t*.17+q.ph)*.15*d;const a=gl*(.4+.6*Math.max(0,Math.sin(t*.8+q.ph)));const rr=6*d*q.s,g2=x.createRadialGradient(q.x,q.y,0,q.x,q.y,rr);g2.addColorStop(0,`hsla(${q.hue},100%,75%,${a})`);g2.addColorStop(1,`hsla(${q.hue},100%,60%,0)`);x.fillStyle=g2;x.fillRect(q.x-rr,q.y-rr,rr*2,rr*2)}x.restore()}
 const m=Math.round(Math.pow(p,1.7)*4000);dp.textContent=m.toLocaleString('en-US')+' m';gb.style.setProperty('--g',(p*100).toFixed(1)+'%');if(!RM)requestAnimationFrame(frame)}
addEventListener('resize',size);size();frame(4000);if(RM)addEventListener('scroll',()=>requestAnimationFrame(frame));''')

CHS = [("I", "Wet on wet", "Paper soaked first, colour dropped in, and the water decides where it goes.", "#5f8fc4"), ("II", "Glazing", "Thin transparent layers, each one dry before the next, building depth slowly.", "#d47a8a"), ("III", "Dry brush", "Very little water, scraped across the tooth of the paper for texture and grass.", "#c9a24e"), ("IV", "Lifting", "A damp brush or a tissue pulls colour back out to make light and cloud.", "#6f9a7a")]
SC("scroll-watercolor-chapters", "Watercolor Chapters",
   "Each chapter of a long page arrives with its own watercolor wash: as a heading scrolls into view a ragged bloom of pigment spreads behind it, dries to a soft stain and stays.",
   ["scroll", "svg-filter", "watercolor", "editorial", "reveal"],
   [("CHS", "chapter numerals, titles, text and pigment colour"), ("feDisplacementMap scale", "raggedness of each wash"), ("threshold .35", "how much of a chapter must show before it blooms")],
   "body{background:#f5f0e6;color:#2a2722;font-family:Georgia,serif}.ch{position:relative;min-height:95vh;display:grid;align-content:center;justify-items:start;padding:0 12vw}"
   ".ws{position:absolute;left:6vw;top:50%;width:min(70vw,620px);height:min(46vw,380px);margin-top:min(-23vw,-190px);border-radius:46% 54% 50% 50%/55% 45% 55% 45%;background:radial-gradient(closest-side,color-mix(in srgb,var(--c) 55%,transparent),color-mix(in srgb,var(--c) 30%,transparent) 70%,color-mix(in srgb,var(--c) 70%,transparent) 96%,transparent);filter:url(#wsf);mix-blend-mode:multiply;transform:scale(.2);opacity:0;transition:transform 2.4s cubic-bezier(.2,.7,.2,1),opacity 1.4s}"
   ".ch.in .ws{transform:scale(1);opacity:1}.ch>*:not(.ws){position:relative}.ch small{font:500 1.5vmin system-ui;letter-spacing:.4em;text-transform:uppercase;color:#7a7364}.ch h2{margin:1vmin 0 2vmin;font:400 9vmin/1 Georgia,serif;letter-spacing:-.02em}.ch p{max-width:34ch;font-size:2.4vmin;line-height:1.6;opacity:.85}"
   ".ch h2,.ch p,.ch small{opacity:0;transform:translateY(14px);transition:opacity 1s .5s,transform 1s .5s}.ch.in h2,.ch.in p,.ch.in small{opacity:1;transform:none}" + PAPER_CSS,
   '<svg width="0" height="0" style="position:absolute"><filter id="wsf" x="-20%" y="-20%" width="140%" height="140%"><feTurbulence type="fractalNoise" baseFrequency=".012" numOctaves="4" seed="3"/><feDisplacementMap in="SourceGraphic" scale="70"/></filter></svg>'
   + ''.join(f'<section class="ch" style="--c:{c}"><i class="ws"></i><small>Chapter {n}</small><h2>{t}</h2><p>{p}</p></section>' for n, t, p, c in CHS) + PAPER,
   r'''const io=new IntersectionObserver(es=>es.forEach(e=>{if(e.isIntersecting)e.target.classList.add('in')}),{threshold:.35});document.querySelectorAll('.ch').forEach(s=>io.observe(s));
if(RM)document.querySelectorAll('.ch').forEach(s=>s.classList.add('in'));''')

MAPSVG = ('<svg class="map" viewBox="0 0 600 900" preserveAspectRatio="none" aria-hidden="true"><rect width="600" height="900" fill="#efe4c8"/>'
          '<g fill="#cfdcb4">' + ''.join(f'<ellipse cx="{random.Random(i).uniform(0, 600):.0f}" cy="{random.Random(i + 9).uniform(0, 900):.0f}" rx="{random.Random(i + 3).uniform(30, 90):.0f}" ry="{random.Random(i + 4).uniform(20, 60):.0f}"/>' for i in range(14)) + '</g>'
          '<path d="M0 640 C 120 600, 200 700, 320 660 S 520 560, 600 600 V900 H0Z" fill="#a9cbd2"/>'
          '<g fill="#6f8f5a">' + ''.join(f'<path d="M{x} {y} l-9 18 h18z"/>' for x, y in [(80, 120), (100, 140), (60, 150), (470, 300), (500, 320), (450, 330), (200, 420), (230, 440)]) + '</g>'
          '<path d="M60 40 C 200 120, 120 260, 300 300 S 460 480, 320 560 S 160 720, 420 840" fill="none" stroke="#b8432a" stroke-width="5" stroke-dasharray="14 10" stroke-linecap="round"/>'
          '<g font-family="Georgia,serif" font-style="italic" font-size="26" fill="#4a3f2e"><text x="80" y="90">Trailhead</text><text x="320" y="290">Hollow Oak</text><text x="350" y="560">Waterfall</text><text x="420" y="830">Lake Hut</text></g>'
          '<g transform="translate(520 90)" stroke="#4a3f2e" stroke-width="2" fill="none"><circle r="34"/><path d="M0 -40 L 8 0 L 0 40 L -8 0Z" fill="#4a3f2e"/></g></svg>')
SC("scroll-unfolding-map", "Unfolding Trail Map",
   "A folded paper trail map opens panel by panel as you scroll, each crease swinging flat in 3D with shading in the folds until the whole route lies open.",
   ["scroll", "3d", "paper", "map", "fold"],
   [("6 panels", "number of folds"), ("rotateX(±172deg)", "starting fold angle of each crease"), ("MAPSVG", "the illustrated map drawn across the panels")],
   ".w{height:420vh;background:#2f3a2c}.pin{position:sticky;top:0;height:100vh;display:grid;place-items:center;perspective:1400px;overflow:hidden}"
   ".mp{width:min(64vh,82vw);transform-style:preserve-3d;transform:rotateX(18deg)}"
   ".pn{position:relative;height:calc(min(64vh,82vw)*1.5/6);transform-style:preserve-3d;transform-origin:50% 0;background:#efe4c8}"
   ".pn>.sl{position:absolute;inset:0;overflow:hidden;backface-visibility:hidden}.pn>.sl svg{position:absolute;left:0;width:100%;height:600%;top:calc(var(--i)*-100%)}"
   ".pn::after{content:'';position:absolute;inset:0;background:linear-gradient(#000,#0000);opacity:var(--sh,0);pointer-events:none}"
   ".cap{position:absolute;bottom:6vh;left:0;right:0;text-align:center;font:italic 400 3vmin Georgia,serif;color:#efe4c8}",
   '<div class="w" id="w"><div class="pin"><div class="mp" id="mp"></div><p class="cap" id="cap">Unfold the map</p></div></div>',
   r'''const W=document.getElementById('w'),mp=document.getElementById('mp'),cap=document.getElementById('cap'),SV=''' + json.dumps(MAPSVG) + r''';
mp.innerHTML='';let parent=mp;const P=[];for(let i=0;i<6;i++){const p=document.createElement('div');p.className='pn';p.style.setProperty('--i',i);p.innerHTML='<div class="sl">'+SV+'</div>';parent.appendChild(p);P.push(p);parent=p;if(i<5){const s=document.createElement('div');s.style.cssText='position:absolute;left:0;right:0;top:100%;transform-style:preserve-3d';p.appendChild(s);parent=s}}
function upd(){const p=progress(W);P.forEach((e,i)=>{if(!i){e.style.transform='none';return}const k=cl(p*5.4-(i-1)*.9,0,1),a=(i%2?-1:1)*172*(1-k*k*(3-2*k));e.style.transform=`rotateX(${a.toFixed(2)}deg)`;e.style.setProperty('--sh',(Math.min(1,Math.abs(a)/120)*.45).toFixed(3))});
 mp.style.transform=`rotateX(${(30-p*14).toFixed(2)}deg) translateY(${(-(1-p)*20).toFixed(1)}vh)`;cap.textContent=p<.95?'Unfold the map':'The whole route, at a glance'}
addEventListener('scroll',upd);upd();''')
