from fx1 import fx

# A compact particle engine; each effect is a distinct behavior function.
def particles(bg, n, spawn, update, draw, extra="", fade=None):
    clear = f"x.fillStyle='{fade}';x.fillRect(0,0,w,h);" if fade else "x.clearRect(0,0,w,h);"
    return r'''
<canvas id="c"></canvas>
<style>html,body{margin:0;height:100%;overflow:hidden;background:''' + bg + r'''}canvas{display:block;width:100vw;height:100vh}</style>
<script>
const c=document.getElementById('c'),x=c.getContext('2d'),d=Math.min(devicePixelRatio,2),R=Math.random;let w,h,P=[],m={x:-1e4,y:-1e4,down:false},T=0;
const N=''' + str(n) + r''';
function spawn(p){''' + spawn + r'''}
function size(){w=c.width=innerWidth*d;h=c.height=innerHeight*d;P=Array.from({length:N},()=>{const p={};spawn(p);p.init=true;return p})}
addEventListener('resize',size);size();
addEventListener('pointermove',e=>{m.x=e.clientX*d;m.y=e.clientY*d});addEventListener('pointerleave',()=>{m.x=m.y=-1e4});
addEventListener('pointerdown',()=>m.down=true);addEventListener('pointerup',()=>m.down=false);
''' + extra + r'''
(function loop(ms){T=ms/1000;''' + clear + r'''
 for(const p of P){''' + update + r'''}
 for(const p of P){''' + draw + r'''}
 requestAnimationFrame(loop)})(0);
</script>
'''

PP = [("N","particle count"),("spawn()","starting position, speed and look of each particle"),("loop body","the motion rules")]
dot = "x.fillStyle=p.c;x.globalAlpha=p.a??1;x.beginPath();x.arc(p.x,p.y,p.r,0,7);x.fill();x.globalAlpha=1;"

L = [
("snowfall","Snowfall","Gentle snow drifting down at different depths, swaying in a light breeze.",["winter","calm"],"#0b1220",220,
 "p.x=R()*w;p.y=p.init?-10:R()*h;p.z=.3+R()*.7;p.r=(1+p.z*2.5)*d;p.c='#fff';p.a=.4+p.z*.6;p.ph=R()*6;",
 "p.y+=p.z*1.2*d;p.x+=Math.sin(T+p.ph)*.4*d*p.z;if(p.y>h+5)spawn(p);",dot),
("rain","Rainfall","Thin streaks of rain at a slight angle, with tiny splashes at the bottom.",["weather","moody"],"#0c1016",260,
 "p.x=R()*w*1.2;p.y=p.init?-20:R()*h;p.v=(9+R()*7)*d;p.l=(10+R()*14)*d;",
 "p.y+=p.v;p.x-=p.v*.15;if(p.y>h){spawn(p)}",
 "x.strokeStyle='rgba(170,190,220,.45)';x.lineWidth=d;x.beginPath();x.moveTo(p.x,p.y);x.lineTo(p.x+p.l*.15,p.y-p.l);x.stroke();"),
("fireflies","Fireflies","Warm points of light wandering and blinking in the dark.",["nature","glow"],"#050805",60,
 "p.x=R()*w;p.y=R()*h;p.a=0;p.ph=R()*6;p.s=.5+R();p.r=2*d;p.c='#e6ff7a';",
 "p.x+=Math.cos(T*p.s+p.ph)*.5*d;p.y+=Math.sin(T*p.s*.8+p.ph*2)*.5*d;p.a=Math.max(0,Math.sin(T*p.s*1.5+p.ph));",
 "x.shadowBlur=15*d;x.shadowColor='#d4ff4a';"+dot+"x.shadowBlur=0;"),
("confetti","Confetti","Colorful paper pieces tumbling and spinning as they fall.",["celebration","playful"],"#fff",160,
 "p.x=R()*w;p.y=p.init?-20:R()*h;p.vx=(R()-.5)*2*d;p.vy=(1+R()*2)*d;p.rot=R()*6;p.vr=(R()-.5)*.2;p.s=(5+R()*6)*d;p.c=['#ff375f','#ffd60a','#30d158','#0a84ff','#bf5af2'][R()*5|0];",
 "p.x+=p.vx+Math.sin(T*2+p.rot)*.5*d;p.y+=p.vy;p.rot+=p.vr;if(p.y>h+20)spawn(p);",
 "x.save();x.translate(p.x,p.y);x.rotate(p.rot);x.scale(1,Math.cos(p.rot*2));x.fillStyle=p.c;x.fillRect(-p.s/2,-p.s/4,p.s,p.s/2);x.restore();"),
("bubbles","Bubbles","Clear soap bubbles rising and wobbling, with a soft highlight.",["water","playful"],"#0a2a43",50,
 "p.r=(6+R()*26)*d;p.x=R()*w;p.y=p.init?h+p.r:R()*h;p.v=(.4+R())*d;p.ph=R()*6;",
 "p.y-=p.v;p.x+=Math.sin(T*1.5+p.ph)*.6*d;if(p.y<-p.r)spawn(p);",
 "x.strokeStyle='rgba(200,235,255,.6)';x.lineWidth=d;x.beginPath();x.arc(p.x,p.y,p.r,0,7);x.stroke();x.fillStyle='rgba(255,255,255,.5)';x.beginPath();x.arc(p.x-p.r*.35,p.y-p.r*.35,p.r*.2,0,7);x.fill();"),
("embers","Embers","Glowing sparks rising from a fire, cooling from yellow to red as they climb.",["warm","fire"],"#0a0503",180,
 "p.x=w/2+(R()-.5)*w*.6;p.y=p.init?h+5:R()*h;p.vx=(R()-.5)*.6*d;p.vy=-(1+R()*2)*d;p.life=p.init?1:R();p.r=(1+R()*2)*d;",
 "p.x+=p.vx+Math.sin(T*3+p.y*.01)*.3*d;p.y+=p.vy;p.life-=.004;if(p.life<=0||p.y<0)spawn(p),p.life=1;p.c=`hsl(${20+p.life*35},100%,${50+p.life*20}%)`;p.a=p.life;",
 "x.shadowBlur=10*d;x.shadowColor=p.c;"+dot+"x.shadowBlur=0;"),
("leaves","Falling Leaves","Autumn leaves fluttering down, flipping as they catch the air.",["autumn","nature"],"#f6efe6",40,
 "p.x=R()*w;p.y=p.init?-30:R()*h;p.s=(8+R()*10)*d;p.rot=R()*6;p.ph=R()*6;p.c=['#d9480f','#f08c00','#c92a2a','#e67700'][R()*4|0];",
 "p.y+=(1+Math.sin(T+p.ph)*.5)*d;p.x+=Math.sin(T*1.2+p.ph)*1.2*d;p.rot+=.02;if(p.y>h+30)spawn(p);",
 "x.save();x.translate(p.x,p.y);x.rotate(p.rot);x.scale(1,Math.sin(T*2+p.ph));x.fillStyle=p.c;x.beginPath();x.ellipse(0,0,p.s,p.s*.45,0,0,7);x.fill();x.restore();"),
("galaxy","Galaxy Swirl","Thousands of stars orbiting a bright core in spiral arms.",["space","orbit"],"#000",1400,
 "const arm=R()*3|0;p.rr=Math.pow(R(),.6);p.a0=arm*2.094+p.rr*5+(R()-.5)*.6;p.c=`hsl(${210+p.rr*120},90%,${85-p.rr*35}%)`;p.r=(R()*1.2+.3)*d;p.a=.8;",
 "p.ang=p.a0+T*(.3/(p.rr+.15));const s=Math.min(w,h)*.48;p.x=w/2+Math.cos(p.ang)*p.rr*s;p.y=h/2+Math.sin(p.ang)*p.rr*s*.55;",
 "x.fillStyle=p.c;x.fillRect(p.x,p.y,p.r,p.r);"),
("vortex","Vortex","Particles pulled into a whirlpool around the pointer, then flung back out.",["interactive","orbit"],"#07070a",500,
 "p.x=R()*w;p.y=R()*h;p.vx=0;p.vy=0;p.c=`hsl(${190+R()*80},90%,65%)`;p.r=1.2*d;",
 "const cx=m.x<0?w/2+Math.cos(T*.6)*w*.2:m.x,cy=m.x<0?h/2+Math.sin(T*.8)*h*.2:m.y;const dx=cx-p.x,dy=cy-p.y,dd=Math.hypot(dx,dy)+30;p.vx+=(dx/dd*.25-dy/dd*.6)*d;p.vy+=(dy/dd*.25+dx/dd*.6)*d;p.vx*=.96;p.vy*=.96;p.x+=p.vx;p.y+=p.vy;if(dd<35)spawn(p);",
 dot,"","rgba(7,7,10,.18)"),
("flow-field","Flow Field","Thin lines tracing invisible currents, building up silky trails.",["generative","art"],"#0d0d10",900,
 "p.x=R()*w;p.y=R()*h;p.px=p.x;p.py=p.y;p.life=R()*200;p.c=`hsla(${200+R()*60},80%,65%,.35)`;",
 "p.px=p.x;p.py=p.y;const a=(Math.sin(p.x*.003/d+T*.2)+Math.cos(p.y*.004/d-T*.15))*Math.PI;p.x+=Math.cos(a)*1.4*d;p.y+=Math.sin(a)*1.4*d;if(--p.life<0||p.x<0||p.x>w||p.y<0||p.y>h){spawn(p);p.life=200;p.px=p.x;p.py=p.y}",
 "x.strokeStyle=p.c;x.lineWidth=d;x.beginPath();x.moveTo(p.px,p.py);x.lineTo(p.x,p.y);x.stroke();","","rgba(13,13,16,.04)"),
("fountain","Fountain","A jet of particles arcing up and falling back under gravity.",["physics","playful"],"#08090d",600,
 "p.x=w/2;p.y=h*.95;p.vx=(R()-.5)*3*d;p.vy=-(7+R()*4)*d*Math.min(1,h/(700*d));p.c=`hsl(${190+R()*40},100%,70%)`;p.r=1.6*d;p.t=p.init?0:R()*80|0;",
 "if(p.t-->0)continue;p.vy+=.12*d;p.x+=p.vx;p.y+=p.vy;if(p.y>h)spawn(p),p.t=0;",
 dot),
("orbits","Orbits","Small moons circling a center on tilted elliptical paths.",["space","minimal"],"#050507",40,
 "p.rr=(.15+R()*.8);p.sp=(.2+R())*(R()<.5?-1:1);p.ph=R()*6;p.tilt=.3+R()*.5;p.r=(1.5+R()*2.5)*d;p.c='#f5f5f7';",
 "const s=Math.min(w,h)*.45;const a=T*p.sp/p.rr*.4+p.ph;p.x=w/2+Math.cos(a)*p.rr*s;p.y=h/2+Math.sin(a)*p.rr*s*p.tilt;p.a=.4+.6*(Math.sin(a)*.5+.5);",
 dot,"","rgba(5,5,7,.25)"),
("gravity-well","Gravity Well","Hold the pointer down to create a black hole that pulls everything in.",["interactive","physics"],"#000",700,
 "p.x=R()*w;p.y=R()*h;p.vx=(R()-.5)*d;p.vy=(R()-.5)*d;p.c='#fff';p.r=d;",
 "const auto=m.x<0;const cx=auto?w/2:m.x,cy=auto?h/2:m.y,pull=(m.down||(auto&&Math.sin(T)>0))?1:-.15;const dx=cx-p.x,dy=cy-p.y,dd=Math.hypot(dx,dy)+20;p.vx+=dx/dd/dd*900*pull*d;p.vy+=dy/dd/dd*900*pull*d;p.vx*=.98;p.vy*=.98;p.x+=p.vx;p.y+=p.vy;if(p.x<0||p.x>w)p.vx*=-1;if(p.y<0||p.y>h)p.vy*=-1;p.a=Math.min(1,Math.hypot(p.vx,p.vy)/(3*d)+.2);",
 dot,"","rgba(0,0,0,.2)"),
("repel-dots","Repel Field","A calm grid of dots that scatters away from the pointer and springs back.",["interactive","grid"],"#f5f5f7",0,
 "", "", "",
 "const G=24;size=function(){w=c.width=innerWidth*d;h=c.height=innerHeight*d;P=[];for(let gx=G/2*d;gx<w;gx+=G*d)for(let gy=G/2*d;gy<h;gy+=G*d)P.push({x:gx,y:gy,ox:gx,oy:gy,vx:0,vy:0})};size();\nconst upd=p=>{const ax=m.x<0?w/2+Math.cos(T)*w*.25:m.x,ay=m.x<0?h/2+Math.sin(T*1.3)*h*.25:m.y;const dx=p.x-ax,dy=p.y-ay,dd=Math.hypot(dx,dy);if(dd<100*d){const f=(1-dd/(100*d))*4*d;p.vx+=dx/dd*f;p.vy+=dy/dd*f}p.vx+=(p.ox-p.x)*.08;p.vy+=(p.oy-p.y)*.08;p.vx*=.82;p.vy*=.82;p.x+=p.vx;p.y+=p.vy;x.fillStyle='#1d1d1f';x.beginPath();x.arc(p.x,p.y,1.6*d,0,7);x.fill()};\n(function l2(){x.clearRect(0,0,w,h);P.forEach(upd);requestAnimationFrame(l2)})();"),
("fireworks","Fireworks","Rockets launch and burst into glittering shells of color.",["celebration","night"],"#02030a",0,
 "","","",
 "let F=[];function boom(bx,by){const hue=R()*360;for(let i=0;i<90;i++){const a=R()*6.283,s=(R()*4+1)*d;F.push({x:bx,y:by,vx:Math.cos(a)*s,vy:Math.sin(a)*s,l:1,c:`hsl(${hue+R()*30},100%,65%)`})}}\naddEventListener('pointerdown',e=>boom(e.clientX*d,e.clientY*d));setInterval(()=>boom(w*(.2+R()*.6),h*(.15+R()*.4)),900);\n(function l2(){x.fillStyle='rgba(2,3,10,.2)';x.fillRect(0,0,w,h);for(const p of F){p.vy+=.05*d;p.vx*=.985;p.vy*=.985;p.x+=p.vx;p.y+=p.vy;p.l-=.012;x.globalAlpha=Math.max(0,p.l);x.fillStyle=p.c;x.fillRect(p.x,p.y,2*d,2*d)}x.globalAlpha=1;F=F.filter(p=>p.l>0);requestAnimationFrame(l2)})();"),
("magnet-text-particles","Particle Text","A word assembled from hundreds of particles that scatter from the pointer.",["text","interactive"],"#000",0,
 "","","",
 "const WORD='HELLO';size=function(){w=c.width=innerWidth*d;h=c.height=innerHeight*d;const o=document.createElement('canvas'),ox=o.getContext('2d');o.width=w;o.height=h;ox.fillStyle='#fff';ox.font=`800 ${Math.min(w/WORD.length*1.5,h*.5)}px -apple-system,system-ui,sans-serif`;ox.textAlign='center';ox.textBaseline='middle';ox.fillText(WORD,w/2,h/2);const data=ox.getImageData(0,0,w,h).data,st=Math.max(4,Math.round(5*d));P=[];for(let yy=0;yy<h;yy+=st)for(let xx=0;xx<w;xx+=st)if(data[(yy*w+xx)*4+3]>128)P.push({x:R()*w,y:R()*h,ox:xx,oy:yy,vx:0,vy:0})};size();\n(function l2(t){T=t/1000;x.clearRect(0,0,w,h);const ax=m.x<0?w/2+Math.cos(T)*w*.3:m.x,ay=m.x<0?h/2+Math.sin(T*2)*h*.15:m.y;x.fillStyle='#f5f5f7';for(const p of P){const dx=p.x-ax,dy=p.y-ay,dd=Math.hypot(dx,dy);if(dd<70*d){p.vx+=dx/dd*3*d;p.vy+=dy/dd*3*d}p.vx+=(p.ox-p.x)*.05;p.vy+=(p.oy-p.y)*.05;p.vx*=.85;p.vy*=.85;p.x+=p.vx;p.y+=p.vy;x.fillRect(p.x,p.y,2*d,2*d)}requestAnimationFrame(l2)})(0);"),
("dna","DNA Helix","Two strands of points twisting around each other in a rotating double helix.",["science","3d"],"#04060c",0,"","","",
 "(function l2(t){T=t/1000;x.clearRect(0,0,w,h);const n=40;for(let i=0;i<n;i++){const yy=h*.08+i*(h*.84/n),a=i*.35+T*1.5,amp=Math.min(w,h)*.2;const x1=w/2+Math.sin(a)*amp,x2=w/2+Math.sin(a+Math.PI)*amp,z1=Math.cos(a),z2=-z1;x.strokeStyle='rgba(120,160,255,.25)';x.lineWidth=d;x.beginPath();x.moveTo(x1,yy);x.lineTo(x2,yy);x.stroke();x.fillStyle=`rgba(80,200,255,${.4+z1*.3+.3})`;x.beginPath();x.arc(x1,yy,(3+z1*1.5)*d,0,7);x.fill();x.fillStyle=`rgba(255,90,170,${.4+z2*.3+.3})`;x.beginPath();x.arc(x2,yy,(3+z2*1.5)*d,0,7);x.fill()}requestAnimationFrame(l2)})(0);"),
("boids","Flocking Birds","A flock that steers together using simple separation, alignment and cohesion rules.",["simulation","nature"],"#eef2f7",160,
 "p.x=R()*w;p.y=R()*h;const a=R()*6.28;p.vx=Math.cos(a)*2*d;p.vy=Math.sin(a)*2*d;",
 "let ax=0,ay=0,cx=0,cy=0,sx=0,sy=0,k=0;for(const q of P){if(q===p)continue;const dx=q.x-p.x,dy=q.y-p.y,dd=dx*dx+dy*dy;if(dd<(60*d)**2){k++;ax+=q.vx;ay+=q.vy;cx+=dx;cy+=dy;if(dd<(18*d)**2){sx-=dx;sy-=dy}}}if(k){p.vx+=(ax/k-p.vx)*.05+cx/k*.002+sx*.03;p.vy+=(ay/k-p.vy)*.05+cy/k*.002+sy*.03}const sp=Math.hypot(p.vx,p.vy),mx=2.6*d;if(sp>mx){p.vx*=mx/sp;p.vy*=mx/sp}p.x=(p.x+p.vx+w)%w;p.y=(p.y+p.vy+h)%h;",
 "const a=Math.atan2(p.vy,p.vx);x.save();x.translate(p.x,p.y);x.rotate(a);x.fillStyle='#1d1d1f';x.beginPath();x.moveTo(6*d,0);x.lineTo(-4*d,3*d);x.lineTo(-4*d,-3*d);x.fill();x.restore();"),
("sand","Falling Sand","Grains pour from the pointer and pile up in dunes, a tiny cellular simulation.",["simulation","pixel","interactive"],"#111",0,"","","",
 "const S=4;let gw,gh,G;size=function(){w=c.width=innerWidth*d;h=c.height=innerHeight*d;gw=Math.ceil(w/(S*d));gh=Math.ceil(h/(S*d));G=new Uint16Array(gw*gh)};size();let hue=30;\n(function l2(t){T=t/1000;hue=(hue+.3)%360;const px=m.x<0?(gw/2+Math.sin(T)*gw*.3)|0:(m.x/(S*d))|0,py=m.x<0?4:(m.y/(S*d))|0;for(let k=0;k<3;k++){const ix=px+((R()*5|0)-2);if(ix>=0&&ix<gw&&py<gh&&!G[py*gw+ix])G[py*gw+ix]=1+hue|0}\nfor(let yy=gh-2;yy>=0;yy--)for(let xx=0;xx<gw;xx++){const i=yy*gw+xx,v=G[i];if(!v)continue;const b=i+gw;if(!G[b]){G[b]=v;G[i]=0}else{const dir=R()<.5?-1:1,nx=xx+dir;if(nx>=0&&nx<gw&&!G[b+dir]){G[b+dir]=v;G[i]=0}}}\nx.fillStyle='#111';x.fillRect(0,0,w,h);for(let i=0;i<G.length;i++)if(G[i]){x.fillStyle=`hsl(${G[i]-1},70%,60%)`;x.fillRect((i%gw)*S*d,((i/gw)|0)*S*d,S*d,S*d)}if(G.filter(Boolean).length>gw*gh*.5)G.fill(0);requestAnimationFrame(l2)})(0);"),
]
for row in L:
    slug,name,summary,tags,bg,n,sp,up,dr = row[:9]
    extra = row[9] if len(row)>9 else ""
    fade = row[10] if len(row)>10 else None
    if n==0 and extra and not sp:
        code = r'''
<canvas id="c"></canvas>
<style>html,body{margin:0;height:100%;overflow:hidden;background:''' + bg + r'''}canvas{display:block;width:100vw;height:100vh}</style>
<script>
const c=document.getElementById('c'),x=c.getContext('2d'),d=Math.min(devicePixelRatio,2),R=Math.random;let w,h,P=[],m={x:-1e4,y:-1e4,down:false},T=0;
let size=function(){w=c.width=innerWidth*d;h=c.height=innerHeight*d};size();addEventListener('resize',()=>size());
addEventListener('pointermove',e=>{m.x=e.clientX*d;m.y=e.clientY*d});addEventListener('pointerleave',()=>{m.x=m.y=-1e4});
addEventListener('pointerdown',()=>m.down=true);addEventListener('pointerup',()=>m.down=false);
''' + extra + r'''
</script>
'''
    else:
        code = particles(bg,n,sp,up,dr,extra,fade)
    fx(slug,name,"Particles",summary,["canvas","particles"]+tags,PP,code)
