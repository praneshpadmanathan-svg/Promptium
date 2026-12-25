FX = []
def fx(slug, name, cat, summary, tags, params, code):
    FX.append(dict(slug=slug, name=name, cat=cat, summary=summary, tags=tags, params=params, code=code.strip()+"\n"))

BASE = "html,body{margin:0;height:100%;overflow:hidden;background:#000}"

fx("aurora", "Aurora", "Backgrounds",
 "Soft, slow-moving blurred color fields, like northern lights behind glass.",
 ["gradient","ambient","css-only","hero"],
 [("--c1/--c2/--c3","blob colors"),("animation duration","drift speed (default 18s)"),("filter: blur()","softness")],
r'''
<div class="aurora"><span></span><span></span><span></span></div>
<style>
html,body{margin:0;height:100%;overflow:hidden;background:#05060a}
.aurora{position:fixed;inset:0;filter:blur(60px) saturate(140%);--c1:#2e7bff;--c2:#00e0b8;--c3:#a24bff}
.aurora span{position:absolute;width:60vmax;height:60vmax;border-radius:50%;opacity:.55;mix-blend-mode:screen;animation:drift 18s ease-in-out infinite alternate}
.aurora span:nth-child(1){background:var(--c1);left:-20%;top:-30%}
.aurora span:nth-child(2){background:var(--c2);right:-25%;top:-10%;animation-duration:22s;animation-delay:-6s}
.aurora span:nth-child(3){background:var(--c3);left:10%;bottom:-40%;animation-duration:26s;animation-delay:-12s}
@keyframes drift{0%{transform:translate(0,0) scale(1)}50%{transform:translate(12vw,8vh) scale(1.15)}100%{transform:translate(-8vw,14vh) scale(.9)}}
@media (prefers-reduced-motion:reduce){.aurora span{animation:none}}
</style>
''')

fx("starfield-warp", "Starfield Warp", "Backgrounds",
 "Stars streak toward the viewer from a vanishing point. Speeds up while the pointer is held down.",
 ["canvas","space","particles","hero"],
 [("COUNT","number of stars (default 600)"),("SPEED","base speed"),("hold pointer","boost to warp speed")],
r'''
<canvas id="c"></canvas>
<style>html,body{margin:0;height:100%;overflow:hidden;background:#000}canvas{display:block;width:100vw;height:100vh}</style>
<script>
const c=document.getElementById('c'),x=c.getContext('2d');let w,h,stars=[],speed=2,target=2;const COUNT=600;
function size(){w=c.width=innerWidth*Math.min(devicePixelRatio||1,2);h=c.height=innerHeight*Math.min(devicePixelRatio||1,2)}
addEventListener('resize',size);size();
for(let i=0;i<COUNT;i++)stars.push({x:(Math.random()-.5)*w,y:(Math.random()-.5)*h,z:Math.random()*w});
addEventListener('pointerdown',()=>target=24);addEventListener('pointerup',()=>target=2);
(function loop(){speed+=(target-speed)*.05;x.fillStyle='rgba(0,0,0,.35)';x.fillRect(0,0,w,h);
 for(const s of stars){const pz=s.z;s.z-=speed*devicePixelRatio;if(s.z<1){s.z=w;s.x=(Math.random()-.5)*w;s.y=(Math.random()-.5)*h;continue}
  const k=128/s.z,pk=128/pz,sx=s.x*k+w/2,sy=s.y*k+h/2,px=s.x*pk+w/2,py=s.y*pk+h/2;
  x.strokeStyle=`rgba(255,255,255,${Math.min(1,1.2-s.z/w)})`;x.lineWidth=Math.max(.5,2-s.z/w*2)*devicePixelRatio;
  x.beginPath();x.moveTo(px,py);x.lineTo(sx,sy);x.stroke()}
 requestAnimationFrame(loop)})();
</script>
''')

fx("dot-wave", "Dot Grid Wave", "Backgrounds",
 "A calm field of dots that ripples like water, with a bulge that follows the pointer.",
 ["canvas","grid","interactive","minimal"],
 [("GAP","spacing between dots in px"),("AMP","wave height"),("COLOR","dot color")],
r'''
<canvas id="c"></canvas>
<style>html,body{margin:0;height:100%;overflow:hidden;background:#0a0a0c}canvas{display:block;width:100vw;height:100vh}</style>
<script>
const c=document.getElementById('c'),x=c.getContext('2d'),d=Math.min(devicePixelRatio,2);let w,h,mx=-1e4,my=-1e4,auto=true;
const GAP=22,AMP=6,COLOR='255,255,255';
function size(){w=c.width=innerWidth*d;h=c.height=innerHeight*d}addEventListener('resize',size);size();
addEventListener('pointermove',e=>{auto=false;mx=e.clientX*d;my=e.clientY*d});
(function loop(t){t/=1000;x.clearRect(0,0,w,h);
 if(auto){mx=w/2+Math.cos(t*.7)*w*.3;my=h/2+Math.sin(t*1.1)*h*.3}
 const g=GAP*d;for(let gx=g/2;gx<w;gx+=g)for(let gy=g/2;gy<h;gy+=g){
  const dist=Math.hypot(gx-mx,gy-my),near=Math.max(0,1-dist/(160*d));
  const wave=Math.sin(gx*.012/d+t*1.6)*Math.cos(gy*.014/d+t*1.2);
  const r=(1.1+wave*.5+near*2.4)*d,yy=gy+wave*AMP*d-near*10*d;
  x.fillStyle=`rgba(${COLOR},${.25+wave*.15+near*.7})`;x.beginPath();x.arc(gx,yy,r,0,7);x.fill()}
 requestAnimationFrame(loop)})(0);
</script>
''')

fx("constellation", "Constellation", "Backgrounds",
 "Drifting points that link with hairlines when close, and reach toward the pointer.",
 ["canvas","particles","network","tech"],
 [("N","number of points"),("LINK","link distance in px"),("COLOR","line and dot color")],
r'''
<canvas id="c"></canvas>
<style>html,body{margin:0;height:100%;overflow:hidden;background:#06070b}canvas{display:block;width:100vw;height:100vh}</style>
<script>
const c=document.getElementById('c'),x=c.getContext('2d'),d=Math.min(devicePixelRatio,2);let w,h,p=[],m={x:-1e4,y:-1e4};
const LINK=120,COLOR='140,180,255';
function size(){w=c.width=innerWidth*d;h=c.height=innerHeight*d;const N=Math.min(140,Math.floor(innerWidth*innerHeight/9000));
 p=Array.from({length:N},()=>({x:Math.random()*w,y:Math.random()*h,vx:(Math.random()-.5)*.4*d,vy:(Math.random()-.5)*.4*d}))}
addEventListener('resize',size);size();addEventListener('pointermove',e=>{m.x=e.clientX*d;m.y=e.clientY*d});addEventListener('pointerleave',()=>m.x=-1e4);
(function loop(){x.clearRect(0,0,w,h);const L=LINK*d;
 for(const a of p){a.x+=a.vx;a.y+=a.vy;if(a.x<0||a.x>w)a.vx*=-1;if(a.y<0||a.y>h)a.vy*=-1}
 const all=p.concat([m]);
 for(let i=0;i<p.length;i++)for(let j=i+1;j<all.length;j++){const a=p[i],b=all[j],dd=Math.hypot(a.x-b.x,a.y-b.y);
  if(dd<L){x.strokeStyle=`rgba(${COLOR},${(1-dd/L)*.6})`;x.lineWidth=d*.8;x.beginPath();x.moveTo(a.x,a.y);x.lineTo(b.x,b.y);x.stroke()}}
 x.fillStyle=`rgb(${COLOR})`;for(const a of p){x.beginPath();x.arc(a.x,a.y,1.6*d,0,7);x.fill()}
 requestAnimationFrame(loop)})();
</script>
''')

fx("liquid-shader", "Liquid Gradient", "Backgrounds",
 "A WebGL shader of slowly folding liquid color. Smooth on any screen size, one draw call.",
 ["webgl","shader","gradient","hero"],
 [("speed (u_t multiplier)","flow speed"),("palette vec3s","the three colors mixed in the shader")],
r'''
<canvas id="c"></canvas>
<style>html,body{margin:0;height:100%;overflow:hidden;background:#000}canvas{display:block;width:100vw;height:100vh}</style>
<script>
const c=document.getElementById('c'),g=c.getContext('webgl');
const vs=`attribute vec2 p;void main(){gl_Position=vec4(p,0,1);}`;
const fs=`precision highp float;uniform vec2 r;uniform float t;
void main(){vec2 uv=(gl_FragCoord.xy*2.-r)/min(r.x,r.y);float T=t*.15;
for(float i=1.;i<6.;i++){uv.x+=.6/i*cos(i*2.5*uv.y+T);uv.y+=.6/i*cos(i*1.5*uv.x+T*1.3);}
vec3 a=vec3(.05,.1,.35),b=vec3(.1,.7,.9),cc=vec3(.85,.3,.9);
float k=.5+.5*sin(uv.x+uv.y);vec3 col=mix(mix(a,b,k),cc,.5+.5*cos(uv.y*1.3-T));
gl_FragColor=vec4(col*(.75+.25*k),1.);}`;
function sh(t,s){const o=g.createShader(t);g.shaderSource(o,s);g.compileShader(o);return o}
const pr=g.createProgram();g.attachShader(pr,sh(g.VERTEX_SHADER,vs));g.attachShader(pr,sh(g.FRAGMENT_SHADER,fs));g.linkProgram(pr);g.useProgram(pr);
g.bindBuffer(g.ARRAY_BUFFER,g.createBuffer());g.bufferData(g.ARRAY_BUFFER,new Float32Array([-1,-1,3,-1,-1,3]),g.STATIC_DRAW);
const l=g.getAttribLocation(pr,'p');g.enableVertexAttribArray(l);g.vertexAttribPointer(l,2,g.FLOAT,false,0,0);
const ur=g.getUniformLocation(pr,'r'),ut=g.getUniformLocation(pr,'t');
function size(){c.width=innerWidth*Math.min(devicePixelRatio||1,2);c.height=innerHeight*Math.min(devicePixelRatio||1,2);g.viewport(0,0,c.width,c.height)}addEventListener('resize',size);size();
(function loop(ms){g.uniform2f(ur,c.width,c.height);g.uniform1f(ut,ms/1000);g.drawArrays(g.TRIANGLES,0,3);requestAnimationFrame(loop)})(0);
</script>
''')

fx("retro-grid", "Horizon Grid", "Backgrounds",
 "An endless perspective grid rolling toward a glowing horizon. Pure CSS.",
 ["css-only","3d","synthwave","grid"],
 [("--line","grid line color"),("background-size","cell size"),("animation duration","scroll speed")],
r'''
<div class="sky"></div><div class="floor"></div>
<style>
html,body{margin:0;height:100%;overflow:hidden;background:#07030f;perspective:320px}
.sky{position:fixed;inset:0 0 50% 0;background:radial-gradient(ellipse at 50% 100%,#ff3d9a55,transparent 60%)}
.floor{--line:#ff4fd8;position:fixed;left:-50%;right:-50%;top:50%;height:120%;transform-origin:top;transform:rotateX(75deg);
background-image:linear-gradient(var(--line) 1px,transparent 1px),linear-gradient(90deg,var(--line) 1px,transparent 1px);
background-size:48px 48px;animation:roll 1.4s linear infinite;
-webkit-mask-image:linear-gradient(to bottom,transparent,#000 30%);mask-image:linear-gradient(to bottom,transparent,#000 30%)}
@keyframes roll{to{background-position:0 48px}}
@media (prefers-reduced-motion:reduce){.floor{animation:none}}
</style>
''')

fx("code-rain", "Code Rain", "Backgrounds",
 "Columns of falling glyphs with bright leading characters and long fading tails.",
 ["canvas","text","cyber","loop"],
 [("SIZE","glyph size in px"),("GLYPHS","characters used"),("COLOR","rain color")],
r'''
<canvas id="c"></canvas>
<style>html,body{margin:0;height:100%;overflow:hidden;background:#000}canvas{display:block;width:100vw;height:100vh}</style>
<script>
const c=document.getElementById('c'),x=c.getContext('2d'),d=Math.min(devicePixelRatio,2);let w,h,cols,drops;
const SIZE=16,GLYPHS='アカサタナハマヤラワ0123456789ABCDEF',COLOR='0,255,170';
function size(){w=c.width=innerWidth*d;h=c.height=innerHeight*d;cols=Math.ceil(w/(SIZE*d));drops=Array.from({length:cols},()=>Math.random()*-50)}
addEventListener('resize',size);size();
let last=0;(function loop(t){if(t-last>45){last=t;x.fillStyle='rgba(0,0,0,.08)';x.fillRect(0,0,w,h);x.font=`${SIZE*d}px ui-monospace,monospace`;
 for(let i=0;i<cols;i++){const ch=GLYPHS[Math.random()*GLYPHS.length|0],y=drops[i]*SIZE*d;
  x.fillStyle='#e8fff6';x.fillText(ch,i*SIZE*d,y);x.fillStyle=`rgba(${COLOR},.9)`;x.fillText(GLYPHS[Math.random()*GLYPHS.length|0],i*SIZE*d,y-SIZE*d);
  if(y>h&&Math.random()>.975)drops[i]=0;drops[i]++}}
 requestAnimationFrame(loop)})(0);
</script>
''')

fx("bokeh", "Bokeh Lights", "Backgrounds",
 "Out-of-focus circles of warm light floating upward, like a city at night through a lens.",
 ["canvas","ambient","warm","particles"],
 [("N","number of lights"),("HUES","array of hue values"),("rise speed","vy range")],
r'''
<canvas id="c"></canvas>
<style>html,body{margin:0;height:100%;overflow:hidden;background:#0b0705}canvas{display:block;width:100vw;height:100vh}</style>
<script>
const c=document.getElementById('c'),x=c.getContext('2d'),d=Math.min(devicePixelRatio,2);let w,h,b=[];const N=40,HUES=[28,40,12,200];
function mk(y){const r=(10+Math.random()*50)*d;return{x:Math.random()*w,y:y??h+r,r,vy:(.15+Math.random()*.4)*d,hue:HUES[Math.random()*HUES.length|0],a:.08+Math.random()*.25,ph:Math.random()*6}}
function size(){w=c.width=innerWidth*d;h=c.height=innerHeight*d;b=Array.from({length:N},()=>mk(Math.random()*h))}addEventListener('resize',size);size();
(function loop(t){x.clearRect(0,0,w,h);x.globalCompositeOperation='lighter';
 for(const o of b){o.y-=o.vy;o.x+=Math.sin(t/2000+o.ph)*.2*d;if(o.y<-o.r)Object.assign(o,mk());
  const g=x.createRadialGradient(o.x,o.y,0,o.x,o.y,o.r);g.addColorStop(0,`hsla(${o.hue},90%,65%,${o.a})`);g.addColorStop(.7,`hsla(${o.hue},90%,60%,${o.a*.8})`);g.addColorStop(1,'transparent');
  x.fillStyle=g;x.beginPath();x.arc(o.x,o.y,o.r,0,7);x.fill()}
 x.globalCompositeOperation='source-over';requestAnimationFrame(loop)})(0);
</script>
''')

fx("film-grain", "Film Grain", "Backgrounds",
 "A subtle animated noise overlay that makes flat colors and gradients feel photographic.",
 ["overlay","texture","canvas","subtle"],
 [("OPACITY","grain strength (default .08)"),("FPS","grain refresh rate")],
r'''
<div class="scene"><h1>Grain</h1></div><canvas id="grain"></canvas>
<style>
html,body{margin:0;height:100%;overflow:hidden}
.scene{position:fixed;inset:0;display:grid;place-items:center;background:radial-gradient(circle at 30% 20%,#ff8a5c,#6a2cff 60%,#120a2a);color:#fff;font:600 12vmin/1 -apple-system,system-ui,sans-serif;letter-spacing:-.04em}
#grain{position:fixed;inset:0;width:100%;height:100%;pointer-events:none;opacity:.08;mix-blend-mode:overlay}
</style>
<script>
const c=document.getElementById('grain'),x=c.getContext('2d');c.width=256;c.height=256;const FPS=24;let last=0;
const img=x.createImageData(256,256);
(function loop(t){if(t-last>1000/FPS){last=t;const a=img.data;for(let i=0;i<a.length;i+=4){const v=Math.random()*255;a[i]=a[i+1]=a[i+2]=v;a[i+3]=255}x.putImageData(img,0,0)}requestAnimationFrame(loop)})(0);
</script>
''')
