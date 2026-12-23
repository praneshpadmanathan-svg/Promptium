# Batch 16: interactions and transitions in the spirit of award-winning luxury sites
# (watchmakers, jewellers, architecture, fashion, perfume). 80 effects across
# Cursor & Trails, Scroll, Loaders, 3D and Buttons & Hover. All original work.
import math
from fx1 import fx, FX
from fx5 import css, LP
from fx6 import btn, BP, JS
from fx8 import page, AUTOSCROLL, SP
from fx12 import K, PTR, P3, TOG, FIT, C, U, B as BTN, E
from fx14 import S, SB, CL, ON, L as LD, RMA

_START = len(FX)
SERIF = "Georgia,Times New Roman,serif"
GOLD = "#c9a96e"; IVORY = "#f3eee4"; INK = "#0a0a0b"; NAVY = "#0c1424"
RMJ = "const RM=matchMedia('(prefers-reduced-motion: reduce)').matches;\n"
EZ = "cubic-bezier(.77,0,.18,1)"

# Generated "plates" (no photos): muted luxury compositions as CSS backgrounds.
ART = [
 "radial-gradient(circle at 70% 28%,#fff1d6 0 7%,#0000 7.5%),radial-gradient(140% 70% at 30% 110%,#7a4e2c 0 50%,#0000 51%),radial-gradient(120% 60% at 80% 105%,#a8683b 0 48%,#0000 49%),linear-gradient(#f0c9a0,#d99566)",
 "radial-gradient(circle at 30% 30%,#f3e7c9 0 5%,#0000 5.5%),repeating-linear-gradient(#0000 0 6px,#ffffff0d 6px 7px),linear-gradient(#0c1424 0 55%,#2a3a58 55% 56%,#0f1b30 56%)",
 "linear-gradient(90deg,#0000 22%,#efe3c9 22% 78%,#0000 78%) 0 100%/100% 40% no-repeat,radial-gradient(28% 21% at 50% 60%,#efe3c9 0 99%,#0000 100%),linear-gradient(160deg,#8a4a35,#4a2218)",
 "radial-gradient(80% 50% at 20% 30%,#fff 0,#0000 60%),linear-gradient(115deg,#0000 40%,#b8b0a466 41% 42%,#0000 43% 60%,#9c948866 61%,#0000 62%),linear-gradient(160deg,#f2eee8,#d9d2c6)",
 "repeating-linear-gradient(45deg,#ffffff0a 0 2px,#0000 2px 8px),radial-gradient(circle at 30% 20%,#3d7a5e,#0f2a20 70%)",
 "radial-gradient(circle at 50% 62%,#ffe7b0 0 10%,#0000 10.5%),linear-gradient(#0000 64%,#2b1c14 64%),linear-gradient(#e6a25e,#b24a3a 60%,#5a2030)",
 "radial-gradient(circle at 60% 40%,#d6cbf0 0 14%,#0000 42%),conic-gradient(from 200deg at 60% 40%,#3a3360,#7c6fb0,#2b2546,#3a3360)",
 "repeating-linear-gradient(90deg,#d8ccb4 0 9%,#b9ab90 9% 10%,#0000 10% 16%),linear-gradient(#0000 82%,#c8bba0 82%),linear-gradient(#f0e6d2,#cdbf9f)",
]


def D(slug, name, cat, summary, html, style, js="", bg=INK, fg=IVORY, tags=None, params=None):
    """Full-viewport DOM effect (no centering)."""
    st = ("body{background:" + bg + ";color:" + fg + ";font-family:-apple-system,BlinkMacSystemFont,system-ui,sans-serif;-webkit-font-smoothing:antialiased}" + style)
    fx(slug, name, cat, summary, tags or ["js", "css", "interactive"], params or [], page(st, html, js))


# ======================================================================== CURSOR & TRAILS
plates = ''.join('<i class="pl" style="background:%s"></i>' % ART[i % len(ART)] for i in range(12))
D("plate-trail", "Gallery Plate Trail", "Cursor & Trails",
  "Moving the pointer lays down a trail of small framed art plates that bloom in, linger and fade, like a gallery wall being hung.",
  '<h1 class="t">Atelier<br><em>de lumi\u00e8re</em></h1>' + plates,
  ".t{position:fixed;inset:0;margin:0;display:grid;place-content:center;text-align:center;font:400 13vmin/.95 @SERIF@;letter-spacing:-.02em;color:#efe7d8;pointer-events:none}.t em{font-size:.42em;color:#c9a96e}"
  ".pl{position:fixed;left:0;top:0;width:min(24vw,170px);aspect-ratio:3/4;opacity:0;pointer-events:none;box-shadow:0 24px 50px #0009;outline:1px solid #ffffff22;outline-offset:-7px;will-change:transform,opacity}",
  PTR + r'''const pl=[...document.querySelectorAll('.pl')];let k=0,lx=-999,ly=-999;
(function l(t){pt(t);if(Math.hypot(mx-lx,my-ly)>(RM?220:85)){lx=mx;ly=my;const e=pl[k++%pl.length],r=(Math.random()-.5)*14;e.style.left=mx+'px';e.style.top=my+'px';e.style.zIndex=k;e.getAnimations().forEach(a=>a.cancel());
 const f=`translate(-50%,-50%) rotate(${(r*.4).toFixed(1)}deg)`;e.animate([{opacity:0,transform:`translate(-50%,-50%) scale(.7) rotate(${r.toFixed(1)}deg)`},{opacity:1,transform:f+' scale(1)',offset:.22},{opacity:1,transform:f+' scale(1)',offset:.7},{opacity:0,transform:f+' scale(.88)'}],{duration:RM?900:1700,easing:'cubic-bezier(.2,.8,.2,1)',fill:'forwards'})}
 requestAnimationFrame(l)})(0);''',
  tags=["cursor", "image-trail", "gallery", "js"],
  params=[("85 (px)", "distance travelled before the next plate drops"), ("ART backgrounds", "replace with your own images"), ("duration 1700", "how long each plate lingers")])

D("difference-cursor", "Difference Blend Cursor", "Cursor & Trails",
  "An ivory disc follows the pointer with mix-blend-mode difference, inverting a serif headline beneath it and swelling over links.",
  '<main><p class="k">Collection N\u00ba 7</p><h1><a class="hv" href="#">Time,</a> <span>held</span> <a class="hv" href="#">still.</a></h1><nav><a class="hv" href="#">Watches</a><a class="hv" href="#">Jewellery</a><a class="hv" href="#">Maison</a></nav></main><div class="cu" aria-hidden="true"></div>',
  "body{cursor:none}main{position:fixed;inset:0;display:grid;place-content:center;justify-items:center;gap:4vmin;text-align:center}h1{margin:0;font:400 15vmin/1 @SERIF@;letter-spacing:-.03em}a{color:inherit;text-decoration:none}nav{display:flex;gap:5vmin;font-size:12px;letter-spacing:.3em;text-transform:uppercase}.k{margin:0;font-size:11px;letter-spacing:.4em;text-transform:uppercase;color:#a49c8e}"
  ".cu{position:fixed;left:0;top:0;border-radius:50%;background:#f3eee4;mix-blend-mode:difference;pointer-events:none;will-change:transform,width,height}",
  PTR + r'''const cu=document.querySelector('.cu');let px=mx,py=my,s=1;
(function l(t){pt(t);px+=(mx-px)*.18;py+=(my-py)*.18;const el=document.elementFromPoint(mx,my),h=el&&el.closest('.hv');s+=((h?(h.closest('nav')?2.6:6):1)-s)*.14;
 const z=22*s;cu.style.width=cu.style.height=z+'px';cu.style.transform=`translate(${px-z/2}px,${py-z/2}px)`;requestAnimationFrame(l)})(0);''',
  tags=["cursor", "blend-mode", "css", "js"],
  params=[("22 (px)", "resting disc size"), ("6 / 2.6", "growth over headline links and nav links"), (".18", "follow smoothing")])

MENU = ["Collections", "High Jewellery", "Watchmaking", "Heritage", "Boutiques"]
mi = ''.join('<li><span>0%d</span>%s</li>' % (i + 1, m) for i, m in enumerate(MENU))
D("magnetic-spotlight-menu", "Magnetic Spotlight Menu", "Cursor & Trails",
  "A soft spotlight follows the pointer over a dimmed menu and snaps magnetically onto the nearest line, lighting it in champagne gold.",
  '<i class="glow"></i><div class="st"><ul class="m b">' + mi + '</ul><ul class="m g" aria-hidden="true">' + mi + '</ul></div><p class="ft">Maison \u00b7 by appointment</p>',
  ".st{position:fixed;left:50%;top:50%;transform:translate(-50%,-50%);display:grid}.m{grid-area:1/1;list-style:none;margin:0;padding:0}.m li{font:400 clamp(26px,7vmin,62px)/1.28 @SERIF@;letter-spacing:-.01em;display:flex;align-items:baseline;gap:18px;white-space:nowrap}.m span{font:500 11px system-ui;letter-spacing:.2em;opacity:.7}"
  ".b{color:#ffffff24}.g{color:#ead3a2;-webkit-mask:radial-gradient(circle var(--r,130px) at var(--x,50%) var(--y,50%),#000 0,#0009 45%,#0000 100%);mask:radial-gradient(circle var(--r,130px) at var(--x,50%) var(--y,50%),#000 0,#0009 45%,#0000 100%)}"
  ".glow{position:fixed;left:0;top:0;width:560px;height:560px;margin:-280px;border-radius:50%;background:radial-gradient(#c9a96e24,transparent 62%);pointer-events:none}.ft{position:fixed;left:0;right:0;bottom:5vh;margin:0;text-align:center;font-size:11px;letter-spacing:.35em;text-transform:uppercase;color:#6f695f}",
  PTR + r'''const st=document.querySelector('.st'),g=document.querySelector('.g'),gl=document.querySelector('.glow'),li=[...document.querySelectorAll('.b li')];let sx=mx,sy=my,r=130;
(function l(t){pt(t);const R=st.getBoundingClientRect();let tx=mx,ty=my,best=null,bd=1e9,tr=150;
 li.forEach(e=>{const b=e.getBoundingClientRect(),dd=Math.abs(my-(b.top+b.height/2));if(mx>b.left-80&&mx<b.right+80&&dd<bd){bd=dd;best=b}});
 if(best&&bd<best.height*.9){ty=best.top+best.height/2;tx=mx+(best.left+best.width*.4-mx)*.35;tr=100}
 sx+=(tx-sx)*.12;sy+=(ty-sy)*.12;r+=(tr-r)*.1;g.style.setProperty('--x',(sx-R.left).toFixed(1)+'px');g.style.setProperty('--y',(sy-R.top).toFixed(1)+'px');g.style.setProperty('--r',r.toFixed(1)+'px');
 gl.style.transform=`translate(${sx}px,${sy}px)`;requestAnimationFrame(l)})(0);''',
  tags=["cursor", "spotlight", "menu", "magnetic"],
  params=[(".35", "magnetic pull toward a line's centre"), ("100 / 150 (px)", "spotlight radius on a line and between lines"), ("#ead3a2", "lit text color")])

K("harp-strings", "Harp Strings",
  "Fine gold strings span the screen; the pointer bends them as it nears and plucks them as it crosses, leaving each one ringing and settling.",
  r'''const S=[];let pmx=mx;
function onSize(){S.length=0;const n=Math.max(8,Math.round(W/38));for(let i=0;i<n;i++)S.push({x:(i+.5)*W/n,a:0,v:0,yc:H/2,sd:1})}
function frame(){x.clearRect(0,0,W,H);const top=H*.12,bot=H*.88,inb=my>top&&my<bot;
 x.fillStyle='#c9a96e55';x.fillRect(W*.04,top-8,W*.92,1);x.fillRect(W*.04,bot+7,W*.92,1);
 for(const s of S){const dx=mx-s.x,sd=dx<0?-1:1;
  if(sd!==s.sd&&inb){s.v+=Math.max(-14,Math.min(14,(mx-pmx)*.6));s.yc=my}s.sd=sd;
  s.v+=-s.a*.09;s.v*=RM?.88:.976;s.a+=s.v;
  const near=inb&&Math.abs(dx)<60;if(near)s.yc+=(my-s.yc)*.2;
  const dd=s.a+(near?dx*(1-Math.abs(dx)/60)*.5:0),yy=Math.max(top+20,Math.min(bot-20,s.yc)),e=Math.min(1,Math.abs(dd)/14);
  x.strokeStyle=`rgba(${201+e*45|0},${169+e*55|0},${110+e*80|0},${.4+e*.55})`;x.lineWidth=1+e*.4;x.beginPath();x.moveTo(s.x,top);x.quadraticCurveTo(s.x+dd*2,yy,s.x,bot);x.stroke();
  x.fillStyle='#c9a96e';x.fillRect(s.x-1.5,top-7,3,6);x.fillRect(s.x-1.5,bot+1,3,6)}
 pmx=mx;x.fillStyle='#f3eee4';x.beginPath();x.arc(mx,my,3,0,7);x.fill()}''',
  [(".09 / .976", "string tension and ring-out damping"), ("38 (px)", "spacing between strings"), (".6", "how hard a crossing plucks")],
  bg="radial-gradient(ellipse at 50% 40%,#18213a,#070a12 75%)", tags=["canvas", "cursor", "physics", "strings"])

K("gold-leaf-reveal", "Gold Leaf Reveal",
  "The pointer burnishes torn-edged patches of crinkled gold leaf through black lacquer; the leaf slowly tarnishes back to black.",
  r'''let G,gx,M,mc,T,tc,lx=mx,ly=my,fc=0;
function mk(){const o=document.createElement('canvas');o.width=W*d;o.height=H*d;const g=o.getContext('2d');g.setTransform(d,0,0,d,0,0);return [o,g]}
function onSize(){[G,gx]=mk();[M,mc]=mk();[T,tc]=mk();
 const lg=gx.createLinearGradient(0,0,W,H);lg.addColorStop(0,'#8a6a32');lg.addColorStop(.35,'#ecd394');lg.addColorStop(.6,'#b48a45');lg.addColorStop(1,'#f3dca2');gx.fillStyle=lg;gx.fillRect(0,0,W,H);
 for(let i=0;i<1500;i++){const px=Math.random()*W,py=Math.random()*H,r=6+Math.random()*26,a=Math.random()*6.28;gx.fillStyle=Math.random()<.5?'rgba(255,246,214,.1)':'rgba(90,60,20,.12)';gx.beginPath();for(let k=0;k<5;k++){const aa=a+k*1.26+Math.random()*.5,rr=r*(.5+Math.random()*.6);gx.lineTo(px+Math.cos(aa)*rr,py+Math.sin(aa)*rr)}gx.fill()}}
function frame(){const dx=mx-lx,dy=my-ly,n=Math.ceil(Math.hypot(dx,dy)/6);mc.globalCompositeOperation='source-over';mc.fillStyle='#fff';
 for(let i=0;i<=n;i++){const px=lx+dx*i/n||mx,py=ly+dy*i/n||my;for(let k=0;k<3;k++){const r=9+Math.random()*22,a=Math.random()*6.28,o=Math.random()*14;mc.beginPath();mc.arc(px+Math.cos(a)*o,py+Math.sin(a)*o,r,0,7);mc.fill()}}
 lx=mx;ly=my;if(++fc%6===0){mc.globalCompositeOperation='destination-out';mc.fillStyle=`rgba(0,0,0,${RM?.12:.05})`;mc.fillRect(0,0,W,H)}
 tc.globalCompositeOperation='copy';tc.drawImage(G,0,0,W,H);tc.globalCompositeOperation='destination-in';tc.drawImage(M,0,0,W,H);
 x.clearRect(0,0,W,H);x.drawImage(T,0,0,W,H)}''',
  [("r 9..31", "size of each burnished patch"), ("fc%6 / .05", "how fast the leaf tarnishes away"), ("gradient stops", "gold tone of the leaf")],
  bg="radial-gradient(ellipse at 50% 30%,#1b1814,#060505 70%)", tags=["canvas", "cursor", "reveal", "gold"],
  html='<h1 class="t">Gilded<br>by hand</h1>',
  style=".t{position:fixed;inset:0;margin:0;display:grid;place-content:center;text-align:center;font:400 13vmin/.95 @SERIF@;color:#f3eee4;mix-blend-mode:difference;pointer-events:none}")

K("champagne-bubbles", "Champagne Bubbles",
  "Fine bubbles stream up from the pointer through amber liquid, wobbling and swelling as they rise, while steady columns climb from the glass floor.",
  r'''const B=[];let lx=mx,ly=my,acc=0;const SITES=[.18,.5,.83];
function add(px,py,s){B.push({x:px,y:py,r:.8+Math.random()*s,vy:-(.3+Math.random()*.6),ph:Math.random()*6.28,w:.4+Math.random()*.8})}
function frame(t){x.clearRect(0,0,W,H);const mv=Math.hypot(mx-lx,my-ly);acc+=mv*.25+(RM?.05:.35);lx=mx;ly=my;
 while(acc>1&&B.length<700){acc--;add(mx+(Math.random()-.5)*16,my+(Math.random()-.5)*16,3)}acc=Math.min(acc,3);
 SITES.forEach(s=>{if(Math.random()<(RM?.05:.22))add(W*s+(Math.random()-.5)*4,H+4,1.4)});
 x.strokeStyle='rgba(255,236,190,.18)';x.lineWidth=1;x.beginPath();x.moveTo(0,H*.07);x.lineTo(W,H*.07);x.stroke();
 for(let i=B.length-1;i>=0;i--){const b=B[i];b.vy=Math.max(-5,b.vy-.012*(1+b.r*.1));b.y+=b.vy*(RM?.4:1);b.x+=Math.sin(t*.003*b.w+b.ph)*.35;b.r+=.004;
  if(b.y<H*.07){B.splice(i,1);continue}
  x.strokeStyle='rgba(255,236,190,.55)';x.lineWidth=.8;x.beginPath();x.arc(b.x,b.y,b.r,0,7);x.stroke();
  x.fillStyle='rgba(255,250,235,.85)';x.beginPath();x.arc(b.x-b.r*.35,b.y-b.r*.35,b.r*.28,0,7);x.fill()}}''',
  [("SITES", "x positions of the steady bubble columns"), (".25 / .35", "bubbles per pixel moved and idle trickle"), (".012", "buoyancy (how quickly bubbles accelerate)")],
  bg="linear-gradient(#1a1208,#3a2810 60%,#6b4d1e)", tags=["canvas", "cursor", "particles", "bubbles"])

K("gem-cursor", "Brilliant Gem Cursor",
  "The pointer becomes a small brilliant-cut gem seen from above, its facets catching light as it turns, scattering faint prismatic glints behind it.",
  r'''const SP=[];let px=mx,py=my,vx=0,vy=0,rot=0,lx=mx,ly=my;
function poly(P,f){x.beginPath();P.forEach((p,i)=>i?x.lineTo(p[0],p[1]):x.moveTo(p[0],p[1]));x.closePath();x.fillStyle=f;x.fill();x.stroke()}
function pp(cx,cy,r,a){return [cx+Math.cos(a)*r,cy+Math.sin(a)*r]}
function sh(v,h){return `hsl(${h|0},26%,${(22+v*68)|0}%)`}
function gem(cx,cy,R,a){const T=[],M=[],G=[],O=[];for(let i=0;i<8;i++){const q=a+i*Math.PI/4;T.push(pp(cx,cy,R*.52,q));M.push(pp(cx,cy,R*.8,q+Math.PI/8));G.push(pp(cx,cy,R,q));O.push(pp(cx,cy,R,q+Math.PI/8))}
 x.strokeStyle='rgba(255,255,255,.28)';x.lineWidth=.5;
 for(let i=0;i<8;i++){const j=(i+1)%8,k=(i+7)%8,f=i*Math.PI/4;
  poly([T[i],M[k],G[i],M[i]],sh(.5+.5*Math.cos(f*2+rot*3),205+30*Math.sin(f+rot)));
  poly([M[i],G[i],O[i]],sh(.5+.5*Math.cos(f*5-rot),215));poly([M[i],O[i],G[j]],sh(.5+.5*Math.sin(f*5+rot*1.3),200));
  poly([T[i],T[j],M[i]],sh(.5+.5*Math.cos(f*3-rot*2),195+40*Math.cos(f*2-rot)))}
 poly(T,sh(.55+.35*Math.sin(rot*1.7),210))}
function star(r){x.beginPath();x.moveTo(0,-r*2);x.lineTo(r*.3,0);x.lineTo(0,r*2);x.lineTo(-r*.3,0);x.closePath();x.fill()}
function frame(){x.clearRect(0,0,W,H);vx=(vx+(mx-px)*.14)*.72;vy=(vy+(my-py)*.14)*.72;px+=vx;py+=vy;const sp=Math.hypot(vx,vy);rot+=RM?.004:.01+sp*.01;
 const mv=Math.hypot(mx-lx,my-ly);lx=mx;ly=my;if(mv>2&&SP.length<160)for(let k=0;k<Math.min(3,mv/8);k++)SP.push({x:px+(Math.random()-.5)*34,y:py+(Math.random()-.5)*34,h:Math.random()*360,l:1,s:1.5+Math.random()*4,a:Math.random()*.6});
 x.globalCompositeOperation='lighter';
 for(let i=SP.length-1;i>=0;i--){const s=SP[i];s.l-=RM?.03:.016;if(s.l<=0){SP.splice(i,1);continue}x.fillStyle=`hsla(${s.h|0},90%,78%,${s.l*.6})`;x.save();x.translate(s.x,s.y);x.rotate(s.a);star(s.s*s.l);x.rotate(Math.PI/2);star(s.s*s.l*.7);x.restore()}
 x.globalCompositeOperation='source-over';const g=x.createRadialGradient(px,py,0,px,py,60);g.addColorStop(0,'rgba(190,210,255,.18)');g.addColorStop(1,'rgba(190,210,255,0)');x.fillStyle=g;x.fillRect(px-60,py-60,120,120);
 gem(px,py,22,rot)}''',
  [("22", "gem radius in px"), (".14 / .72", "follow spring and damping"), ("hsl hues 195-245", "ice tone of the facets")],
  bg="radial-gradient(circle at 50% 40%,#1a1f2e,#07080c 70%)", tags=["canvas", "cursor", "gem", "jewellery"])

K("jewellers-loupe", "Jeweller's Loupe",
  "A brass-rimmed loupe glides over a guilloch\u00e9 engine-turned dial, magnifying fine rosette lines and micro-engraving too small to read without it.",
  r'''let G,g;const Z=2.6,R=95;let px=mx,py=my;
function onSize(){G=document.createElement('canvas');G.width=W*d;G.height=H*d;g=G.getContext('2d');g.setTransform(d,0,0,d,0,0);
 g.fillStyle='#0d1424';g.fillRect(0,0,W,H);const cx=W/2,cy=H/2,M=Math.hypot(W,H)*.55;g.lineWidth=.35;
 for(let k=0;k<70;k++){const r0=24+k*(M/70);g.strokeStyle=`rgba(${190+k%3*18},205,222,${.22+.2*(k%2)})`;g.beginPath();for(let a=0;a<=6.29;a+=.01){const r=r0+5*Math.sin(a*24+k*.35)+3*Math.sin(a*7-k*.2);g.lineTo(cx+Math.cos(a)*r,cy+Math.sin(a)*r)}g.stroke()}
 g.fillStyle='#d8c59a';g.font='3.4px Georgia,serif';g.textAlign='center';const TX='HAND FINISHED \u00b7 N\u00ba 0427 \u00b7 TWO HUNDRED HOURS \u00b7 ';
 [150,265].forEach((rr,j)=>{const n=Math.floor(6.283*rr/2.6);for(let i=0;i<n;i++){const a=i/n*6.283;g.save();g.translate(cx+Math.cos(a)*rr,cy+Math.sin(a)*rr);g.rotate(a+Math.PI/2);g.fillText(TX[(i+j*7)%TX.length],0,0);g.restore()}})}
function frame(){px+=(mx-px)*.2;py+=(my-py)*.2;x.clearRect(0,0,W,H);x.globalAlpha=.7;x.drawImage(G,0,0,W,H);x.globalAlpha=1;
 x.save();x.beginPath();x.arc(px,py,R,0,7);x.clip();x.translate(px,py);x.scale(Z,Z);x.translate(-px,-py);x.drawImage(G,0,0,W,H);x.restore();
 const vg=x.createRadialGradient(px,py,R*.6,px,py,R);vg.addColorStop(0,'rgba(0,0,0,0)');vg.addColorStop(1,'rgba(0,0,0,.55)');x.fillStyle=vg;x.beginPath();x.arc(px,py,R,0,7);x.fill();
 const rg=x.createLinearGradient(px-R,py-R,px+R,py+R);rg.addColorStop(0,'#f3e2b8');rg.addColorStop(.5,'#6d5630');rg.addColorStop(1,'#d9c08a');x.strokeStyle=rg;x.lineWidth=10;x.beginPath();x.arc(px,py,R+5,0,7);x.stroke();
 x.strokeStyle='rgba(255,255,255,.45)';x.lineWidth=.6;for(let i=-4;i<=4;i++){x.beginPath();x.moveTo(px+i*10,py+R-(i%2?14:18));x.lineTo(px+i*10,py+R-9);x.stroke()}
 x.fillStyle='rgba(255,255,255,.07)';x.beginPath();x.ellipse(px-R*.35,py-R*.45,R*.42,R*.18,-.6,0,7);x.fill()}''',
  [("Z", "magnification (default 2.6)"), ("R", "loupe radius in px"), ("rosette formula", "the engine-turned pattern drawn once on resize")],
  bg="#0d1424", tags=["canvas", "cursor", "magnifier", "watchmaking"])

K("stitch-trail", "Stitch Trail",
  "The pointer sews a running stitch of champagne thread across woven linen, each stitch with its own shadow and needle holes, slowly unpicking over time.",
  r'''const ST=[];let sx=mx,sy=my,on=true,na=0;
function frame(){let dx=mx-sx,dy=my-sy,dd=Math.hypot(dx,dy);
 while(dd>=(on?10:6)){const l=on?10:6,nx=sx+dx/dd*l,ny=sy+dy/dd*l;if(on)ST.push({a:sx,b:sy,c:nx,e:ny,t:1});on=!on;sx=nx;sy=ny;dx=mx-sx;dy=my-sy;dd=Math.hypot(dx,dy)}
 if(ST.length>700)ST.splice(0,ST.length-700);x.clearRect(0,0,W,H);x.lineCap='round';
 for(let i=ST.length-1;i>=0;i--){const s=ST[i];s.t-=RM?.004:.0016;if(s.t<=0){ST.splice(i,1);continue}const al=Math.min(1,s.t*2);
  x.strokeStyle=`rgba(60,40,20,${.22*al})`;x.lineWidth=3;x.beginPath();x.moveTo(s.a+1,s.b+1.5);x.lineTo(s.c+1,s.e+1.5);x.stroke();
  x.strokeStyle=`rgba(184,146,82,${al})`;x.lineWidth=2.2;x.beginPath();x.moveTo(s.a,s.b);x.lineTo(s.c,s.e);x.stroke();
  x.strokeStyle=`rgba(255,240,205,${.6*al})`;x.lineWidth=.7;x.beginPath();x.moveTo(s.a,s.b-.6);x.lineTo(s.c,s.e-.6);x.stroke();
  x.fillStyle=`rgba(70,55,40,${.45*al})`;x.fillRect(s.a-1,s.b-1,1.6,1.6);x.fillRect(s.c-1,s.e-1,1.6,1.6)}
 const L2=ST[ST.length-1];if(L2){const ta=Math.atan2(L2.e-L2.b,L2.c-L2.a);let df=ta-na;df=Math.atan2(Math.sin(df),Math.cos(df));na+=df*.2}
 x.save();x.translate(mx,my);x.rotate(na);const ng=x.createLinearGradient(-26,0,4,0);ng.addColorStop(0,'#8e9399');ng.addColorStop(.6,'#eef1f4');ng.addColorStop(1,'#9aa0a6');x.strokeStyle=ng;x.lineWidth=1.6;x.beginPath();x.moveTo(-26,0);x.lineTo(4,0);x.stroke();x.strokeStyle='#5c6066';x.lineWidth=.6;x.beginPath();x.ellipse(-22,0,2.4,.8,0,0,7);x.stroke();x.restore()}''',
  [("10 / 6", "stitch and gap length in px"), (".0016", "how quickly stitches unpick"), ("thread colors", "rgba values in the three stroke passes")],
  bg="repeating-linear-gradient(0deg,#0000 0 2px,#00000009 2px 3px),repeating-linear-gradient(90deg,#0000 0 2px,#0000000b 2px 3px),#ebe3d4", tags=["canvas", "cursor", "trail", "fashion"])

K("perfume-mist", "Perfume Mist",
  "A soft atomised mist sprays from the pointer in the direction it moves, rose, amber and iris clouds that drift, widen and dissolve.",
  r'''const COL=['232,164,160','230,185,128','201,178,217'];let SPR=[];const P=[];let lx=mx,ly=my,ang=-1.2;
function onSize(){if(SPR.length)return;SPR=COL.map(c=>{const o=document.createElement('canvas');o.width=o.height=128;const g=o.getContext('2d'),rg=g.createRadialGradient(64,64,0,64,64,64);rg.addColorStop(0,`rgba(${c},.9)`);rg.addColorStop(.45,`rgba(${c},.25)`);rg.addColorStop(1,`rgba(${c},0)`);g.fillStyle=rg;g.fillRect(0,0,128,128);return o})}
function frame(){const dx=mx-lx,dy=my-ly,mv=Math.hypot(dx,dy);if(mv>.5){const ta=Math.atan2(dy,dx);let df=ta-ang;df=Math.atan2(Math.sin(df),Math.cos(df));ang+=df*.25}lx=mx;ly=my;
 const n=RM?1:Math.min(6,1+mv*.3);for(let i=0;i<n&&P.length<520;i++){const a=ang+(Math.random()-.5)*.7,sp=.6+Math.random()*1.6+mv*.05;P.push({x:mx,y:my,vx:Math.cos(a)*sp,vy:Math.sin(a)*sp,r:5+Math.random()*9,l:1,c:SPR[(Math.random()*3)|0]})}
 x.clearRect(0,0,W,H);x.globalCompositeOperation='lighter';
 for(let i=P.length-1;i>=0;i--){const p=P[i];p.x+=p.vx;p.y+=p.vy;p.vx*=.97;p.vy=p.vy*.97-.008;p.r+=.6;p.l-=.009;if(p.l<=0){P.splice(i,1);continue}x.globalAlpha=p.l*p.l*.32;x.drawImage(p.c,p.x-p.r,p.y-p.r,p.r*2,p.r*2)}
 x.globalAlpha=1;x.globalCompositeOperation='source-over';x.fillStyle='#f3eee4';x.beginPath();x.arc(mx,my,2.5,0,7);x.fill()}''',
  [("COL", "the three mist tints (r,g,b)"), (".7", "spray cone width in radians"), (".009", "how fast each cloud dissolves")],
  bg="radial-gradient(ellipse at 50% 60%,#24141c,#0c0709 75%)", tags=["canvas", "cursor", "particles", "perfume"],
  html='<h1 class="t">Eau de nuit</h1>',
  style=".t{position:fixed;inset:0;margin:0;display:grid;place-content:center;font:italic 400 12vmin/1 @SERIF@;color:#f3eee41f;pointer-events:none}")

K("marble-veins", "Marble Veins",
  "Wherever the pointer travels, grey and gilt veins branch through pale marble like a stone being quarried, then slowly fade into the slab.",
  r'''let V,v,BG,fc=0,lx=mx,ly=my,acc=0;const TIP=[];
function onSize(){BG=document.createElement('canvas');BG.width=W*d;BG.height=H*d;const g=BG.getContext('2d');g.setTransform(d,0,0,d,0,0);g.fillStyle='#efebe4';g.fillRect(0,0,W,H);
 for(let i=0;i<60;i++){const px=Math.random()*W,py=Math.random()*H,r=60+Math.random()*220,rg=g.createRadialGradient(px,py,0,px,py,r);rg.addColorStop(0,Math.random()<.5?'rgba(205,198,186,.35)':'rgba(255,255,255,.45)');rg.addColorStop(1,'rgba(255,255,255,0)');g.fillStyle=rg;g.fillRect(px-r,py-r,r*2,r*2)}
 V=document.createElement('canvas');V.width=W*d;V.height=H*d;v=V.getContext('2d');v.setTransform(d,0,0,d,0,0);v.lineCap='round'}
function frame(){const dx=mx-lx,dy=my-ly,mv=Math.hypot(dx,dy);acc+=mv;
 if(acc>26&&TIP.length<90){acc=0;TIP.push({x:mx,y:my,a:Math.atan2(dy,dx)+(Math.random()-.5)*1.2,w:1.4+Math.random()*1.4,l:40+Math.random()*80,g:Math.random()<.22})}lx=mx;ly=my;
 for(let i=TIP.length-1;i>=0;i--){const p=TIP[i],ox=p.x,oy=p.y;p.a+=(Math.random()-.5)*.45;p.x+=Math.cos(p.a)*2.2;p.y+=Math.sin(p.a)*2.2;p.l--;p.w*=.992;
  v.strokeStyle=p.g?'rgba(184,149,90,.85)':`rgba(110,102,92,${.3+p.w*.15})`;v.lineWidth=p.w;v.beginPath();v.moveTo(ox,oy);v.lineTo(p.x,p.y);v.stroke();
  if(Math.random()<.025&&TIP.length<90)TIP.push({x:p.x,y:p.y,a:p.a+(Math.random()<.5?-.7:.7),w:p.w*.6,l:p.l*.7,g:p.g});if(p.l<=0||p.w<.25)TIP.splice(i,1)}
 if(++fc%6===0){v.globalCompositeOperation='destination-out';v.fillStyle=`rgba(0,0,0,${RM?.12:.07})`;v.fillRect(0,0,W,H);v.globalCompositeOperation='source-over'}
 x.drawImage(BG,0,0,W,H);x.drawImage(V,0,0,W,H);x.strokeStyle='#b8955a';x.lineWidth=1;x.beginPath();x.arc(mx,my,7,0,7);x.stroke()}''',
  [("26 (px)", "travel before a new vein starts"), (".45", "how much a vein wanders"), (".22", "share of gilt veins")],
  bg="#efebe4", tags=["canvas", "cursor", "generative", "architecture"])

K("dimension-cursor", "Dimension Lines Cursor",
  "On an architect's floor plan the pointer becomes a drafting crosshair that measures to the walls of whichever room it is in, with ticked dimension lines and live millimetre labels.",
  r'''const RO=[[.07,.1,.38,.48,'Salon'],[.38,.1,.93,.42,'Gallery'],[.38,.42,.66,.9,'Atelier'],[.66,.42,.93,.9,'Library'],[.07,.48,.38,.9,'Garden room']];let px=mx,py=my;
function dim(x1,y1,x2,y2,hz){const L2=Math.round(Math.hypot(x2-x1,y2-y1)*10);if(L2<120)return;x.strokeStyle='#a87b35';x.lineWidth=1;x.beginPath();x.moveTo(x1,y1);x.lineTo(x2,y2);
 [[x1,y1],[x2,y2]].forEach(p=>{x.moveTo(p[0]-4,p[1]+4);x.lineTo(p[0]+4,p[1]-4)});x.stroke();const t=L2.toLocaleString('en-US')+' mm',mxx=(x1+x2)/2,myy=(y1+y2)/2;
 x.font='10px ui-monospace,Menlo,monospace';const w=x.measureText(t).width+8;x.fillStyle='#f1ece2';x.fillRect(mxx-w/2,myy-7,w,14);x.fillStyle='#a87b35';x.textAlign='center';x.textBaseline='middle';x.fillText(t,mxx,myy+.5)}
function frame(){px+=(mx-px)*.25;py+=(my-py)*.25;x.clearRect(0,0,W,H);let cur=null;
 RO.forEach(r=>{const a=r[0]*W,b=r[1]*H,c=r[2]*W,e=r[3]*H,inn=px>a&&px<c&&py>b&&py<e;if(inn)cur=[a,b,c,e];x.fillStyle=inn?'rgba(168,123,53,.07)':'rgba(0,0,0,0)';x.fillRect(a,b,c-a,e-b);
  x.strokeStyle='#2a2723';x.lineWidth=2.5;x.strokeRect(a,b,c-a,e-b);x.fillStyle='#6d665c';x.font='italic 13px Georgia,serif';x.textAlign='left';x.textBaseline='top';x.fillText(r[4],a+10,b+10)});
 const [a,b,c,e]=cur||[0,0,W,H];dim(a+2,py,px-10,py);dim(px+10,py,c-2,py);dim(px,b+2,px,py-10);dim(px,py+10,px,e-2);
 x.strokeStyle='#2a2723';x.lineWidth=1;x.beginPath();x.arc(px,py,6,0,7);x.moveTo(px-12,py);x.lineTo(px+12,py);x.moveTo(px,py-12);x.lineTo(px,py+12);x.stroke()}''',
  [("RO", "rooms as fractions of the viewport plus a label"), ("*10", "pixels to millimetres scale"), ("#a87b35", "dimension line color")],
  bg="linear-gradient(#0000 calc(100% - 1px),#2a272312 0) 0 0/24px 24px,linear-gradient(90deg,#0000 calc(100% - 1px),#2a272312 0) 0 0/24px 24px,#f1ece2", tags=["canvas", "cursor", "architecture", "measure"])

cols = ''.join('<i class="col"><b></b></i>' for _ in range(9))
D("colonnade-light", "Colonnade Light", "Cursor & Trails",
  "A lantern follows the pointer along a dark colonnade; each fluted column is lit on the side facing the light and a warm pool glows on the floor.",
  '<div class="row">' + cols + '</div><div class="floor"></div><div class="pool"></div><p class="cap">The Colonnade</p>',
  ".row{position:fixed;left:6vw;right:6vw;top:16vh;height:56vh;display:flex;justify-content:space-between;z-index:1}.row::before{content:'';position:absolute;left:-3vw;right:-3vw;top:-5vh;height:3.4vh;background:linear-gradient(90deg,#1a1713,#3a332a var(--lx,50%),#1a1713);box-shadow:0 2vh 0 -1vh #12100d}"
  ".col{position:relative;width:5vw;max-width:56px;height:100%;background:linear-gradient(90deg,hsl(36 18% calc(6% + var(--a,0)*62%)),hsl(36 16% calc(6% + var(--m,0)*48%)) 50%,hsl(36 18% calc(6% + var(--b,0)*62%)))}"
  ".col::before{content:'';position:absolute;inset:0;background:repeating-linear-gradient(90deg,#0000 0 5px,#0000002a 5px 7px)}.col b{position:absolute;top:-1.6vh;left:-12%;right:-12%;height:1.6vh;background:hsl(36 18% calc(8% + var(--m,0)*52%))}.col::after{content:'';position:absolute;bottom:-1.6vh;left:-14%;right:-14%;height:1.6vh;background:hsl(36 18% calc(6% + var(--m,0)*40%))}"
  ".floor{position:fixed;left:0;right:0;top:73.6vh;bottom:0;background:linear-gradient(#1c1915,#0b0a09)}.pool{position:fixed;left:0;top:73.6vh;width:70vw;height:18vh;margin-left:-35vw;border-radius:50%;background:radial-gradient(closest-side,#f1d9a640,transparent);pointer-events:none}"
  ".cap{position:fixed;left:0;right:0;bottom:6vh;margin:0;text-align:center;font:italic 400 3.4vmin @SERIF@;color:#8c8273;z-index:2}",
  PTR + r'''const C=[...document.querySelectorAll('.col')],pool=document.querySelector('.pool'),row=document.querySelector('.row');let lx=mx,ly=my;
(function l(t){pt(t);lx+=(mx-lx)*.08;ly+=(my-ly)*.08;const W=innerWidth,H=innerHeight,k=.6+.4*(1-Math.min(1,Math.max(0,ly/H)));
 C.forEach(c=>{const r=c.getBoundingClientRect(),dx=r.left+r.width/2-lx,i=Math.exp(-(dx*dx)/(2*(W*.18)**2))*k,s=Math.max(-1,Math.min(1,dx/(W*.08)));
  c.style.setProperty('--a',(i*(.3+.7*Math.max(0,s))).toFixed(3));c.style.setProperty('--b',(i*(.3+.7*Math.max(0,-s))).toFixed(3));c.style.setProperty('--m',(i*.7).toFixed(3))});
 row.style.setProperty('--lx',(lx/W*100).toFixed(1)+'%');pool.style.transform=`translateX(${lx}px)`;pool.style.opacity=k;requestAnimationFrame(l)})(0);''',
  tags=["cursor", "lighting", "architecture", "css-vars"],
  params=[("W*.18", "how far the lantern's light reaches"), ("62% / 48%", "maximum lightness of lit faces and fronts"), ("9 columns", "number of .col elements")])

D("parting-letters", "Parting Letters", "Cursor & Trails",
  "Letters of an editorial paragraph part gently around the pointer like water around a finger, warming to gold as they move and springing back behind it.",
  '<p class="tx" id="tx">Every piece begins as a sketch on cream paper, passes through forty pairs of hands, and leaves the atelier only when nothing more can be taken away. Slowness is the material we work in.</p>',
  ".tx{position:fixed;left:50%;top:50%;transform:translate(-50%,-50%);width:min(82vw,760px);margin:0;font:400 clamp(20px,4.2vmin,40px)/1.5 @SERIF@;color:#e9e2d3;text-align:center}.tx .w{display:inline-block;white-space:nowrap}.tx .c{display:inline-block;will-change:transform}",
  PTR + r'''const tx=document.getElementById('tx');tx.innerHTML=tx.textContent.split(' ').map(w=>'<span class="w">'+[...w].map(c=>'<span class="c">'+c+'</span>').join('')+'</span>').join(' ');
const Cs=[...tx.querySelectorAll('.c')].map(el=>({el,x:0,y:0,vx:0,vy:0,cx:0,cy:0,on:false}));const R=140;
function meas(){Cs.forEach(c=>{const r=c.el.getBoundingClientRect();c.cx=r.left+r.width/2-c.x;c.cy=r.top+r.height/2-c.y})}addEventListener('resize',meas);meas();
(function l(t){pt(t);for(const c of Cs){const dx=c.cx-mx,dy=c.cy-my,dd=Math.hypot(dx,dy)||1,f=Math.max(0,1-dd/R),tx2=dx/dd*f*f*R*.42,ty=dy/dd*f*f*R*.42;
 c.vx=(c.vx+(tx2-c.x)*.12)*.78;c.vy=(c.vy+(ty-c.y)*.12)*.78;c.x+=c.vx;c.y+=c.vy;const mv=Math.abs(c.x)+Math.abs(c.y)>.05;
 if(mv||c.on){c.on=mv;c.el.style.transform=mv?`translate(${c.x.toFixed(2)}px,${c.y.toFixed(2)}px) rotate(${(c.x*.35).toFixed(2)}deg)`:'';c.el.style.color=f>.04?`color-mix(in srgb,#d9b97a ${Math.round(f*100)}%,#e9e2d3)`:''}}
 requestAnimationFrame(l)})(0);''',
  tags=["cursor", "text", "physics", "editorial"],
  params=[("R", "radius of influence in px"), (".42", "how far letters part"), (".12 / .78", "spring stiffness and damping")])

LIST = [("Nocturne", "Watches", "2026"), ("Rivi\u00e8re", "High jewellery", "2025"), ("Atrium", "Architecture", "2024"), ("Ambre", "Fragrance", "2026"), ("Lumen", "Lighting", "2023")]
rows = ''.join('<li><span class="n">0%d</span><b>%s</b><em>%s</em><span class="y">%s</span></li>' % (i + 1, a, b, c) for i, (a, b, c) in enumerate(LIST))
pv = ''.join('<i style="background:%s"></i>' % ART[i] for i in (5, 2, 7, 0, 6))
D("floating-preview-list", "Floating Preview List", "Cursor & Trails",
  "Hovering a row of a project index summons a floating preview plate that trails the pointer with lag, leans with its speed and crossfades between rows.",
  '<ul class="ls">' + rows + '</ul><div class="pv" aria-hidden="true">' + pv + '</div>',
  ".ls{position:fixed;left:8vw;right:8vw;top:50%;transform:translateY(-50%);margin:0;padding:0;list-style:none}.ls li{display:grid;grid-template-columns:3em 1fr auto 4em;align-items:baseline;gap:12px;padding:2.1vmin 0;border-top:1px solid #ffffff1c;transition:color .5s}.ls li:last-child{border-bottom:1px solid #ffffff1c}"
  ".ls b{font:400 clamp(26px,7vmin,62px)/1.05 @SERIF@;letter-spacing:-.02em;transition:transform .7s cubic-bezier(.2,.8,.2,1)}.ls em{font-style:normal;font-size:11px;letter-spacing:.25em;text-transform:uppercase;color:#8d867a}.n,.y{font-size:12px;color:#8d867a}.y{text-align:right}"
  ".ls.h li{color:#ffffff40}.ls.h li.on{color:#f3eee4}.ls li.on b{transform:translateX(2vw)}"
  ".pv{position:fixed;left:0;top:0;width:min(26vw,240px);aspect-ratio:4/5;pointer-events:none;overflow:hidden;opacity:0;transition:opacity .45s;box-shadow:0 30px 60px #000b;z-index:2;will-change:transform}.pv.on{opacity:1}.pv i{position:absolute;inset:0;opacity:0;transform:scale(1.18);transition:opacity .5s,transform .9s cubic-bezier(.2,.8,.2,1)}.pv i.on{opacity:1;transform:none}",
  RMJ + r'''let mx=innerWidth*.6,my=innerHeight/2,auto=true;addEventListener('pointermove',e=>{auto=false;mx=e.clientX;my=e.clientY});
const ls=document.querySelector('.ls'),rows=[...ls.children],pv=document.querySelector('.pv'),A=[...pv.children];let px=mx,py=my,cur=-1,rot=0;
(function l(t){if(auto){const r=ls.getBoundingClientRect(),s=RM?.3:1;my=r.top+r.height*(.5+.47*Math.sin(t*.00045*s));mx=innerWidth*(.55+.18*Math.sin(t*.0011*s))}
 const el=document.elementFromPoint(mx,my),row=el&&el.closest('.ls li'),i=row?rows.indexOf(row):-1;
 if(i!==cur){cur=i;rows.forEach((r,k)=>r.classList.toggle('on',k===i));ls.classList.toggle('h',i>=0);pv.classList.toggle('on',i>=0);if(i>=0)A.forEach((a,k)=>a.classList.toggle('on',k===i))}
 const nx=px+(mx-px)*.1,vx=nx-px;px=nx;py+=(my-py)*.1;rot+=(Math.max(-12,Math.min(12,vx*.8))-rot)*.1;
 pv.style.transform=`translate(${px.toFixed(1)}px,${py.toFixed(1)}px) translate(-50%,-50%) rotate(${rot.toFixed(2)}deg)`;requestAnimationFrame(l)})(0);''',
  tags=["cursor", "hover", "list", "image-reveal"],
  params=[(".1", "how lazily the preview trails the pointer"), ("vx*.8 / 12deg", "lean from horizontal speed and its cap"), ("ART plates", "one preview background per row")])

D("italic-lens", "Italic Reveal Lens", "Cursor & Trails",
  "A circular lens follows the pointer and reveals a second version of the page beneath: the bold upright headline turns into gold italic serif on deep navy.",
  '<section class="a"><p>Form</p><p>follows</p><p>feeling.</p></section><section class="b" aria-hidden="true"><p>Form</p><p>follows</p><p>feeling.</p></section><i class="rg"></i>',
  "section{position:fixed;inset:0;display:grid;place-content:center;text-align:center}p{margin:0}.a{background:#0b0b0d;color:#e9e4da;font:800 16vmin/.95 system-ui,sans-serif;letter-spacing:-.06em;text-transform:uppercase}"
  ".b{background:#0f1a2e;color:#e2c58f;font:italic 400 17vmin/.95 @SERIF@;letter-spacing:-.02em;clip-path:circle(var(--r,60px) at var(--x,50%) var(--y,50%));pointer-events:none}"
  ".rg{position:fixed;left:0;top:0;border-radius:50%;border:1px solid #c9a96e88;pointer-events:none}",
  PTR + r'''const b=document.querySelector('.b'),rg=document.querySelector('.rg');let px=mx,py=my,r=60;
(function l(t){pt(t);px+=(mx-px)*.14;py+=(my-py)*.14;const el=document.elementFromPoint(mx,my),on=el&&el.tagName==='P';r+=((on?170:64)-r)*.09;
 b.style.setProperty('--x',px.toFixed(1)+'px');b.style.setProperty('--y',py.toFixed(1)+'px');b.style.setProperty('--r',r.toFixed(1)+'px');
 rg.style.width=rg.style.height=(r*2)+'px';rg.style.transform=`translate(${px-r}px,${py-r}px)`;requestAnimationFrame(l)})(0);''',
  tags=["cursor", "clip-path", "reveal", "typography"],
  params=[("64 / 170 (px)", "lens radius at rest and over the headline"), (".b styles", "the hidden second design"), (".14", "follow smoothing")])

K("bezel-cursor", "Bezel Ring Cursor",
  "A dive-watch bezel trails the pointer on a spring, its sixty-minute scale turning as it travels and widening slightly with speed, over a sunburst dial.",
  r'''let px=mx,py=my,vx=0,vy=0,ang=0,s=1;
function frame(){x.clearRect(0,0,W,H);vx=(vx+(mx-px)*.12)*.74;vy=(vy+(my-py)*.12)*.74;px+=vx;py+=vy;const sp=Math.hypot(vx,vy);ang+=sp*.004+(RM?0:.0015);s+=((1+Math.min(sp,30)/60)-s)*.1;
 const R=46*s;x.save();x.translate(px,py);x.rotate(ang);x.fillStyle='rgba(12,16,24,.55)';x.beginPath();x.arc(0,0,R+16,0,7);x.arc(0,0,R-16,0,7,true);x.fill();
 x.strokeStyle='rgba(201,169,110,.4)';x.lineWidth=1;x.beginPath();x.arc(0,0,R+16,0,7);x.stroke();x.beginPath();x.arc(0,0,R-16,0,7);x.stroke();
 for(let i=0;i<60;i++){const a=i*Math.PI/30-Math.PI/2,big=i%5===0;x.strokeStyle=big?'#e5cd98':'rgba(229,205,152,.5)';x.lineWidth=big?1.6:.8;x.beginPath();x.moveTo(Math.cos(a)*(R+14),Math.sin(a)*(R+14));x.lineTo(Math.cos(a)*(R+(big?6:10)),Math.sin(a)*(R+(big?6:10)));x.stroke()}
 x.fillStyle='#e5cd98';x.font='8px Georgia,serif';x.textAlign='center';x.textBaseline='middle';for(let i=1;i<6;i++){const a=i*Math.PI/3-Math.PI/2;x.save();x.translate(Math.cos(a)*(R-6),Math.sin(a)*(R-6));x.rotate(a+Math.PI/2);x.fillText(String(i*10),0,0);x.restore()}
 x.beginPath();x.moveTo(0,-R+2);x.lineTo(-5,-R-6);x.lineTo(5,-R-6);x.closePath();x.fill();x.restore();
 x.fillStyle='#f3eee4';x.beginPath();x.arc(mx,my,2.5,0,7);x.fill()}''',
  [("46", "bezel radius"), (".004", "rotation per pixel of travel"), (".12 / .74", "follow spring and damping")],
  bg="repeating-conic-gradient(from 0deg at 50% 50%,#121826 0 1deg,#0c1018 1deg 2deg)", tags=["canvas", "cursor", "watchmaking", "ring"])

K("zen-rake-trail", "Zen Rake Trail",
  "The pointer drags a five-tine rake through fine raked sand, cutting parallel grooves with lit edges that slowly settle smooth again.",
  r'''let SA,TR,tr,fc=0,ang=0,lx=mx,ly=my,PV=null;const N=5,GAP=7;
function onSize(){SA=document.createElement('canvas');SA.width=W*d;SA.height=H*d;const g=SA.getContext('2d');g.setTransform(d,0,0,d,0,0);g.fillStyle='#e3dac6';g.fillRect(0,0,W,H);
 const n=Math.min(30000,W*H/40);for(let i=0;i<n;i++){g.fillStyle=Math.random()<.5?'rgba(255,252,240,.5)':'rgba(120,105,80,.22)';g.fillRect(Math.random()*W,Math.random()*H,1,1)}
 TR=document.createElement('canvas');TR.width=W*d;TR.height=H*d;tr=TR.getContext('2d');tr.setTransform(d,0,0,d,0,0);tr.drawImage(SA,0,0,W,H);tr.lineCap='round';PV=null}
function frame(){const dx=mx-lx,dy=my-ly,mv=Math.hypot(dx,dy);
 if(mv>.8){const ta=Math.atan2(dy,dx);let df=ta-ang;df=Math.atan2(Math.sin(df),Math.cos(df));ang+=df*.3;const nx=-Math.sin(ang),ny=Math.cos(ang),P=[];
  for(let k=0;k<N;k++){const o=(k-(N-1)/2)*GAP;P.push([mx+nx*o,my+ny*o])}
  if(PV&&mv<80)for(let k=0;k<N;k++){const a=PV[k],b=P[k];tr.strokeStyle='rgba(255,251,240,.7)';tr.lineWidth=1.2;tr.beginPath();tr.moveTo(a[0]-1,a[1]-1);tr.lineTo(b[0]-1,b[1]-1);tr.stroke();tr.strokeStyle='rgba(120,104,78,.5)';tr.lineWidth=2.6;tr.beginPath();tr.moveTo(a[0]+.6,a[1]+.6);tr.lineTo(b[0]+.6,b[1]+.6);tr.stroke()}
  PV=P;lx=mx;ly=my}
 if(++fc%4===0){tr.globalAlpha=RM?.08:.03;tr.drawImage(SA,0,0,W,H);tr.globalAlpha=1}
 x.drawImage(TR,0,0,W,H);const nx=-Math.sin(ang),ny=Math.cos(ang),hw=(N-1)/2*GAP+6;x.strokeStyle='#7a5c3a';x.lineWidth=3;x.lineCap='round';x.beginPath();x.moveTo(mx-nx*hw,my-ny*hw);x.lineTo(mx+nx*hw,my+ny*hw);x.stroke()}''',
  [("N / GAP", "number of tines and spacing"), ("fc%4 / .03", "how quickly the sand settles"), ("sand colors", "#e3dac6 base and grain tones")],
  bg="#e3dac6", tags=["canvas", "cursor", "trail", "calm"])


# ======================================================================== SCROLL
SS = (".hd{min-height:72vh;display:grid;place-content:center;justify-items:center;gap:2vmin;text-align:center;padding:0 6vw}.hd small,.kk{font-size:11px;letter-spacing:.4em;text-transform:uppercase;opacity:.6}"
      ".hd h1{margin:0;font:400 9vmin/1 @SERIF@;letter-spacing:-.02em}.hd span{font-size:10px;letter-spacing:.35em;text-transform:uppercase;opacity:.45}"
      ".ft{min-height:60vh;display:grid;place-items:center;font:italic 400 3.2vmin @SERIF@;opacity:.6;text-align:center;padding:0 8vw}")


def hd(k, t):
    return '<header class="hd"><small>%s</small><h1>%s</h1><span>Scroll</span></header>' % (k, t)


def ft(t):
    return '<footer class="ft">%s</footer>' % t


def SC(slug, name, summary, html, style, js, bg=INK, fg=IVORY, params=None, tags=None):
    S(slug, name, summary, html, "body{background:%s;color:%s}" % (bg, fg) + SS + style, js,
      params=params, tags=tags or ["scroll", "js", "css"])


EASE3 = "const ez=v=>v<.5?4*v*v*v:1-Math.pow(-2*v+2,3)/2;"
PROG = "const prog=w=>cl((scrollY-w.offsetTop)/Math.max(1,w.offsetHeight-innerHeight));"

SC("curtain-section-wipe", "Curtain Section Wipe",
   "A pinned stage where velvet curtains with a gilt hem draw closed over the first chapter and part again on the second as you scroll.",
   hd("Two chapters", "Draw the curtain") + '<div class="w" id="w"><div class="pin"><section class="pa" id="pa"><small>Chapter I</small><h2>The Workshop</h2></section><section class="pb" id="pb"><small>Chapter II</small><h2>The Salon</h2></section><i class="cu l" id="cL"></i><i class="cu r" id="cR"></i></div></div>' + ft("Curtain down, curtain up."),
   ".w{height:320vh}.pin{position:sticky;top:0;height:100vh;overflow:hidden}.pin section{position:absolute;inset:0;display:grid;place-content:center;justify-items:center;gap:2vmin}.pa{background:#f3eee4;color:#1b1814}.pb{background:#0c1424;color:#e7d3a8;opacity:0}"
   ".pin h2{margin:0;font:400 12vmin/1 @SERIF@;will-change:transform}.pin small{letter-spacing:.4em;text-transform:uppercase;font-size:11px;opacity:.7}"
   ".cu{position:absolute;top:0;bottom:0;width:51%;background:repeating-linear-gradient(90deg,#3e0c13 0,#6d1a22 2.2vw,#4a0f16 4.4vw);box-shadow:0 0 60px #000a;will-change:transform}.cu::after{content:'';position:absolute;left:0;right:0;bottom:0;height:2.6vh;background:linear-gradient(#e2c58f,#8a6a32)}.l{left:0;transform:translateX(-101%)}.r{right:0;transform:translateX(101%)}",
   CL + EASE3 + PROG + r'''const w=document.getElementById('w'),cL=document.getElementById('cL'),cR=document.getElementById('cR'),pa=document.getElementById('pa'),pb=document.getElementById('pb');
function u(){const k=prog(w),c=k<.5?ez(cl(k/.42)):ez(cl((1-k)/.42)),o=(1-c)*101;cL.style.transform=`translateX(${-o}%) skewX(${((1-c)*3).toFixed(2)}deg)`;cR.style.transform=`translateX(${o}%) skewX(${(-(1-c)*3).toFixed(2)}deg)`;
 pa.style.opacity=k<.5?1:0;pb.style.opacity=k<.5?0:1;const h=(k<.5?pa:pb).querySelector('h2');h.style.transform=`scale(${(1-c*.06).toFixed(3)})`}''' + ON,
   params=[(".42", "share of the scroll spent closing (and opening) the curtains"), ("curtain gradient", "velvet folds and color"), ("320vh", "length of the pinned section")],
   tags=["scroll", "sticky", "transition", "curtain"])

HERO = '<div class="hc"><small>Haute joaillerie</small><h2>Lumi\u00e8re</h2></div>'
SC("split-hero-reveal", "Split Hero Reveal",
   "The hero splits along a glowing hairline into top and bottom halves that slide apart as you scroll, revealing the chapter underneath.",
   '<div class="w" id="w"><div class="pin"><section class="un" id="un"><small class="kk">Beneath the surface</small><h3>Every stone is chosen by eye,<br>then set by hand.</h3></section>'
   '<div class="hh t" id="ht">' + HERO + '</div><div class="hh b" id="hb">' + HERO + '</div><i class="sl" id="sl"></i></div></div>' + ft("Split, then still."),
   ".w{height:260vh}.pin{position:sticky;top:0;height:100vh;overflow:hidden}.un{position:absolute;inset:0;display:grid;place-content:center;justify-items:center;gap:3vmin;text-align:center;background:#0c1424;color:#e9dcc0}.un h3{margin:0;font:400 5.4vmin/1.25 @SERIF@}"
   ".hh{position:absolute;inset:0;background:radial-gradient(circle at 50% 38%,#fff6e0,#e9d6b0 45%,#b89563);will-change:transform}.t{clip-path:inset(0 0 50% 0)}.b{clip-path:inset(50% 0 0 0)}"
   ".hc{position:absolute;inset:0;display:grid;place-content:center;justify-items:center;gap:2vmin;color:#2a2016}.hc small{font-size:11px;letter-spacing:.45em;text-transform:uppercase}.hc h2{margin:0;font:400 18vmin/1 @SERIF@;letter-spacing:-.03em}"
   ".sl{position:absolute;left:0;right:0;top:50%;height:1px;background:#fff8e6;box-shadow:0 0 18px 3px #ffe9b8;transform:scaleX(0)}",
   CL + EASE3 + PROG + r'''const w=document.getElementById('w'),ht=document.getElementById('ht'),hb=document.getElementById('hb'),un=document.getElementById('un'),sl=document.getElementById('sl');
function u(){const k=prog(w),a=cl(k/.18),o=ez(cl((k-.15)/.7));sl.style.transform=`scaleX(${ez(a).toFixed(3)})`;sl.style.opacity=(1-o).toFixed(3);
 ht.style.transform=`translateY(${(-o*52).toFixed(2)}vh)`;hb.style.transform=`translateY(${(o*52).toFixed(2)}vh)`;un.style.transform=`scale(${(.9+o*.1).toFixed(3)})`;un.style.opacity=(.3+o*.7).toFixed(3)}''' + ON,
   params=[(".18", "scroll share for the hairline to draw"), ("52vh", "how far each half travels"), ("clip-path halves", "where the hero splits")],
   tags=["scroll", "sticky", "clip-path", "transition"])

SCENE = ('<div class="sky"></div><i class="sun"></i><i class="hl h1"></i><i class="hl h2"></i><i class="hl h3"></i>')
SC("arch-portal-zoom", "Arch Portal Zoom",
   "An arched window floats in the dark; scrolling pushes the camera through it as the arch grows to fill the screen and the landscape inside settles into place.",
   '<div class="w" id="w"><div class="pin"><div class="ar" id="ar"><div class="sc" id="sc">' + SCENE + '</div></div><h2 id="tt">Step through</h2></div></div><section class="af"><p>On the other side, the light is softer.</p></section>',
   ".w{height:300vh}.pin{position:sticky;top:0;height:100vh;overflow:hidden;background:#0b0a09}.ar{position:absolute;left:50%;top:50%;width:26vmin;height:40vmin;margin:-20vmin 0 0 -13vmin;border-radius:13vmin 13vmin 0 0;overflow:hidden;box-shadow:0 0 0 1px #c9a96e88;will-change:transform}"
   ".sc{position:absolute;left:50%;top:50%;width:100vw;height:100vh;margin:-50vh 0 0 -50vw;will-change:transform}.sky{position:absolute;inset:0;background:linear-gradient(#a7b9d6,#f0c9a3 58%,#f6dfc0)}.sun{position:absolute;left:58%;top:34%;width:12vmin;height:12vmin;border-radius:50%;background:#fff4dc;box-shadow:0 0 80px 20px #ffe7bd88}"
   ".hl{position:absolute;left:-10%;right:-10%;border-radius:50% 50% 0 0}.h1{top:56%;bottom:0;background:#9b8fb0}.h2{top:64%;bottom:0;left:-30%;right:20%;background:#6f6688}.h3{top:72%;bottom:0;left:10%;right:-30%;background:#3e3a52}"
   "#tt{position:absolute;left:0;right:0;top:calc(50% + 24vmin);margin:0;text-align:center;font:italic 400 4vmin @SERIF@;color:#d9c9a8}.af{min-height:80vh;display:grid;place-items:center;background:#3e3a52;color:#f3eee4;font:400 5vmin @SERIF@;text-align:center;padding:0 8vw}",
   CL + PROG + r'''const w=document.getElementById('w'),ar=document.getElementById('ar'),sc=document.getElementById('sc'),tt=document.getElementById('tt');
function u(){const k=prog(w),vm=Math.min(innerWidth,innerHeight)/100,mx=Math.max(innerWidth/(26*vm),innerHeight/(20*vm))*1.15,e=k*k*(3-2*k),s=1+(mx-1)*Math.pow(e,2.2);
 ar.style.transform=`scale(${s.toFixed(4)})`;sc.style.transform=`scale(${((1.35-.35*e)/s).toFixed(5)})`;tt.style.opacity=cl(1-k*4).toFixed(3);tt.style.transform=`translateY(${(-k*60).toFixed(1)}px)`}''' + ON,
   params=[("26vmin x 40vmin", "arch size at rest"), ("1.35 - .35*e", "zoom of the scene inside the arch"), ("pow(e,2.2)", "how the push-through accelerates")],
   tags=["scroll", "sticky", "zoom", "architecture"])

slats = ''.join('<i style="--i:%d"></i>' % i for i in range(10))
SC("venetian-blinds-scroll", "Venetian Blinds Transition",
   "Horizontal slats tilt shut one after another as you scroll, assembling the next scene like closing blinds, then its title settles in.",
   hd("Light and shade", "Close the blinds") + '<div class="w" id="w"><div class="pin"><section class="sa"><small class="kk">Morning</small><h2>Light</h2></section><div class="bl" id="bl">' + slats + '</div><section class="sb" id="sb"><small class="kk">Evening</small><h2>Shade</h2></section></div></div>' + ft("Ten slats, one scene."),
   ".w{height:300vh}.pin{position:sticky;top:0;height:100vh;overflow:hidden;perspective:1400px}.pin section{position:absolute;inset:0;display:grid;place-content:center;justify-items:center;gap:2vmin}.pin h2{margin:0;font:400 14vmin/1 @SERIF@}"
   ".sa{background:linear-gradient(#f6efe2,#eadcc2);color:#2a2016}.sb{color:#e7d3a8;opacity:0;pointer-events:none}.bl{position:absolute;inset:0;display:grid;grid-template-rows:repeat(10,1fr);transform-style:preserve-3d}"
   ".bl i{background:radial-gradient(circle at 70% 30%,#f2d8a8 0 5vmin,#0000 5.3vmin),linear-gradient(160deg,#0c1424,#1b2a44 55%,#33415f);background-size:100% 100vh;background-position:0 calc(var(--i) * -10vh);transform:rotateX(90deg);transform-origin:50% 0;will-change:transform;box-shadow:0 1px 0 #0003}",
   CL + EASE3 + PROG + r'''const w=document.getElementById('w'),S2=[...document.querySelectorAll('.bl i')],sb=document.getElementById('sb');
function u(){const k=prog(w);S2.forEach((s,i)=>{const q=ez(cl(k*1.8-i*.07));s.style.transform=`rotateX(${((1-q)*90).toFixed(2)}deg)`});const o=cl((k-.78)/.15);sb.style.opacity=o.toFixed(3);sb.querySelector('h2').style.transform=`translateY(${((1-o)*30).toFixed(1)}px)`}''' + ON,
   params=[("10 slats", "rows in .bl (update the -10vh step to match)"), (".07", "stagger between slats"), ("slat background", "the scene they assemble")],
   tags=["scroll", "sticky", "3d", "transition"])

figs = ''.join('<figure class="c%d" data-p="%.2f"><div style="background:%s"></div><figcaption>N\u00ba %02d \u2014 %s</figcaption></figure>' % (i % 3, i * 1.3, ART[i % 8], i + 1, n)
               for i, n in enumerate(["Ambre", "Nocturne", "Arcade", "Marbre", "Jardin", "Couchant"]))
D("infinite-loop-gallery", "Infinite Loop Gallery", "Scroll",
  "An archive that never ends: the gallery scroll wraps seamlessly, columns breathe at offset rhythms and the whole rail leans with scroll speed.",
  '<h1 class="ov">Endless<br><em>Archive</em></h1><div class="rail" id="rail">' + ('<div class="set">' + figs + '</div>') * 3 + '</div>',
  "html,body{overflow:auto!important;height:auto}.ov{position:fixed;inset:0;margin:0;display:grid;place-content:center;text-align:center;pointer-events:none;mix-blend-mode:difference;color:#f3eee4;font:400 11vmin/.95 @SERIF@;z-index:2}.ov em{color:#c9a96e}"
  ".rail{will-change:transform}.set{display:grid;grid-template-columns:repeat(3,1fr);gap:6vh 5vw;padding:6vh 8vw;min-height:130vh;box-sizing:border-box;align-content:start}"
  ".set figure{margin:0;will-change:transform}.set .c1{margin-top:18vh}.set .c2{margin-top:8vh}.set figure div{aspect-ratio:3/4;box-shadow:0 20px 40px #0007}.set figcaption{margin-top:10px;font-size:11px;letter-spacing:.2em;text-transform:uppercase;color:#8d867a}",
  RMJ + r'''const R=document.getElementById('rail'),sets=R.children,F=[...R.querySelectorAll('figure')];let sh=1,last=0,sk=0;
function meas(){sh=sets[1].offsetTop-sets[0].offsetTop;if(scrollY<sh*.5||scrollY>=sh*2)scrollTo(0,sh);last=scrollY}addEventListener('resize',meas);meas();
(function l(){let y=scrollY;if(y>=sh*2){scrollTo(0,y-sh);y-=sh;last-=sh}else if(y<sh*.5){scrollTo(0,y+sh);y+=sh;last+=sh}
 const v=y-last;last=y;sk+=(Math.max(-7,Math.min(7,v*.45))-sk)*.12;R.style.transform=`skewY(${(RM?0:sk).toFixed(2)}deg)`;
 const ph=y/sh*6.2832;F.forEach(f=>{f.style.transform=`translateY(${(Math.sin(ph+ +f.dataset.p)*(RM?0:36)).toFixed(1)}px)`});requestAnimationFrame(l)})();
''' + AUTOSCROLL + "if(RM)au=false;",
  bg="#0e0d0c", tags=["scroll", "infinite", "gallery", "velocity"],
  params=[("3 x .set", "the set is repeated three times; the scroll wraps between copies"), ("v*.45 / 7deg", "skew per pixel of scroll speed and its cap"), ("36 (px)", "column breathing amplitude")])

CH = [("I", "Origins", "A valley, a river, a single bench by the window.", "#f3eee4", "#1b1814"), ("II", "Materials", "Gold refined twice, stones chosen by eye.", "#e3d5bb", "#241c12"), ("III", "Hands", "Forty artisans, one piece at a time.", "#24344f", "#efe2c4"), ("IV", "Light", "Finished only when it catches the morning.", "#0c1424", "#e2c58f")]
SC("receding-chapters", "Receding Chapters",
   "Full-screen chapters pin and stack; as each new one rises, the previous tips back into depth, dims and rounds its corners like a page being set aside.",
   hd("A short history", "Four chapters") + '<div class="chs">' + ''.join('<section class="ch"><div class="in" style="--c:%s;--f:%s"><b class="nu">%s</b><small class="kk">Chapter %s</small><h2>%s</h2><p>%s</p></div></section>' % (c, f, n, n, t, p) for n, t, p, c, f in CH) + '</div>' + ft("Set aside, never lost."),
   ".ch{position:sticky;top:0;height:100vh;perspective:1200px;overflow:hidden}.in{position:absolute;inset:0;display:grid;place-content:center;justify-items:center;gap:2vmin;text-align:center;background:var(--c);color:var(--f);transform-origin:50% 0;will-change:transform,filter;overflow:hidden}"
   ".in h2{margin:0;font:400 12vmin/1 @SERIF@}.in p{margin:0;max-width:30ch;font-size:2.6vmin;opacity:.75}.nu{position:absolute;right:5vw;bottom:-6vh;font:400 40vh/1 @SERIF@;opacity:.08}",
   CL + r'''const I=[...document.querySelectorAll('.ch .in')],h0=document.querySelector('.hd');
function u(){const H=innerHeight;I.forEach((e,i)=>{if(i===I.length-1)return;const k=cl((scrollY-(h0.offsetHeight+i*H))/H);e.style.transform=`translateY(${(-k*3).toFixed(2)}vh) scale(${(1-k*.12).toFixed(4)}) rotateX(${(k*9).toFixed(2)}deg)`;e.style.filter=`brightness(${(1-k*.55).toFixed(3)})`;e.style.borderRadius=(k*28).toFixed(1)+'px'})}''' + ON,
   params=[(".12 / 9deg", "how far a chapter shrinks and tips back"), (".55", "how much it dims"), ("CH", "chapter numerals, titles and colors")],
   tags=["scroll", "sticky", "3d", "chapters"])

LAY = [("Sapphire caseback", "l0"), ("Automatic movement", "l1"), ("Grand feu dial", "l2"), ("Leaf hands", "l3"), ("Domed crystal", "l4")]
SC("exploded-watch", "Exploded Watch View",
   "A watch seen in isometric separates into caseback, movement, dial, hands and crystal as you scroll, each layer lifting on its own axis with a label.",
   hd("Calibre 7.21", "Inside the case") + '<div class="w" id="w"><div class="pin"><div class="iso" id="iso">' + ''.join('<div class="ly %s" style="--i:%d"><span class="lb">%s</span></div>' % (c, i, t) for i, (t, c) in enumerate(LAY)) + '</div><p class="cap" id="cap">Five layers, assembled by one watchmaker.</p></div></div>' + ft("Then closed again, for a lifetime."),
   ".w{height:320vh}.pin{position:sticky;top:0;height:100vh;display:grid;place-items:center;perspective:1800px;overflow:hidden;background:radial-gradient(circle at 50% 45%,#1d2433,#080a0f 70%)}"
   ".iso{--rz:-38deg;position:relative;width:min(42vmin,280px);aspect-ratio:1;transform:rotateX(58deg) rotateZ(var(--rz));transform-style:preserve-3d}.ly{position:absolute;inset:0;border-radius:50%;transform:translateZ(calc(var(--i) * var(--g,5px)));transform-style:preserve-3d}"
   ".l0{background:radial-gradient(circle,#232832 0 36%,#9aa1ab 37% 40%,#d6dbe0 42%,#7b8089 62%,#dde1e6 72%,#5d6169);box-shadow:0 0 50px #0009}"
   ".l1{inset:6%;background:radial-gradient(circle at 50% 50%,#9b2335 0 2.4%,#0000 2.8%),radial-gradient(circle at 33% 40%,#9b2335 0 2%,#0000 2.4%),radial-gradient(circle at 33% 40%,#efd9a6 0 13%,#0000 13.5%),radial-gradient(circle at 66% 62%,#e2c58f 0 16%,#0000 16.5%),repeating-linear-gradient(115deg,#c9a35e 0 6px,#b08a47 6px 12px)}"
   ".l2{inset:5%;background:radial-gradient(circle,#fbf7ee,#e7dfcc)}.l2::before{content:'';position:absolute;inset:6%;border-radius:50%;background:repeating-conic-gradient(from -.7deg,#2a2620 0 1.4deg,#0000 1.4deg 30deg);-webkit-mask:radial-gradient(circle,#0000 0 74%,#000 75%);mask:radial-gradient(circle,#0000 0 74%,#000 75%)}"
   ".l3::before,.l3::after{content:'';position:absolute;left:calc(50% - 3px);width:6px;border-radius:3px;background:linear-gradient(#f1dca6,#a8843f);transform-origin:50% 100%}.l3::before{top:26%;height:24%;transform:rotate(-52deg)}.l3::after{top:14%;height:36%;width:4px;left:calc(50% - 2px);transform:rotate(64deg)}"
   ".l4{inset:3%;background:radial-gradient(circle at 34% 28%,#ffffff60,#ffffff12 38%,#ffffff06 70%);box-shadow:inset 0 0 0 2px #ffffff3a}"
   ".lb{position:absolute;left:96%;top:50%;margin-left:3vmin;white-space:nowrap;font-size:11px;letter-spacing:.22em;text-transform:uppercase;color:#e2c58f;transform:rotateZ(calc(var(--rz) * -1)) rotateX(-58deg);transform-origin:0 50%;opacity:var(--o,0);padding-left:28px}.lb::before{content:'';position:absolute;left:0;top:50%;width:22px;height:1px;background:#e2c58f88}"
   ".cap{position:absolute;bottom:8vh;left:0;right:0;margin:0;text-align:center;font:italic 400 2.8vmin @SERIF@;color:#a99f8c}",
   CL + EASE3 + PROG + r'''const w=document.getElementById('w'),iso=document.getElementById('iso');
function u(){const k=prog(w),e=ez(cl(k/.8)),vm=Math.min(innerWidth,innerHeight)/100;iso.style.setProperty('--g',(5+e*16*vm).toFixed(1)+'px');iso.style.setProperty('--rz',(-38+e*20).toFixed(2)+'deg');iso.style.setProperty('--o',cl((k-.3)*3).toFixed(3))}''' + ON,
   params=[("16*vm", "maximum gap between layers"), ("rotateX(58deg) rotateZ(--rz)", "isometric camera angle"), ("LAY", "layer labels and their CSS classes")],
   tags=["scroll", "3d", "exploded", "watchmaking"])

SC("scroll-turned-ring", "Scroll-Turned Ring",
   "A gold band set with a brilliant turns a full revolution as you scroll, lit with real-time shading and specular glints, while captions change beside it.",
   hd("The Solitaire", "One full turn") + '<div class="w" id="w"><div class="pin"><canvas id="c"></canvas><div class="cal"><p class="on"><small>01</small>Eighteen-carat band</p><p><small>02</small>Brilliant cut, 58 facets</p><p><small>03</small>Set by hand in four claws</p></div></div></div>' + ft("Made to be turned in the light."),
   ".w{height:340vh}.pin{position:sticky;top:0;height:100vh;overflow:hidden;background:radial-gradient(ellipse at 50% 45%,#2a231a,#070605 70%)}canvas{position:absolute;inset:0;width:100%;height:100%}"
   ".cal{position:absolute;left:7vw;bottom:10vh;display:grid}.cal p{grid-area:1/1;margin:0;font:400 3.6vmin/1.2 @SERIF@;color:#efe2c4;opacity:0;transform:translateY(12px);transition:opacity .6s,transform .8s cubic-bezier(.2,.8,.2,1)}.cal p.on{opacity:1;transform:none}.cal small{display:block;font:500 10px system-ui;letter-spacing:.3em;color:#c9a96e;margin-bottom:8px}",
   CL + PROG + r'''const c=document.getElementById('c'),x=c.getContext('2d'),w=document.getElementById('w'),P=[...document.querySelectorAll('.cal p')],dp=Math.min(devicePixelRatio,2);let W=1,H=1,k=0,ks=-1,cur=0;
function size(){W=c.clientWidth;H=c.clientHeight;c.width=W*dp;c.height=H*dp;x.setTransform(dp,0,0,dp,0,0);ks=-1}addEventListener('resize',size);size();
const NU=64,NV=12,R1=1,R2=.12,V=[],N=[],Q=[];
for(let i=0;i<NU;i++)for(let j=0;j<NV;j++){const u2=i/NU*6.2832,v=j/NV*6.2832,cu=Math.cos(u2),su=Math.sin(u2),cv=Math.cos(v),sv=Math.sin(v);V.push([(R1+R2*cv)*cu,(R1+R2*cv)*su,R2*1.7*sv]);N.push([cv*cu,cv*su,sv])}
for(let i=0;i<NU;i++)for(let j=0;j<NV;j++){const a=i*NV+j,b=((i+1)%NU)*NV+j,cc=((i+1)%NU)*NV+(j+1)%NV,dd=i*NV+(j+1)%NV;Q.push([a,b,cc,dd,0])}
const GV=[],GF=[],gy=-(R1+R2)-.02;for(let i=0;i<8;i++){const a=i/8*6.2832;GV.push([Math.cos(a)*.24,gy-.06,Math.sin(a)*.24])}for(let i=0;i<8;i++){const a=i/8*6.2832;GV.push([Math.cos(a)*.13,gy-.17,Math.sin(a)*.13])}GV.push([0,gy+.2,0]);
for(let i=0;i<8;i++){const j=(i+1)%8;GF.push([i,j,8+j,8+i]);GF.push([j,i,16])}GF.push([8,9,10,11,12,13,14,15]);
const L=[-.45,-.6,.66],Lm=Math.hypot(...L);L.forEach((v,i)=>L[i]=v/Lm);const Hh=[L[0],L[1],L[2]+1],Hm=Math.hypot(...Hh);Hh.forEach((v,i)=>Hh[i]=v/Hm);
function rot(p,ay,ax){const ca=Math.cos(ay),sa=Math.sin(ay),cb=Math.cos(ax),sb=Math.sin(ax);let X=p[0]*ca+p[2]*sa,Z=-p[0]*sa+p[2]*ca,Y=p[1]*cb-Z*sb;Z=p[1]*sb+Z*cb;return [X,Y,Z]}
function draw(){const ay=ks*6.2832+.5,ax=.18+Math.sin(ks*Math.PI)*.22,Rr=Math.min(W,H)*.27,cx=W/2,cy=H*.54,f=4.5;x.clearRect(0,0,W,H);
 const sg=x.createRadialGradient(cx,cy+Rr*1.35,0,cx,cy+Rr*1.35,Rr*1.2);sg.addColorStop(0,'rgba(0,0,0,.55)');sg.addColorStop(1,'rgba(0,0,0,0)');x.save();x.translate(cx,cy+Rr*1.35);x.scale(1,.18);x.translate(-cx,-(cy+Rr*1.35));x.fillStyle=sg;x.fillRect(cx-Rr*1.3,cy,Rr*2.6,Rr*2.7);x.restore();
 const RV=V.map(p=>rot(p,ay,ax)),RN=N.map(p=>rot(p,ay,ax)),pr=q=>{const s=f/(f-q[2]);return [cx+q[0]*Rr*s,cy+q[1]*Rr*s]},polys=[];
 Q.forEach(q=>{let nx=0,ny=0,nz=0,z=0;for(let t=0;t<4;t++){const n=RN[q[t]];nx+=n[0];ny+=n[1];nz+=n[2];z+=RV[q[t]][2]}if(nz<-.2)return;const m=Math.hypot(nx,ny,nz);nx/=m;ny/=m;nz/=m;
  const df=Math.max(0,nx*L[0]+ny*L[1]+nz*L[2]),sp=Math.pow(Math.max(0,nx*Hh[0]+ny*Hh[1]+nz*Hh[2]),28),r=Math.min(255,201*(.22+.78*df)+255*sp),g=Math.min(255,158*(.22+.78*df)+240*sp),b=Math.min(255,88*(.22+.78*df)+200*sp);
  polys.push([z/4,[q[0],q[1],q[2],q[3]].map(i=>pr(RV[i])),`rgb(${r|0},${g|0},${b|0})`])});
 const RG=GV.map(p=>rot(p,ay,ax));GF.forEach((F2,fi)=>{const A=RG[F2[0]],B=RG[F2[1]],C2=RG[F2[2]];const u1=[B[0]-A[0],B[1]-A[1],B[2]-A[2]],u2=[C2[0]-A[0],C2[1]-A[1],C2[2]-A[2]];let n=[u1[1]*u2[2]-u1[2]*u2[1],u1[2]*u2[0]-u1[0]*u2[2],u1[0]*u2[1]-u1[1]*u2[0]];
  let cxx=0,cyy=0,cz=0;F2.forEach(i=>{cxx+=RG[i][0];cyy+=RG[i][1];cz+=RG[i][2]});cxx/=F2.length;cyy/=F2.length;cz/=F2.length;const gc=rot([0,gy-.02,0],ay,ax);if(n[0]*(cxx-gc[0])+n[1]*(cyy-gc[1])+n[2]*(cz-gc[2])<0)n=n.map(v=>-v);const m=Math.hypot(...n)||1;n=n.map(v=>v/m);if(n[2]<0)return;
  const df=Math.max(0,n[0]*L[0]+n[1]*L[1]+n[2]*L[2]),sp=Math.pow(Math.max(0,n[0]*Hh[0]+n[1]*Hh[1]+n[2]*Hh[2]),40),fire=.5+.5*Math.sin(fi*2.1+ks*20),l=Math.min(98,20+df*35+fire*30+sp*60);
  polys.push([cz+.05,F2.map(i=>pr(RG[i])),`hsl(${205+fire*30|0},${30}%,${l|0}%)`])});
 polys.sort((a,b)=>a[0]-b[0]);x.lineJoin='round';polys.forEach(p=>{x.beginPath();p[1].forEach((q,i)=>i?x.lineTo(q[0],q[1]):x.moveTo(q[0],q[1]));x.closePath();x.fillStyle=p[2];x.strokeStyle=p[2];x.lineWidth=.6;x.fill();x.stroke()})}
function u(){k=prog(w);const s=Math.min(2,Math.floor(k*3));if(s!==cur){cur=s;P.forEach((p,i)=>p.classList.toggle('on',i===s))}}
(function l(){if(Math.abs(k-ks)>.0004){ks+=(k-ks)*.12;draw()}requestAnimationFrame(l)})();''' + ON,
   params=[("NU / NV", "band mesh resolution"), ("R2*1.7", "band width"), ("L", "light direction (specular uses the half vector)")],
   tags=["scroll", "canvas", "3d", "jewellery"])

HC = [("Origins", "#f3eee4", "#1b1814", 0), ("Materials", "#e7dcc6", "#241c12", 3), ("Hands", "#24344f", "#efe2c4", 7), ("Light", "#0c1424", "#e2c58f", 1), ("Legacy", "#2a1a14", "#efd9b4", 5)]
HTXT = ["A valley town with one workshop and a long bench beneath north-facing windows.", "Recycled gold, refined twice; stones selected by eye under daylight lamps.", "Forty artisans, each finishing one step before handing the piece on.", "Polished until it catches the morning, then left alone.", "Pieces return for service decades later and leave looking new."]
SC("horizontal-chapter-story", "Horizontal Chapter Story",
   "Vertical scroll drives a sideways story of five chapters; giant numerals and plates drift at their own depths while a hairline tracks progress.",
   hd("A story in five parts", "Read sideways") + '<div class="w" id="w"><div class="pin"><div class="tr" id="tr">' + ''.join('<section class="pn" style="--bg:%s;--fg:%s"><b class="nu">0%d</b><div class="tx"><small class="kk">Chapter 0%d</small><h2>%s</h2><p>%s</p></div><div class="art" style="background:%s"></div></section>' % (b, f, i + 1, i + 1, t, HTXT[i], ART[a]) for i, (t, b, f, a) in enumerate(HC))
   + '</div><div class="bar"><i id="pg"></i></div></div></div>' + ft("Fin."),
   ".w{height:520vh}.pin{position:sticky;top:0;height:100vh;overflow:hidden}.tr{display:flex;height:100%;width:500vw;will-change:transform}.pn{position:relative;width:100vw;height:100%;flex:none;display:grid;grid-template-columns:1fr 1fr;align-items:center;gap:6vw;padding:0 10vw;box-sizing:border-box;background:var(--bg);color:var(--fg);overflow:hidden}"
   ".nu{position:absolute;left:3vw;bottom:-8vh;font:400 46vh/1 @SERIF@;opacity:.08;will-change:transform}.tx{position:relative}.tx h2{margin:1vh 0;font:400 9vmin/1 @SERIF@}.tx p{max-width:32ch;font-size:2.4vmin;line-height:1.6;opacity:.75}.art{aspect-ratio:4/5;max-height:62vh;box-shadow:0 30px 60px #0005;will-change:transform}"
   ".bar{position:absolute;left:10vw;right:10vw;bottom:6vh;height:1px;background:#ffffff40;mix-blend-mode:difference}.bar i{position:absolute;inset:0;background:#fff;transform-origin:left;transform:scaleX(0)}@media (max-width:600px){.pn{grid-template-columns:1fr;align-content:center}.art{max-height:34vh}}",
   CL + PROG + r'''const w=document.getElementById('w'),tr=document.getElementById('tr'),pg=document.getElementById('pg'),Pn=[...tr.children];
function u(){const k=prog(w),n=Pn.length-1;tr.style.transform=`translate3d(${(-k*n*100).toFixed(3)}vw,0,0)`;pg.style.transform=`scaleX(${k.toFixed(4)})`;
 Pn.forEach((p,i)=>{const o=i-k*n;p.querySelector('.nu').style.transform=`translateX(${(-o*28).toFixed(2)}vw)`;p.querySelector('.art').style.transform=`translateX(${(o*9).toFixed(2)}vw) scale(${(1-Math.min(1,Math.abs(o))*.08).toFixed(3)})`})}''' + ON,
   params=[("520vh", "scroll length (more height = slower story)"), ("28vw / 9vw", "parallax of numerals and plates"), ("HC", "chapter titles, colors and plates")],
   tags=["scroll", "horizontal", "sticky", "story"])

def colfig(seed):
    return ''.join('<figure><div style="background:%s"></div><figcaption>Look %02d</figcaption></figure>' % (ART[(seed + i * 3) % 8], seed * 5 + i + 1) for i in range(5))
SC("counter-scrolling-columns", "Counter-Scrolling Columns",
   "Three columns of a lookbook glide in opposite directions as you scroll, the outer pair rising while the centre column descends behind a blended title.",
   hd("Autumn edit", "Counter motion") + '<div class="w" id="w"><div class="pin"><div class="cols"><div class="col" id="c0">' + colfig(0) + '</div><div class="col" id="c1">' + colfig(1) + '</div><div class="col" id="c2">' + colfig(2) + '</div></div><h2 class="ov">Collection<br><em>Automne</em></h2></div></div>' + ft("Fifteen looks, two directions."),
   ".w{height:320vh}.pin{position:sticky;top:0;height:100vh;overflow:hidden}.cols{display:grid;grid-template-columns:repeat(3,1fr);gap:2.4vw;padding:0 6vw;height:100%}.col{display:grid;gap:2.4vw;align-content:start;padding:4vh 0;will-change:transform}"
   ".col figure{margin:0}.col div{aspect-ratio:3/4}.col figcaption{margin-top:8px;font-size:10px;letter-spacing:.25em;text-transform:uppercase;color:#8d867a}.ov{position:absolute;inset:0;display:grid;place-content:center;text-align:center;margin:0;font:400 11vmin/.95 @SERIF@;color:#f3eee4;mix-blend-mode:difference;pointer-events:none}.ov em{font-style:italic}",
   CL + PROG + r'''const w=document.getElementById('w'),C3=[0,1,2].map(i=>document.getElementById('c'+i));
function u(){const k=prog(w);C3.forEach((c,i)=>{const r=Math.max(0,c.scrollHeight-innerHeight);c.style.transform=`translate3d(0,${(-(i===1?1-k:k)*r).toFixed(1)}px,0)`})}''' + ON,
   bg="#0e0d0c", params=[("i===1", "which column runs against the others"), ("320vh", "scroll length"), ("colfig", "plates per column")],
   tags=["scroll", "sticky", "parallax", "fashion"])

MT = ('<svg id="sv" viewBox="0 0 1600 900" preserveAspectRatio="xMidYMid slice" aria-label="Horizon"><defs><linearGradient id="sky" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#1b2440"/><stop offset=".55" stop-color="#c98a5e"/><stop offset="1" stop-color="#f1d3a1"/></linearGradient>'
      '<linearGradient id="sea" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#3b3f5c"/><stop offset="1" stop-color="#11142a"/></linearGradient>'
      '<mask id="m"><rect id="mr" width="1600" height="900" fill="#fff"/><text id="mt" x="800" y="470" text-anchor="middle" dominant-baseline="middle" font-family="Georgia,serif" font-size="300" fill="#fff" letter-spacing="-6">Horizon</text></mask></defs>'
      '<rect width="1600" height="900" fill="#0b0b0d"/><g mask="url(#m)"><g id="scn"><rect width="1600" height="1000" y="-50" fill="url(#sky)"/><circle cx="980" cy="520" r="70" fill="#fff1d2"/><path d="M0 600 L240 470 L420 560 L620 430 L860 600 Z" fill="#4a3a52"/><path d="M700 600 L980 500 L1240 580 L1600 470 L1600 600 Z" fill="#5c4560"/>'
      '<rect y="600" width="1600" height="400" fill="url(#sea)"/>' + ''.join('<rect x="%d" y="%d" width="%d" height="2" fill="#fff1d2" opacity="%.2f"/>' % (980 - w // 2, 620 + i * 18, w, .6 - i * .04) for i, w in enumerate([160, 120, 140, 90, 110, 60, 80, 40])) + '</g></g></svg>')
SC("retreat-into-type", "Retreat Into Type",
   "A full-bleed coastal scene shrinks back into the letters of one serif word as you scroll, the rest of the frame darkening while the view keeps drifting inside the type.",
   '<div class="w" id="w"><div class="pin">' + MT + '<p class="cp" id="cp">Seen through the word, not around it.</p></div></div>' + ft("Coastline studies, 2026."),
   ".w{height:300vh}.pin{position:sticky;top:0;height:100vh;overflow:hidden}svg{position:absolute;inset:0;width:100%;height:100%}.cp{position:absolute;left:0;right:0;bottom:9vh;margin:0;text-align:center;font:italic 400 2.8vmin @SERIF@;color:#cdbfa6;opacity:0}",
   CL + EASE3 + PROG + r'''const w=document.getElementById('w'),mr=document.getElementById('mr'),mt=document.getElementById('mt'),scn=document.getElementById('scn'),cp=document.getElementById('cp');
function u(){const k=prog(w),a=ez(cl(k/.6)),s=6-5*a;mr.setAttribute('fill-opacity',(1-a).toFixed(3));mt.setAttribute('transform',`translate(800 470) scale(${s.toFixed(4)}) translate(-800 -470)`);
 scn.setAttribute('transform',`translate(${(-k*140).toFixed(1)} ${(k*40).toFixed(1)}) scale(${(1.15-k*.1).toFixed(4)})`);cp.style.opacity=cl((k-.55)*4).toFixed(3)}''' + ON,
   params=[("6 - 5*a", "starting and resting scale of the word"), ("Horizon", "the word inside the SVG mask"), ("scn transform", "drift of the scene inside the type")],
   tags=["scroll", "svg", "mask", "typography"])

ROOMS = [("I", "#1d2633"), ("II", "#2b1d1a"), ("III", "#1e2a24"), ("IV", "#2a2433"), ("V", "#2a2218"), ("VI", "#1a2230")]
SC("gallery-doorways", "Gallery Doorways",
   "Scrolling walks the camera through a sequence of arched doorways in a private gallery, each wall a different hue, until the last room glows gold.",
   '<div class="w" id="w"><div class="pin"><div class="cam" id="cam">' + ''.join('<div class="dr" style="--c:%s"><span>Room %s</span></div>' % (c, n) for n, c in ROOMS) + '<div class="dr last"><p>The Private Room</p></div></div><p class="hint">Walk through</p></div></div>' + ft("Thank you for visiting."),
   ".w{height:460vh}.pin{position:sticky;top:0;height:100vh;overflow:hidden;perspective:800px;background:radial-gradient(#2a2016,#0b0907 70%)}.cam{position:absolute;left:50%;top:50%;transform-style:preserve-3d}"
   ".dr{position:absolute;left:-22vmin;top:-32vmin;width:44vmin;height:64vmin;border-radius:22vmin 22vmin 0 0;box-shadow:0 0 0 1.1vmin #c9a96e,0 0 0 1.3vmin #0006,0 0 0 220vmax var(--c);will-change:transform,opacity}"
   ".dr span{position:absolute;left:0;right:0;top:calc(100% + 4vmin);text-align:center;font-size:1.6vmin;letter-spacing:.4em;text-transform:uppercase;color:#c9a96e}"
   ".dr.last{box-shadow:none;border-radius:22vmin 22vmin 0 0;background:radial-gradient(circle at 50% 40%,#fff2cf,#d9b46e 45%,#7a5a2a);display:grid;place-items:center}.dr.last p{margin:0;font:italic 400 3.6vmin @SERIF@;color:#3a2a14;text-align:center}"
   ".hint{position:absolute;bottom:5vh;left:0;right:0;margin:0;text-align:center;font-size:10px;letter-spacing:.4em;text-transform:uppercase;color:#c9a96e99}",
   CL + PROG + r'''const w=document.getElementById('w'),Dr=[...document.querySelectorAll('.dr')],DZ=900;
function u(){const k=prog(w),n=Dr.length;Dr.forEach((e,i)=>{const z=-i*DZ+k*(n-1)*DZ;e.style.transform=`translateZ(${z.toFixed(1)}px)`;e.style.opacity=z>560?cl((770-z)/210).toFixed(3):1;e.style.visibility=z>770?'hidden':'visible';e.style.zIndex=n-i})}''' + ON,
   params=[("DZ", "distance between doorways in px"), ("ROOMS", "room numerals and wall colors"), ("460vh", "length of the walk")],
   tags=["scroll", "3d", "perspective", "architecture"])

LK = ["Look 01 \u2014 Wool crepe", "Look 02 \u2014 Silk faille", "Look 03 \u2014 Cashmere", "Look 04 \u2014 Duchess satin", "Look 05 \u2014 Organza", "Look 06 \u2014 Velvet", "Look 07 \u2014 Linen", "Look 08 \u2014 Tweed"]
SC("velocity-skew-gallery", "Velocity Skew Gallery",
   "A two-column lookbook whose plates lean and stretch with the speed of the scroll and ease back upright the moment it slows.",
   hd("Lookbook", "Autumn / Winter") + '<div class="lb" id="lb">' + ''.join('<figure><div class="im"><div style="background:%s"></div></div><figcaption>%s</figcaption></figure>' % (ART[(i * 3 + 1) % 8], t) for i, t in enumerate(LK)) + '</div>' + ft("Eight looks."),
   ".lb{display:grid;grid-template-columns:1fr 1fr;gap:10vh 6vw;padding:0 12vw 10vh;will-change:transform}.lb figure{margin:0}.lb figure:nth-child(even){margin-top:16vh}.im{aspect-ratio:3/4;overflow:hidden}.im div{width:100%;height:100%;will-change:transform;transform-origin:50% 0}.lb figcaption{margin-top:12px;font-size:11px;letter-spacing:.2em;text-transform:uppercase;color:#8d867a}",
   RMJ.replace("const RM", "const RM2") + r'''const lb=document.getElementById('lb'),IM=[...lb.querySelectorAll('.im div')];let last=scrollY,sk=0;
(function l(){const v=scrollY-last;last=scrollY;sk+=(Math.max(-9,Math.min(9,v*.6))-sk)*.1;const s=RM2?0:sk;lb.style.transform=`skewY(${(s*.5).toFixed(3)}deg)`;const st=1+Math.abs(s)*.012;IM.forEach(e=>e.style.transform=`scaleY(${st.toFixed(4)})`);requestAnimationFrame(l)})();''',
   bg="#0e0d0c", params=[("v*.6 / 9", "lean per pixel of scroll speed and its cap"), (".1", "how quickly it eases back upright"), (".012", "vertical stretch with speed")],
   tags=["scroll", "velocity", "skew", "fashion"])

SPEC = [("Diameter", 39.5, 1, "mm"), ("Thickness", 8.9, 1, "mm"), ("Components", 212, 0, ""), ("Jewels", 31, 0, ""), ("Power reserve", 72, 0, "h"), ("Frequency", 28800, 0, "vph"), ("Water resistance", 50, 0, "m"), ("Hand finishing", 140, 0, "hrs")]
SC("ruled-spec-sheet", "Ruled Spec Sheet",
   "A watch's technical sheet assembles as you scroll: each gold rule draws across, its label slides in and its figure counts up to the exact value.",
   hd("Calibre 7.21", "Technical sheet") + '<section class="sh"><dl>' + ''.join('<div class="rw"><dt>%s</dt><dd data-v="%s" data-d="%d">0</dd><span class="un">%s</span></div>' % (a, v, dd, u) for a, v, dd, u in SPEC) + '</dl></section>' + ft("Specifications subject to the watchmaker's patience."),
   ".sh{width:min(84vw,720px);margin:0 auto}.sh dl{margin:0}.rw{position:relative;display:grid;grid-template-columns:1fr auto 3.4em;align-items:baseline;gap:14px;padding:3vh 0}.rw::after{content:'';position:absolute;left:0;right:0;bottom:0;height:1px;background:#c9a96e77;transform:scaleX(0);transform-origin:left;transition:transform 1.2s cubic-bezier(.2,.8,.2,1)}"
   ".rw dt{font-size:12px;letter-spacing:.25em;text-transform:uppercase;color:#a99f8c;opacity:0;transform:translateX(-14px);transition:opacity .8s .2s,transform .8s .2s cubic-bezier(.2,.8,.2,1)}.rw dd{margin:0;font:400 clamp(26px,5vmin,48px)/1 @SERIF@;font-variant-numeric:tabular-nums}.un{font-size:12px;color:#c9a96e}"
   ".rw.in::after{transform:none}.rw.in dt{opacity:1;transform:none}",
   r'''const fm=(v,d)=>v.toLocaleString('en-US',{minimumFractionDigits:d,maximumFractionDigits:d});
const io=new IntersectionObserver(es=>es.forEach(e=>{const r=e.target,dd=r.querySelector('dd'),v=+dd.dataset.v,d=+dd.dataset.d;r.classList.toggle('in',e.isIntersecting);cancelAnimationFrame(r._f);
 if(e.isIntersecting){const t0=performance.now();const st=t=>{const p=Math.min(1,(t-t0)/1400),q=1-Math.pow(1-p,4);dd.textContent=fm(v*q,d);if(p<1)r._f=requestAnimationFrame(st)};r._f=requestAnimationFrame(st)}else dd.textContent=fm(0,d)}),{threshold:.6});
document.querySelectorAll('.rw').forEach(r=>io.observe(r));''',
   params=[("SPEC", "label, value, decimals and unit per row"), ("1400 (ms)", "count-up duration"), ("threshold", "how much of a row must show before it draws")],
   tags=["scroll", "counter", "data", "watchmaking"])

CW = [("Rose de mai", "#e8a4a6", "#2a1418"), ("Ambre gris", "#d8a25c", "#1d140a"), ("V\u00e9tiver", "#8fa67a", "#111a12"), ("Iris pallida", "#a9a2d8", "#14131f")]
SC("colorway-scroll", "Colorway Scroll",
   "A glass flacon stays pinned at centre while scrolling blends it through four fragrance colorways, its liquid, the room and the name changing together.",
   '<div class="w" id="w"><div class="pin" id="pin"><div class="fl" id="fl"><i class="cap"></i><i class="neck"></i><div class="gl"><i class="lq"></i><span class="lab">Atelier<br><b>12</b></span></div><i class="flr"></i></div>'
   '<div class="nm"><small class="kk">Eau de parfum</small><div class="win"><ul id="nm">' + ''.join('<li>%s</li>' % n for n, a, b in CW) + '</ul></div></div></div></div>' + ft("Four moods, one bottle."),
   ".w{height:420vh}.pin{position:sticky;top:0;height:100vh;overflow:hidden;display:grid;place-items:center;background:var(--bg,#2a1418);--lq:#e8a4a6}.fl{position:relative;width:min(28vmin,190px);height:min(46vmin,310px);will-change:transform}"
   ".cap{position:absolute;left:30%;right:30%;top:0;height:16%;border-radius:4px;background:linear-gradient(90deg,#121212,#4b4b4b 40%,#0c0c0c)}.neck{position:absolute;left:38%;right:38%;top:15%;height:9%;background:linear-gradient(90deg,#9e7c3e,#f0dca8,#a7823f)}"
   ".gl{position:absolute;left:0;right:0;bottom:0;height:77%;border-radius:16%/11%;background:linear-gradient(90deg,#ffffff38,#ffffff08 30%,#ffffff14 70%,#ffffff40);box-shadow:inset 0 0 0 1px #ffffff55,0 40px 70px #0007;overflow:hidden}"
   ".lq{position:absolute;left:0;right:0;bottom:0;height:74%;background:linear-gradient(var(--lq),color-mix(in srgb,var(--lq),#000 40%))}.lq::before{content:'';position:absolute;left:-10%;right:-10%;top:-6px;height:12px;border-radius:50%;background:color-mix(in srgb,var(--lq),#fff 35%);animation:sl 5s ease-in-out infinite alternate}@keyframes sl{to{transform:rotate(2deg) translateY(2px)}}"
   ".lab{position:absolute;left:22%;right:22%;top:30%;padding:10px 0;background:#f6f0e4;color:#2a2016;text-align:center;font:400 9px/1.6 system-ui;letter-spacing:.3em;text-transform:uppercase}.lab b{font:400 22px/1 @SERIF@;letter-spacing:0}"
   ".flr{position:absolute;left:-30%;right:-30%;bottom:-6%;height:12%;border-radius:50%;background:radial-gradient(closest-side,#0008,#0000);z-index:-1}"
   ".nm{position:absolute;left:7vw;bottom:10vh;color:#f3eee4}.win{height:1.15em;overflow:hidden;font:400 6vmin/1.15 @SERIF@}.win ul{margin:0;padding:0;list-style:none;transition:transform .8s cubic-bezier(.2,.8,.2,1)}",
   CL + PROG + "const CW=" + str([[a, b] for n, a, b in CW]).replace("'", '"') + ";" + r'''const w=document.getElementById('w'),pin=document.getElementById('pin'),fl=document.getElementById('fl'),nm=document.getElementById('nm');let ci=-1;
const hx=h=>[1,3,5].map(i=>parseInt(h.slice(i,i+2),16)),mix=(a,b,t)=>{const A=hx(a),B=hx(b);return 'rgb('+A.map((v,i)=>Math.round(v+(B[i]-v)*t)).join(',')+')'};
function u(){const k=prog(w),f=k*(CW.length-1),i=Math.min(CW.length-2,Math.floor(f)),t=f-i,s=t*t*(3-2*t);pin.style.setProperty('--lq',mix(CW[i][0],CW[i+1][0],s));pin.style.setProperty('--bg',mix(CW[i][1],CW[i+1][1],s));
 fl.style.transform=`rotate(${(Math.sin(k*Math.PI*3)*4).toFixed(2)}deg) translateY(${(Math.sin(k*Math.PI*6)*6).toFixed(1)}px)`;const r=Math.round(f);if(r!==ci){ci=r;nm.style.transform=`translateY(${-r*1.15}em)`}}''' + ON,
   params=[("CW", "colorway names, liquid and room colors"), ("smoothstep s", "blend curve between colorways"), ("420vh", "scroll length")],
   tags=["scroll", "sticky", "product", "perfume"])

ticks = ''.join('<line x1="60" y1="%s" x2="60" y2="%s" transform="rotate(%d 60 60)" stroke="%s" stroke-width="%s"/>' % (6, 11 if i % 5 else 14, i * 6, "#c9a96e" if i % 5 == 0 else "#c9a96e88", 1.2 if i % 5 == 0 else .6) for i in range(60))
BZ = [("I", "The workshop", "Long benches, north light and the quiet tick of a hundred movements under test."), ("II", "The bench", "Each watchmaker keeps their own tools, some older than the building."), ("III", "The test", "Every watch spends three weeks on the winder before it is allowed to leave."), ("IV", "The box", "Wrapped in tissue, signed by hand, sent without hurry.")]
SC("bezel-scroll-index", "Bezel Scroll Index",
   "A small watch bezel in the corner keeps time with your reading: its gold hand sweeps with scroll progress and the centre shows the current chapter numeral.",
   ''.join('<section class="bs"><small class="kk">Chapter %s</small><h2>%s</h2><p>%s</p></section>' % (n, t, p) for n, t, p in BZ)
   + '<div class="bz" aria-hidden="true"><svg viewBox="0 0 120 120"><circle cx="60" cy="60" r="56" fill="#0c1424ee" stroke="#c9a96e55"/><circle id="pr" cx="60" cy="60" r="44" fill="none" stroke="#c9a96e" stroke-width="2" pathLength="1" stroke-dasharray="1" stroke-dashoffset="1" transform="rotate(-90 60 60)"/>' + ticks
   + '<line id="hd2" x1="60" y1="60" x2="60" y2="18" stroke="#f1dca6" stroke-width="1.6" stroke-linecap="round"/><circle cx="60" cy="60" r="3" fill="#f1dca6"/></svg><b id="nu">I</b></div>',
   ".bs{min-height:100vh;display:grid;place-content:center;justify-items:start;gap:2vh;padding:0 14vw;box-sizing:border-box}.bs:nth-child(even){background:#efe7d8}.bs h2{margin:0;font:400 9vmin/1 @SERIF@}.bs p{margin:0;max-width:36ch;font-size:2.4vmin;line-height:1.6;opacity:.75}"
   ".bz{position:fixed;right:4vmin;bottom:4vmin;width:min(22vmin,120px);aspect-ratio:1}.bz svg{width:100%;height:100%;display:block}#hd2{transform-origin:60px 60px}.bz b{position:absolute;inset:0;display:grid;place-items:center;padding-top:42%;font:400 min(3.4vmin,15px) @SERIF@;color:#f1dca6}",
   CL + r'''const pr=document.getElementById('pr'),h=document.getElementById('hd2'),nu=document.getElementById('nu'),R=['I','II','III','IV'];
function u(){const k=cl(scrollY/Math.max(1,document.body.scrollHeight-innerHeight));pr.setAttribute('stroke-dashoffset',(1-k).toFixed(4));h.setAttribute('transform',`rotate(${(k*360).toFixed(2)} 60 60)`);nu.textContent=R[Math.min(3,Math.floor(k*4))]}''' + ON,
   bg="#f6f1e7", fg="#1b1814",
   params=[("pr stroke-dashoffset", "the gold arc of progress"), ("R", "chapter numerals shown in the centre"), ("ticks", "sixty generated SVG tick lines")],
   tags=["scroll", "progress", "svg", "watchmaking"])

colsF = ''.join('<g><rect x="%d" y="330" width="60" height="370" fill="url(#cs)"/><rect class="lit" x="%d" y="330" width="30" height="370" fill="#fff"/><rect x="%d" y="314" width="84" height="16" fill="#e3d6bd"/><rect x="%d" y="700" width="84" height="14" fill="#d8c9ad"/></g>' % (x, x, x - 12, x - 12) for x in range(330, 1300, 160))
SC("facade-shadow-study", "Facade Shadow Study",
   "Scrolling moves the sun across a classical portico from dawn to dusk: shadows of the columns swing and stretch across the plaza while the sky changes hour by hour.",
   hd("Light study", "A day on the portico") + '<div class="w" id="w"><div class="pin"><svg viewBox="0 0 1600 900" preserveAspectRatio="xMidYMid slice"><defs><linearGradient id="sk" x1="0" y1="0" x2="0" y2="1"><stop id="s1" offset="0"/><stop id="s2" offset="1"/></linearGradient><linearGradient id="cs" x1="0" x2="1"><stop offset="0" stop-color="#cfc2a6"/><stop offset=".5" stop-color="#efe5cf"/><stop offset="1" stop-color="#bfb193"/></linearGradient></defs>'
   '<rect width="1600" height="900" fill="url(#sk)"/><circle id="sun" r="46" fill="#fff3d4"/><rect y="714" width="1600" height="186" fill="#cbbd9f"/><g id="shd" fill="#3a2f22"></g>'
   '<rect x="260" y="330" width="1080" height="384" fill="#d9ccb0"/><rect x="290" y="380" width="1020" height="320" fill="#b9aa8c"/>' + colsF + '<path d="M240 314 L800 150 L1360 314 Z" fill="#e8dcc3"/><path d="M300 300 L800 170 L1300 300 Z" fill="#d6c7a9"/><rect x="240" y="300" width="1120" height="16" fill="#efe4cd"/><rect id="tint" width="1600" height="900" fill="#ff9a5a" opacity="0"/></svg><p class="tm" id="tm">06:00</p></div></div>' + ft("Sunset, and the stone keeps the warmth."),
   ".w{height:360vh}.pin{position:sticky;top:0;height:100vh;overflow:hidden}.pin svg{position:absolute;inset:0;width:100%;height:100%}.tm{position:absolute;left:5vw;top:5vh;margin:0;font:400 5vmin/1 @SERIF@;color:#fff;mix-blend-mode:difference;font-variant-numeric:tabular-nums}",
   CL + PROG + r'''const w=document.getElementById('w'),sun=document.getElementById('sun'),shd=document.getElementById('shd'),s1=document.getElementById('s1'),s2=document.getElementById('s2'),tm=document.getElementById('tm'),tint=document.getElementById('tint'),LIT=[...document.querySelectorAll('.lit')],XS=[330,490,650,810,970,1130,1290];
const ns='http://www.w3.org/2000/svg',PL=XS.map(()=>{const p=document.createElementNS(ns,'polygon');shd.appendChild(p);return p});
const K3=[[0,'#f2b48a','#fbe2c4'],[.5,'#7fb0e0','#d8e8f4'],[1,'#2b3a63','#e48a6a']],hx=h=>[1,3,5].map(i=>parseInt(h.slice(i,i+2),16)),mx2=(a,b,t)=>'rgb('+hx(a).map((v,i)=>Math.round(v+(hx(b)[i]-v)*t)).join(',')+')';
function u(){const k=prog(w),th=k*Math.PI,el=Math.sin(th),sx=800-Math.cos(th)*700,sy=640-el*520;sun.setAttribute('cx',sx.toFixed(1));sun.setAttribute('cy',sy.toFixed(1));
 const j=k<.5?0:1,t=(k-K3[j][0])/.5;s1.setAttribute('stop-color',mx2(K3[j][1],K3[j+1][1],t));s2.setAttribute('stop-color',mx2(K3[j][2],K3[j+1][2],t));
 const L2=Math.min(900,70/Math.max(el,.08)),dx=Math.cos(th)*L2,dy=Math.min(170,40/Math.max(el,.25));PL.forEach((p,i)=>{const x0=XS[i];p.setAttribute('points',`${x0},714 ${x0+60},714 ${x0+60+dx},${714+dy} ${x0+dx},${714+dy}`)});
 shd.setAttribute('opacity',(.12+.3*el).toFixed(3));LIT.forEach((r,i)=>{r.setAttribute('x',XS[i]+(Math.cos(th)>0?0:30));r.setAttribute('opacity',(.08+.2*el).toFixed(3))});tint.setAttribute('opacity',(.18*(1-el)).toFixed(3));
 const hr=6+k*14,hh=Math.floor(hr),mm=Math.floor((hr-hh)*60);tm.textContent=String(hh).padStart(2,'0')+':'+String(mm).padStart(2,'0')}''' + ON,
   params=[("70 / el", "shadow length versus sun elevation"), ("K3", "sky colors at dawn, noon and dusk"), ("6 + k*14", "the hours the scroll covers")],
   tags=["scroll", "svg", "lighting", "architecture"])

SC("ink-wipe-sections", "Ink Wipe Sections",
   "Scrolling spills ink up from the bottom of a cream page: a ragged, turbulent blot spreads until the next section has fully bled through.",
   hd("Paper and ink", "Let it spill") + '<div class="w" id="w"><div class="pin"><section class="pa"><small class="kk">Folio I</small><h2>Paper</h2></section>'
   '<svg class="pb" viewBox="0 0 1600 900" preserveAspectRatio="xMidYMid slice"><defs><filter id="ink" x="-30%" y="-30%" width="160%" height="160%"><feTurbulence type="fractalNoise" baseFrequency=".011" numOctaves="3" seed="7"/><feDisplacementMap in="SourceGraphic" scale="150" xChannelSelector="R" yChannelSelector="G"/></filter>'
   '<mask id="im"><circle id="ci" cx="800" cy="980" r="1" fill="#fff" filter="url(#ink)"/></mask></defs><g mask="url(#im)"><rect width="1600" height="900" fill="#0a0a0b"/><text x="800" y="420" text-anchor="middle" font-family="Georgia,serif" font-size="13" letter-spacing="7" fill="#c9a96e">FOLIO II</text><text x="800" y="540" text-anchor="middle" font-family="Georgia,serif" font-size="170" fill="#efe6d4">Ink</text></g></svg></div></div>' + ft("Dry to the touch by morning."),
   ".w{height:300vh}.pin{position:sticky;top:0;height:100vh;overflow:hidden}.pa{position:absolute;inset:0;display:grid;place-content:center;justify-items:center;gap:2vmin;background:#f3eee4;color:#1b1814}.pa h2{margin:0;font:400 15vmin/1 @SERIF@}.pb{position:absolute;inset:0;width:100%;height:100%}",
   CL + EASE3 + PROG + r'''const w=document.getElementById('w'),ci=document.getElementById('ci');function u(){const k=prog(w);ci.setAttribute('r',Math.max(1,ez(cl(k/.85))*1350).toFixed(1))}''' + ON,
   bg=IVORY, fg="#1b1814",
   params=[("baseFrequency / scale", "raggedness of the ink edge"), ("1350", "final blot radius in SVG units"), ("cx / cy", "where the ink spills from")],
   tags=["scroll", "svg-filter", "mask", "transition"])


# ======================================================================== LOADERS
def gear(r, n, h, holes=4):
    """SVG path for a spur gear centred on 0,0 (pitch radius r, n teeth, tooth height h) with spoke holes."""
    pts = []
    for i in range(n):
        for f, rr in ((0, r - h), (.2, r - h), (.34, r + h * .6), (.66, r + h * .6), (.8, r - h)):
            a = 2 * math.pi * (i + f) / n
            pts.append("%.2f %.2f" % (math.cos(a) * rr, math.sin(a) * rr))
    d = "M" + " L".join(pts) + "Z"
    hr = r * .2
    for k in range(holes):
        a = 2 * math.pi * k / holes + math.pi / 4
        cx, cy, hw = math.cos(a) * r * .55, math.sin(a) * r * .55, r * .2
        d += " M%.2f %.2f a%.2f %.2f 0 1 0 %.2f 0 a%.2f %.2f 0 1 0 %.2f 0" % (cx - hw, cy, hw, hw, hw * 2, hw, hw, -hw * 2)
    d += " M%.2f 0 a%.2f %.2f 0 1 0 %.2f 0 a%.2f %.2f 0 1 0 %.2f 0" % (-hr * .4, hr * .4, hr * .4, hr * .8, hr * .4, hr * .4, -hr * .8)
    return d


def LL(slug, name, summary, html, style, js="", bg="#0b0b0d", fg="#f5f5f7", params=None, tags=None):
    LD(slug, name, summary, html, style.replace("@CAP@", ".cp{margin-top:22px;font:500 10px/1 system-ui;letter-spacing:.45em;text-transform:uppercase;color:#c9a96e;text-align:center}"), bg, fg, js, params, tags)


BRASS = '<linearGradient id="br" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#f1dca6"/><stop offset=".5" stop-color="#b8904c"/><stop offset="1" stop-color="#e8cd8e"/></linearGradient>'
LL("gear-train-loader", "Gear Train Movement",
   "Three brass wheels of a watch movement mesh and turn at true tooth ratios on a dark bridge, ruby jewels at their pivots.",
   '<div><svg viewBox="0 0 250 190" width="260"><defs>' + BRASS + '</defs><rect x="12" y="14" width="226" height="164" rx="26" fill="#171a21" stroke="#ffffff10"/>'
   '<g transform="translate(78 108)"><g transform="rotate(0)"><path class="ga" d="' + gear(46, 20, 5) + '" fill="url(#br)" fill-rule="evenodd"/></g><circle r="4.5" fill="#9b2335"/></g>'
   '<g transform="translate(151.6 108)"><g transform="rotate(15)"><path class="gb" d="' + gear(27.6, 12, 5) + '" fill="url(#br)" fill-rule="evenodd"/></g><circle r="3.5" fill="#9b2335"/></g>'
   '<g transform="translate(176.9 64.2)"><g transform="rotate(12)"><path class="gc" d="' + gear(23, 10, 4.6, 3) + '" fill="url(#br)" fill-rule="evenodd"/></g><circle r="3" fill="#9b2335"/></g>'
   + ''.join('<circle cx="%d" cy="%d" r="4" fill="#2a2e36" stroke="#8a8f98" stroke-width=".8"/><path d="M%d %d h6" stroke="#8a8f98" stroke-width=".8"/>' % (cx, cy, cx - 3, cy) for cx, cy in ((28, 30), (222, 30), (28, 162), (222, 162)))
   + '</svg><p class="cp">Assembling</p></div>',
   ".ga{animation:cw 8s linear infinite}.gb{animation:ccw 4.8s linear infinite}.gc{animation:cw 4s linear infinite}@keyframes cw{to{transform:rotate(360deg)}}@keyframes ccw{to{transform:rotate(-360deg)}}svg{max-width:80vw;height:auto;display:block}@CAP@",
   bg="#0c0d10", params=[("8s / 4.8s / 4s", "periods in tooth ratio 20:12:10"), ("gear(r, n, h)", "Python helper that generated each wheel path"), ("rotate(15) / rotate(12)", "phase offsets so the teeth interleave")],
   tags=["loader", "svg", "watchmaking", "gears"])

spiral = "M0 0 " + " ".join("L%.2f %.2f" % (math.cos(t) * (2 + t * 1.55), math.sin(t) * (2 + t * 1.55)) for t in [i * .12 for i in range(1, 160)])
screws = ''.join('<circle cx="%.2f" cy="%.2f" r="2.4" fill="#e8cd8e"/>' % (math.cos(i * math.pi / 6) * 58, math.sin(i * math.pi / 6) * 58) for i in range(12))
LL("balance-wheel-loader", "Balance Wheel",
   "A screwed gold balance wheel swings back and forth on its blued hairspring, which coils and breathes with each beat.",
   '<div><svg viewBox="-80 -80 160 160" width="200"><defs>' + BRASS + '</defs><circle r="74" fill="#14171d" stroke="#ffffff12"/>'
   '<g class="hs"><path d="' + spiral + '" fill="none" stroke="#4a6fb3" stroke-width="1.1"/></g>'
   '<g class="bw"><circle r="55" fill="none" stroke="url(#br)" stroke-width="6"/>' + screws + '<path d="M-55 0H55M0 -55V55" stroke="url(#br)" stroke-width="3.4"/><circle r="7" fill="url(#br)"/></g><circle r="3" fill="#9b2335"/></svg><p class="cp">Regulating</p></div>',
   ".bw{animation:os 1.3s cubic-bezier(.45,0,.55,1) infinite alternate}.hs{animation:hs 1.3s cubic-bezier(.45,0,.55,1) infinite alternate}@keyframes os{from{transform:rotate(-150deg)}to{transform:rotate(150deg)}}@keyframes hs{from{transform:rotate(-40deg) scale(.94)}to{transform:rotate(40deg) scale(1.05)}}svg{display:block;max-width:60vw;height:auto}@CAP@",
   bg="#0c0d10", params=[("150deg", "swing amplitude"), ("1.3s", "half a beat"), ("spiral", "Archimedean hairspring generated in Python")],
   tags=["loader", "svg", "watchmaking", "oscillate"])

ct = ''.join('<line x1="0" y1="-88" x2="0" y2="%d" transform="rotate(%d)" stroke="%s" stroke-width="%s"/>' % (-80 if i % 5 == 0 else -84, i * 6, "#2a2620" if i % 5 == 0 else "#2a262088", 1.4 if i % 5 == 0 else .7) for i in range(60))
cn = ''.join('<text x="%.1f" y="%.1f" text-anchor="middle" dominant-baseline="middle" font-size="8" fill="#5c5446" font-family="Georgia,serif">%d</text>' % (math.sin(i * math.pi / 6) * 70, -math.cos(i * math.pi / 6) * 70, i * 5 or 60) for i in range(12))
LL("chronograph-counter", "Chronograph Counter",
   "A cream chronograph dial counts up: the centre seconds hand sweeps a lap while the totaliser ticks and the readout climbs to one hundred, then flies back.",
   '<svg viewBox="-100 -100 200 200" width="230"><circle r="96" fill="#1d1b18"/><circle r="92" fill="#f4eee1"/>' + ct + cn
   + '<g transform="translate(0 38)"><circle r="20" fill="#ebe3d2" stroke="#2a262033"/>' + ''.join('<line x1="0" y1="-19" x2="0" y2="-15" transform="rotate(%d)" stroke="#2a2620" stroke-width=".7"/>' % (i * 36) for i in range(10)) + '<line id="sub" x1="0" y1="3" x2="0" y2="-16" stroke="#9b2335" stroke-width="1.2" stroke-linecap="round"/><circle r="2" fill="#9b2335"/></g>'
   '<text id="rd" y="-30" text-anchor="middle" font-family="Georgia,serif" font-size="20" fill="#2a2620">000</text><line id="sec" x1="0" y1="14" x2="0" y2="-86" stroke="#9b2335" stroke-width="1.3" stroke-linecap="round"/><circle r="3.4" fill="#9b2335"/></svg>',
   "svg{display:block;max-width:80vw;height:auto;filter:drop-shadow(0 20px 40px #0008)}#rd{font-variant-numeric:tabular-nums}",
   bg="#0c0d10", js=RMJ + r'''const sec=document.getElementById('sec'),sub=document.getElementById('sub'),rd=document.getElementById('rd'),RUN=3200,BACK=500,HOLD=700,T=RUN+HOLD+BACK;
(function l(t){const p=t%T;let v,a;if(p<RUN){v=p/RUN;a=v*360}else if(p<RUN+HOLD){v=1;a=360}else{const q=(p-RUN-HOLD)/BACK,e=1-Math.pow(1-q,3);v=1-e;a=360*(1-e)}
 sec.setAttribute('transform',`rotate(${a.toFixed(2)})`);sub.setAttribute('transform',`rotate(${(Math.floor(v*10)*36)})`);rd.textContent=String(Math.round(v*100)).padStart(3,'0');requestAnimationFrame(l)})(0);''',
   params=[("RUN / HOLD / BACK", "count, pause and fly-back durations in ms"), ("totaliser steps", "ten 36deg steps per lap"), ("#9b2335", "hand color")],
   tags=["loader", "svg", "counter", "watchmaking"])

LL("curtain-intro-loader", "Curtain Intro Loader",
   "A full-screen intro counts from 000 to 100 beside a hairline, then splits horizontally like a curtain to reveal the page, and closes again to loop.",
   '<main class="pg" id="pg"><small>Spring collection</small><h1>La Lumi\u00e8re</h1></main><div class="ld"><i class="pn t" id="pt"></i><i class="pn b" id="pb"></i><div class="cn" id="cn"><span id="n">000</span><i class="ln"><b id="bar"></b></i><small>Loading the collection</small></div></div>',
   ".pg{position:fixed;inset:0;display:grid;place-content:center;justify-items:center;gap:2vmin;background:radial-gradient(circle at 50% 40%,#fbf3e2,#e3cfa6);color:#2a2016}.pg small{font-size:11px;letter-spacing:.45em;text-transform:uppercase}.pg h1{margin:0;font:400 14vmin/1 Georgia,serif;will-change:transform}"
   ".pn{position:fixed;left:0;right:0;height:50.5vh;background:#0b0b0d;will-change:transform}.t{top:0}.b{bottom:0}.cn{position:fixed;left:6vw;bottom:8vh;color:#efe6d4;display:grid;gap:12px;will-change:opacity}.cn span{font:300 16vmin/1 Georgia,serif;font-variant-numeric:tabular-nums;letter-spacing:-.03em}"
   ".ln{position:relative;width:min(40vw,320px);height:1px;background:#ffffff26}.ln b{position:absolute;inset:0;background:#c9a96e;transform-origin:left;transform:scaleX(0)}.cn small{font-size:10px;letter-spacing:.35em;text-transform:uppercase;color:#8d867a}",
   js=RMJ + r'''const pt=document.getElementById('pt'),pb=document.getElementById('pb'),cn=document.getElementById('cn'),n=document.getElementById('n'),bar=document.getElementById('bar'),h1=document.querySelector('.pg h1'),ez=v=>v<.5?4*v*v*v:1-Math.pow(-2*v+2,3)/2,CYC=6200;
(function l(t){const T=t%CYC;let p=0,o=0,c=1;if(T<2400){p=ez(T/2400)}else if(T<3400){p=1;o=ez((T-2400)/1000)}else if(T<5100){p=1;o=1}else{o=1-ez((T-5100)/1100);p=0;c=0}
 n.textContent=String(Math.round(p*100)).padStart(3,'0');bar.style.transform=`scaleX(${p.toFixed(4)})`;cn.style.opacity=(c*(1-Math.min(1,o*2.5))).toFixed(3);
 const d=RM?0:o*100;pt.style.transform=`translateY(${-d}%)`;pb.style.transform=`translateY(${d}%)`;if(RM){pt.style.opacity=pb.style.opacity=(1-o).toFixed(3)}h1.style.transform=`scale(${(1.08-.08*o).toFixed(4)})`;requestAnimationFrame(l)})(0);''',
   params=[("CYC", "loop length in ms (count 2400, open 1000, hold, close)"), ("50.5vh panels", "the two halves of the curtain"), ("ez", "easing for counter and panels")],
   tags=["loader", "intro", "page-transition", "counter"])

LL("champagne-ring-sweep", "Champagne Ring Sweep",
   "A hairline ring with a champagne-gold sweep whose bright head carries a soft glint, easing faster and slower as it laps.",
   '<div class="l"><i class="g"></i><b>Loading</b></div>',
   "@property --a{syntax:'<angle>';inherits:true;initial-value:0deg}.l{--s:130px;position:relative;width:var(--s);height:var(--s);display:grid;place-items:center;animation:a 1.9s cubic-bezier(.6,.1,.4,.9) infinite}"
   ".l::before{content:'';position:absolute;inset:0;border-radius:50%;border:1px solid #c9a96e2e}.l::after{content:'';position:absolute;inset:0;border-radius:50%;background:conic-gradient(from var(--a),#0000 0 62%,#c9a96e 92%,#fff3d6 100%);-webkit-mask:radial-gradient(farthest-side,#0000 calc(100% - 2px),#000 calc(100% - 1.5px));mask:radial-gradient(farthest-side,#0000 calc(100% - 2px),#000 calc(100% - 1.5px))}"
   ".g{position:absolute;inset:0;transform:rotate(var(--a))}.g::after{content:'';position:absolute;left:50%;top:-4px;width:8px;height:8px;margin-left:-4px;border-radius:50%;background:#fff6dc;box-shadow:0 0 10px 3px #e9cf9a,0 0 24px 6px #c9a96e66}"
   ".l b{font:500 10px/1 system-ui;letter-spacing:.42em;text-indent:.42em;text-transform:uppercase;color:#c9a96e}@keyframes a{to{--a:360deg}}",
   bg="#0b0b0d", params=[("--s", "ring size"), ("1.9s / cubic-bezier", "lap time and the surge"), ("62% / 92%", "where the tail fades in and peaks")],
   tags=["loader", "css", "ring", "gold"])

LL("falling-sand-glass", "Falling Sand Glass",
   "A brass-capped sand glass drains grain by grain into a growing cone, then turns over smoothly and starts again.",
   '<div><div class="hg" id="hg"><canvas id="c" width="140" height="230"></canvas></div><p class="cp">Please wait</p></div>',
   ".hg{width:140px;height:230px;transition:transform .9s cubic-bezier(.65,0,.35,1)}.hg.f{transform:rotate(180deg)}.hg.n{transition:none}canvas{width:140px;height:230px;display:block}@CAP@",
   bg="#0c0d10", js=RMJ + r'''const c=document.getElementById('c'),hg=document.getElementById('hg'),d=Math.min(devicePixelRatio,2),x=c.getContext('2d');c.width=140*d;c.height=230*d;x.setTransform(d,0,0,d,0,0);
const DUR=RM?9000:6000;let A=1,t0=0,flip=false;const G=[];
function bulb(){x.beginPath();x.moveTo(26,22);x.bezierCurveTo(26,82,64,96,66,115);x.bezierCurveTo(64,134,26,148,26,208);x.lineTo(114,208);x.bezierCurveTo(114,148,76,134,74,115);x.bezierCurveTo(76,96,114,82,114,22);x.closePath()}
function draw(){x.clearRect(0,0,140,230);x.save();bulb();x.clip();x.fillStyle='#d9b77a';const ly=24+(1-A)*86;x.fillRect(0,ly,140,113-ly);
 const h=(1-A)*78;if(h>0){x.beginPath();x.moveTo(20,208);x.quadraticCurveTo(70,208-h*2.1,120,208);x.closePath();x.fill()}
 if(A>0&&A<1){x.fillRect(69.2,113,1.6,95-h*.9);G.forEach(g=>{g.y+=2.4;if(g.y>205-h)g.y=115;x.fillRect(68.6+g.o,g.y,1.1,1.1)})}x.restore();
 bulb();x.strokeStyle='#ffffff55';x.lineWidth=1.4;x.stroke();x.fillStyle='rgba(255,255,255,.07)';x.fillRect(32,30,6,60);
 const cg=x.createLinearGradient(0,0,140,0);cg.addColorStop(0,'#8a6a32');cg.addColorStop(.5,'#f1dca6');cg.addColorStop(1,'#8a6a32');x.fillStyle=cg;x.fillRect(14,8,112,12);x.fillRect(14,210,112,12);x.fillRect(16,20,4,190);x.fillRect(120,20,4,190)}
for(let i=0;i<14;i++)G.push({y:115+i*7,o:(Math.random()-.5)*1.4});
(function l(t){if(!t0)t0=t;if(!flip){A=Math.max(0,1-(t-t0)/DUR);if(A===0){flip=true;hg.classList.add('f');setTimeout(()=>{hg.classList.add('n');hg.classList.remove('f');A=1;t0=0;flip=false;draw();requestAnimationFrame(()=>hg.classList.remove('n'))},950)}}draw();requestAnimationFrame(l)})(0);''',
   params=[("DUR", "time to drain in ms"), ("bulb()", "the glass silhouette"), ("#d9b77a", "sand color")],
   tags=["loader", "canvas", "hourglass", "timer"])

LL("monogram-stroke-loader", "Monogram Stroke Loader",
   "A geometric monogram draws itself in fine gold strokes, fills with a soft gilt glow, holds, then fades to draw again.",
   '<div><svg viewBox="0 0 120 120" width="150"><circle class="p p1" cx="60" cy="60" r="54" pathLength="1"/><path class="p p2" d="M60 10 L110 60 L60 110 L10 60 Z" pathLength="1"/><path class="p p3 fl" d="M60 32 L88 60 L60 88 L32 60 Z" pathLength="1"/><path class="p p4" d="M60 10 V110 M10 60 H110" pathLength="1"/></svg><p class="cp">Atelier</p></div>',
   "svg{display:block;overflow:visible}.p{fill:none;stroke:#c9a96e;stroke-width:1;stroke-dasharray:1;stroke-dashoffset:1;animation:dr 4.4s cubic-bezier(.65,0,.35,1) infinite}.p2{animation-delay:.15s}.p3{animation-delay:.3s}.p4{animation-delay:.45s;stroke-width:.6}"
   ".fl{fill:#c9a96e;fill-opacity:0;animation-name:dr,fi}@keyframes dr{0%{stroke-dashoffset:1;opacity:1}40%,78%{stroke-dashoffset:0;opacity:1}92%,100%{stroke-dashoffset:0;opacity:0}}@keyframes fi{0%,38%{fill-opacity:0}55%,78%{fill-opacity:.85}92%,100%{fill-opacity:0}}@CAP@",
   bg="#0b0b0d", params=[("paths", "your own monogram strokes (each with pathLength=1)"), ("4.4s", "full cycle"), ("animation-delay", "stagger between strokes")],
   tags=["loader", "svg", "stroke", "monogram"])

col = '<span class="dg"><span class="s">' + ''.join('<i>%d</i>' % (i % 10) for i in range(11)) + '</span></span>'
LL("odometer-percent", "Odometer Percent",
   "Serif digits roll like a mechanical odometer from 0 to 100 percent, the tens wheel turning only as the units pass nine, above a hairline that fills.",
   '<div class="w"><div class="od">' + col.replace('class="dg"', 'class="dg h" id="d2"') + col.replace('class="dg"', 'class="dg" id="d1"') + col.replace('class="dg"', 'class="dg" id="d0"') + '<span class="pc">%</span></div><i class="hl"><b id="hb"></b></i></div>',
   ".od{display:flex;align-items:flex-start;font:300 76px/1 Georgia,serif;color:#efe6d4}.dg{display:block;height:1em;overflow:hidden;-webkit-mask:linear-gradient(#0000,#000 22%,#000 78%,#0000);mask:linear-gradient(#0000,#000 22%,#000 78%,#0000)}.dg.h{transition:width .4s;width:0}.dg.h.on{width:.62em}.s{display:block;will-change:transform}.s i{display:block;height:1em;font-style:normal;text-align:center;width:.62em}"
   ".pc{font-size:.4em;margin:.2em 0 0 .1em;color:#c9a96e}.hl{display:block;position:relative;margin-top:22px;height:1px;background:#ffffff22}.hl b{position:absolute;inset:0;background:#c9a96e;transform-origin:left;transform:scaleX(0)}",
   bg="#0b0b0d", js=r'''const S=[0,1,2].map(i=>document.querySelector('#d'+i+' .s')),d2=document.getElementById('d2'),hb=document.getElementById('hb'),RUN=3600,T=RUN+1600,ez=v=>1-Math.pow(1-v,2.2);
(function l(t){const p=t%T,v=p<RUN?ez(p/RUN)*100:p<RUN+1000?100:100*(1-(p-RUN-1000)/600),u=v%10,te=Math.floor(v/10)%10+Math.max(0,u-9),hu=Math.floor(v/100)+Math.max(0,v%100-99);
 S[0].style.transform=`translateY(${-u}em)`;S[1].style.transform=`translateY(${-te}em)`;S[2].style.transform=`translateY(${-hu}em)`;d2.classList.toggle('on',v>99);hb.style.transform=`scaleX(${(v/100).toFixed(4)})`;requestAnimationFrame(l)})(0);''',
   params=[("RUN", "time to reach 100% in ms"), ("max(0,u-9)", "the carry that turns the next wheel"), ("76px", "digit size")],
   tags=["loader", "counter", "odometer", "typography"])

pearls = ''.join('<i style="--i:%d"><b></b></i>' % i for i in range(14))
LL("pearl-strand-loader", "Pearl Strand",
   "Fourteen lustrous pearls on a silk thread swell and catch the light one after another around a small gold clasp.",
   '<div class="ps">' + pearls + '<em></em></div>',
   ".ps{position:relative;width:120px;height:120px}.ps::before{content:'';position:absolute;inset:12px;border-radius:50%;border:1px solid #ffffff18}.ps i{position:absolute;left:50%;top:50%;width:15px;height:15px;margin:-7.5px;transform:rotate(calc(var(--i)*25.714deg)) translateY(-48px)}"
   ".ps b{display:block;width:100%;height:100%;border-radius:50%;background:radial-gradient(circle at 35% 30%,#fff 0 10%,#f6f0e8 26%,#ddd2c6 60%,#a99f96);box-shadow:inset -2px -2px 4px #b8a79a66,0 2px 4px #0006;animation:pe 2.1s ease-in-out infinite;animation-delay:calc(var(--i)*.15s - 2.1s)}"
   "@keyframes pe{0%,100%{transform:scale(.82);filter:brightness(.82)}18%{transform:scale(1.12);filter:brightness(1.12);box-shadow:inset -2px -2px 4px #b8a79a66,0 0 10px #fff6}40%{transform:scale(.9);filter:brightness(.9)}}"
   ".ps em{position:absolute;left:50%;top:2px;width:10px;height:6px;margin-left:-5px;border-radius:2px;background:linear-gradient(90deg,#8a6a32,#f1dca6,#8a6a32)}",
   bg="#141210", params=[("14 pearls / 25.714deg", "count and spacing (360 / count)"), ("2.1s / .15s", "cycle and stagger"), ("pearl gradient", "lustre and tint")],
   tags=["loader", "css", "jewellery", "sequence"])

LL("perfume-drop-loader", "Perfume Drop",
   "A single amber drop gathers at a gold nozzle, falls, and lands in a still pool, sending out two slow rings.",
   '<svg viewBox="0 0 200 200" width="200"><defs><radialGradient id="dg" cx=".35" cy=".35"><stop offset="0" stop-color="#fff3d6"/><stop offset=".5" stop-color="#e0a95c"/><stop offset="1" stop-color="#9a5f22"/></radialGradient><linearGradient id="pl" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#e0a95c" stop-opacity=".55"/><stop offset="1" stop-color="#7a4a1a" stop-opacity=".1"/></linearGradient></defs>'
   '<rect x="88" y="10" width="24" height="18" rx="3" fill="#c9a96e"/><rect x="96" y="27" width="8" height="8" fill="#a7823f"/><ellipse cx="100" cy="160" rx="70" ry="9" fill="url(#pl)"/>'
   '<ellipse class="rp" cx="100" cy="160" rx="40" ry="5" fill="none" stroke="#f0c88a"/><ellipse class="rp r2" cx="100" cy="160" rx="40" ry="5" fill="none" stroke="#f0c88a"/>'
   '<path class="dp" d="M100 35 C 92 47, 92 56, 100 58 C 108 56, 108 47, 100 35 Z" fill="url(#dg)"/><circle class="sp s1" cx="100" cy="158" r="2" fill="#f0c88a"/><circle class="sp s2" cx="100" cy="158" r="1.6" fill="#f0c88a"/></svg>',
   "svg{display:block;max-width:70vw;height:auto}.dp,.rp,.sp{transform-box:fill-box}.dp{transform-origin:50% 0;animation:dp 2.6s infinite}.rp{transform-origin:50% 50%;opacity:0;animation:rp 2.6s infinite}.r2{animation-delay:.35s}.sp{opacity:0;animation:sp 2.6s infinite}.s2{animation-name:sp2}"
   "@keyframes dp{0%{transform:translateY(0) scale(0);opacity:1;animation-timing-function:cubic-bezier(.3,.7,.4,1)}38%{transform:translateY(0) scale(1)}46%{transform:translateY(0) scale(.96,1.12);animation-timing-function:cubic-bezier(.5,0,.9,.6)}62%{transform:translateY(96px) scale(.88,1.18);opacity:1}63%,100%{transform:translateY(96px);opacity:0}}"
   "@keyframes rp{0%,62%{transform:scale(.2);opacity:0}66%{opacity:.9}100%{transform:scale(1.7);opacity:0}}@keyframes sp{0%,62%{transform:translate(0,0);opacity:0}64%{opacity:1}80%{transform:translate(-14px,-18px);opacity:.8}92%,100%{transform:translate(-20px,0);opacity:0}}@keyframes sp2{0%,62%{transform:translate(0,0);opacity:0}64%{opacity:1}80%{transform:translate(12px,-14px);opacity:.8}92%,100%{transform:translate(17px,0);opacity:0}}",
   bg="#120d09", params=[("2.6s", "one drop cycle"), ("38% / 62%", "when the drop is full and when it lands"), ("#e0a95c", "liquid tint")],
   tags=["loader", "svg", "perfume", "drop"])

stars = ",".join("radial-gradient(circle at %d%% %d%%,#e9d6a8 0 .8px,#0000 1.2px)" % (x, y) for x, y in ((18, 30), (30, 70), (44, 14), (60, 84), (72, 40), (84, 66), (12, 52), (56, 46), (88, 22), (38, 90)))
LL("moon-phase-loader", "Moon Phase",
   "A watch moon-phase complication: two gilt moons on a starry navy disc turn slowly through the aperture, waxing and waning behind its curved shoulders.",
   '<div><div class="mp"><div class="disc"><i class="m a"></i><i class="m b"></i></div><i class="hm l"></i><i class="hm r"></i></div><p class="cp">Waxing</p></div>',
   ".mp{position:relative;width:160px;height:80px;border-radius:80px 80px 0 0;overflow:hidden;background:#0c1424;box-shadow:0 0 0 3px #c9a96e,0 0 0 9px #efe6d4,0 0 0 10px #c9a96e66}"
   ".disc{position:absolute;left:0;top:0;width:160px;height:160px;border-radius:50%;background:" + stars + ",#0c1424;animation:mr 9s linear infinite}"
   ".m{position:absolute;left:50%;width:56px;height:56px;margin-left:-28px;border-radius:50%;background:radial-gradient(circle at 38% 34%,#fff3cf,#e2c07c 55%,#a7823f)}.m.a{top:4px}.m.b{bottom:4px}"
   ".hm{position:absolute;bottom:-30px;width:60px;height:60px;border-radius:50%;background:#efe6d4;box-shadow:inset 0 0 0 1px #c9a96e55}.hm.l{left:-8px}.hm.r{right:-8px}@keyframes mr{to{transform:rotate(360deg)}}@CAP@",
   bg="#0b0b0d", params=[("9s", "one full disc turn (two lunations)"), ("hump size / position", "how much of the moon is hidden"), ("stars", "radial-gradient dots on the disc")],
   tags=["loader", "css", "watchmaking", "moon"])

LL("tourbillon-loader", "Tourbillon",
   "A tourbillon cage turns once every few seconds while the balance inside swings and the escape wheel steps, all on separate rhythms.",
   '<svg viewBox="-100 -100 200 200" width="220"><defs>' + BRASS + '</defs><circle r="92" fill="#13161c"/><circle r="86" fill="none" stroke="url(#br)" stroke-width="2"/>'
   '<g class="cage"><circle r="62" fill="none" stroke="#cfd4da" stroke-width="2.2"/>' + ''.join('<path d="M0 0 L%.1f %.1f" stroke="#cfd4da" stroke-width="5" stroke-linecap="round"/><circle cx="%.1f" cy="%.1f" r="4" fill="#9b2335"/>' % (math.cos(a) * 62, math.sin(a) * 62, math.cos(a) * 62, math.sin(a) * 62) for a in (0, 2.094, 4.189))
   + '<g transform="translate(0 40)"><path class="esc" d="' + gear(13, 15, 2.6, 0) + '" fill="url(#br)" fill-rule="evenodd"/></g>'
   '<g class="bal"><circle r="30" fill="none" stroke="url(#br)" stroke-width="3.5"/><path d="M-30 0H30M0 -30V30" stroke="url(#br)" stroke-width="2"/></g><circle r="5" fill="#9b2335"/></g></svg>',
   "svg{display:block;max-width:80vw;height:auto;filter:drop-shadow(0 20px 40px #0009)}.cage{animation:cg 6s linear infinite}.bal{animation:bl .5s cubic-bezier(.45,0,.55,1) infinite alternate}.esc{animation:es 4s steps(15) infinite}"
   "@keyframes cg{to{transform:rotate(360deg)}}@keyframes bl{from{transform:rotate(-120deg)}to{transform:rotate(120deg)}}@keyframes es{to{transform:rotate(360deg)}}",
   bg="#0c0d10", params=[("6s", "one cage rotation"), (".5s", "balance half-beat"), ("steps(15)", "escape wheel ticking tooth by tooth")],
   tags=["loader", "svg", "watchmaking", "complication"])

marks = ''.join('<i style="left:%d%%" data-v="%d"></i>' % (v, v) for v in (25, 50, 75, 100))
LL("hairline-progress", "Hairline Progress",
   "An editorial loader: a single gold hairline crosses the screen with a serif percentage, quarter marks lighting as it passes and roman section labels beneath.",
   '<div class="hp"><div class="rw"><small>Loading the collection</small><span id="pc">0</span></div><div class="ln"><b id="f"></b>' + marks + '</div><div class="rw2"><span>I</span><span>II</span><span>III</span><span>IV</span></div></div>',
   ".hp{width:min(72vw,620px);color:#efe6d4}.rw{display:flex;justify-content:space-between;align-items:baseline;margin-bottom:14px}.rw small{font-size:10px;letter-spacing:.38em;text-transform:uppercase;color:#8d867a}.rw span{font:300 44px/1 Georgia,serif;font-variant-numeric:tabular-nums}.rw span::after{content:'%';font-size:.4em;color:#c9a96e;margin-left:4px}"
   ".ln{position:relative;height:1px;background:#ffffff22}.ln b{position:absolute;inset:0;background:#c9a96e;transform-origin:left;transform:scaleX(0)}.ln i{position:absolute;top:-4px;width:1px;height:9px;background:#ffffff33;transition:background .4s,box-shadow .4s}.ln i.on{background:#f1dca6;box-shadow:0 0 6px #f1dca6}"
   ".rw2{display:grid;grid-template-columns:repeat(4,1fr);margin-top:12px;font:italic 13px Georgia,serif;color:#8d867a}.rw2 span{text-align:right}",
   bg="#0b0b0d", js=r'''const f=document.getElementById('f'),pc=document.getElementById('pc'),M=[...document.querySelectorAll('.ln i')],RUN=4200,T=RUN+1500;
const curve=p=>{const s=p*p*(3-2*p);return Math.min(1,s+.035*Math.sin(p*Math.PI*4)*(1-p))};
(function l(t){const q=t%T,p=q<RUN?Math.max(0,curve(q/RUN)):q<RUN+900?1:1-(q-RUN-900)/600,v=Math.max(0,p)*100;f.style.transform=`scaleX(${(v/100).toFixed(4)})`;pc.textContent=Math.round(v);M.forEach(m=>m.classList.toggle('on',v>=+m.dataset.v-.5));requestAnimationFrame(l)})(0);''',
   params=[("RUN", "time to complete in ms"), ("curve()", "an uneven but always-forward progress curve"), ("marks", "quarter positions that light up")],
   tags=["loader", "progress", "editorial", "minimal"])

slatsL = ''.join('<i style="--i:%d"></i>' % i for i in range(7))
LL("slat-reveal-loader", "Slat Reveal Loader",
   "Seven narrow slats turn in sequence to assemble a gold foil emblem, hold it, then turn away the other way like louvres.",
   '<div><div class="sl">' + slatsL + '</div><p class="cp">Loading</p></div>',
   ".sl{display:flex;width:98px;height:120px;perspective:500px}.sl i{width:14px;height:100%;background:radial-gradient(circle at 50% 50%,#0000 0 16px,#3b2c14 16.5px 18px,#0000 18.5px),linear-gradient(115deg,#7d5f2c,#f3dca2 40%,#a8813e 58%,#f8e7b9 78%,#8a6a32);background-size:98px 120px;background-position:calc(var(--i)*-14px) 0;"
   "transform:rotateY(90deg);animation:sv 3.2s cubic-bezier(.65,0,.35,1) infinite;animation-delay:calc(var(--i)*.08s);box-shadow:inset -1px 0 0 #0002}@keyframes sv{0%{transform:rotateY(90deg)}28%,64%{transform:rotateY(0)}92%,100%{transform:rotateY(-90deg)}}@CAP@",
   bg="#0b0b0d", params=[("7 slats x 14px", "count and width (background offsets follow --i)"), (".08s", "stagger"), ("background", "the emblem the slats assemble")],
   tags=["loader", "css", "3d", "louvre"])

LL("gem-facet-loader", "Gem Facet Loader",
   "The side profile of a brilliant-cut stone draws itself facet by facet in hairline gold, then a soft light sweeps across the crown.",
   '<div><svg viewBox="0 0 120 112" width="170"><defs><linearGradient id="hl" x1="0" x2="1"><stop offset="0" stop-color="#fff" stop-opacity="0"/><stop offset=".5" stop-color="#fff6dc" stop-opacity=".55"/><stop offset="1" stop-color="#fff" stop-opacity="0"/></linearGradient><clipPath id="gc"><path d="M38 28 H82 L110 48 L60 104 L10 48 Z"/></clipPath></defs>'
   '<g clip-path="url(#gc)"><rect class="sw" x="-40" y="0" width="34" height="112" fill="url(#hl)"/></g>'
   '<path class="o" d="M38 28 H82 L110 48 L60 104 L10 48 Z" pathLength="1"/><path class="f" d="M10 48 H110 M38 28 L26 48 M82 28 L94 48 M60 28 L46 48 M60 28 L74 48 M26 48 L60 104 M46 48 L60 104 M74 48 L60 104 M94 48 L60 104" pathLength="1"/></svg><p class="cp">Cutting</p></div>',
   "svg{display:block;overflow:visible}.o,.f{fill:none;stroke:#c9a96e;stroke-width:1;stroke-linejoin:round;stroke-dasharray:1;stroke-dashoffset:1;animation:gd 4s cubic-bezier(.65,0,.35,1) infinite}.f{stroke-width:.6;animation-delay:.35s}.sw{animation:sw 4s ease-in-out infinite}"
   "@keyframes gd{0%{stroke-dashoffset:1;opacity:1}42%,82%{stroke-dashoffset:0;opacity:1}96%,100%{stroke-dashoffset:0;opacity:0}}@keyframes sw{0%,45%{transform:translateX(0);opacity:0}50%{opacity:1}78%{transform:translateX(170px);opacity:1}80%,100%{transform:translateX(170px);opacity:0}}@CAP@",
   bg="#0b0b0d", params=[("outline / facets paths", "the stone profile"), ("4s", "cycle length"), ("#hl gradient", "the light that sweeps the crown")],
   tags=["loader", "svg", "jewellery", "stroke"])

trk = ''.join('<i style="--i:%d"%s></i>' % (i, ' class="b"' if i % 5 == 0 else '') for i in range(60))
LL("seconds-track-loader", "Seconds Track",
   "A railway seconds track of sixty ticks lights clockwise in a smooth sweep, each tick glowing gold then fading slowly behind the leading edge.",
   '<div class="tk">' + trk + '<b>Calibrating</b></div>',
   ".tk{position:relative;width:150px;height:150px;display:grid;place-items:center}.tk i{position:absolute;left:50%;top:0;width:1.4px;height:9px;margin-left:-.7px;transform-origin:50% 75px;transform:rotate(calc(var(--i)*6deg));background:#c9a96e;opacity:.14;animation:tk 3s linear infinite;animation-delay:calc(var(--i)*.05s - 3s)}"
   ".tk i.b{width:2.4px;margin-left:-1.2px;height:15px}@keyframes tk{0%{opacity:1;box-shadow:0 0 6px #e8cf98}35%{opacity:.35;box-shadow:none}100%{opacity:.14}}.tk b{font:500 9px/1 system-ui;letter-spacing:.38em;text-indent:.38em;text-transform:uppercase;color:#8d867a}",
   bg="#0b0b0d", params=[("60 ticks / 6deg", "track resolution"), ("3s", "one sweep"), ("35%", "length of the fading tail")],
   tags=["loader", "css", "watchmaking", "sweep"])


# ======================================================================== 3D
D3P = [("perspective", "camera distance"), ("rotation", "angles and periods in the keyframes"), ("colors", "hex values in the CSS")]


def K3c(slug, name, summary, js, params, bg=INK, tags=None, html="", style=""):
    K(slug, name, summary, P3 + js, params, bg, tags or ["canvas", "3d", "interactive"], cat="3D", html=html, style=style)


def C3(slug, name, summary, html, style, js="", bg=INK, fg=IVORY, tags=None, params=None):
    C(slug, name, "3D", summary, html, style, js, bg, fg, tags or ["css", "3d", "animation"], params or D3P)


K("constellation-navigation", "Constellation Navigation",
  "Five named constellations hang at different depths in a 3D starfield; the camera glides from one to the next on a timer, on click or with the arrow keys.",
  r'''let sd=11;const rnd=()=>(sd=(sd*16807)%2147483647)/2147483647;
const CN=[['Lyra',-260,-90,-400],['Cygnus',360,80,-1500],['Orion',-220,160,-2600],['Cassiopeia',300,-170,-3700],['Aquila',-40,40,-4800]].map(([n,X,Y,Z])=>{const st=[],k=6+(rnd()*3|0);for(let i=0;i<k;i++)st.push([X+(rnd()-.5)*280,Y+(rnd()-.5)*190,Z+(rnd()-.5)*160,1.1+rnd()*1.6]);return {n,c:[X,Y,Z],st}});
const BG=[];for(let i=0;i<1100;i++)BG.push([(rnd()-.5)*4200,(rnd()-.5)*2800,-5800+rnd()*6400,rnd()]);
let cur=0,last=0;const cam=[CN[0].c[0],CN[0].c[1],CN[0].c[2]+520],F=520;
function go(dn){cur=(cur+dn+CN.length)%CN.length;last=performance.now()}
addEventListener('pointerdown',()=>go(1));addEventListener('keydown',e=>{if(e.key==='ArrowRight')go(1);if(e.key==='ArrowLeft')go(-1)});
function P(p,ox,oy){const z=cam[2]-p[2];if(z<20)return null;const s=F/z*Math.min(W,H)/700;return [W/2+(p[0]-cam[0]-ox)*s,H/2+(p[1]-cam[1]-oy)*s,s,z]}
function frame(t){if(!last)last=t;if(t-last>(RM?8000:4800))go(1);const tg=CN[cur].c,e=RM?.06:.03;cam[0]+=(tg[0]-cam[0])*e;cam[1]+=(tg[1]-cam[1])*e;cam[2]+=(tg[2]+520-cam[2])*e;
 const ox=(mx/W-.5)*-60,oy=(my/H-.5)*-40;x.clearRect(0,0,W,H);
 for(const b of BG){const q=P(b,ox,oy);if(!q||q[3]>5200)continue;const a=Math.min(1,(5200-q[3])/2000)*(.3+.5*Math.sin(t*.0008+b[3]*30)**2),r=Math.max(.6,q[2]*1.3);x.fillStyle=`rgba(230,225,240,${a.toFixed(3)})`;x.fillRect(q[0]-r/2,q[1]-r/2,r,r)}
 CN.forEach(c=>{const cz=cam[2]-c.c[2];if(cz<60)return;const pts=c.st.map(s=>P(s,ox,oy)),near=Math.max(0,1-Math.abs(cz-520)/900);
  x.strokeStyle=`rgba(201,169,110,${(.12+near*.45).toFixed(3)})`;x.lineWidth=.8;x.beginPath();let st=false;pts.forEach(q=>{if(!q){st=false;return}if(!st){x.moveTo(q[0],q[1]);st=true}else x.lineTo(q[0],q[1])});x.stroke();
  pts.forEach((q,i)=>{if(!q)return;const r=c.st[i][3]*q[2]*2.2,g=x.createRadialGradient(q[0],q[1],0,q[0],q[1],r*4);g.addColorStop(0,'rgba(255,246,220,.95)');g.addColorStop(.25,'rgba(233,207,150,.35)');g.addColorStop(1,'rgba(233,207,150,0)');x.fillStyle=g;x.fillRect(q[0]-r*4,q[1]-r*4,r*8,r*8)});
  const cq=P([c.c[0],c.c[1]+140,c.c[2]],ox,oy);if(cq&&near>.05){x.globalAlpha=near;x.fillStyle='#efe2c4';x.font=`italic ${Math.max(12,Math.min(30,cq[2]*26))|0}px Georgia,serif`;x.textAlign='center';x.fillText(c.n,cq[0],cq[1]);x.globalAlpha=1}});
 const gap=Math.min(96,W/6),y=H-34;CN.forEach((c,i)=>{const xx=W/2+(i-(CN.length-1)/2)*gap;x.fillStyle=i===cur?'#e2c58f':'rgba(226,197,143,.35)';x.font='9px system-ui';x.textAlign='center';x.fillText(c.n.toUpperCase(),xx,y+16);x.beginPath();x.arc(xx,y,i===cur?3.5:2,0,7);x.fill()})}''',
  [("CN", "constellation names and their 3D centres"), ("4800 (ms)", "time on each constellation before flying on"), (".03", "camera glide smoothing")],
  bg="radial-gradient(ellipse at 50% 40%,#111a30,#04060c 75%)", tags=["canvas", "3d", "navigation", "stars"], cat="3D")

C3("pedestal-product", "Pedestal Product",
   "A glass flacon with a gilt cap floats and turns above a marble pedestal, its glow pooling on the stone as it rises and falls, tilting toward the pointer.",
   '<div class="sc"><div class="pd"><i class="bd"></i><i class="tp"></i><i class="rf"></i></div><div class="tl" id="tl"><div class="ob"><div class="bx"><i class="f fr"></i><i class="f bk"></i><i class="f rt"></i><i class="f lt"></i><i class="f top"></i><i class="f bt"></i><div class="cp"><i></i><i></i><i></i><i></i><i class="ct"></i></div></div></div></div></div>',
   r'''body{background:radial-gradient(ellipse at 50% 22%,#3b3127,#0e0c0a 70%)!important}.sc{position:relative;width:340px;height:420px;perspective:1000px;transform:scale(var(--k,1))}.tl{position:absolute;inset:0;transform-style:preserve-3d}
.ob{position:absolute;left:125px;top:90px;width:90px;height:130px;transform-style:preserve-3d;animation:fl 5s ease-in-out infinite}.bx{position:absolute;inset:0;transform-style:preserve-3d;animation:sp 16s linear infinite}
.f{position:absolute;box-sizing:border-box;border:1px solid #ffffff3a;background:linear-gradient(90deg,#ffffff38,#ffffff00 35%,#ffffff00 70%,#ffffff2e),linear-gradient(#ffffff0e 0 24%,#d39646b0 24%,#8a4f1cd0)}
.fr,.bk{left:0;top:0;width:90px;height:130px}.fr{transform:translateZ(20px)}.bk{transform:rotateY(180deg) translateZ(20px)}.rt,.lt{left:25px;top:0;width:40px;height:130px}.rt{transform:rotateY(90deg) translateZ(45px)}.lt{transform:rotateY(-90deg) translateZ(45px)}
.top,.bt{left:0;top:45px;width:90px;height:40px}.top{transform:rotateX(90deg) translateZ(65px);background:#ffffff22}.bt{transform:rotateX(-90deg) translateZ(65px);background:#8a4f1c}
.fr::after{content:'AMBRE';position:absolute;left:13px;right:13px;top:58px;padding:7px 0;background:#f4ede0;color:#2a2016;font:400 9px Georgia,serif;letter-spacing:.34em;text-indent:.34em;text-align:center}
.cp{position:absolute;left:27px;top:-34px;width:36px;height:34px;transform-style:preserve-3d}.cp i{position:absolute;left:0;top:0;width:36px;height:34px;background:linear-gradient(90deg,#8a6a32,#f1dca6 50%,#8a6a32)}
.cp i:nth-child(1){transform:translateZ(18px)}.cp i:nth-child(2){transform:rotateY(90deg) translateZ(18px)}.cp i:nth-child(3){transform:rotateY(180deg) translateZ(18px)}.cp i:nth-child(4){transform:rotateY(270deg) translateZ(18px)}.cp .ct{height:36px;top:-1px;transform:rotateX(90deg) translateZ(18px);background:radial-gradient(#f6e4b4,#b48a45)}
.pd{position:absolute;left:60px;top:270px;width:220px;height:140px}.bd{position:absolute;left:0;top:28px;width:220px;height:110px;border-radius:0 0 50% 50%/0 0 28px 28px;background:linear-gradient(90deg,#8f877a,#e9e2d5 40%,#f5efe4 55%,#a39b8b)}
.tp{position:absolute;left:0;top:0;width:220px;height:56px;border-radius:50%;background:radial-gradient(ellipse at 50% 40%,#fbf7f0,#ddd4c5 70%,#c4baa9)}.rf{position:absolute;left:70px;top:14px;width:80px;height:28px;border-radius:50%;background:radial-gradient(closest-side,#d39646aa,#0000);filter:blur(3px);animation:gw 5s ease-in-out infinite}
@keyframes fl{0%,100%{transform:translateY(0)}50%{transform:translateY(-16px)}}@keyframes sp{to{transform:rotateY(360deg)}}@keyframes gw{50%{transform:scale(.78);opacity:.55}}''',
   FIT(380, 460) + PTR + r'''const tl=document.getElementById('tl');(function l(t){pt(t);tl.style.transform=`rotateX(${((my/innerHeight-.5)*-14).toFixed(2)}deg) rotateY(${((mx/innerWidth-.5)*24).toFixed(2)}deg)`;requestAnimationFrame(l)})(0);''',
   tags=["css", "3d", "product", "perfume"], params=[("16s / 5s", "turn and float periods"), ("face gradients", "glass and liquid tint"), ("-14deg / 24deg", "pointer tilt range")])

K3c("faceted-gem", "Faceted Gem",
    "A brilliant-cut stone with table, crown and pavilion facets turns under a key light; each facet is flat-shaded with fire and specular flashes that glint as it rotates.",
    r'''const V=[],F2=[],TN=8,GN=16;for(let j=0;j<TN;j++){const a=j/TN*6.2832;V.push([Math.cos(a)*.56,-.4,Math.sin(a)*.56])}for(let i=0;i<GN;i++){const a=i/GN*6.2832;V.push([Math.cos(a),0,Math.sin(a)])}V.push([0,1.05,0]);const CU=V.length-1,G0=TN;
F2.push([...Array(TN).keys()]);for(let j=0;j<TN;j++){const j1=(j+1)%TN,g0=G0+2*j,g1=G0+2*j+1,g2=G0+(2*j+2)%GN;F2.push([j,g1,g0],[j,j1,g1],[j1,g2,g1])}for(let i=0;i<GN;i++)F2.push([G0+i,G0+(i+1)%GN,CU]);
const L=[-.4,-.7,-.6],lm=Math.hypot(...L);for(let i=0;i<3;i++)L[i]/=lm;const HV=[L[0],L[1],L[2]-1],hm=Math.hypot(...HV);for(let i=0;i<3;i++)HV[i]/=hm;
function frame(t){x.clearRect(0,0,W,H);const sp=RM?.3:1,ay=t*.00035*sp+(mx/W-.5)*1.4,ax=.42+(my/H-.5)*.7,R=Math.min(W,H)*.28,Q=V.map(p=>rot(p,ay,ax)),Pp=Q.map(q=>proj(q,R,4)),out=[];
 const sg=x.createRadialGradient(W/2,H/2+R*1.45,0,W/2,H/2+R*1.45,R*1.1);sg.addColorStop(0,'rgba(140,170,230,.16)');sg.addColorStop(1,'rgba(140,170,230,0)');x.fillStyle=sg;x.fillRect(0,0,W,H);
 F2.forEach((f,fi)=>{const a=Q[f[0]],b=Q[f[1]],c=Q[f[2]];let n=[(b[1]-a[1])*(c[2]-a[2])-(b[2]-a[2])*(c[1]-a[1]),(b[2]-a[2])*(c[0]-a[0])-(b[0]-a[0])*(c[2]-a[2]),(b[0]-a[0])*(c[1]-a[1])-(b[1]-a[1])*(c[0]-a[0])];
  let cx=0,cy=0,cz=0;f.forEach(i=>{cx+=Q[i][0];cy+=Q[i][1];cz+=Q[i][2]});cx/=f.length;cy/=f.length;cz/=f.length;if(n[0]*cx+n[1]*cy+n[2]*cz<0)n=n.map(v=>-v);const m=Math.hypot(...n)||1;n=n.map(v=>v/m);if(n[2]>.02)return;out.push([cz,f,n,fi])});
 out.sort((a,b)=>b[0]-a[0]);x.lineJoin='round';
 out.forEach(([cz,f,n,fi])=>{const df=Math.max(0,n[0]*L[0]+n[1]*L[1]+n[2]*L[2]),spc=Math.pow(Math.max(0,n[0]*HV[0]+n[1]*HV[1]+n[2]*HV[2]),40),fire=.5+.5*Math.sin(fi*2.7+ay*3),l=Math.min(97,12+df*30+fire*34+spc*55),h=200+40*Math.sin(fi*1.3+ay*2);
  x.beginPath();f.forEach((i,k)=>k?x.lineTo(Pp[i][0],Pp[i][1]):x.moveTo(Pp[i][0],Pp[i][1]));x.closePath();x.fillStyle=`hsl(${h|0},${(22+fire*20)|0}%,${l|0}%)`;x.fill();x.strokeStyle='rgba(255,255,255,.2)';x.lineWidth=.6;x.stroke();
  if(spc>.6){let px=0,py=0;f.forEach(i=>{px+=Pp[i][0];py+=Pp[i][1]});px/=f.length;py/=f.length;const s=(spc-.6)*2.5,r=6+s*10;x.strokeStyle=`rgba(255,255,255,${s.toFixed(3)})`;x.lineWidth=1;x.beginPath();x.moveTo(px-r,py);x.lineTo(px+r,py);x.moveTo(px,py-r);x.lineTo(px,py+r);x.stroke()}})}''',
    [("TN / GN", "table and girdle vertex counts"), ("L", "key light direction"), ("fire term", "fake internal reflections per facet")],
    bg="radial-gradient(circle at 50% 45%,#202634,#06070a 65%)", tags=["canvas", "3d", "gem", "jewellery"])

CFT = ["Nocturne", "Arcade", "Marbre", "Jardin", "Lumen", "Ambre", "Iris", "Couchant", "Atrium"]
C3("coverflow-collection", "Coverflow Collection",
   "Collection plates arranged in a coverflow: the focused plate faces you with a soft floor reflection while the rest fan back in perspective; it advances on its own and on click or arrow keys.",
   '<div class="cf">' + ''.join('<div class="cd" style="background:%s" data-i="%d"></div>' % (ART[(i * 5) % 8], i) for i in range(9)) + '</div><p class="ti" id="ti"></p>',
   ".cf{position:relative;width:100vw;height:64vh;perspective:1100px;transform-style:preserve-3d}.cd{position:absolute;left:50%;top:50%;width:min(34vmin,230px);aspect-ratio:3/4;transform:translate(-50%,-50%);box-shadow:0 30px 60px #0009;transition:transform .9s cubic-bezier(.2,.8,.2,1),filter .9s;-webkit-box-reflect:below 4px linear-gradient(#0000 62%,#0005);cursor:pointer;outline:1px solid #ffffff1f;outline-offset:-8px}"
   ".ti{position:fixed;left:0;right:0;bottom:7vh;margin:0;text-align:center;font:italic 400 3.4vmin Georgia,serif;color:#efe6d4}.ti small{display:block;font:500 10px system-ui;font-style:normal;letter-spacing:.35em;color:#c9a96e;margin-bottom:6px}",
   "const T=" + str(CFT).replace("'", '"') + ";" + r'''const C2=[...document.querySelectorAll('.cd')],ti=document.getElementById('ti'),N=C2.length;let cur=4,dir=1,au=true;
function lay(){C2.forEach((c,i)=>{const o=i-cur,a=Math.abs(o),s=Math.sign(o);c.style.transform=o===0?'translate(-50%,-50%) translateZ(140px)':`translate(-50%,-50%) translateX(${s*(15+a*7.5)}vmin) translateZ(${-a*50}px) rotateY(${-s*58}deg)`;c.style.zIndex=50-a;c.style.filter=`brightness(${(1-Math.min(a,4)*.16).toFixed(2)})`});ti.innerHTML='<small>N\u00ba 0'+(cur+1)+'</small>'+T[cur]}
lay();setInterval(()=>{if(!au)return;if(cur+dir<0||cur+dir>=N)dir=-dir;cur+=dir;lay()},2200);
addEventListener('pointermove',()=>au=false,{once:true});C2.forEach((c,i)=>c.addEventListener('click',()=>{au=false;cur=i;lay()}));addEventListener('keydown',e=>{if(e.key==='ArrowRight'&&cur<N-1){au=false;cur++;lay()}if(e.key==='ArrowLeft'&&cur>0){au=false;cur--;lay()}});''',
   bg="radial-gradient(ellipse at 50% 30%,#1d1a16,#070605 70%)", tags=["css", "3d", "carousel", "gallery"],
   params=[("58deg / 7.5vmin", "side plate angle and spacing"), ("2200 (ms)", "auto-advance interval"), ("-webkit-box-reflect", "floor reflection (WebKit/Blink)")])

segs = ''.join('<b class="gs" style="transform:rotateY(%.1fdeg) translateZ(120px)"></b>' % a for a in [55 + i * 17.5 for i in range(5)] + [235 + i * 17.5 for i in range(5)])
C3("revolving-door", "Revolving Door",
   "A brass-framed glass revolving door turns slowly under its canopy in a warm lobby, the four wings catching light as they pass the curved glass drum.",
   '<div class="sc"><i class="gl"></i><div class="st"><i class="fl"></i><div class="dr">' + ''.join('<i style="--i:%d"></i>' % i for i in range(4)) + '<b class="ax"></b></div>' + segs + '<i class="cn"></i></div></div>',
   r'''body{background:radial-gradient(ellipse at 50% 55%,#3a2c1c,#0d0a07 70%)!important}.sc{position:relative;width:300px;height:340px;perspective:1100px;transform:scale(var(--k,1))}.gl{position:absolute;left:50%;top:50%;width:420px;height:420px;margin:-210px;border-radius:50%;background:radial-gradient(#f3cf8a33,#0000 60%)}
.st{position:absolute;inset:0;transform-style:preserve-3d;transform:rotateX(-12deg)}.dr{position:absolute;left:150px;top:40px;width:0;height:260px;transform-style:preserve-3d;animation:rv 14s linear infinite}
.dr i{position:absolute;left:0;top:0;width:118px;height:260px;transform-origin:0 50%;transform:rotateY(calc(var(--i)*90deg));box-sizing:border-box;border:3px solid #c9a96e;border-left-width:1px;background:linear-gradient(100deg,#ffffff10,#cfe0f01c 38%,#ffffff4a 46%,#ffffff0c 54%,#ffffff06)}.dr i::after{content:'';position:absolute;left:30%;right:18%;top:54%;height:3px;background:#e2c58f}
.ax{position:absolute;left:-3px;top:0;width:6px;height:260px;background:linear-gradient(90deg,#8a6a32,#f1dca6,#8a6a32)}.gs{position:absolute;left:131px;top:40px;width:38px;height:260px;box-sizing:border-box;background:#ffffff0a;border-left:1px solid #c9a96e55}
.cn,.fl{position:absolute;left:30px;width:240px;height:240px;border-radius:50%}.cn{top:-80px;transform:rotateX(90deg);background:radial-gradient(#2a2620,#14110d);box-shadow:0 0 0 4px #c9a96e}.fl{top:180px;transform:rotateX(90deg);background:radial-gradient(#f3cf8a44,#2a2016 70%);box-shadow:0 0 0 3px #8a6a32}
@keyframes rv{to{transform:rotateY(360deg)}}''',
   FIT(320, 360), tags=["css", "3d", "architecture", "glass"], params=[("14s", "one revolution"), ("118px wings", "door radius; drum segments sit at 120px"), ("rotateX(-12deg)", "camera height")])

C3("gatefold-invitation", "Gatefold Invitation",
   "A gatefold invitation opens its two navy flaps on paper hinges to reveal the engraved card inside, holds, then folds shut over its gilt wax seal.",
   '<div class="sc"><div class="cd"><div class="ctr"><small>You are invited to</small><h2>An Evening<br>of Light</h2><p>Saturday, the ninth<br>at eight o\u2019clock</p></div><div class="fl l"><i class="fa"></i><i class="fb"></i></div><div class="fl r"><i class="fa"></i><i class="fb"></i></div></div></div>',
   r'''.sc{perspective:1400px;transform:scale(var(--k,1))}.cd{position:relative;width:200px;height:280px;transform-style:preserve-3d;transform:rotateX(16deg) rotateZ(-3deg)}
.ctr{position:absolute;inset:0;background:#f6f0e4;box-shadow:0 30px 60px #0008;display:grid;place-content:center;text-align:center;color:#2a2016;box-sizing:border-box;padding:18px;outline:1px solid #c9a96e;outline-offset:-10px}
.ctr small{font:500 8px system-ui;letter-spacing:.3em;text-transform:uppercase;color:#8a6a32}.ctr h2{margin:12px 0;font:italic 400 26px/1.1 Georgia,serif}.ctr p{margin:0;font:400 10px/1.6 Georgia,serif;color:#5c5446}
.fl{position:absolute;top:0;width:100px;height:280px;transform-style:preserve-3d}.fl.l{left:-100px;transform-origin:100% 50%;animation:fL 7s cubic-bezier(.65,0,.35,1) infinite}.fl.r{right:-100px;transform-origin:0 50%;animation:fR 7s cubic-bezier(.65,0,.35,1) infinite}
.fa,.fb{position:absolute;inset:0;backface-visibility:hidden;-webkit-backface-visibility:hidden;overflow:hidden}.fa{background:repeating-linear-gradient(135deg,#efe7d6 0 6px,#ebe2cf 6px 12px);box-shadow:inset 0 0 0 1px #c9a96e55}.fb{transform:rotateY(180deg);background:#0c1424;box-shadow:inset 0 0 0 6px #0c1424,inset 0 0 0 7px #c9a96e}
.fb::after{content:'';position:absolute;top:50%;width:44px;height:44px;margin-top:-22px;border-radius:50%;background:radial-gradient(circle at 40% 35%,#f1dca6,#b48a45 60%,#7d5f2c)}.l .fb::after{right:-22px}.r .fb::after{left:-22px}
@keyframes fL{0%,14%{transform:rotateY(178deg)}38%,72%{transform:rotateY(0)}94%,100%{transform:rotateY(178deg)}}@keyframes fR{0%,14%{transform:rotateY(-178deg)}38%,72%{transform:rotateY(0)}94%,100%{transform:rotateY(-178deg)}}''',
   FIT(460, 380), bg="radial-gradient(ellipse at 50% 40%,#2a2420,#0b0908 70%)",
   tags=["css", "3d", "fold", "paper"], params=[("178deg", "closed angle of each flap"), ("7s", "open-hold-close cycle"), ("seal gradient", "the wax seal split across the flaps")])

idx = ''.join('<i class="ix" style="transform:rotate(%ddeg) translateY(-92px)"></i>' % (i * 30) for i in range(12))
rings = ''.join('<i style="--i:%d"></i>' % i for i in range(10))
C3("floating-watch-head", "Floating Watch Head",
   "A gold watch head with real case depth, sunburst navy dial and live sweeping hands floats and tilts toward the pointer, its crystal glare sliding across the glass.",
   '<div class="sc"><div class="wt" id="wt"><i class="sp t"></i><i class="sp b"></i><i class="lg a"></i><i class="lg b2"></i><i class="lg c"></i><i class="lg d"></i><div class="ca">' + rings + '</div><div class="dl">' + idx + '<span>AUTOMATIQUE</span></div><i class="hd hh" id="hh"></i><i class="hd mh" id="mh"></i><i class="hd sh" id="sh"></i><i class="pin"></i><i class="gl" id="gl"></i></div></div>',
   r'''.sc{perspective:900px;transform:scale(var(--k,1))}.wt{position:relative;width:240px;height:240px;transform-style:preserve-3d}.wt>*{position:absolute}
.ca{inset:0;transform-style:preserve-3d}.ca i{position:absolute;inset:0;border-radius:50%;background:linear-gradient(135deg,#f6e4b4,#9c7a3c 45%,#efd8a2 62%,#7d5f2c);transform:translateZ(calc(var(--i) * 1.7px))}
.dl{inset:16px;border-radius:50%;transform:translateZ(18px);background:repeating-conic-gradient(from 0deg,#0f1b33 0 2deg,#15233f 2deg 4deg);box-shadow:inset 0 0 20px #0009}.ix{position:absolute;left:50%;top:50%;width:4px;height:14px;margin:-7px -2px;background:linear-gradient(#f6e4b4,#b48a45)}
.dl span{position:absolute;left:0;right:0;top:64%;text-align:center;font:500 6px system-ui;letter-spacing:.3em;color:#c9a96e}
.hd{left:50%;top:50%;transform-origin:50% 100%;border-radius:3px}.hh{width:6px;height:56px;margin:-56px 0 0 -3px;background:linear-gradient(#f6e4b4,#a8843f)}.mh{width:4px;height:84px;margin:-84px 0 0 -2px;background:linear-gradient(#f6e4b4,#a8843f)}.sh{width:1.4px;height:96px;margin:-96px 0 0 -.7px;background:#e0b25e}
.pin{left:50%;top:50%;width:10px;height:10px;margin:-5px;border-radius:50%;background:#f1dca6;transform:translateZ(22px)}.gl{inset:16px;border-radius:50%;transform:translateZ(24px);background:radial-gradient(circle at var(--gx,35%) var(--gy,30%),#ffffff45,#ffffff0a 34%,#0000 60%);pointer-events:none}
.lg{width:30px;height:44px;background:linear-gradient(90deg,#8a6a32,#f1dca6,#8a6a32);transform:translateZ(9px)}.lg.a{left:58px;top:-28px}.lg.b2{left:152px;top:-28px}.lg.c{left:58px;top:224px}.lg.d{left:152px;top:224px}
.sp{left:64px;width:112px;height:130px;background:linear-gradient(#0000,#2a1c14 40%);border:1px dashed #c9a96e44;border-width:0 1px;transform:translateZ(4px)}.sp.t{top:-140px;background:linear-gradient(#0000,#2a1c14 45%)}.sp.b{top:250px;background:linear-gradient(#2a1c14 55%,#0000)}''',
   FIT(360, 520) + PTR + r'''const wt=document.getElementById('wt'),hh=document.getElementById('hh'),mh=document.getElementById('mh'),sh=document.getElementById('sh'),gl=document.getElementById('gl');
(function l(t){pt(t);const ax=(my/innerHeight-.5)*-34,ay=(mx/innerWidth-.5)*40;wt.style.transform=`rotateX(${ax.toFixed(2)}deg) rotateY(${ay.toFixed(2)}deg)`;gl.style.setProperty('--gx',(50-ay*1.4).toFixed(1)+'%');gl.style.setProperty('--gy',(45+ax*1.4).toFixed(1)+'%');
 const d=new Date(),s=d.getSeconds()+d.getMilliseconds()/1000,m=d.getMinutes()+s/60,h=d.getHours()%12+m/60;hh.style.transform=`translateZ(19px) rotate(${h*30}deg)`;mh.style.transform=`translateZ(20px) rotate(${m*6}deg)`;sh.style.transform=`translateZ(21px) rotate(${s*6}deg)`;requestAnimationFrame(l)})(0);''',
   bg="radial-gradient(ellipse at 50% 40%,#1f2330,#07080b 70%)", tags=["css", "3d", "watch", "realtime"],
   params=[("10 case rings x 1.7px", "case thickness"), ("translateZ per hand", "hands float at different depths"), ("-34deg / 40deg", "pointer tilt range")])

K3c("wireframe-pavilion", "Wireframe Pavilion",
    "A classical domed pavilion drawn in fine gold linework, steps, colonnade, entablature and lantern, turns slowly in 3D with depth-faded lines.",
    r'''const SEG=[];function ring(r,y,n=64){for(let i=0;i<n;i++){const a=i/n*6.2832,b=(i+1)/n*6.2832;SEG.push([[Math.cos(a)*r,y,Math.sin(a)*r],[Math.cos(b)*r,y,Math.sin(b)*r]])}}
ring(1.32,1);ring(1.22,.92);ring(1.12,.84);ring(1.02,.76);for(let i=0;i<14;i++){const a=i/14*6.2832,c=Math.cos(a),s=Math.sin(a);SEG.push([[c*.93,.76,s*.93],[c*.93,-.1,s*.93]],[[c*.86,.76,s*.86],[c*.86,-.1,s*.86]],[[c*.82,-.1,s*.82],[c*.97,-.1,s*.97]],[[c*.82,.76,s*.82],[c*.97,.76,s*.97]])}
ring(1,-.12);ring(1,-.24);ring(.9,-.24);for(let k=1;k<7;k++){const f=k/7*Math.PI/2;ring(.88*Math.cos(f),-.24-.78*Math.sin(f),48)}
for(let i=0;i<16;i++){const a=i/16*6.2832;for(let k=0;k<12;k++){const f0=k/12*Math.PI/2,f1=(k+1)/12*Math.PI/2,P=f=>[Math.cos(a)*.88*Math.cos(f),-.24-.78*Math.sin(f),Math.sin(a)*.88*Math.cos(f)];SEG.push([P(f0),P(f1)])}}
ring(.13,-1.02,16);ring(.13,-1.16,16);for(let i=0;i<8;i++){const a=i/8*6.2832;SEG.push([[Math.cos(a)*.13,-1.02,Math.sin(a)*.13],[Math.cos(a)*.13,-1.16,Math.sin(a)*.13]])}SEG.push([[0,-1.16,0],[0,-1.34,0]]);
function frame(t){x.clearRect(0,0,W,H);const sp=RM?.25:1,ay=t*.00018*sp+(mx/W-.5)*1.2,ax=.3+(my/H-.5)*.5,R=Math.min(W,H)*.33,B=[[],[],[],[],[],[]];
 for(const s of SEG){const a=rot(s[0],ay,ax),b=rot(s[1],ay,ax),z=(a[2]+b[2])/2,k=Math.max(0,Math.min(5,Math.floor((1-(z+1.4)/2.8)*6))),pa=proj(a,R,3.4),pb=proj(b,R,3.4);B[k].push(pa[0],pa[1]+R*.1,pb[0],pb[1]+R*.1)}
 B.forEach((L2,k)=>{x.strokeStyle=`rgba(226,197,143,${(.12+k*.15).toFixed(2)})`;x.lineWidth=.6+k*.12;x.beginPath();for(let i=0;i<L2.length;i+=4){x.moveTo(L2[i],L2[i+1]);x.lineTo(L2[i+2],L2[i+3])}x.stroke()})}''',
    [("ring() / SEG", "the generated line model"), ("6 depth buckets", "line brightness by distance"), (".00018", "turn speed")],
    bg="radial-gradient(ellipse at 50% 45%,#121b30,#05070d 75%)", tags=["canvas", "3d", "wireframe", "architecture"])

C3("arcade-corridor", "Arcade Corridor",
   "An endless arcade of stone arches with gilt edges glides toward you down a long corridor, a warm light glowing at its far end.",
   '<div class="co">' + ''.join('<i style="--i:%d"></i>' % i for i in range(10)) + '<b class="lt"></b><b class="fl"></b></div>',
   r'''.co{position:fixed;inset:0;perspective:600px;perspective-origin:50% 42%;overflow:hidden;background:radial-gradient(circle at 50% 42%,#f6dea8 0,#8a6638 4%,#2a1e14 22%,#0b0907 60%)}
.co i{position:absolute;left:50%;top:42%;width:60vmin;height:84vmin;margin:-44vmin 0 0 -30vmin;border-radius:30vmin 30vmin 0 0;box-shadow:0 0 0 2.4vmin #3b2d20,0 0 0 2.8vmin #c9a96e66,0 0 0 9vmin #1a130d;animation:go 13s linear infinite;animation-delay:calc(var(--i) * -1.3s);will-change:transform,opacity}
@keyframes go{0%{transform:translateZ(-3200px);opacity:0}14%{opacity:1}88%{opacity:1}100%{transform:translateZ(560px);opacity:0}}
.lt{position:absolute;left:50%;top:42%;width:24vmin;height:24vmin;margin:-12vmin;border-radius:50%;background:radial-gradient(#fff4d6,#f1cf8a55 40%,#0000 70%);animation:br 6s ease-in-out infinite alternate}@keyframes br{to{transform:scale(1.15);opacity:.8}}
.fl{position:absolute;left:-50%;right:-50%;top:70%;height:120vh;transform-origin:50% 0;transform:rotateX(78deg);background:repeating-linear-gradient(#0000 0 8vh,#c9a96e1c 8vh 8.3vh),linear-gradient(#2a2016,#0b0907);background-size:100% 8.3vh,100% 100%;animation:fw 1.3s linear infinite}@keyframes fw{to{background-position:0 8.3vh,0 0}}''',
   tags=["css", "3d", "perspective", "architecture"], params=[("13s / -1.3s", "travel time per arch and spacing between arches"), ("-3200px to 560px", "depth range each arch travels"), ("box-shadow rings", "arch moulding and wall")])

K("silk-drape", "Silk Drape",
  "A champagne satin panel hangs from a gilt rod and ripples in a soft breeze with real cloth physics; the pointer pushes into it and the sheen moves across the folds.",
  r'''const NX=26,NY=18;let Pn=[],sp=10,ox=0,oy=0,pmx=mx,pmy=my;const id=(i,j)=>j*NX+i;
function onSize(){sp=Math.min(W*.62/(NX-1),H*.7/(NY-1));ox=(W-sp*(NX-1))/2;oy=H*.12;Pn=[];for(let j=0;j<NY;j++)for(let i=0;i<NX;i++){const X=ox+i*sp,Y=oy+j*sp;Pn.push({x:X,y:Y,z:0,px:X,py:Y,pz:0,pin:j===0})}}
function con(a,b){const dx=b.x-a.x,dy=b.y-a.y,dz=b.z-a.z,dd=Math.sqrt(dx*dx+dy*dy+dz*dz)||1,df=(dd-sp)/dd,wa=a.pin?0:b.pin?1:.5,wb=b.pin?0:a.pin?1:.5;a.x+=dx*df*wa;a.y+=dy*df*wa;a.z+=dz*df*wa;b.x-=dx*df*wb;b.y-=dy*df*wb;b.z-=dz*df*wb}
const L=[-.3,-.45,-.84],lm=Math.hypot(...L);for(let i=0;i<3;i++)L[i]/=lm;const HV=[L[0],L[1],L[2]-1],hm=Math.hypot(...HV);for(let i=0;i<3;i++)HV[i]/=hm;
function frame(t){const vmx=mx-pmx,vmy=my-pmy;pmx=mx;pmy=my;const wd=RM?.25:1;
 for(const p of Pn){if(p.pin)continue;const vx=(p.x-p.px)*.985,vy=(p.y-p.py)*.985,vz=(p.z-p.pz)*.985;p.px=p.x;p.py=p.y;p.pz=p.z;
  p.x+=vx;p.y+=vy+.3;p.z+=vz+(Math.sin(t*.0011+p.x*.012)*.5+Math.sin(t*.0023+p.y*.02)*.3)*wd*.22;const dx=p.x-mx,dy=p.y-my,dd=dx*dx+dy*dy;if(dd<8100){const f=1-Math.sqrt(dd)/90;p.z+=f*2.5;p.x+=vmx*f*.25;p.y+=vmy*f*.25}}
 for(let it=0;it<4;it++)for(let j=0;j<NY;j++)for(let i=0;i<NX;i++){const a=Pn[id(i,j)];if(i<NX-1)con(a,Pn[id(i+1,j)]);if(j<NY-1)con(a,Pn[id(i,j+1)])}
 const f=700,cy=H*.3,P2=Pn.map(p=>{const s=f/(f+p.z);return [W/2+(p.x-W/2)*s,cy+(p.y-cy)*s]}),Q=[];
 for(let j=0;j<NY-1;j++)for(let i=0;i<NX-1;i++){const a=Pn[id(i,j)],b=Pn[id(i+1,j)],c=Pn[id(i,j+1)],e=Pn[id(i+1,j+1)],ux=b.x-a.x,uy=b.y-a.y,uz=b.z-a.z,vx=c.x-a.x,vy=c.y-a.y,vz=c.z-a.z;let nx=uy*vz-uz*vy,ny=uz*vx-ux*vz,nz=ux*vy-uy*vx;const m=Math.hypot(nx,ny,nz)||1;nx/=m;ny/=m;nz/=m;
  const df=Math.abs(nx*L[0]+ny*L[1]+nz*L[2]),sh=Math.pow(Math.abs(nx*HV[0]+ny*HV[1]+nz*HV[2]),14),r=Math.min(255,228*(.28+.72*df)+120*sh),g=Math.min(255,203*(.28+.72*df)+110*sh),bb=Math.min(255,156*(.28+.72*df)+90*sh);
  Q.push([(a.z+b.z+c.z+e.z)/4,[id(i,j),id(i+1,j),id(i+1,j+1),id(i,j+1)],`rgb(${r|0},${g|0},${bb|0})`])}
 Q.sort((a,b)=>b[0]-a[0]);x.clearRect(0,0,W,H);x.lineJoin='round';Q.forEach(q=>{x.beginPath();q[1].forEach((k,n)=>n?x.lineTo(P2[k][0],P2[k][1]):x.moveTo(P2[k][0],P2[k][1]));x.closePath();x.fillStyle=q[2];x.strokeStyle=q[2];x.lineWidth=.7;x.fill();x.stroke()});
 const rg=x.createLinearGradient(0,oy-6,0,oy+2);rg.addColorStop(0,'#f6e4b4');rg.addColorStop(1,'#8a6a32');x.fillStyle=rg;x.fillRect(ox-26,oy-6,sp*(NX-1)+52,7);x.beginPath();x.arc(ox-28,oy-2.5,6,0,7);x.arc(ox+sp*(NX-1)+28,oy-2.5,6,0,7);x.fill()}''',
  [("NX / NY", "cloth resolution"), (".22", "breeze strength"), ("90 (px)", "pointer push radius")],
  bg="radial-gradient(ellipse at 50% 35%,#2a221a,#0a0806 70%)", tags=["canvas", "3d", "cloth", "physics"], cat="3D")

K3c("pearl-orbit", "Pearl Orbit",
    "Lustrous pearls with pink-green iridescent rims orbit a larger central pearl on tilted paths, depth-sorted so they pass in front of and behind it, tilting with the pointer.",
    r'''let SPR,RIM;function onSize(){if(SPR)return;SPR=document.createElement('canvas');SPR.width=SPR.height=128;let g=SPR.getContext('2d'),rg=g.createRadialGradient(46,40,4,64,64,64);rg.addColorStop(0,'#ffffff');rg.addColorStop(.25,'#f7f1ea');rg.addColorStop(.7,'#d8ccc2');rg.addColorStop(1,'#8f857e');g.fillStyle=rg;g.beginPath();g.arc(64,64,63,0,7);g.fill();
 RIM=document.createElement('canvas');RIM.width=RIM.height=128;g=RIM.getContext('2d');rg=g.createRadialGradient(64,64,38,64,64,64);rg.addColorStop(0,'rgba(255,200,220,0)');rg.addColorStop(.8,'rgba(255,190,215,.32)');rg.addColorStop(1,'rgba(170,230,215,.5)');g.fillStyle=rg;g.beginPath();g.arc(64,64,63,0,7);g.fill()}
const PE=[];for(let i=0;i<12;i++)PE.push({r:.55+(i%4)*.2,inc:((i*.7)%1.4)-.7,ph:i*1.9,sp:(.5+((i*37)%10)/20)*(i%2?1:-1)*.6,s:.07+((i*13)%5)*.012});
const orb=(p,a)=>{const q=[Math.cos(a)*p.r,0,Math.sin(a)*p.r],ci=Math.cos(p.inc),si=Math.sin(p.inc);return [q[0],-q[2]*si,q[2]*ci]};
function frame(t){x.clearRect(0,0,W,H);const ay=(mx/W-.5)*.8+t*.00005,ax=.35+(my/H-.5)*.5,R=Math.min(W,H)*.34,tt=t*.001*(RM?.25:1),L2=[];
 x.strokeStyle='rgba(233,215,180,.08)';x.lineWidth=1;PE.forEach(p=>{x.beginPath();for(let k=0;k<=64;k++){const pp=proj(rot(orb(p,k/64*6.2832),ay,ax),R,3);k?x.lineTo(pp[0],pp[1]):x.moveTo(pp[0],pp[1])}x.stroke()});
 PE.forEach(p=>L2.push([rot(orb(p,p.ph+tt*p.sp),ay,ax),p.s]));L2.push([[0,0,0],.26]);
 L2.sort((a,b)=>b[0][2]-a[0][2]).forEach(([q,s])=>{const pp=proj(q,R,3),r=s*R*pp[2];x.drawImage(SPR,pp[0]-r,pp[1]-r,r*2,r*2);x.drawImage(RIM,pp[0]-r,pp[1]-r,r*2,r*2)})}''',
    [("PE", "orbit radius, tilt, phase, speed and size per pearl"), ("SPR / RIM", "pre-rendered pearl and iridescent rim sprites"), (".26", "central pearl size")],
    bg="radial-gradient(ellipse at 50% 45%,#2a2228,#0a080a 72%)", tags=["canvas", "3d", "orbit", "jewellery"])

C3("lookbook-volume", "Lookbook Volume",
   "A cloth-bound lookbook with gilt title, striped page edges and marbled endpapers turns in 3D, pausing at the front to lift its cover and show the first page.",
   '<div class="sc"><div class="bk"><div class="cv"><i class="out"><small>Volume II</small><b>Lookbook</b><span>Autumn \u00b7 Winter</span></i><i class="inn"></i></div><i class="pg"><small>Contents</small><span>I. Wool</span><span>II. Silk</span><span>III. Light</span></i><i class="back"></i><i class="spn"><b>LOOKBOOK \u00b7 II</b></i><i class="edge"></i><i class="tp"></i><i class="bt"></i></div></div>',
   r'''.sc{perspective:1300px;transform:scale(var(--k,1))}.bk{position:relative;width:200px;height:270px;transform-style:preserve-3d;animation:tn 16s cubic-bezier(.45,0,.55,1) infinite}.bk>*{position:absolute;box-sizing:border-box}
.cv{inset:0;transform-style:preserve-3d;transform-origin:0 50%;transform:translateZ(20px);animation:op 16s cubic-bezier(.65,0,.35,1) infinite}.cv i{position:absolute;inset:0;backface-visibility:hidden;-webkit-backface-visibility:hidden}
.out{background:repeating-linear-gradient(45deg,#ffffff06 0 2px,#0000 2px 5px),#0c1a33;box-shadow:inset 0 0 0 10px #0c1a33,inset 0 0 0 11px #c9a96e;display:grid;place-content:center;justify-items:center;gap:8px;color:#e2c58f;text-align:center}.out small{font:500 8px system-ui;letter-spacing:.35em;text-transform:uppercase}.out b{font:italic 400 30px/1 Georgia,serif}.out span{font:400 9px Georgia,serif;letter-spacing:.2em}
.inn{transform:rotateY(180deg);background:radial-gradient(circle at 30% 30%,#c9b6d8,#0000 40%),radial-gradient(circle at 70% 70%,#d7c3a2,#0000 45%),linear-gradient(120deg,#8a7aa6,#e9dcc7 40%,#a89ac0 70%,#e2d1b2)}
.pg{left:4px;top:4px;width:194px;height:262px;transform:translateZ(19px);background:#f8f4ec;display:grid;align-content:center;gap:8px;padding:0 28px;color:#2a2016;font:400 11px Georgia,serif}.pg small{font:500 8px system-ui;letter-spacing:.3em;text-transform:uppercase;color:#8a6a32;margin-bottom:6px}
.back{inset:0;transform:rotateY(180deg) translateZ(20px);background:#0c1a33}.spn{left:-20px;top:0;width:40px;height:270px;transform:rotateY(-90deg);background:linear-gradient(90deg,#08132a,#16284a 50%,#08132a);display:grid;place-items:center}.spn b{transform:rotate(-90deg);white-space:nowrap;font:500 8px system-ui;letter-spacing:.35em;color:#e2c58f}
.edge{left:178px;top:4px;width:38px;height:262px;transform:rotateY(90deg);background:repeating-linear-gradient(90deg,#f3ede1 0 1px,#d9d0bf 1px 2px)}.tp,.bt{left:4px;width:194px;height:38px;background:repeating-linear-gradient(#f3ede1 0 1px,#d9d0bf 1px 2px)}.tp{top:-15px;transform:rotateX(90deg)}.bt{top:247px;transform:rotateX(-90deg)}
@keyframes tn{0%,28%{transform:rotateX(8deg) rotateY(-22deg)}100%{transform:rotateX(8deg) rotateY(338deg)}}@keyframes op{0%,3%{transform:translateZ(20px) rotateY(0)}11%,19%{transform:translateZ(20px) rotateY(-128deg)}26%,100%{transform:translateZ(20px) rotateY(0)}}''',
   FIT(360, 380), bg="radial-gradient(ellipse at 50% 40%,#2a2622,#0b0a09 70%)", tags=["css", "3d", "book", "fashion"],
   params=[("200 x 270 x 40", "cover size and thickness (keep face offsets in step)"), ("tn / op keyframes", "turn and cover-lift timing"), ("cover colors", "cloth, foil and endpaper")])

C3("gilded-doors", "Gilded Doors",
   "Tall panelled doors with gilt mouldings swing inward on their hinges, warm light flooding across the floor from the salon beyond, then close softly.",
   '<div class="sc"><div class="fr"><div class="rm"><p>Welcome<br><em>to the salon</em></p></div><i class="spill"></i><div class="dw l"><i class="hd"></i></div><div class="dw r"><i class="hd"></i></div></div></div>',
   r'''.sc{perspective:1000px;transform:scale(var(--k,1))}.fr{position:relative;width:260px;height:360px;transform-style:preserve-3d;box-shadow:0 0 0 14px #2a2016,0 0 0 16px #c9a96e88,0 0 0 40px #17110c}
.rm{position:absolute;inset:0;display:grid;place-items:center;background:radial-gradient(ellipse at 50% 45%,#fff2cf,#e2b86c 40%,#6b4a22 80%);text-align:center}.rm p{margin:0;font:400 26px/1.2 Georgia,serif;color:#3a2814;opacity:0;animation:tx 7s ease-in-out infinite}.rm em{font-size:15px}
.spill{position:absolute;left:-60px;right:-60px;top:100%;height:200px;background:linear-gradient(#f6d79a88,#0000);clip-path:polygon(38% 0,62% 0,100% 100%,0 100%);transform-origin:50% 0;animation:sl 7s ease-in-out infinite}
.dw{position:absolute;top:0;width:130px;height:360px;background:linear-gradient(#2e2318,#1b140d);box-shadow:inset 0 0 0 2px #c9a96e55}.dw.l{left:0;transform-origin:0 50%;animation:dl 7s cubic-bezier(.65,0,.35,1) infinite}.dw.r{right:0;transform-origin:100% 50%;animation:dr 7s cubic-bezier(.65,0,.35,1) infinite}
.dw::before,.dw::after{content:'';position:absolute;left:16px;right:16px;border:1px solid #c9a96e;box-shadow:inset 0 0 0 5px #24190f,inset 0 0 0 6px #c9a96e66}.dw::before{top:18px;height:150px}.dw::after{bottom:18px;height:150px}
.hd{position:absolute;top:174px;width:4px;height:24px;background:linear-gradient(#f1dca6,#8a6a32);border-radius:2px}.l .hd{right:10px}.r .hd{left:10px}
@keyframes dl{0%,14%{transform:rotateY(0)}40%,70%{transform:rotateY(104deg)}94%,100%{transform:rotateY(0)}}@keyframes dr{0%,14%{transform:rotateY(0)}40%,70%{transform:rotateY(-104deg)}94%,100%{transform:rotateY(0)}}
@keyframes tx{0%,30%{opacity:0;transform:translateY(8px)}46%,70%{opacity:1;transform:none}86%,100%{opacity:0}}@keyframes sl{0%,14%{transform:scaleY(.05);opacity:0}40%,70%{transform:none;opacity:1}94%,100%{transform:scaleY(.05);opacity:0}}''',
   FIT(380, 620), bg="radial-gradient(ellipse at 50% 40%,#1e1712,#080605 70%)", tags=["css", "3d", "doors", "architecture"],
   params=[("104deg", "how far the doors swing"), ("7s", "open-hold-close cycle"), ("room gradient", "the light beyond")])

K3c("gold-chain", "Gold Chain",
    "A heavy gold chain of interlocking oval links hangs in a gentle catenary and sways, rendered as shaded tubes with specular sheen that turns toward the pointer.",
    r'''const NL=9,SPC=.36,A=.25,B=.13,NS=40;const L=[-.35,-.6,-.72],lm=Math.hypot(...L);for(let i=0;i<3;i++)L[i]/=lm;const HV=[L[0],L[1],L[2]-1],hm=Math.hypot(...HV);for(let i=0;i<3;i++)HV[i]/=hm;
function frame(t){x.clearRect(0,0,W,H);const tt=t*.001*(RM?.2:1),ay=Math.sin(tt*.35)*.5+(mx/W-.5)*.9,ax=.12+(my/H-.5)*.4,R=Math.min(W,H)*.38,S2=[];
 for(let l=0;l<NL;l++){const cx=(l-(NL-1)/2)*SPC,cy=.35-.42*cx*cx,tl=Math.atan(-.84*cx),sw=Math.sin(tt*1.1+l*.5)*.14,odd=l%2,c=Math.cos(tl),s=Math.sin(tl),c2=Math.cos(sw),s2=Math.sin(sw);
  const T=(px,py,pz,tr)=>{if(odd){pz=py;py=0}const X=px*c-py*s,Y=px*s+py*c,Y2=Y*c2-pz*s2,Z2=Y*s2+pz*c2;return tr?[X+cx,Y2+cy,Z2]:[X,Y2,Z2]};
  for(let k=0;k<NS;k++){const a0=k/NS*6.2832,a1=(k+1)/NS*6.2832,am=(a0+a1)/2,p0=rot(T(Math.cos(a0)*A,Math.sin(a0)*B,0,1),ay,ax),p1=rot(T(Math.cos(a1)*A,Math.sin(a1)*B,0,1),ay,ax),n=rot(T(Math.cos(am),Math.sin(am)*1.8,0,0),ay,ax),nm=Math.hypot(...n);
   S2.push([(p0[2]+p1[2])/2,p0,p1,n.map(v=>v/nm)])}}
 S2.sort((a,b)=>b[0]-a[0]);x.lineCap='round';
 S2.forEach(([z,p0,p1,n])=>{const a=proj(p0,R,3),b=proj(p1,R,3),df=Math.max(0,n[0]*L[0]+n[1]*L[1]+n[2]*L[2]),sp=Math.pow(Math.max(0,n[0]*HV[0]+n[1]*HV[1]+n[2]*HV[2]),22),w=.05*R*a[2];
  x.strokeStyle=`rgb(${Math.min(255,212*(.25+.75*df)+255*sp)|0},${Math.min(255,168*(.25+.75*df)+235*sp)|0},${Math.min(255,92*(.25+.75*df)+190*sp)|0})`;x.lineWidth=w;x.beginPath();x.moveTo(a[0],a[1]);x.lineTo(b[0],b[1]);x.stroke();
  if(sp>.08){x.strokeStyle=`rgba(255,248,226,${Math.min(1,sp*1.4).toFixed(3)})`;x.lineWidth=w*.3;x.beginPath();x.moveTo(a[0]-w*.12,a[1]-w*.18);x.lineTo(b[0]-w*.12,b[1]-w*.18);x.stroke()}})}''',
    [("NL / SPC", "number of links and spacing"), ("A / B", "link oval radii"), (".42", "catenary sag")],
    bg="radial-gradient(circle at 50% 40%,#1f1a14,#070605 70%)", tags=["canvas", "3d", "jewellery", "metal"])


# ======================================================================== BUTTONS & HOVER
BTN("crinkled-foil-button", "Crinkled Foil Engraved Button",
    "A square-cornered call to action pressed in crinkled gold foil with engraved lettering; on hover the foil shifts and a bright sheen glides across it.",
    '<button class="fx">Discover the collection</button>',
    ".fx{font:500 13px/1 system-ui,sans-serif;letter-spacing:.28em;text-transform:uppercase;padding:21px 46px;border-radius:2px;color:#2a1e0c;background:linear-gradient(115deg,#8a6a32,#e8cf93 22%,#b38b45 38%,#f6e4b4 52%,#a17b3a 70%,#e2c586 88%,#8a6a32) 0 0/220% 100%;box-shadow:inset 0 1px 0 #fff7,inset 0 -1px 0 #0004,0 10px 30px #c9a96e2a;text-shadow:0 1px 0 #fff6;overflow:hidden;transition:background-position 1.4s cubic-bezier(.2,.8,.2,1),transform .4s,box-shadow .4s}"
    ".fx::before{content:'';position:absolute;inset:0;background:repeating-conic-gradient(from 10deg at 30% 40%,#ffffff14 0 3deg,#0000 3deg 9deg);mix-blend-mode:overlay;pointer-events:none}"
    ".fx::after{content:'';position:absolute;top:-20%;bottom:-20%;left:-40%;width:28%;background:linear-gradient(100deg,#0000,#fffbea 50%,#0000);transform:skewX(-18deg);opacity:.75;transition:left 1s cubic-bezier(.6,0,.2,1)}"
    ".fx:hover,.fx.demo{background-position:100% 0;transform:translateY(-2px);box-shadow:inset 0 1px 0 #fff7,inset 0 -1px 0 #0004,0 18px 40px #c9a96e44}.fx:hover::after,.fx.demo::after{left:120%}",
    "#0b0b0d", tags=["css", "hover", "button", "gold"],
    params=[("gradient stops", "the foil tones"), ("220% / background-position", "how far the foil shifts on hover"), ("::after", "the sheen band and its timing")])

BTN("hairline-frame-button", "Hairline Frame Draw",
    "A quiet text button whose gold hairline frame draws itself around it on hover, top and right from one corner, bottom and left from the other.",
    '<button class="fx">Book an appointment</button>',
    ".fx{background:none;color:#e9e2d3;border-radius:0;padding:21px 46px;font:500 12px/1 system-ui,sans-serif;letter-spacing:.32em;text-transform:uppercase;box-shadow:inset 0 0 0 1px #ffffff1c;transition:color .5s}"
    ".fx::before,.fx::after{content:'';position:absolute;width:0;height:0;box-sizing:border-box;border:1px solid #0000}.fx::before{top:0;left:0}.fx::after{bottom:0;right:0}"
    ".fx::before,.fx::after{transition:border-color 0s .5s,width .25s .25s,height .25s}"
    ".fx:hover,.fx.demo{color:#e2c58f}.fx:hover::before,.fx.demo::before{width:100%;height:100%;border-top-color:#c9a96e;border-right-color:#c9a96e;transition:width .25s,height .25s .25s}"
    ".fx:hover::after,.fx.demo::after{width:100%;height:100%;border-bottom-color:#c9a96e;border-left-color:#c9a96e;transition:border-color 0s .5s,width .25s .5s,height .25s .75s}",
    "#0b0b0d", tags=["css", "hover", "button", "outline"],
    params=[(".25s steps", "duration of each side of the frame"), ("#c9a96e", "hairline color"), ("inset box-shadow", "the faint resting frame")])

BTN("molten-gold-button", "Molten Gold Fill",
    "On hover, viscous molten gold wells up inside an outlined pill as gooey blobs that merge into a full fill, turning the label dark.",
    '<svg width="0" height="0" style="position:absolute"><filter id="goo"><feGaussianBlur in="SourceGraphic" stdDeviation="6"/><feColorMatrix values="1 0 0 0 0 0 1 0 0 0 0 0 1 0 0 0 0 0 22 -10"/></filter></svg><button class="fx"><span class="lq"><i></i><i></i><i></i><i></i><i></i></span><b>Reserve</b></button>',
    ".fx{background:transparent;color:#e2c58f;box-shadow:inset 0 0 0 1px #c9a96e;overflow:hidden;padding:20px 58px;font:500 13px/1 system-ui,sans-serif;letter-spacing:.3em;text-transform:uppercase}.fx b{position:relative;z-index:1;font-weight:inherit;transition:color .5s .15s}"
    ".lq{position:absolute;inset:-14px;filter:url(#goo)}.lq i{position:absolute;bottom:-70%;width:40%;aspect-ratio:1;border-radius:50%;background:linear-gradient(#f1d79c,#c19a52);transition:transform 1s cubic-bezier(.3,.7,.2,1)}"
    ".lq i:nth-child(1){left:-6%;transition-delay:.05s}.lq i:nth-child(2){left:16%;transition-delay:.18s}.lq i:nth-child(3){left:38%}.lq i:nth-child(4){left:60%;transition-delay:.12s}.lq i:nth-child(5){left:80%;transition-delay:.24s}"
    ".fx:hover .lq i,.fx.demo .lq i{transform:translateY(-150%) scale(1.7)}.fx:hover b,.fx.demo b{color:#1a1307}",
    "#0b0b0d", tags=["css", "svg-filter", "hover", "gooey"],
    params=[("stdDeviation / 22 -10", "goo blur and threshold"), ("blob delays", "stagger of the rising blobs"), ("scale(1.7)", "how full the fill gets")])

SWASH = '<svg viewBox="0 0 200 20" preserveAspectRatio="none" aria-hidden="true"><path pathLength="1" d="M2 12 C 40 4, 90 18, 130 9 S 185 6, 198 13"/></svg>'
U("swash-underline-links", "Swash Underline Links",
  "Serif navigation links whose underline is a calligraphic swash that draws itself in gold on hover and withdraws on leave.",
  '<nav>' + ''.join('<a class="sw" href="#">%s%s</a>' % (t, SWASH) for t in ("Collections", "Maison", "Journal")) + '</nav>',
  "nav{display:flex;gap:clamp(22px,6vw,52px);flex-wrap:wrap;justify-content:center}.sw{position:relative;padding:6px 0;color:#efe8da;font:400 clamp(20px,4vmin,28px)/1 Georgia,serif;text-decoration:none;transition:color .5s}"
  ".sw svg{position:absolute;left:-4%;width:108%;bottom:-12px;height:14px;overflow:visible}.sw path{fill:none;stroke:#c9a96e;stroke-width:1.4;stroke-linecap:round;vector-effect:non-scaling-stroke;stroke-dasharray:1;stroke-dashoffset:1;transition:stroke-dashoffset .8s cubic-bezier(.6,0,.2,1)}"
  ".sw:hover,.sw.demo{color:#fff}.sw:hover path,.sw.demo path{stroke-dashoffset:0}",
  r'''const Ls=[...document.querySelectorAll('.sw')];let k=0;const it=setInterval(()=>{Ls.forEach((l,i)=>l.classList.toggle('demo',i===k%Ls.length));k++},1300);addEventListener('pointermove',()=>{clearInterval(it);Ls.forEach(l=>l.classList.remove('demo'))},{once:true});''',
  tags=["css", "svg", "links", "underline"], params=[("path d", "the swash shape"), (".8s", "draw duration"), ("#c9a96e", "ink color")])

refl = ''.join('<rect x="%d" y="%d" width="%d" height="2" fill="#fff1d2" opacity="%.2f"/>' % (190 - w // 2, 272 + i * 14, w, .7 - i * .07) for i, w in enumerate([90, 70, 80, 50, 60, 30]))
U("ripple-distort-card", "Ripple Distort Hover",
  "Hovering an image card sends a liquid ripple through it: an SVG displacement swells mid-transition and settles as the picture eases into a slight zoom.",
  '<figure class="cd" id="cd"><svg viewBox="0 0 300 400"><defs><filter id="dz" x="-10%" y="-10%" width="120%" height="120%"><feTurbulence id="tb" type="fractalNoise" baseFrequency=".012 .03" numOctaves="2" seed="3"/><feDisplacementMap id="dm" in="SourceGraphic" scale="0" xChannelSelector="R" yChannelSelector="G"/></filter>'
  '<linearGradient id="sk" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#1b2440"/><stop offset=".6" stop-color="#d98f62"/><stop offset="1" stop-color="#f4d6a6"/></linearGradient><clipPath id="cl"><rect width="300" height="400"/></clipPath></defs>'
  '<g clip-path="url(#cl)"><g id="im" filter="url(#dz)"><rect x="-30" y="-30" width="360" height="300" fill="url(#sk)"/><circle cx="190" cy="230" r="34" fill="#fff1d2"/><path d="M-30 262 L60 200 L130 250 L200 215 L330 262 Z" fill="#3e3550"/><rect x="-30" y="262" width="360" height="170" fill="#15182c"/>' + refl + '</g></g></svg>'
  '<figcaption><small>N\u00ba 04</small>Couchant</figcaption></figure>',
  ".cd{margin:0;width:min(62vw,300px);position:relative;cursor:pointer}.cd svg{display:block;width:100%;height:auto;box-shadow:0 30px 60px #0008}.cd figcaption{margin-top:14px;font:italic 400 20px Georgia,serif;color:#efe6d4}.cd small{display:block;font:500 9px system-ui;font-style:normal;letter-spacing:.3em;color:#c9a96e;margin-bottom:4px}",
  RMJ + r'''const cd=document.getElementById('cd'),dm=document.getElementById('dm'),tb=document.getElementById('tb'),im=document.getElementById('im');let on=false,p=0,auto=true;
cd.addEventListener('pointerenter',()=>on=true);cd.addEventListener('pointerleave',()=>on=false);const it=setInterval(()=>{if(auto)on=!on},2300);
addEventListener('pointermove',()=>{if(auto){auto=false;clearInterval(it);on=cd.matches(':hover')}},{once:true});
(function l(t){p+=((on?1:0)-p)*.05;if(p>.001||on){const amp=RM?0:p*(1-p)*4*42+p*4;dm.setAttribute('scale',amp.toFixed(2));tb.setAttribute('baseFrequency',(.012+Math.sin(t*.0007)*.002).toFixed(4)+' '+(.03+Math.cos(t*.0009)*.006).toFixed(4))}
 im.setAttribute('transform',`translate(150 200) scale(${(1+p*.08).toFixed(4)}) translate(-150 -200)`);requestAnimationFrame(l)})(0);''',
  tags=["svg-filter", "hover", "image", "distortion"], params=[("42", "peak displacement during the transition"), ("baseFrequency", "ripple grain"), (".08", "hover zoom")])

FAC = [("rect", (40, 120, 520, 250)), ("poly", "30,122 300,40 570,122"), ("rect", (20, 370, 560, 14)), ("rect", (0, 384, 600, 16))] + [("rect", (78 + i * 92, 140, 34, 220)) for i in range(5) if i != 2] + [("door", None)] + [("rect", (66 + i * 92, 128, 58, 12)) for i in range(5) if i != 2]


def facade(render):
    out = []
    for kind, a in FAC:
        if render:
            st = 'fill="url(#st)" stroke="#a8977a" stroke-width=".6"'
        else:
            st = 'fill="none" stroke="#2a3b5c" stroke-width="1.1"'
        if kind == "rect":
            out.append('<rect x="%d" y="%d" width="%d" height="%d" %s/>' % (a + (st,)))
        elif kind == "poly":
            out.append('<polygon points="%s" %s/>' % (a, st))
        else:
            out.append('<path d="M262 370 V230 a38 38 0 0 1 76 0 V370 Z" %s/>' % ('fill="#2a1e14" stroke="#c9a96e" stroke-width="1.5"' if render else st))
    return ''.join(out)


SKY = '<defs><linearGradient id="sy" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#9fb6d6"/><stop offset="1" stop-color="#f1dcc0"/></linearGradient><linearGradient id="st" x1="0" x2="1"><stop offset="0" stop-color="#d9cbb0"/><stop offset=".5" stop-color="#f2e9d6"/><stop offset="1" stop-color="#cbbb9c"/></linearGradient><pattern id="gp" width="20" height="20" patternUnits="userSpaceOnUse"><path d="M20 0H0V20" fill="none" stroke="#2a3b5c22" stroke-width=".5"/></pattern></defs>'
U("before-after-drag", "Before & After Drag",
  "Drag the handle to compare an architect's blueprint sketch with the finished rendering of the same facade; it sways on its own until you take hold.",
  '<div class="ba" id="ba" role="slider" aria-label="Compare sketch and render" aria-valuemin="0" aria-valuemax="100"><svg viewBox="0 0 600 400" preserveAspectRatio="xMidYMid slice">' + SKY + '<rect width="600" height="400" fill="url(#sy)"/><circle cx="470" cy="90" r="30" fill="#fff4dc"/>' + facade(True) + '<rect y="384" width="600" height="16" fill="#b9aa8c"/></svg>'
  '<svg class="b" viewBox="0 0 600 400" preserveAspectRatio="xMidYMid slice">' + SKY + '<rect width="600" height="400" fill="#f4efe4"/><rect width="600" height="400" fill="url(#gp)"/>' + facade(False) + '<path d="M40 30 H560 M40 24 V36 M560 24 V36" stroke="#a87b35" stroke-width=".8"/><text x="300" y="22" text-anchor="middle" font-family="ui-monospace,monospace" font-size="10" fill="#a87b35">24 600 mm</text></svg>'
  '<div class="hd"><span>\u2039 \u203a</span></div><small class="la">Sketch</small><small class="lb">Finished</small></div>',
  ".ba{position:relative;width:min(88vw,640px);aspect-ratio:3/2;overflow:hidden;touch-action:none;cursor:ew-resize;box-shadow:0 30px 60px #0008;outline:none}.ba>svg{position:absolute;inset:0;width:100%;height:100%}.b{clip-path:inset(0 calc(100% - var(--p,50%)) 0 0)}"
  ".hd{position:absolute;top:0;bottom:0;left:var(--p,50%);width:1px;background:#f3eee4;box-shadow:0 0 12px #0006}.hd span{position:absolute;left:50%;top:50%;width:44px;height:44px;margin:-22px;border-radius:50%;background:#0b0b0dcc;border:1px solid #c9a96e;color:#e2c58f;display:grid;place-items:center;font:16px/1 Georgia,serif;letter-spacing:.2em;text-indent:.2em}"
  ".la,.lb{position:absolute;top:14px;font:500 9px system-ui;letter-spacing:.3em;text-transform:uppercase;padding:6px 10px;background:#0b0b0d99;color:#efe6d4}.la{left:14px}.lb{right:14px}",
  RMJ + r'''const ba=document.getElementById('ba');let p=50,auto=true,drag=false;ba.tabIndex=0;
function setp(v){p=Math.max(0,Math.min(100,v));ba.style.setProperty('--p',p.toFixed(2)+'%');ba.setAttribute('aria-valuenow',Math.round(p))}
function fromE(e){const r=ba.getBoundingClientRect();setp((e.clientX-r.left)/r.width*100)}
ba.addEventListener('pointerdown',e=>{auto=false;drag=true;ba.setPointerCapture(e.pointerId);fromE(e)});ba.addEventListener('pointermove',e=>{if(drag)fromE(e)});ba.addEventListener('pointerup',()=>drag=false);
addEventListener('pointermove',()=>auto=false,{once:true});ba.addEventListener('keydown',e=>{if(e.key==='ArrowLeft'){auto=false;setp(p-4)}if(e.key==='ArrowRight'){auto=false;setp(p+4)}});
(function l(t){if(auto)setp(50+32*Math.sin(t*(RM?.0003:.0009)));requestAnimationFrame(l)})(0);''',
  tags=["interactive", "compare", "drag", "architecture"], params=[("--p", "divider position in percent"), ("facade()", "Python helper that draws both versions from one shape list"), ("32 / .0009", "auto-sway range and speed")])

MN = ["Collections", "High Jewellery", "Watchmaking", "The Maison", "Boutiques"]
U("fullscreen-menu-reveal", "Fullscreen Menu Reveal",
  "A Menu toggle wipes a navy panel down over the page, serif links rising out of masks one after another while the toggle morphs into a close cross.",
  '<header class="hb"><span class="lg">Maison</span><button class="tg" id="tg" aria-expanded="false"><i></i><i></i><span>Menu</span></button></header><main class="hero"><small>Autumn 2026</small><h1>Quiet<br><em>splendour</em></h1></main>'
  '<nav class="mn"><ul>' + ''.join('<li style="--i:%d"><a href="#"><small>0%d</small><span>%s</span></a></li>' % (i, i + 1, m) for i, m in enumerate(MN)) + '</ul><aside><p>By appointment</p><p>Monday to Saturday</p></aside></nav>',
  ".hb{position:fixed;left:0;right:0;top:0;display:flex;justify-content:space-between;align-items:center;padding:22px 5vw;z-index:6;mix-blend-mode:difference;color:#f3eee4}.lg{font:400 18px Georgia,serif;letter-spacing:.2em;text-transform:uppercase}"
  ".tg{display:flex;align-items:center;gap:12px;background:none;border:0;color:inherit;cursor:pointer;font:500 11px system-ui;letter-spacing:.3em;text-transform:uppercase;padding:8px 0;position:relative}.tg i{position:absolute;left:-30px;width:20px;height:1px;background:currentColor;transition:transform .6s cubic-bezier(.77,0,.18,1)}.tg i:nth-child(1){transform:translateY(-4px)}.tg i:nth-child(2){transform:translateY(4px)}"
  ".open .tg i:nth-child(1){transform:rotate(45deg)}.open .tg i:nth-child(2){transform:rotate(-45deg)}.hero{position:fixed;inset:0;display:grid;place-content:center;justify-items:center;gap:2vmin;text-align:center;background:radial-gradient(circle at 50% 40%,#fbf3e2,#e3cfa6);color:#2a2016}.hero small{font-size:11px;letter-spacing:.4em;text-transform:uppercase}.hero h1{margin:0;font:400 12vmin/1 Georgia,serif}"
  ".mn{position:fixed;inset:0;z-index:5;background:#0c1424;color:#f3eee4;clip-path:inset(0 0 100% 0);transition:clip-path .9s cubic-bezier(.77,0,.18,1) .25s;display:grid;align-content:center;padding:0 10vw}.open .mn{clip-path:inset(0);transition-delay:0s}"
  ".mn ul{list-style:none;margin:0;padding:0}.mn li{overflow:hidden}.mn a{display:flex;align-items:baseline;gap:16px;color:inherit;text-decoration:none;padding:.6vh 0;transform:translateY(110%);transition:transform .6s cubic-bezier(.7,0,.84,0),color .4s;transition-delay:calc(var(--i)*.03s)}"
  ".open .mn a{transform:none;transition:transform .9s cubic-bezier(.2,.8,.2,1),color .4s;transition-delay:calc(.35s + var(--i)*.07s)}.mn a span{font:400 clamp(30px,8vmin,72px)/1.05 Georgia,serif}.mn a small{font:500 10px system-ui;letter-spacing:.2em;color:#c9a96e}.mn a:hover{color:#e2c58f}"
  ".mn aside{position:absolute;right:6vw;bottom:6vh;text-align:right;font-size:11px;letter-spacing:.2em;text-transform:uppercase;color:#8d867a;opacity:0;transition:opacity .4s}.open .mn aside{opacity:1;transition-delay:.9s}.mn aside p{margin:4px 0}",
  r'''const tg=document.getElementById('tg');function tgl(){const o=document.body.classList.toggle('open');tg.setAttribute('aria-expanded',o)}const au=setInterval(tgl,2900);
tg.addEventListener('click',()=>{clearInterval(au);tgl()});addEventListener('pointermove',()=>clearInterval(au),{once:true});''',
  tags=["menu", "navigation", "clip-path", "stagger"], params=[("clip-path .9s", "panel wipe timing"), (".07s", "stagger between links"), ("2900 (ms)", "auto-demo toggle interval")])


def two_pages(btn_a, btn_b):
    return ('<section class="pg on" style="--b:#f3eee4;--f:#1b1814"><small>Chapter I</small><h1>The Atelier</h1><button class="go">%s</button></section>'
            '<section class="pg" style="--b:#0c1424;--f:#e7d3a8"><small>Chapter II</small><h1>The Salon</h1><button class="go">%s</button></section>') % (btn_a, btn_b)


PGS = (".pg{position:fixed;inset:0;display:grid;place-content:center;justify-items:center;gap:3vmin;background:var(--b);color:var(--f);visibility:hidden;text-align:center}.pg.on{visibility:visible}"
       ".pg small{font-size:11px;letter-spacing:.4em;text-transform:uppercase;opacity:.7}.pg h1{margin:0;font:400 12vmin/1 Georgia,serif}.pg.on h1{animation:pin 1.1s cubic-bezier(.2,.8,.2,1) .15s both}@keyframes pin{from{opacity:0;transform:translateY(24px)}}"
       ".go{margin-top:2vmin;background:none;border:0;border-bottom:1px solid currentColor;color:inherit;font:500 11px system-ui;letter-spacing:.3em;text-transform:uppercase;padding:8px 0;cursor:pointer}")
SWAP = "const pg=[...document.querySelectorAll('.pg')];let cur=0,busy=false;function swap(){pg[cur].classList.remove('on');cur=1-cur;pg[cur].classList.add('on')}\n"
AUTOGO = "const it=setInterval(()=>go(),3400);document.querySelectorAll('.go').forEach(b=>b.addEventListener('click',e=>{e.stopPropagation();clearInterval(it);go()}));addEventListener('pointermove',()=>clearInterval(it),{once:true});"

U("curtain-page-transition", "Curtain Page Transition",
  "Clicking through to the next page raises two layered panels, navy then gold with the house name, which cover the screen, swap the page and sweep away upward.",
  two_pages("Enter the salon \u2192", "Return to the atelier \u2190") + '<div class="cv" style="background:#0c1424"></div><div class="cv" style="background:linear-gradient(#e2c58f,#b48a45)"><span>Maison</span></div>',
  PGS + ".cv{position:fixed;inset:0;transform:translateY(100%);display:grid;place-items:center;z-index:5;will-change:transform}.cv span{font:400 6vmin Georgia,serif;letter-spacing:.3em;text-transform:uppercase;color:#2a1e0c}",
  RMJ + SWAP + r'''const cv=[...document.querySelectorAll('.cv')];
function go(){if(busy)return;busy=true;if(RM){swap();busy=false;return}cv.forEach((e,k)=>{e.getAnimations().forEach(a=>a.cancel());e.animate([{transform:'translateY(100%)'},{transform:'translateY(0)',offset:.42},{transform:'translateY(0)',offset:.58},{transform:'translateY(-100%)'}],{duration:1600,delay:k*110,easing:'cubic-bezier(.77,0,.18,1)',fill:'both'})});setTimeout(swap,850);setTimeout(()=>busy=false,1800)}
''' + AUTOGO,
  tags=["page-transition", "waapi", "curtain", "navigation"], params=[("1600 / 110 (ms)", "transition length and layer offset"), (".42 / .58", "when the curtain is fully closed"), ("panel backgrounds", "colors and the house name")])

U("circle-clip-transition", "Circle Clip Transition",
  "The next page grows out of the exact point you click as an expanding circle, with a thin gold ring rippling out ahead of it.",
  two_pages("Enter the salon \u2192", "Return to the atelier \u2190") + '<i class="rg" id="rg"></i>',
  PGS + ".rg{position:fixed;left:0;top:0;width:220px;height:220px;border-radius:50%;border:1px solid #c9a96e;transform:translate(-50%,-50%) scale(0);pointer-events:none;z-index:4}",
  RMJ + SWAP.replace("let cur=0,busy=false;", "let cur=0,busy=false;const rg=document.getElementById('rg');") + r'''function go(px=innerWidth/2,py=innerHeight/2){if(busy)return;busy=true;const a=pg[cur],b=pg[1-cur],r=Math.hypot(Math.max(px,innerWidth-px),Math.max(py,innerHeight-py));b.style.zIndex=2;a.style.zIndex=1;b.classList.add('on');
 rg.style.left=px+'px';rg.style.top=py+'px';rg.animate([{transform:'translate(-50%,-50%) scale(0)',opacity:1},{transform:'translate(-50%,-50%) scale(1.4)',opacity:0}],{duration:900,easing:'cubic-bezier(.2,.8,.2,1)'});
 const an=b.animate([{clipPath:`circle(0px at ${px}px ${py}px)`},{clipPath:`circle(${r}px at ${px}px ${py}px)`}],{duration:RM?1:1100,easing:'cubic-bezier(.7,0,.2,1)'});an.onfinish=()=>{a.classList.remove('on');cur=1-cur;busy=false}}
addEventListener('click',e=>{clearInterval(it);go(e.clientX,e.clientY)});const it=setInterval(()=>go(innerWidth*(.2+Math.random()*.6),innerHeight*(.25+Math.random()*.5)),3000);addEventListener('pointermove',()=>clearInterval(it),{once:true});''',
  tags=["page-transition", "clip-path", "waapi", "click"], params=[("1100 (ms)", "reveal duration"), ("cubic-bezier(.7,0,.2,1)", "reveal easing"), ("ring", "the gold ripple ahead of the circle")])

bl = ''.join('<i></i>' for _ in range(8))
U("blinds-page-transition", "Blinds Page Transition",
  "Eight vertical blinds sweep closed from the left in a quick stagger, the page changes behind them, and they draw open again to the right.",
  two_pages("Enter the salon \u2192", "Return to the atelier \u2190") + '<div class="bl">' + bl + '</div>',
  PGS + ".bl{position:fixed;inset:0;display:grid;grid-template-columns:repeat(8,1fr);z-index:5;pointer-events:none}.bl i{background:linear-gradient(#d9bd84,#a88443);transform:scaleX(0);transform-origin:0 50%;box-shadow:1px 0 0 #0001}",
  RMJ + SWAP + r'''const S2=[...document.querySelectorAll('.bl i')];
function go(){if(busy)return;busy=true;if(RM){swap();busy=false;return}S2.forEach((s,i)=>{s.getAnimations().forEach(a=>a.cancel());s.animate([{transform:'scaleX(0)',transformOrigin:'0 50%'},{transform:'scaleX(1)',transformOrigin:'0 50%',offset:.35},{transform:'scaleX(1)',transformOrigin:'100% 50%',offset:.65},{transform:'scaleX(0)',transformOrigin:'100% 50%'}],{duration:1600,delay:i*40,easing:'cubic-bezier(.77,0,.18,1)',fill:'both'})});setTimeout(swap,940);setTimeout(()=>busy=false,2000)}
''' + AUTOGO,
  tags=["page-transition", "waapi", "stagger", "blinds"], params=[("8 blinds", "columns in .bl"), ("40 (ms)", "stagger; keep the closed window overlapping"), ("blind gradient", "color of the slats")])

U("split-screen-transition", "Split Screen Transition",
  "Two half-screen panels slide in from opposite ends, one from above and one from below, meet in the middle with the house name split across them, then carry on out.",
  two_pages("Enter the salon \u2192", "Return to the atelier \u2190") + '<div class="sp l"><span>Mai</span></div><div class="sp r"><span>son</span></div>',
  PGS + ".sp{position:fixed;top:0;bottom:0;width:50%;z-index:5;display:flex;align-items:center;overflow:hidden;will-change:transform}.sp.l{left:0;background:#1b1814;transform:translateY(-100%);justify-content:flex-end}.sp.r{right:0;background:#c9a96e;transform:translateY(100%);justify-content:flex-start}"
  ".sp span{font:400 7vmin Georgia,serif;letter-spacing:.2em;text-transform:uppercase}.sp.l span{color:#c9a96e;padding-right:.1em}.sp.r span{color:#1b1814}",
  RMJ + SWAP + r'''const L2=document.querySelector('.sp.l'),R2=document.querySelector('.sp.r');
function go(){if(busy)return;busy=true;if(RM){swap();busy=false;return}[[L2,-1],[R2,1]].forEach(([e,s])=>{e.getAnimations().forEach(a=>a.cancel());e.animate([{transform:`translateY(${s*100}%)`},{transform:'translateY(0)',offset:.4},{transform:'translateY(0)',offset:.6},{transform:`translateY(${-s*100}%)`}],{duration:1700,easing:'cubic-bezier(.77,0,.18,1)',fill:'both'})});setTimeout(swap,850);setTimeout(()=>busy=false,1800)}
''' + AUTOGO,
  tags=["page-transition", "waapi", "split", "navigation"], params=[("1700 (ms)", "transition length"), (".4 / .6", "how long the panels meet"), ("Mai / son", "the word split across the seam")])

U("rotating-seal-button", "Rotating Seal Button",
  "A circular seal of engraved lettering slowly turns around an arrow; on hover it spins faster, the centre fills with gold and the whole badge leans magnetically toward the pointer.",
  '<a class="seal" href="#" id="sl" aria-label="Book a private viewing"><svg viewBox="0 0 200 200" aria-hidden="true"><defs><path id="cpth" d="M100,100 m-74,0 a74,74 0 1,1 148,0 a74,74 0 1,1 -148,0"/></defs><circle cx="100" cy="100" r="96" fill="none" stroke="#c9a96e33"/><g id="rg"><text font-size="12.5" fill="#e2c58f" font-family="system-ui,sans-serif" letter-spacing="3"><textPath href="#cpth" textLength="458" lengthAdjust="spacing">BOOK A PRIVATE VIEWING \u00b7 BOOK A PRIVATE VIEWING \u00b7</textPath></text></g></svg><span class="ct"><svg viewBox="0 0 24 24"><path d="M6 18L18 6M9 6h9v9"/></svg></span></a>',
  ".seal{position:relative;display:block;width:200px;height:200px;border-radius:50%;will-change:transform}.seal>svg{position:absolute;inset:0;width:100%;height:100%}.ct{position:absolute;left:50%;top:50%;width:84px;height:84px;margin:-42px;border-radius:50%;box-shadow:inset 0 0 0 1px #c9a96e;display:grid;place-items:center;transition:background .5s,transform .6s cubic-bezier(.2,.8,.2,1)}"
  ".ct svg{width:26px;fill:none;stroke:#e2c58f;stroke-width:1.4;transition:transform .6s cubic-bezier(.2,.8,.2,1),stroke .5s}.seal:hover .ct,.seal.demo .ct{background:#c9a96e;transform:scale(1.06)}.seal:hover .ct svg,.seal.demo .ct svg{stroke:#14100a;transform:rotate(45deg)}",
  RMJ + r'''const sl=document.getElementById('sl'),rg=document.getElementById('rg');let a=0,v=.35,tx=0,ty=0,cx=0,cy=0;
const it=setInterval(()=>sl.classList.toggle('demo'),1900);addEventListener('pointermove',e=>{clearInterval(it);sl.classList.remove('demo');const r=sl.getBoundingClientRect(),dx=e.clientX-(r.left+r.width/2-cx),dy=e.clientY-(r.top+r.height/2-cy),d=Math.hypot(dx,dy);if(d<180){tx=dx*.22;ty=dy*.22}else{tx=0;ty=0}});
(function l(){const hv=sl.matches(':hover')||sl.classList.contains('demo');v+=((hv?2.4:.35)-v)*.05;a=(a+v*(RM?.2:1))%360;rg.setAttribute('transform',`rotate(${a.toFixed(2)} 100 100)`);cx+=(tx-cx)*.12;cy+=(ty-cy)*.12;sl.style.transform=`translate(${cx.toFixed(2)}px,${cy.toFixed(2)}px)`;requestAnimationFrame(l)})();''',
  tags=["svg", "textpath", "magnetic", "button"], params=[(".35 / 2.4", "resting and hover spin speed (deg per frame)"), (".22 / 180px", "magnetic pull and its reach"), ("textPath", "the engraved phrase")])

BTN("letterpress-button", "Letterpress Button",
    "An ivory paper button with debossed lettering that lifts gently on hover, the ink warming to gold, and sinks into the sheet when pressed.",
    '<button class="fx">Request an appointment</button>',
    ".fx{font:500 13px/1 system-ui,sans-serif;letter-spacing:.3em;text-transform:uppercase;padding:22px 48px;border-radius:3px;color:#b5a991;background:linear-gradient(#f7f2e8,#ece4d4);text-shadow:0 1px 0 #fff,0 -1px 0 #0000002e;box-shadow:inset 0 1px 0 #fff,0 1px 2px #0002,0 10px 24px -12px #5a4a2a55;transition:color .5s,box-shadow .4s,transform .4s cubic-bezier(.2,.8,.2,1)}"
    ".fx::after{content:'';position:absolute;inset:6px;border:1px solid #c9a96e40;border-radius:2px;pointer-events:none}.fx:hover,.fx.demo{color:#a07d3e;transform:translateY(-2px);box-shadow:inset 0 1px 0 #fff,0 2px 4px #0002,0 22px 34px -14px #5a4a2a66}"
    ".fx:active{transform:translateY(1px);box-shadow:inset 0 2px 5px #0002,inset 0 -1px 0 #fff}",
    "repeating-linear-gradient(0deg,#0000 0 2px,#00000006 2px 3px),#ece5d8", "#1b1814", tags=["css", "hover", "button", "paper"],
    params=[("text-shadow pair", "the deboss illusion"), ("::after", "the fine gold border"), (":active", "the pressed state")])

TL = [("Nocturne", "Watches"), ("Rivi\u00e8re", "Jewellery"), ("Atrium", "Architecture"), ("Ambre", "Fragrance"), ("Lumen", "Lighting"), ("Marbre", "Objects")]
U("focus-collection-grid", "Focus Collection Grid",
  "Hovering one tile of a collection grid dims and desaturates its siblings, while the focused plate zooms softly and its caption slides up from below.",
  '<div class="g" id="g">' + ''.join('<figure class="t"><div style="background:%s"></div><figcaption><small>%s</small>%s</figcaption></figure>' % (ART[(i * 3 + 2) % 8], b, a) for i, (a, b) in enumerate(TL)) + '</div>',
  ".g{display:grid;grid-template-columns:repeat(3,1fr);gap:14px;width:min(86vw,720px)}.t{position:relative;margin:0;aspect-ratio:4/5;overflow:hidden;cursor:pointer;transition:filter .6s,transform .7s cubic-bezier(.2,.8,.2,1)}.t>div{position:absolute;inset:0;transition:transform 1.1s cubic-bezier(.2,.8,.2,1)}"
  ".t::after{content:'';position:absolute;inset:0;background:linear-gradient(#0000 45%,#000b);opacity:0;transition:opacity .6s}.t figcaption{position:absolute;left:12px;right:12px;bottom:12px;z-index:1;color:#f3eee4;font:400 clamp(13px,2.4vmin,18px) Georgia,serif;transform:translateY(140%);transition:transform .7s cubic-bezier(.2,.8,.2,1)}.t small{display:block;font:500 8px system-ui;letter-spacing:.3em;text-transform:uppercase;color:#e2c58f;margin-bottom:4px}"
  ".g:is(:hover,.h) .t:not(:hover,.f){filter:grayscale(.7) brightness(.5);transform:scale(.97)}.t:is(:hover,.f)>div{transform:scale(1.08)}.t:is(:hover,.f) figcaption{transform:none}.t:is(:hover,.f)::after{opacity:1}",
  r'''const g=document.getElementById('g'),T=[...g.children];let k=0;const it=setInterval(()=>{g.classList.add('h');T.forEach((t,i)=>t.classList.toggle('f',i===k%T.length));k++},1500);
addEventListener('pointermove',()=>{clearInterval(it);g.classList.remove('h');T.forEach(t=>t.classList.remove('f'))},{once:true});''',
  tags=["css", "hover", "grid", "gallery"], params=[("grayscale(.7) brightness(.5)", "how far siblings recede"), ("scale(1.08)", "focused plate zoom"), ("1500 (ms)", "auto-demo focus interval")])


# ---------------------------------------------------------------- finalize tokens
for _f in FX[_START:]:
    _f["code"] = _f["code"].replace("@SERIF@", SERIF)
