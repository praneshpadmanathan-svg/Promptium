from fx1 import fx
from fx3 import shader, P
from fx4 import particles, PP
from fx8 import page, BG

# ---------------------------------------------------------------- helpers
CV = [("frame()", "drawing code that runs every frame"), ("colors", "rgba / hsl values in the script"), ("d", "pixel ratio, capped at 2 for speed")]

def cv(bg, js):
    """Bare full-screen canvas. js must define frame(); it may set onsize."""
    return r'''
<canvas id="c"></canvas>
<style>html,body{margin:0;height:100%;overflow:hidden;background:''' + bg + r'''}canvas{display:block;width:100vw;height:100vh}</style>
<script>
const c=document.getElementById('c'),x=c.getContext('2d'),d=Math.min(devicePixelRatio,2),R=Math.random;let w=0,h=0,T=0,m={x:-1e4,y:-1e4,down:false},onsize=()=>{};
function size(){w=c.width=innerWidth*d;h=c.height=innerHeight*d;onsize()}addEventListener('resize',size);
addEventListener('pointermove',e=>{m.x=e.clientX*d;m.y=e.clientY*d});addEventListener('pointerleave',()=>{m.x=m.y=-1e4});
addEventListener('pointerdown',()=>m.down=true);addEventListener('pointerup',()=>m.down=false);
''' + js.strip() + r'''
size();(function L(ms){T=ms/1000;frame();requestAnimationFrame(L)})(0);
</script>
'''

# ================================================================ SHADERS
S = [
("gyroid-slice","Gyroid","A slice through a slowly moving gyroid surface, drawn as fine glowing contours.",["math","minimal"],
 "vec3 p=vec3(uv*3.2,t*.25);float g=sin(p.x)*cos(p.y)+sin(p.y)*cos(p.z)+sin(p.z)*cos(p.x);vec3 q=vec3(uv*7.,t*.4+1.7);float g2=sin(q.x)*cos(q.y)+sin(q.y)*cos(q.z)+sin(q.z)*cos(q.x);float e=abs(g)+abs(g2)*.15;col=vec3(.02,.025,.045)+vec3(.45,.65,1.)*(.035/(e+.03))*.5+vec3(.9,.55,1.)*(1.-smoothstep(0.,.08,abs(g2)))*.12;col*=1.-.15*dot(uv,uv);"),
("liquid-chrome","Liquid Chrome","A polished, mirror-like liquid metal surface that folds and flows.",["metal","premium"],
 "vec2 p=uv*1.2;for(int i=0;i<3;i++){float fi=float(i);p+=vec2(sin(p.y*2.+t*.4+fi),cos(p.x*2.-t*.3+fi*1.3))*.25;}float v=sin(p.x*3.+p.y*2.);float s=.5+.5*v;col=mix(vec3(.08,.09,.11),vec3(.92,.94,.97),s*s)+vec3(1.)*pow(s,24.)*.6+vec3(.3,.4,.6)*pow(1.-s,6.)*.4;"),
("prism-light","Prism","A white beam enters a glass prism and fans out into a soft spectrum.",["light","rainbow"],
 "float b=uv.y+uv.x*.32-.08*sin(t*.4);float s=(uv.x+1.4)*.06;vec3 sp=vec3(exp(-(b+s)*(b+s)*25.),exp(-b*b*25.),exp(-(b-s)*(b-s)*25.));float bb=uv.y-uv.x*.12-.02;float beam=exp(-bb*bb*1600.)*(1.-smoothstep(-.25,-.1,uv.x));float tri=max(abs(uv.x)*.866+uv.y*.5,-uv.y)-.18;col=vec3(.012,.012,.018)+sp*smoothstep(-.15,.7,uv.x)*.85+vec3(1.)*beam*.9+vec3(.6,.7,.9)*min(.0025/abs(tri),1.)+vec3(.05,.06,.08)*(1.-smoothstep(-.01,0.,tri));"),
("starburst-rays","Starburst","Warm rays of light fanning out from a bright center, slowly turning.",["light","warm"],
 "float a=atan(uv.y,uv.x),rr=length(uv);float ray=pow(.5+.5*sin(a*12.+t*.25),10.)+pow(.5+.5*sin(a*7.-t*.18+1.),14.)*.7+pow(.5+.5*sin(a*19.+t*.1+2.),20.)*.5;float fall=1./(rr*4.+.4);col=vec3(1.,.82,.58)*ray*fall*.35+vec3(1.,.9,.75)*(.05/(rr+.05))+vec3(.03,.015,.04);col=min(col,vec3(1.));"),
("glow-cells","Bioluminescence","Soft glowing cells that drift and pulse like light under the sea.",["organic","glow"],
 "vec2 p=uv*2.5;vec2 ci=floor(p),f=fract(p);float d1=8.;vec2 id=vec2(0.);for(int y=-1;y<=1;y++)for(int x=-1;x<=1;x++){vec2 o=vec2(float(x),float(y));vec2 q=vec2(h(ci+o),h(ci+o+13.));q=.5+.35*sin(t*.5+6.2832*q);float dd=length(o+q-f);if(dd<d1){d1=dd;id=ci+o;}}float pu=.5+.5*sin(t*1.2+h(id)*6.2832);col=pal(h(id)*.3+.45,vec3(.5),vec3(.5),vec3(1.),vec3(0.,.1,.2))*exp(-d1*4.)*(.4+.8*pu);"),
("wave-tank","Wave Tank","Three wave sources circle each other, their ripples crossing into shifting patterns.",["water","physics"],
 "float v=0.;for(int i=0;i<3;i++){float fi=float(i);vec2 s=vec2(cos(fi*2.094+t*.15),sin(fi*2.094+t*.15))*.7;v+=sin(length(uv-s)*28.-t*3.);}v/=3.;col=mix(vec3(.01,.05,.09),vec3(.3,.75,.95),.5+.5*v)*(.6+.4*v*v)+vec3(1.)*pow(max(v,0.),8.)*.5;"),
("sand-ripples","Sand Ripples","Wind-carved ripples in fine desert sand, slowly creeping forward.",["nature","warm"],
 "vec2 p=uv*vec2(1.,1.6);float wv=p.y*14.+sin(p.x*2.+fbm(p*1.5)*3.)*1.6+fbm(p*3.+vec2(t*.05,0.))*2.;float r0=fract(wv*.5+t*.05);float sh=smoothstep(0.,.6,r0)*(1.-smoothstep(.65,1.,r0));col=mix(vec3(.62,.42,.28),vec3(.96,.82,.64),sh)*(.88+.12*n(uv*120.));"),
("halftone-wave","Halftone","Printed halftone dots that swell and shrink with a moving wave of tone.",["print","pattern"],
 "float a=.6;mat2 RT=mat2(cos(a),-sin(a),sin(a),cos(a));vec2 p=RT*uv*24.;vec2 cid=floor(p)+.5;vec2 q=(cid*RT)/24.;float v=.5+.5*sin(length(q-vec2(sin(t*.3),cos(t*.23))*.6)*4.-t*.8);v=v*.9+.1*fbm(q*2.+t*.1);float dd=length(fract(p)-.5);float ink=1.-smoothstep(-.02,.02,dd-v*.48);col=mix(vec3(.97,.96,.94),vec3(.1,.12,.2),ink);"),
("moire-lines","Moire Lines","Two fine line gratings rotate against each other, making large ghostly moire bands.",["op-art","minimal"],
 "float a1=t*.05,a2=-t*.04+.1;vec2 e1=vec2(cos(a1),sin(a1)),e2=vec2(cos(a2),sin(a2));float g1=smoothstep(.35,.5,abs(fract(dot(uv,e1)*30.)-.5));float g2=smoothstep(.35,.5,abs(fract(dot(uv,e2)*30.)-.5));col=mix(vec3(.96),vec3(.08,.08,.1),max(g1,g2));"),
("light-speed","Light Speed","Stars stretch into streaks as you jump forward through space.",["space","motion"],
 "float a=atan(uv.y,uv.x)/6.2832+.5,rr=length(uv);for(int i=0;i<3;i++){float fi=float(i);float cells=80.+fi*45.;float id=floor(a*cells);float fa=fract(a*cells)-.5;float z=fract(h(vec2(id,fi))+t*(.12+.2*h(vec2(fi+3.,id))));float rad=z*z*1.7;float len=.04+z*z*.45;float on=step(rr,rad)*(1.-smoothstep(0.,len,rad-rr));float wd=1.-smoothstep(.1,.45,abs(fa));col+=vec3(.65,.8,1.)*on*wd*z*1.3;}col+=vec3(.35,.45,1.)*(.03/(rr+.03))+vec3(.005,.008,.02);"),
("satin-folds","Satin Folds","Soft satin fabric folding and catching the light in long, smooth highlights.",["fabric","premium"],
 "vec2 p=uv*1.3;float v=fbm(p+vec2(t*.04,t*.02));float f=sin((p.x+p.y*.6)*4.+v*6.+t*.3);float sh=.5+.5*f;col=mix(vec3(.12,.05,.1),vec3(.85,.55,.6),sh)+vec3(1.,.9,.9)*pow(sh,18.)*.35;"),
("velvet-flow","Velvet Flow","Deep violet color currents folding over each other in slow, warped noise.",["noise","dark"],
 "vec2 q=vec2(fbm(uv*1.2+t*.05),fbm(uv*1.2+vec2(5.2,1.3)-t*.04));vec2 w2=vec2(fbm(uv*1.2+q*2.+vec2(1.7,9.2)+t*.03),fbm(uv*1.2+q*2.+vec2(8.3,2.8)));float v=fbm(uv*1.2+w2*2.);col=mix(vec3(.05,.03,.12),vec3(.35,.2,.7),clamp(v*v*2.,0.,1.));col=mix(col,vec3(.95,.6,.75),clamp(length(q)*.5-.2,0.,1.)*.5);col=mix(col,vec3(.2,.7,.9),clamp(w2.x*w2.x,0.,1.)*.4);"),
("turing-pattern","Turing Pattern","A living maze like a reaction-diffusion pattern, slowly rewriting itself.",["organic","pattern"],
 "vec2 p=uv*3.;float v=sin(p.x*3.+fbm(p+t*.05)*6.)+sin(p.y*3.+fbm(p.yx-t*.04)*6.)+sin((p.x+p.y)*2.1+fbm(p*1.3)*5.);float pat=smoothstep(-.15,.15,v);col=mix(vec3(.95,.93,.88),vec3(.1,.35,.4),pat);"),
("lens-flare","Lens Flare","A drifting light source with an anamorphic streak and soft colored ghosts.",["light","cinematic"],
 "vec2 sp=vec2(sin(t*.25)*.7,.3+cos(t*.21)*.2);vec2 dv=uv-sp;col=vec3(1.,.9,.75)*(.03/length(dv))+vec3(.5,.7,1.)*exp(-abs(dv.y)*70.)*exp(-abs(dv.x)*1.2)*.5;for(int i=0;i<5;i++){float fi=float(i);vec2 gp=sp*(.6-fi*.45);float rad=.04+fi*.03;float g=1.-smoothstep(rad*.7,rad,length(uv-gp));col+=pal(fi*.2,vec3(.5),vec3(.5),vec3(1.),vec3(0.,.33,.67))*g*.08;}col+=vec3(.02,.03,.06)*(1.-uv.y*.3);col=min(col,vec3(1.));"),
("iris-shader","Iris","A close-up iris with radial fibers and a pupil that gently dilates.",["organic","macro"],
 "vec2 q=uv-(m-.5)*.1;float a=atan(q.y,q.x),rr=length(q);vec2 dir=vec2(cos(a),sin(a));float pup=.17+.035*sin(t*.5)+.02*sin(t*1.3);float fib=fbm(dir*7.+vec2(rr*1.5,t*.02))*.65+n(dir*40.+rr*2.)*.35;vec3 ic=mix(vec3(.04,.2,.26),vec3(.55,.72,.5),fib);ic=mix(ic,vec3(.75,.48,.2),(1.-smoothstep(pup,pup+.16,rr))*.6);ic*=1.-smoothstep(.45,.62,rr)*.85;col=ic*(1.-smoothstep(.6,.64,rr));col*=smoothstep(pup-.01,pup+.01,rr);col+=vec3(.95)*(1.-smoothstep(.02,.05,length(q-vec2(-.15,.17))))*.85;"),
("aurora-peaks","Aurora Over Peaks","Green and violet aurora ribbons above a dark mountain ridge and a starry sky.",["sky","night"],
 "vec3 sky=mix(vec3(.01,.02,.05),vec3(.02,.06,.1),uv.y*.5+.5);float s=0.;for(int i=0;i<4;i++){float fi=float(i);float y0=.1+fi*.12+.15*sin(uv.x*(1.2+fi*.3)+t*(.15+fi*.05)+fi);float dy=uv.y-y0;s+=exp(-dy*dy*36.)*(.5+.5*n(vec2(uv.x*18.+fi*7.,t*.3)))*(1.-fi*.18);}sky+=mix(vec3(.1,.9,.55),vec3(.5,.3,.9),clamp(uv.y*.6+.3,0.,1.))*s*.6;vec2 sc=floor(gl_FragCoord.xy*.5);sky+=vec3(step(.995,h(sc))*(.4+.3*sin(t*1.2+h(sc+1.)*6.2832)))*step(0.,uv.y);float mtn=-.55+.18*n(vec2(uv.x*2.,1.))+.06*n(vec2(uv.x*9.,3.));col=uv.y<mtn?vec3(.005,.01,.02):sky;"),
("heat-haze","Heat Haze","A desert horizon shimmering in rising heat, with a mirage near the ground.",["atmosphere","warm"],
 "float hz=fbm(vec2(uv.x*5.,uv.y*9.-t*1.1));float k=1.-smoothstep(-.5,.15,uv.y);vec2 p=uv+vec2((hz-.5)*.015,(hz-.5)*.05)*k;vec3 sky=mix(vec3(.99,.84,.66),vec3(.52,.68,.9),smoothstep(-.1,.9,p.y));float sun=1.-smoothstep(.15,.165,length(p-vec2(.25,.08)));sky=mix(sky,vec3(1.,.96,.88),sun);vec3 grd=mix(vec3(.78,.58,.42),vec3(.42,.3,.25),1.-smoothstep(-1.,-.1,p.y));float mir=smoothstep(-.35,-.1,p.y);vec3 mirage=mix(vec3(.99,.84,.66),vec3(.52,.68,.9),smoothstep(-.1,.9,-.2-p.y));col=p.y<-.1?mix(grd,mirage,mir*.45):sky;"),
("pastel-mesh","Pastel Mesh","Four pastel color points blend into a soft, slowly shifting mesh gradient.",["gradient","soft"],
 "vec2 p=uv+.15*vec2(sin(uv.y*2.+t*.3),cos(uv.x*2.-t*.25));vec3 acc=vec3(.95)*.02;float ws=.02;for(int i=0;i<4;i++){float fi=float(i);vec2 cc=vec2(sin(t*.17+fi*1.9),cos(t*.13+fi*2.7))*.8;float wt=exp(-dot(p-cc,p-cc)*2.5);acc+=pal(fi*.23+.1,vec3(.75),vec3(.25),vec3(1.),vec3(0.,.33,.67))*wt;ws+=wt;}col=acc/ws+(h(gl_FragCoord.xy+fract(t))-.5)*.02;"),
("event-horizon","Event Horizon","A black hole wrapped in a swirling, glowing accretion disk.",["space","3d"],
 "vec2 q=vec2(uv.x,uv.y*3.);float dr=length(q),rr=length(uv);float a=atan(q.y,q.x);float sw=a+t*.5/(dr+.3);vec2 sd=vec2(cos(sw),sin(sw));float tex=n(sd*3.+vec2(dr*5.,0.))*.6+n(sd*9.+dr*12.)*.4;float disk=exp(-(dr-.75)*(dr-.75)*5.)*(1.-smoothstep(1.3,1.7,dr))*smoothstep(.35,.5,dr);vec3 dk=mix(vec3(1.,.45,.15),vec3(1.,.9,.7),tex)*disk*(.4+.9*tex)*(1.+.5*uv.x);float hole=smoothstep(.3,.34,rr);vec3 bgs=vec3(step(.997,h(floor(gl_FragCoord.xy))))*.5;col=(uv.y<0.?dk:dk*hole)+vec3(1.,.8,.55)*exp(-(rr-.36)*(rr-.36)*400.)*.9+bgs*hole;col=min(col,vec3(1.));"),
("ferrofluid","Ferrofluid","A glossy black magnetic fluid that grows soft spikes and leans toward the pointer.",["liquid","interactive"],
 "vec2 q=uv-(m-.5)*.2;float a=atan(q.y,q.x),rr=length(q);float sp=pow(.5+.5*sin(a*14.+t*.4),4.)*(.07+.05*sin(t*.7))+pow(.5+.5*sin(a*9.-t*.3+1.),6.)*.05;float R0=.42+sp+.015*sin(t*1.1);float dd=rr-R0;float ins=1.-smoothstep(-.004,.004,dd);vec3 bgc=mix(vec3(.93,.93,.95),vec3(.82,.83,.87),length(uv)*.5);float rim=1.-smoothstep(0.,.08,-dd);vec2 hl=q-vec2(-.15,.18);vec3 fl=vec3(.02,.02,.03)+vec3(.35,.38,.45)*rim*.5+vec3(1.)*exp(-dot(hl,hl)*30.)*.6;col=mix(bgc-vec3(.075)*exp(-max(dd,0.)*12.),fl,ins);"),
("soap-film","Soap Film","An iridescent soap bubble with thin-film colors swirling across its surface.",["iridescent","glass"],
 "float rr=length(uv);float v=fbm(uv*1.5+vec2(t*.03,-t*.02)+fbm(uv*2.2-t*.04)*1.3);float th=v*2.6+rr*.8+t*.02;vec3 ir=.55+.45*cos(6.2832*(th+vec3(0.,.33,.67)));float ins=1.-smoothstep(.78,.8,rr);float fres=smoothstep(.3,.8,rr);vec3 bgc=vec3(.035,.04,.05);col=mix(bgc,mix(bgc,ir,.25+.6*fres),ins);vec2 hl=uv-vec2(-.32,.34);col+=vec3(1.)*exp(-dot(hl,hl)*60.)*.7*ins;col+=ir*(1.-smoothstep(0.,.02,abs(rr-.79)))*.4;"),
("color-wheel-glow","Color Wheel Glow","A thin ring of full-spectrum light, rotating and softly breathing.",["minimal","rainbow"],
 "float a=atan(uv.y,uv.x),rr=length(uv);float R0=.55+.02*sin(t*.8);vec3 cc=.5+.5*cos(a+t*.5+vec3(0.,2.094,4.189));float dd=abs(rr-R0);col=cc*(exp(-dd*dd*300.)*.9+.012/(dd+.012)*.35)+cc*.06*(1.-smoothstep(0.,R0,rr));"),
("twisting-ribbons","Twisting Ribbons","Five pastel ribbons weaving across a pale backdrop, shaded as they twist.",["soft","lines"],
 "col=mix(vec3(.97,.96,.95),vec3(.9,.9,.93),uv.y*.5+.5);for(int i=0;i<5;i++){float fi=float(i);float y=sin(uv.x*1.5+t*.5+fi*.7)*.35+(fi-2.)*.12;float wd=.05+.04*sin(uv.x*3.+t+fi);float dd=abs(uv.y-y);float mk=1.-smoothstep(wd-.005,wd,dd);float sh=.6+.4*cos(uv.x*3.+t+fi);col=mix(col,pal(fi*.12+.55,vec3(.5),vec3(.5),vec3(1.),vec3(0.,.1,.2))*sh,mk*.85);}"),
("rain-puddle","Rain Puddle","Raindrops landing on a dark puddle, each sending out a fading ring.",["water","calm"],
 "vec2 p=uv*3.5;vec2 ci=floor(p),f=fract(p);float v=0.;for(int y=-1;y<=1;y++)for(int x=-1;x<=1;x++){vec2 o=vec2(float(x),float(y));vec2 id=ci+o;float k=fract(t*.3+h(id));vec2 cen=o+.5+(vec2(h(id+3.1),h(id+7.3))-.5)*.6;float dd=length(f-cen);float rad=k*.9;v+=(1.-smoothstep(0.,.035,abs(dd-rad)))*(1.-k)*(1.-k)*(.5+.5*sin(dd*60.));}col=mix(vec3(.03,.06,.09),vec3(.5,.65,.8),.25+.1*fbm(uv*2.+t*.05))*(.6+.3*uv.y)+vec3(.7,.85,1.)*v*.6;"),
("fractal-zoom","Fractal Zoom","A slow dive into the edge of the Mandelbrot set and back out again.",["math","fractal"],
 "float z0=pow(.5,4.+3.5*(.5-.5*cos(t*.12)));vec2 cc=vec2(-.743643,.131825)+uv*z0;vec2 z=vec2(0.);float k=0.;for(int i=0;i<160;i++){z=vec2(z.x*z.x-z.y*z.y,2.*z.x*z.y)+cc;if(dot(z,z)>16.)break;k+=1.;}float sm=k-log2(log2(max(dot(z,z),2.)))+4.;col=k>159.?vec3(0.):pal(sm*.02+.6,vec3(.5),vec3(.5),vec3(1.),vec3(0.,.1,.2));"),
("dither-gradient","Dither","A moving gradient rendered in two colors with ordered dithering, like early screens.",["retro","pixel"],
 "vec2 px=floor(gl_FragCoord.xy/3.);vec2 a1=floor(px*.5);float b=fract(a1.x*.5+a1.y*a1.y*.75)*.25+fract(px.x*.5+px.y*px.y*.75);float v=.5+.5*sin(uv.x*1.5+t*.4)*cos(uv.y*1.2-t*.3);v=v*.8+.2*(1.-length(uv)*.5);col=mix(vec3(.11,.1,.16),vec3(1.,.55,.4),step(b,v));"),
("glass-lens","Glass Lens","A clear glass lens glides over a striped backdrop, bending what is behind it.",["glass","refraction"],
 "vec2 cc=vec2(sin(t*.35)*.55,cos(t*.27)*.22);vec2 dv=uv-cc;float rr=length(dv);float R0=.36;float ins=1.-smoothstep(R0-.004,R0,rr);float z=sqrt(max(R0*R0-rr*rr,0.))/R0;vec2 p=mix(uv,cc+dv*(.55+.2*(1.-z)),ins);float s=.5+.5*sin((p.x+p.y)*16.+t*.3);col=mix(vec3(.94,.95,.97),vec3(.32,.42,.95),smoothstep(.35,.65,s));col=mix(col,vec3(1.,.55,.45),smoothstep(.35,.65,.5+.5*sin((p.x-p.y)*7.-t*.2))*.35);col=mix(col,col*.85+vec3(.04),ins*(1.-z)*.6);col+=vec3(1.)*(1.-smoothstep(0.,.012,abs(rr-R0+.006)))*.5;vec2 hl=dv-vec2(-.12,.14);col+=vec3(1.)*exp(-dot(hl,hl)*120.)*.7*ins;col-=vec3(.05)*exp(-max(rr-R0,0.)*30.)*(1.-ins);"),
("paper-layers","Paper Layers","Stacked cut-paper waves with soft shadows, gently rolling.",["paper","soft"],
 "col=vec3(.98,.95,.9);for(int i=0;i<6;i++){float fi=float(i);float y=.6-fi*.28+.08*sin(uv.x*(1.5+fi*.4)+t*(.2+fi*.05)+fi*2.)+.04*sin(uv.x*4.+fi);float sd=uv.y-y;if(sd>0.)col*=1.-.22*exp(-sd*28.);else col=mix(vec3(.99,.83,.72),vec3(.28,.18,.4),fi/5.);}"),
("ringed-planet","Ringed Planet","A banded gas giant with tilted rings, lit from one side against the stars.",["space","3d"],
 "float ang=.35+.08*sin(t*.2);float ca=cos(ang),sa=sin(ang);vec2 q=vec2(ca*uv.x+sa*uv.y,-sa*uv.x+ca*uv.y);float e=length(vec2(q.x,q.y/.28));float rr=length(uv);float R0=.38;col=vec3(.01,.012,.02)+vec3(.8)*step(.9975,h(floor(gl_FragCoord.xy)));vec3 nrm=vec3(uv/R0,sqrt(max(0.,1.-rr*rr/(R0*R0))));float lt=max(dot(nrm,normalize(vec3(-.55,.45,.7))),0.);vec3 pl=mix(vec3(.86,.72,.52),vec3(.62,.46,.32),.5+.5*sin(q.y*28.+n(q*6.+vec2(t*.05,0.))*2.5))*(lt*.95+.05);float ring=smoothstep(.55,.57,e)*(1.-smoothstep(.92,.94,e));float gap=smoothstep(.74,.75,e)*(1.-smoothstep(.77,.78,e));vec3 rc=vec3(.85,.78,.65)*(.55+.45*sin(e*70.))*(.7+.3*n(vec2(e*40.,0.)))*(1.-gap*.85);col=mix(col,rc,ring*.85*step(0.,q.y));col=mix(col,pl,1.-smoothstep(R0-.004,R0,rr));col=mix(col,rc,ring*.85*(1.-step(0.,q.y)));"),
("chladni-plate","Chladni Plate","Sand gathers on the still lines of a vibrating plate, morphing between modes.",["physics","pattern"],
 "vec2 p=uv*1.57;float ph=t*.12;float i0=floor(ph);float k=smoothstep(.7,1.,fract(ph));float A=2.+mod(i0,4.),B=A+1.+mod(i0,2.);float A2=2.+mod(i0+1.,4.),B2=A2+1.+mod(i0+1.,2.);float v1=cos(A*p.x)*cos(B*p.y)-cos(B*p.x)*cos(A*p.y);float v2=cos(A2*p.x)*cos(B2*p.y)-cos(B2*p.x)*cos(A2*p.y);float v=mix(v1,v2,k);float sand=1.-smoothstep(0.,.12,abs(v));col=mix(vec3(.08,.08,.09),vec3(.95,.9,.82),sand*(.7+.3*n(gl_FragCoord.xy*.7)));"),
]
for slug, name, summary, tags, body in S:
    fx(slug, name, "Shaders", summary + " WebGL, one fragment shader.", ["webgl", "shader"] + tags, P, shader(body))

# ================================================================ PARTICLES (engine)
dot = "x.fillStyle=p.c;x.globalAlpha=p.a??1;x.beginPath();x.arc(p.x,p.y,p.r,0,7);x.fill();x.globalAlpha=1;"
seg = "x.strokeStyle=p.c;x.lineWidth=d;x.beginPath();x.moveTo(p.px,p.py);x.lineTo(p.x,p.y);x.stroke();"
POLES = "const s=Math.min(w,h)*.2,ca=Math.cos(T*.1),sa=Math.sin(T*.1);const ax=w/2-ca*s,ay=h/2-sa*s,bx=m.x<0?w/2+ca*s:m.x,by=m.x<0?h/2+sa*s:m.y;"

E = [
("magnetic-field","Magnetic Field","Particles trace the field lines between two magnetic poles; the pointer moves one pole.",["physics","interactive"],"#07080b",420,
 POLES + "const a=R()*6.283;p.x=p.init?ax+Math.cos(a)*8*d:R()*w;p.y=p.init?ay+Math.sin(a)*8*d:R()*h;p.px=p.x;p.py=p.y;p.l=200+R()*300;p.c=`hsla(${200+R()*50},80%,${60+R()*20}%,.55)`;",
 POLES + "const dx1=p.x-ax,dy1=p.y-ay,dx2=p.x-bx,dy2=p.y-by;const r1=Math.pow(dx1*dx1+dy1*dy1,1.5)+1,r2=Math.pow(dx2*dx2+dy2*dy2,1.5)+1;const ex=dx1/r1-dx2/r2,ey=dy1/r1-dy2/r2,L=Math.hypot(ex,ey)||1;p.px=p.x;p.py=p.y;p.x+=ex/L*1.6*d;p.y+=ey/L*1.6*d;if(--p.l<0||Math.hypot(dx2,dy2)<10*d||p.x<0||p.x>w||p.y<0||p.y>h)spawn(p);",
 seg, "", "rgba(7,8,11,.05)"),
("swarm","Swarm","A buzzing swarm that circles a moving target, or the pointer, never quite settling.",["nature","interactive"],"#f3f3f1",260,
 "p.x=R()*w;p.y=R()*h;p.vx=0;p.vy=0;p.k=.6+R()*.8;",
 "const tx=m.x<0?w/2+Math.sin(T*.6)*w*.28:m.x,ty=m.x<0?h/2+Math.sin(T*1.1)*h*.22:m.y;const dx=tx-p.x,dy=ty-p.y,dd=Math.hypot(dx,dy)+1;p.vx+=(dx/dd*.25*p.k-dy/dd*.1+(R()-.5)*.8)*d;p.vy+=(dy/dd*.25*p.k+dx/dd*.1+(R()-.5)*.8)*d;p.vx*=.95;p.vy*=.95;p.x+=p.vx;p.y+=p.vy;",
 "x.fillStyle='#1d1d1f';x.fillRect(p.x,p.y,1.6*d,1.6*d);", "", "rgba(243,243,241,.35)"),
("dust-motes","Dust in Light","Tiny dust motes floating through a warm beam of sunlight, bright only inside the beam.",["calm","warm"],
 "linear-gradient(115deg,#0e0a06 0%,#1a130b 36%,#3b2b18 50%,#1a130b 64%,#0e0a06 100%)",320,
 "p.x=R()*w;p.y=R()*h;p.z=R();p.r=(.5+p.z*1.6)*d;p.ph=R()*6;p.s=.2+R()*.5;p.c='#ffe7c2';",
 "p.x+=Math.sin(T*p.s+p.ph)*.15*d+.08*d;p.y+=Math.cos(T*p.s*.7+p.ph)*.12*d-.03*d;if(p.x>w)p.x=0;if(p.y<0)p.y=h;const L=w*.906+h*.423,pr=((p.x-w/2)*.906+(p.y-h/2)*.423)/(L*.13);p.a=(.06+.94*Math.exp(-pr*pr))*(.5+.5*p.z)*(.7+.3*Math.sin(T*2*p.s+p.ph));",
 dot),
("lorenz-attractor","Lorenz Attractor","Hundreds of points follow the Lorenz equations, tracing the famous butterfly as it turns.",["math","chaos"],"#06070a",240,
 "p.X=(R()-.5)*20;p.Y=(R()-.5)*20;p.Z=R()*30+5;p.sx=undefined;p.c=R()<.5?'rgba(255,170,120,.7)':'rgba(140,180,255,.7)';",
 "for(let k=0;k<3;k++){const dt=.004,dx=10*(p.Y-p.X),dy=p.X*(28-p.Z)-p.Y,dz=p.X*p.Y-8/3*p.Z;p.X+=dx*dt;p.Y+=dy*dt;p.Z+=dz*dt}const a=T*.15,ca=Math.cos(a),sa=Math.sin(a),s=Math.min(w,h)/62,X=p.X*ca-p.Y*sa;p.ox=p.sx;p.oy=p.sy;p.sx=w/2+X*s;p.sy=h/2-(p.Z-25)*s;",
 "if(p.ox===undefined)continue;x.strokeStyle=p.c;x.lineWidth=d;x.beginPath();x.moveTo(p.ox,p.oy);x.lineTo(p.sx,p.sy);x.stroke();", "", "rgba(6,7,10,.08)"),
("lissajous-trails","Lissajous Trails","Points flowing along three nested Lissajous curves, leaving glowing trails.",["math","minimal"],"#050507",500,
 "p.s=R()*6.283;p.k=[.55,.78,1][R()*3|0];p.c=`hsl(${190+p.k*120},85%,${62+p.k*10}%)`;p.r=1.2*d;",
 "const A=Math.min(w,h)*.38*p.k;p.s+=.002/p.k;p.x=w/2+Math.sin(3*p.s+T*.4/p.k)*A*1.25;p.y=h/2+Math.sin(2*p.s)*A;",
 "x.fillStyle=p.c;x.fillRect(p.x,p.y,p.r,p.r);", "", "rgba(5,5,7,.18)"),
("dandelion-seeds","Dandelion Seeds","Dandelion seeds drifting sideways on a soft breeze, rocking under their tiny parachutes.",["nature","calm"],
 "linear-gradient(#6f94b8,#d9c9b6)",40,
 "p.x=p.init?-30*d:R()*w;p.y=R()*h;p.s=(10+R()*14)*d;p.vx=(.4+R()*.6)*d;p.ph=R()*6;p.rot=0;",
 "p.x+=p.vx+Math.sin(T*.7+p.ph)*.3*d;p.y+=Math.sin(T*.9+p.ph)*.35*d-.08*d;p.rot=Math.sin(T*1.1+p.ph)*.35;if(p.x>w+40*d||p.y<-40*d)spawn(p);",
 "x.save();x.translate(p.x,p.y);x.rotate(p.rot);x.strokeStyle='rgba(255,255,255,.85)';x.lineWidth=.8*d;x.beginPath();x.moveTo(0,0);x.lineTo(0,p.s);for(let i=0;i<11;i++){const a=-Math.PI/2+(i-5)*.26;x.moveTo(0,0);x.lineTo(Math.cos(a)*p.s*.7,Math.sin(a)*p.s*.7)}x.stroke();x.fillStyle='#7a5f40';x.beginPath();x.ellipse(0,p.s,1.4*d,3*d,0,0,7);x.fill();x.restore();"),
("spark-shower","Spark Shower","A shower of hot sparks spraying out, falling under gravity and skipping off the floor.",["fire","physics"],"#09080a",700,
 "const ox=w*.35+Math.sin(T*.5)*w*.1,oy=h*.3,a=.15+R()*.9,s=(6+R()*8)*d;p.x=ox;p.y=oy;p.px=ox;p.py=oy;p.vx=Math.cos(a)*s;p.vy=Math.sin(a)*s-3*d;p.l=1;p.t=p.init?0:(R()*60|0);",
 "if(p.t-->0)continue;p.px=p.x;p.py=p.y;p.vy+=.25*d;p.vx*=.99;p.x+=p.vx;p.y+=p.vy;if(p.y>h-2*d&&p.vy>0){p.y=h-2*d;p.vy*=-.35;p.vx*=.7}p.l-=.012;if(p.l<=0)spawn(p);",
 "x.strokeStyle=`hsla(${30+p.l*25},100%,${55+p.l*30}%,${p.l})`;x.lineWidth=1.2*d;x.beginPath();x.moveTo(p.px,p.py);x.lineTo(p.x,p.y);x.stroke();", "", "rgba(9,8,10,.25)"),
("point-sphere","Point Sphere","A sphere made of hundreds of points, turning slowly with a gentle breathing ripple.",["3d","minimal"],"#050608",900,
 "const u=R()*2-1,th=R()*6.283,s=Math.sqrt(1-u*u);p.X=s*Math.cos(th);p.Y=u;p.Z=s*Math.sin(th);p.c='#dfe6ff';",
 "const a=T*.25,ca=Math.cos(a),sa=Math.sin(a),X=p.X*ca+p.Z*sa,Z=-p.X*sa+p.Z*ca,tl=.35,Y=p.Y*Math.cos(tl)-Z*Math.sin(tl),Z2=p.Y*Math.sin(tl)+Z*Math.cos(tl);const br=1+.06*Math.sin(T*1.2+p.Y*4+p.X*3),s=Math.min(w,h)*.33*br,pz=1/(1.8-Z2*.6);p.x=w/2+X*s*pz*1.2;p.y=h/2+Y*s*pz*1.2;p.r=(.5+(Z2+1)*.7)*d;p.a=.15+(Z2+1)*.42;",
 dot),
("champagne","Champagne","Fine golden bubbles rising in steady streams, speeding up and growing as they climb.",["luxury","warm"],
 "radial-gradient(ellipse at 50% 120%,#5a3c12,#1a1106 70%)",260,
 "const k=R()*9|0;p.x=w*(.1+k*.1)+(R()-.5)*4*d;p.y=p.init?h+R()*20*d:R()*h;p.v=(.3+R()*.3)*d;p.r=(.6+R()*.8)*d;p.ph=R()*6;",
 "p.v=Math.min(p.v*1.006,4*d);p.r+=.004*d;p.y-=p.v;p.x+=Math.sin(T*3+p.ph+p.y*.02/d)*.2*d;if(p.y<-10*d)spawn(p);",
 "x.strokeStyle='rgba(255,226,160,.6)';x.lineWidth=.7*d;x.beginPath();x.arc(p.x,p.y,p.r,0,7);x.stroke();x.fillStyle='rgba(255,240,200,.5)';x.fillRect(p.x-p.r*.4,p.y-p.r*.4,p.r*.5,p.r*.5);"),
("smoke-puffs","Smoke Puffs","Soft gray puffs rising from below, widening and fading as they drift.",["atmosphere","soft"],"#0e0f12",70,
 "p.x=w/2+(R()-.5)*w*.12;p.y=p.init?h+40*d:h*(.3+R()*.7);p.r=(10+R()*14)*d;p.vy=-(.5+R()*.6)*d;p.vx=(R()-.5)*.3*d;p.life=p.init?1:R();p.ph=R()*6;",
 "p.x+=p.vx+Math.sin(T*.6+p.ph)*.3*d;p.y+=p.vy;p.r+=.12*d;p.life-=.0035;if(p.life<=0)spawn(p);",
 "const g=x.createRadialGradient(p.x,p.y,0,p.x,p.y,p.r);g.addColorStop(0,`rgba(210,215,225,${.09*p.life})`);g.addColorStop(1,'rgba(210,215,225,0)');x.fillStyle=g;x.beginPath();x.arc(p.x,p.y,p.r,0,7);x.fill();"),
]
for row in E:
    slug, name, summary, tags, bg, n, sp, up, dr = row[:9]
    extra = row[9] if len(row) > 9 else ""
    fade = row[10] if len(row) > 10 else None
    fx(slug, name, "Particles", summary, ["canvas", "particles"] + tags, PP, particles(bg, n, sp, up, dr, extra, fade))

# ================================================================ PARTICLES (custom canvas)
C = [
("rain-on-glass","Rain on Glass","Raindrops slide down a misted window over blurred city lights; drag to wipe the glass.",["weather","interactive"],"#0d1422",r'''
let bgc,sc,sx,drops=[];
function drop(g,px,py,r){const k=g.createRadialGradient(px-r*.3,py-r*.4,r*.1,px,py,r);k.addColorStop(0,'rgba(255,255,255,.55)');k.addColorStop(.5,'rgba(190,200,230,.16)');k.addColorStop(1,'rgba(15,20,35,.45)');g.fillStyle=k;g.beginPath();g.arc(px,py,r,0,7);g.fill()}
function nd(init){return{x:R()*w,y:init?R()*h:R()*h*.5,r:(3+R()*4)*d,v:0,hold:R()*2}}
onsize=()=>{bgc=document.createElement('canvas');bgc.width=w;bgc.height=h;const b=bgc.getContext('2d');const g=b.createLinearGradient(0,0,0,h);g.addColorStop(0,'#0d1422');g.addColorStop(1,'#1c1a2a');b.fillStyle=g;b.fillRect(0,0,w,h);b.filter='blur('+(18*d)+'px)';for(let i=0;i<40;i++){b.fillStyle=`hsla(${[25,40,205,330][i%4]},90%,${55+R()*15}%,${.25+R()*.35})`;b.beginPath();b.arc(R()*w,h*.3+R()*h*.7,(20+R()*70)*d,0,7);b.fill()}
 sc=document.createElement('canvas');sc.width=w;sc.height=h;sx=sc.getContext('2d');for(let i=0;i<w*h/(2600*d*d);i++)drop(sx,R()*w,R()*h,(.6+R()*2)*d);drops=[];for(let i=0;i<14;i++)drops.push(nd(true))};
function frame(){x.drawImage(bgc,0,0);for(let i=0;i<3;i++)drop(sx,R()*w,R()*h,(.6+R()*1.8)*d);
 sx.globalCompositeOperation='destination-out';if(m.down&&m.x>0){sx.beginPath();sx.arc(m.x,m.y,34*d,0,7);sx.fill()}
 for(const q of drops){q.hold-=1/60;if(q.hold<=0){q.v=Math.min(q.v+.08*d,(2+q.r/d*.4)*d);if(R()<.015){q.hold=R()*.6;q.v=0}}q.y+=q.v;q.x+=Math.sin(q.y*.02/d)*.15*d;if(q.v>0){sx.beginPath();sx.arc(q.x,q.y,q.r*.85,0,7);sx.fill();q.r=Math.min(q.r+.004*d,9*d)}}
 sx.globalCompositeOperation='source-over';
 for(let i=0;i<drops.length;i++){const q=drops[i];if(q.v>0&&R()<.05)drop(sx,q.x+(R()-.5)*q.r,q.y-q.r*2,(.8+R())*d);if(q.y>h+q.r*2)drops[i]=nd(false)}
 x.drawImage(sc,0,0);for(const q of drops)drop(x,q.x,q.y,q.r)}
'''),
("plasma-globe","Plasma Globe","Glowing filaments crawl from a bright core to the glass; the pointer draws them in.",["electric","interactive"],"#05030a",r'''
let cx,cy,R0;onsize=()=>{cx=w/2;cy=h/2;R0=Math.min(w,h)*.38};
function nz(a,b){return Math.sin(a*1.7+b)*.5+Math.sin(a*3.1-b*1.3)*.3+Math.sin(a*5.3+b*.7)*.2}
function frame(){x.clearRect(0,0,w,h);let g=x.createRadialGradient(cx,cy,R0*.2,cx,cy,R0);g.addColorStop(0,'rgba(60,20,90,.35)');g.addColorStop(.85,'rgba(25,10,45,.25)');g.addColorStop(1,'rgba(160,120,255,.25)');x.fillStyle=g;x.beginPath();x.arc(cx,cy,R0,0,7);x.fill();
 x.globalCompositeOperation='lighter';const F=8,pa=Math.atan2(m.y-cy,m.x-cx),near=m.x>0&&Math.hypot(m.x-cx,m.y-cy)<R0*1.6;
 for(let i=0;i<F;i++){let ta=i/F*6.283+nz(T*.3,i*2.1)*1.2;if(near&&i<3)ta=pa+(i-1)*.12;const ex=cx+Math.cos(ta)*R0*.97,ey=cy+Math.sin(ta)*R0*.97,nx=-(ey-cy)/R0,ny=(ex-cx)/R0;
  for(let pass=0;pass<2;pass++){x.strokeStyle=pass?'rgba(255,230,255,.85)':'rgba(190,110,255,.3)';x.lineWidth=(pass?1.2:5)*d;x.beginPath();x.moveTo(cx,cy);for(let k=1;k<=24;k++){const u=k/24,off=nz(u*6+i*3,T*2+i)*R0*.06*Math.sin(u*Math.PI);x.lineTo(cx+(ex-cx)*u+nx*off,cy+(ey-cy)*u+ny*off)}x.stroke()}
  g=x.createRadialGradient(ex,ey,0,ex,ey,24*d);g.addColorStop(0,'rgba(240,200,255,.55)');g.addColorStop(1,'rgba(150,80,255,0)');x.fillStyle=g;x.beginPath();x.arc(ex,ey,24*d,0,7);x.fill()}
 g=x.createRadialGradient(cx,cy,0,cx,cy,R0*.18);g.addColorStop(0,'rgba(255,240,255,1)');g.addColorStop(.3,'rgba(220,150,255,.8)');g.addColorStop(1,'rgba(120,60,255,0)');x.fillStyle=g;x.beginPath();x.arc(cx,cy,R0*.18,0,7);x.fill();
 x.globalCompositeOperation='source-over';x.strokeStyle='rgba(255,255,255,.18)';x.lineWidth=2*d;x.beginPath();x.arc(cx,cy,R0,3.6,4.6);x.stroke()}
'''),
("clifford-attractor","Clifford Attractor","Thousands of iterations of a strange attractor build a silky shape that slowly morphs.",["math","generative"],"#07070a",r'''
let px=.1,py=.1;onsize=()=>{x.fillStyle='#07070a';x.fillRect(0,0,w,h)};
function frame(){x.fillStyle='rgba(7,7,10,.06)';x.fillRect(0,0,w,h);const a=-1.4+Math.sin(T*.05)*.3,b=1.6+Math.cos(T*.043)*.2,cc=1+Math.sin(T*.031)*.15,dd=.7+Math.cos(T*.037)*.15,s=Math.min(w,h)*.21;
 x.fillStyle=`hsla(${210+Math.sin(T*.1)*35},80%,72%,.16)`;for(let i=0;i<14000;i++){const nx=Math.sin(a*py)+cc*Math.cos(a*px),ny=Math.sin(b*px)+dd*Math.cos(b*py);px=nx;py=ny;x.fillRect(w/2+px*s,h/2+py*s,d,d)}}
'''),
("spring-mesh","Spring Mesh","A grid of points joined by springs that bends and wobbles where it is pushed.",["physics","interactive"],"#0a0b10",r'''
let G=[],cols=0,rows=0;
onsize=()=>{const gap=34*d;cols=Math.ceil(w/gap)+1;rows=Math.ceil(h/gap)+1;G=[];for(let j=0;j<rows;j++)for(let i=0;i<cols;i++)G.push({x:i*gap,y:j*gap,ox:i*gap,oy:j*gap,vx:0,vy:0})};
function link(a,b){const k=.02,fx=(b.x-a.x)-(b.ox-a.ox),fy=(b.y-a.y)-(b.oy-a.oy);a.vx+=fx*k;a.vy+=fy*k;b.vx-=fx*k;b.vy-=fy*k}
function frame(){x.clearRect(0,0,w,h);const auto=m.x<0,px=auto?w/2+Math.sin(T*.7)*w*.35:m.x,py=auto?h/2+Math.sin(T*1.13)*h*.3:m.y,RR=120*d;
 for(const p of G){const dx=p.x-px,dy=p.y-py,dd=Math.hypot(dx,dy);if(dd<RR&&dd>0){const f=(1-dd/RR)*2.2*d;p.vx+=dx/dd*f;p.vy+=dy/dd*f}p.vx+=(p.ox-p.x)*.03;p.vy+=(p.oy-p.y)*.03}
 for(let j=0;j<rows;j++)for(let i=0;i<cols;i++){const p=G[j*cols+i];if(i<cols-1)link(p,G[j*cols+i+1]);if(j<rows-1)link(p,G[(j+1)*cols+i])}
 for(const p of G){p.vx*=.9;p.vy*=.9;p.x+=p.vx;p.y+=p.vy}
 x.lineWidth=d;x.strokeStyle='rgba(120,140,255,.32)';x.beginPath();for(let j=0;j<rows;j++)for(let i=0;i<cols;i++){const p=G[j*cols+i];if(i)x.lineTo(p.x,p.y);else x.moveTo(p.x,p.y)}for(let i=0;i<cols;i++)for(let j=0;j<rows;j++){const p=G[j*cols+i];if(j)x.lineTo(p.x,p.y);else x.moveTo(p.x,p.y)}x.stroke();
 x.fillStyle='#c8d0ff';for(const p of G){x.globalAlpha=.25+.75*Math.min(1,Math.hypot(p.x-p.ox,p.y-p.oy)/(20*d));x.fillRect(p.x-d,p.y-d,2*d,2*d)}x.globalAlpha=1}
'''),
("hanging-cloth","Hanging Cloth","A soft curtain hanging from pins, swaying in the wind; push it with the pointer.",["physics","fabric","interactive"],"#e9e7e2",r'''
let pts=[],cons=[],cw=28,ch=18,sp=10;
onsize=()=>{sp=Math.min(w*.7/cw,h*.7/ch);const ox=(w-sp*cw)/2,oy=h*.12;pts=[];cons=[];for(let j=0;j<=ch;j++)for(let i=0;i<=cw;i++)pts.push({x:ox+i*sp,y:oy+j*sp,px:ox+i*sp,py:oy+j*sp,pin:j===0&&i%4===0});for(let j=0;j<=ch;j++)for(let i=0;i<=cw;i++){const k=j*(cw+1)+i;if(i<cw)cons.push([k,k+1]);if(j<ch)cons.push([k,k+cw+1])}};
function frame(){const wind=Math.sin(T*.6)*.6+Math.sin(T*1.7)*.25;
 for(const p of pts){if(p.pin)continue;const vx=(p.x-p.px)*.985,vy=(p.y-p.py)*.985;p.px=p.x;p.py=p.y;p.x+=vx+wind*.25*d*(.6+.4*Math.sin(p.y*.01/d+T*2));p.y+=vy+.35*d;if(m.x>0){const dx=p.x-m.x,dy=p.y-m.y,dd=Math.hypot(dx,dy),RR=60*d;if(dd<RR&&dd>0){p.x+=dx/dd*(RR-dd)*.3;p.y+=dy/dd*(RR-dd)*.3}}}
 for(let it=0;it<6;it++)for(const [a,b] of cons){const A=pts[a],B=pts[b],dx=B.x-A.x,dy=B.y-A.y,dd=Math.hypot(dx,dy)||1,df=(dd-sp)/dd*.5;if(!A.pin){A.x+=dx*df;A.y+=dy*df}if(!B.pin){B.x-=dx*df;B.y-=dy*df}}
 x.clearRect(0,0,w,h);x.lineWidth=.6;
 for(let j=0;j<ch;j++)for(let i=0;i<cw;i++){const k=j*(cw+1)+i,a=pts[k],b=pts[k+1],e=pts[k+cw+2],f=pts[k+cw+1];const sh=Math.max(.3,Math.min(1,(b.x-a.x)/sp)),col=`hsl(222,30%,${24+sh*44}%)`;x.fillStyle=col;x.strokeStyle=col;x.beginPath();x.moveTo(a.x,a.y);x.lineTo(b.x,b.y);x.lineTo(e.x,e.y);x.lineTo(f.x,f.y);x.closePath();x.fill();x.stroke()}
 x.fillStyle='#8e8e93';x.fillRect(pts[0].x-10*d,pts[0].y-3*d,sp*cw+20*d,4*d)}
'''),
("figure-eight","Figure Eight","Three equal masses chase each other around a figure-eight orbit, a real three-body solution.",["physics","space","minimal"],"#060609",r'''
let B=[],tr=[[],[],[]];const COL=['#ff8a7a','#f6d38b','#8ab4ff'];
onsize=()=>{B=[{x:.97000436,y:-.24308753,vx:.466203685,vy:.43236573},{x:-.97000436,y:.24308753,vx:.466203685,vy:.43236573},{x:0,y:0,vx:-.93240737,vy:-.86473146}];tr=[[],[],[]]};
function acc(){for(const b of B){b.ax=0;b.ay=0}for(let i=0;i<3;i++)for(let j=i+1;j<3;j++){const A=B[i],C=B[j],dx=C.x-A.x,dy=C.y-A.y,r2=dx*dx+dy*dy,inv=1/(r2*Math.sqrt(r2));A.ax+=dx*inv;A.ay+=dy*inv;C.ax-=dx*inv;C.ay-=dy*inv}}
function frame(){for(let k=0;k<8;k++){const dt=.0016;acc();for(const b of B){b.vx+=b.ax*dt/2;b.vy+=b.ay*dt/2;b.x+=b.vx*dt;b.y+=b.vy*dt}acc();for(const b of B){b.vx+=b.ax*dt/2;b.vy+=b.ay*dt/2}}
 x.clearRect(0,0,w,h);const s=Math.min(w*.4,h*.9);x.lineWidth=1.6*d;x.lineCap='round';
 B.forEach((b,i)=>{const t=tr[i];t.push([w/2+b.x*s,h/2+b.y*s]);if(t.length>170)t.shift();x.strokeStyle=COL[i];for(let k=1;k<t.length;k++){x.globalAlpha=k/t.length*.8;x.beginPath();x.moveTo(t[k-1][0],t[k-1][1]);x.lineTo(t[k][0],t[k][1]);x.stroke()}x.globalAlpha=1;x.shadowBlur=16*d;x.shadowColor=COL[i];x.fillStyle=COL[i];x.beginPath();x.arc(w/2+b.x*s,h/2+b.y*s,5*d,0,7);x.fill();x.shadowBlur=0})}
'''),
("noise-rings","Noise Rings","Concentric rings of dots, each gently warped by its own slow wave.",["minimal","generative"],"#08080a",r'''
function frame(){x.fillStyle='rgba(8,8,10,.22)';x.fillRect(0,0,w,h);const s=Math.min(w,h);
 for(let k=0;k<6;k++){const R0=s*(.12+k*.055);x.fillStyle=`hsl(${200+k*24},75%,72%)`;for(let i=0;i<240;i++){const a=i/240*6.283,nn=Math.sin(a*3+T*.6+k)*.5+Math.sin(a*5-T*.4+k*2)*.3+Math.sin(a*2+T*.9-k)*.2,rr=R0+nn*s*.03*(1+k*.3);x.fillRect(w/2+Math.cos(a)*rr,h/2+Math.sin(a)*rr,1.4*d,1.4*d)}}}
'''),
("phyllotaxis","Phyllotaxis","Seeds placed by the golden angle form sunflower spirals that slowly twist and reform.",["math","nature"],"#0a0908",r'''
function frame(){x.fillStyle='rgba(10,9,8,.35)';x.fillRect(0,0,w,h);const N=900,s=Math.min(w,h)*.47,ga=2.39996323+Math.sin(T*.05)*.0025;
 for(let i=0;i<N;i++){const k=i/N,rr=Math.sqrt(k)*s,a=i*ga+T*.08,sz=(1+k*2.4)*d*(.85+.15*Math.sin(T*1.5-k*12));x.fillStyle=`hsl(${35+k*20},${70-k*20}%,${78-k*30}%)`;x.beginPath();x.arc(w/2+Math.cos(a)*rr,h/2+Math.sin(a)*rr,sz,0,7);x.fill()}}
'''),
("shape-morph","Shape Morph","Hundreds of particles flow between a circle, triangle, square, star and infinity sign.",["morph","geometry"],"#07070a",r'''
let P=[];const N=700;onsize=()=>{P=Array.from({length:N},(_,i)=>({x:R()*w,y:R()*h,vx:0,vy:0,u:i/N}))};
function poly(v,u){const q=u*v.length,e=Math.floor(q)%v.length,f=q-Math.floor(q),a=v[e],b=v[(e+1)%v.length];return[a[0]+(b[0]-a[0])*f,a[1]+(b[1]-a[1])*f]}
const STAR=Array.from({length:10},(_,i)=>{const a=-Math.PI/2+i*Math.PI/5,r=i%2?.45:1;return[Math.cos(a)*r,Math.sin(a)*r]});
const TRI=[[0,-1],[.95,.7],[-.95,.7]],SQ=[[-.85,-.85],[.85,-.85],[.85,.85],[-.85,.85]];
function target(k,u){const a=u*6.283;if(k===0)return[Math.cos(a),Math.sin(a)];if(k===1)return poly(TRI,u);if(k===2)return poly(SQ,u);if(k===3)return poly(STAR,u);const dn=1+Math.sin(a)**2;return[Math.cos(a)*1.3/dn,Math.sin(a)*Math.cos(a)*1.3/dn]}
function frame(){x.fillStyle='rgba(7,7,10,.3)';x.fillRect(0,0,w,h);const k=Math.floor(T/3.5)%5,s=Math.min(w,h)*.32;x.fillStyle='#e8ecff';
 for(const p of P){const t=target(k,p.u),tx=w/2+t[0]*s,ty=h/2+t[1]*s;p.vx+=(tx-p.x)*.02;p.vy+=(ty-p.y)*.02;p.vx*=.86;p.vy*=.86;p.x+=p.vx;p.y+=p.vy;x.fillRect(p.x,p.y,1.6*d,1.6*d)}}
'''),
("signal-network","Signal Network","A quiet network of nodes where pulses of light hop from link to link.",["network","tech"],"#07090d",r'''
let N=[],E=[],Q=[],last=0;
onsize=()=>{N=[];E=[];Q=[];const n=Math.round(Math.max(14,Math.min(46,innerWidth*innerHeight/26000)));for(let i=0;i<n;i++)N.push({bx:R()*w,by:R()*h,x:0,y:0,ph:R()*6,g:0});
 for(let i=0;i<n;i++){const ds=N.map((q,j)=>[Math.hypot(q.bx-N[i].bx,q.by-N[i].by),j]).sort((a,b)=>a[0]-b[0]);for(let k=1;k<=2;k++){const j=ds[k][1];if(!E.some(e=>(e[0]===i&&e[1]===j)||(e[0]===j&&e[1]===i)))E.push([i,j])}}};
function frame(){x.clearRect(0,0,w,h);for(const q of N){q.x=q.bx+Math.sin(T*.3+q.ph)*10*d;q.y=q.by+Math.cos(T*.25+q.ph)*10*d;q.g*=.95}
 if(T-last>.35&&E.length&&Q.length<60){last=T;const e=E[R()*E.length|0];Q.push({a:e[0],b:e[1],u:0,hops:3})}
 x.strokeStyle='rgba(255,255,255,.08)';x.lineWidth=d;x.beginPath();for(const e of E){x.moveTo(N[e[0]].x,N[e[0]].y);x.lineTo(N[e[1]].x,N[e[1]].y)}x.stroke();
 for(let i=Q.length-1;i>=0;i--){const p=Q[i],A=N[p.a],B=N[p.b];p.u+=.012;const u0=Math.max(0,p.u-.18),u1=Math.min(1,p.u);const g=x.createLinearGradient(A.x+(B.x-A.x)*u0,A.y+(B.y-A.y)*u0,A.x+(B.x-A.x)*u1,A.y+(B.y-A.y)*u1);g.addColorStop(0,'rgba(124,196,255,0)');g.addColorStop(1,'rgba(124,196,255,.95)');x.strokeStyle=g;x.lineWidth=2*d;x.beginPath();x.moveTo(A.x+(B.x-A.x)*u0,A.y+(B.y-A.y)*u0);x.lineTo(A.x+(B.x-A.x)*u1,A.y+(B.y-A.y)*u1);x.stroke();
  if(p.u>=1){B.g=1;Q.splice(i,1);if(p.hops>0){const o=E.filter(e=>e[0]===p.b||e[1]===p.b).map(e=>e[0]===p.b?e[1]:e[0]).filter(j=>j!==p.a);if(o.length)Q.push({a:p.b,b:o[R()*o.length|0],u:0,hops:p.hops-1})}}}
 for(const q of N){x.fillStyle=`rgba(200,225,255,${.3+q.g*.65})`;x.beginPath();x.arc(q.x,q.y,(2+q.g*2.5)*d,0,7);x.fill()}}
'''),
("meteor-shower","Meteor Shower","Shooting stars streak across a calm, softly twinkling night sky.",["space","night"],"#03040a",r'''
let st=[],me=[];onsize=()=>{st=Array.from({length:Math.floor(w*h/(5000*d*d))},()=>({x:R()*w,y:R()*h,r:(R()*1.1+.3)*d,ph:R()*6}));me=[]};
function frame(){const g=x.createLinearGradient(0,0,0,h);g.addColorStop(0,'#03040a');g.addColorStop(1,'#0b1025');x.fillStyle=g;x.fillRect(0,0,w,h);x.fillStyle='#fff';
 for(const s of st){x.globalAlpha=.35+.35*Math.sin(T*.8+s.ph);x.fillRect(s.x,s.y,s.r,s.r)}x.globalAlpha=1;
 if(R()<.03&&me.length<6)me.push({x:R()*w*1.2,y:-20*d-R()*h*.2,v:(9+R()*7)*d,l:(80+R()*140)*d,life:1});
 const dx=-.82,dy=.57;for(let i=me.length-1;i>=0;i--){const q=me[i];q.x+=dx*q.v;q.y+=dy*q.v;q.life-=.008;const k=x.createLinearGradient(q.x,q.y,q.x-dx*q.l,q.y-dy*q.l);k.addColorStop(0,`rgba(255,255,255,${q.life})`);k.addColorStop(1,'rgba(160,190,255,0)');x.strokeStyle=k;x.lineWidth=1.6*d;x.lineCap='round';x.beginPath();x.moveTo(q.x,q.y);x.lineTo(q.x-dx*q.l,q.y-dy*q.l);x.stroke();if(q.life<=0||q.y>h+q.l||q.x<-q.l)me.splice(i,1)}}
'''),
("spirograph","Spirograph","A pen traces looping spirograph curves whose gears slowly change size.",["generative","math"],"#0a0a0d",r'''
let px=null,py=null,th=0;onsize=()=>{x.fillStyle='#0a0a0d';x.fillRect(0,0,w,h);px=null};
function frame(){x.fillStyle='rgba(10,10,13,.03)';x.fillRect(0,0,w,h);const s=Math.min(w,h)*.42,rr=.37+.06*Math.sin(T*.03),pp=.62+.15*Math.sin(T*.021);x.lineWidth=1.1*d;
 for(let k=0;k<12;k++){th+=.02;const X=((1-rr)*Math.cos(th)+pp*Math.cos((1-rr)/rr*th))*s*.75,Y=((1-rr)*Math.sin(th)-pp*Math.sin((1-rr)/rr*th))*s*.75,nx=w/2+X,ny=h/2+Y;if(px!==null){x.strokeStyle=`hsla(${(th*4)%360},70%,68%,.7)`;x.beginPath();x.moveTo(px,py);x.lineTo(nx,ny);x.stroke()}px=nx;py=ny}}
'''),
("iron-filings","Iron Filings","Iron filings on paper turn to line up with the field of two magnets; the pointer moves one.",["physics","interactive"],"#ecebe6",r'''
let F=[];onsize=()=>{F=[];const g=18*d;for(let y=g/2;y<h;y+=g)for(let X=g/2;X<w;X+=g)F.push({x:X+(R()-.5)*g*.6,y:y+(R()-.5)*g*.6,a:R()*6,l:(5+R()*5)*d})};
function frame(){x.clearRect(0,0,w,h);const s=Math.min(w,h)*.16,ca=Math.cos(T*.2),sa=Math.sin(T*.2),ax=w/2-ca*s,ay=h/2-sa*s,bx=m.x>0?m.x:w/2+ca*s,by=m.x>0?m.y:h/2+sa*s;
 x.strokeStyle='#2b2b2e';x.lineWidth=1.3*d;x.lineCap='round';x.beginPath();
 for(const f of F){const d1x=f.x-ax,d1y=f.y-ay,d2x=f.x-bx,d2y=f.y-by,r1=Math.pow(d1x*d1x+d1y*d1y,1.5)+1,r2=Math.pow(d2x*d2x+d2y*d2y,1.5)+1,ex=d1x/r1-d2x/r2,ey=d1y/r1-d2y/r2;let da=Math.atan2(ey,ex)-f.a;da=Math.atan2(Math.sin(2*da),Math.cos(2*da))/2;f.a+=da*.12;const cx=Math.cos(f.a)*f.l/2,cy=Math.sin(f.a)*f.l/2;x.moveTo(f.x-cx,f.y-cy);x.lineTo(f.x+cx,f.y+cy)}x.stroke();
 for(const [px,py,col] of [[ax,ay,'#d94c3d'],[bx,by,'#3d6fd9']]){x.fillStyle=col;x.beginPath();x.arc(px,py,7*d,0,7);x.fill()}}
'''),
("pendulum-wave","Pendulum Wave","A row of pendulums with slightly different lengths drift in and out of beautiful waves.",["physics","minimal"],"#08090c",r'''
function frame(){x.fillStyle='rgba(8,9,12,.2)';x.fillRect(0,0,w,h);const n=24,span=Math.min(w*.8,h*1.4),A=h*.3;
 for(let i=0;i<n;i++){const k=i/(n-1),px=w/2+(k-.5)*span,py=h/2+A*Math.cos(6.283*(51+i)/60*T);x.strokeStyle='rgba(255,255,255,.05)';x.lineWidth=d;x.beginPath();x.moveTo(px,h/2-A);x.lineTo(px,h/2+A);x.stroke();x.fillStyle=`hsl(${190+k*140},80%,68%)`;x.beginPath();x.arc(px,py,5*d,0,7);x.fill()}}
'''),
("soft-bounce","Soft Bounce","Glossy pastel balls bouncing and colliding with real physics; hold the pointer to push them away.",["physics","playful","interactive"],"#f2f1ee",r'''
let B=[];const COL=['#ff8a80','#ffd180','#80d8ff','#b9f6ca','#ea80fc','#ffab91','#82b1ff','#ccff90','#f8bbd0'];
onsize=()=>{const s=Math.min(w,h);B=COL.map(c=>({x:R()*w,y:R()*h*.5,vx:(R()-.5)*8*d,vy:0,r:s*(.04+R()*.05),c}))};
function frame(){x.clearRect(0,0,w,h);
 for(const b of B){b.vy+=.35*d;b.x+=b.vx;b.y+=b.vy;if(b.y>h-b.r){b.y=h-b.r;b.vy*=-.86;if(Math.abs(b.vy)<4*d)b.vy=-(10+R()*6)*d;b.vx*=.995}if(b.x<b.r){b.x=b.r;b.vx=Math.abs(b.vx)}if(b.x>w-b.r){b.x=w-b.r;b.vx=-Math.abs(b.vx)}if(m.down&&m.x>0){const dx=b.x-m.x,dy=b.y-m.y,dd=Math.hypot(dx,dy)+1;if(dd<200*d){b.vx+=dx/dd*2*d;b.vy+=dy/dd*2*d}}}
 for(let i=0;i<B.length;i++)for(let j=i+1;j<B.length;j++){const a=B[i],b=B[j],dx=b.x-a.x,dy=b.y-a.y,dd=Math.hypot(dx,dy),mn=a.r+b.r;if(dd<mn&&dd>0){const nx=dx/dd,ny=dy/dd,ov=(mn-dd)/2;a.x-=nx*ov;a.y-=ny*ov;b.x+=nx*ov;b.y+=ny*ov;const ma=a.r*a.r,mb=b.r*b.r,rv=(b.vx-a.vx)*nx+(b.vy-a.vy)*ny;if(rv<0){const imp=2*rv/(ma+mb)*.9;a.vx+=imp*mb*nx;a.vy+=imp*mb*ny;b.vx-=imp*ma*nx;b.vy-=imp*ma*ny}}}
 for(const b of B){x.fillStyle='rgba(0,0,0,.07)';x.beginPath();x.ellipse(b.x,h-2*d,b.r*(.6+.4*b.y/h),b.r*.15,0,0,7);x.fill();const g=x.createRadialGradient(b.x-b.r*.35,b.y-b.r*.4,b.r*.1,b.x,b.y,b.r);g.addColorStop(0,'#fff');g.addColorStop(.25,b.c);g.addColorStop(1,b.c);x.fillStyle=g;x.beginPath();x.arc(b.x,b.y,b.r,0,7);x.fill()}}
'''),
]
for slug, name, summary, tags, bg, js in C:
    fx(slug, name, "Particles", summary, ["canvas", "particles"] + tags, CV, cv(bg, js))

# ================================================================ BACKGROUNDS
import random
rnd = random.Random(13)

def stars(n, size):
    return ",".join(f"{rnd.uniform(0,100):.1f}vw {rnd.uniform(0,100):.1f}vh 0 {size} #fff" for _ in range(n))

def fleck():
    cols = ["#c9573f", "#e8b04a", "#2f3e5c", "#8fa98a", "#d9cfc1", "#1d1d1f", "#e7a58c"]
    out = []
    for i in range(80):
        s = rnd.uniform(.6, 2.8)
        br = "%d%% %d%% %d%% %d%%" % tuple(rnd.randint(30, 70) for _ in range(4))
        out.append(f'<i style="left:{rnd.uniform(-2,100):.1f}vw;top:{rnd.uniform(-2,100):.1f}vh;width:{s:.2f}vmin;height:{s*rnd.uniform(.6,1.4):.2f}vmin;border-radius:{br};background:{rnd.choice(cols)};--r:{rnd.randint(0,360)}deg;animation-delay:-{rnd.uniform(0,30):.1f}s"></i>')
    return "".join(out)

def shapes():
    cols = ["#ff8a65", "#4db6ac", "#5c6bc0", "#ffd54f", "#1d1d1f"]
    kinds = ["ring", "dotc", "tri", "pill", "sq"]
    out = []
    for i in range(16):
        k = kinds[i % 5]
        out.append(f'<i class="{k}" style="left:{rnd.uniform(3,90):.0f}vw;top:{rnd.uniform(3,85):.0f}vh;--c:{rnd.choice(cols)};--s:{rnd.uniform(4,9):.1f}vmin;animation-duration:{rnd.uniform(14,26):.0f}s;animation-delay:-{rnd.uniform(0,20):.0f}s"></i>')
    return "".join(out)

GRAIN = "url(\"data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' width='220' height='220'%3E%3Cfilter id='n'%3E%3CfeTurbulence type='fractalNoise' baseFrequency='.85' numOctaves='3' stitchTiles='stitch'/%3E%3C/filter%3E%3Crect width='100%25' height='100%25' filter='url(%23n)'/%3E%3C/svg%3E\")"

POINTER_JS = "let auto=true;function at(px,py){document.body.style.setProperty('--x',px+'px');document.body.style.setProperty('--y',py+'px')}addEventListener('pointermove',e=>{auto=false;at(e.clientX,e.clientY)});(function l(t){if(auto){at(innerWidth/2+Math.sin(t/1500)*innerWidth*.32,innerHeight/2+Math.sin(t/1100)*innerHeight*.28);requestAnimationFrame(l)}})(0);"

CSSBG = [
("conic-aura","Conic Aura","A blurred ring of spectrum color slowly turning behind a dark center, like a product reveal.",
 ".a{position:fixed;left:50%;top:50%;width:90vmax;height:90vmax;margin:-45vmax 0 0 -45vmax;border-radius:50%;background:conic-gradient(from 0deg,#ff6b9a,#ffb36b,#ffe76b,#6bffb8,#6bb8ff,#b86bff,#ff6b9a);filter:blur(80px);opacity:.45;animation:sp 24s linear infinite}.v{position:fixed;inset:0;background:radial-gradient(circle at 50% 50%,#050507 0,#05050700 32%,#05050700 45%,#050507 78%)}body{background:#050507}@keyframes sp{to{transform:rotate(1turn)}}",
 '<div class="a"></div><div class="v"></div>'),
("grain-wash","Grain Wash","Soft pastel color pools under a fine film grain, drifting like a printed poster.",
 "body{background:radial-gradient(at 15% 20%,#ff9a8b 0,transparent 55%),radial-gradient(at 85% 30%,#8bb6ff 0,transparent 55%),radial-gradient(at 50% 90%,#c9a7ff 0,transparent 60%),#f6efe9;background-size:160% 160%;animation:mv 18s ease-in-out infinite alternate}body::after{content:'';position:fixed;inset:-50%;background:" + GRAIN + ";opacity:.32;mix-blend-mode:multiply;animation:gr 1.2s steps(3) infinite}@keyframes mv{to{background-position:100% 100%}}@keyframes gr{33%{transform:translate(-3%,2%)}66%{transform:translate(2%,-3%)}}"),
("tile-wave","Tile Wave","A grid of rounded tiles lit by a slow diagonal wave of light.",
 "body{background:#0b0b0e}#g{position:fixed;inset:0;display:grid;justify-content:center;align-content:center}#g i{border-radius:22%;background:#16161b;animation:sh 5s ease-in-out infinite;animation-delay:calc(var(--k) * -.09s)}@keyframes sh{0%,100%{background:#16161b;transform:scale(.9)}50%{background:#2c3352;transform:scale(1)}}",
 '<div id="g"></div>',
 "const g=document.getElementById('g');function build(){g.innerHTML='';const t=Math.min(innerWidth,innerHeight)*.085,cs=Math.ceil(innerWidth/t)+1,rs=Math.ceil(innerHeight/t)+1;g.style.gridTemplateColumns=`repeat(${cs},${t*.84}px)`;g.style.gridAutoRows=t*.84+'px';g.style.gap=t*.16+'px';for(let r=0;r<rs;r++)for(let c=0;c<cs;c++){const i=document.createElement('i');i.style.setProperty('--k',r+c);g.appendChild(i)}}build();addEventListener('resize',build);"),
("soft-columns","Soft Columns","Rows of translucent gradient columns rising and falling like a calm equalizer.",
 "body{box-sizing:border-box;background:linear-gradient(#0d0c14,#1b1630);display:flex;align-items:flex-end;gap:.6vw;padding:0 2vw}.c{flex:1;height:40vh;border-radius:1vw 1vw 0 0;background:linear-gradient(hsl(var(--h) 80% 72% / .5),hsl(var(--h) 80% 60% / 0));transform-origin:bottom;animation:gr 7s ease-in-out infinite alternate}@keyframes gr{from{transform:scaleY(.35)}to{transform:scaleY(1.6)}}",
 "".join(f'<i class="c" style="--h:{220+i*5};animation-delay:-{(i*1.37)%7:.2f}s;animation-duration:{6+(i*53)%5}s"></i>' for i in range(24))),
("sonar","Sonar","Thin rings expanding from the center in a slow, steady pulse.",
 "body{background:radial-gradient(circle,#0f1a22,#060a0d 70%)}.r{position:fixed;left:50%;top:50%;border-radius:50%;border:1px solid #6ee7d8;transform:translate(-50%,-50%);opacity:0;animation:s 6s cubic-bezier(.2,.6,.3,1) infinite}.r:nth-child(2){animation-delay:1.2s}.r:nth-child(3){animation-delay:2.4s}.r:nth-child(4){animation-delay:3.6s}.r:nth-child(5){animation-delay:4.8s}.dot{position:fixed;left:50%;top:50%;width:10px;height:10px;margin:-5px;border-radius:50%;background:#6ee7d8;box-shadow:0 0 20px #6ee7d8;animation:p 6s ease-in-out infinite}@keyframes s{0%{width:0;height:0;opacity:0}10%{opacity:.7}100%{width:150vmax;height:150vmax;opacity:0}}@keyframes p{0%,100%{transform:scale(1)}10%{transform:scale(1.5)}}",
 '<i class="r"></i><i class="r"></i><i class="r"></i><i class="r"></i><i class="r"></i><i class="dot"></i>'),
("linen-light","Linen Light","A woven linen texture with a soft band of light sliding across it.",
 "body{background-color:#f3efe8;background-image:repeating-linear-gradient(0deg,#0000000a 0 1px,transparent 1px 3px),repeating-linear-gradient(90deg,#0000000a 0 1px,transparent 1px 3px)}body::before{content:'';position:fixed;inset:0;background:radial-gradient(ellipse at center,transparent 40%,#8a7a6022)}body::after{content:'';position:fixed;inset:-50%;background:linear-gradient(105deg,transparent 42%,#ffffffaa 50%,transparent 58%);mix-blend-mode:soft-light;animation:sw 9s ease-in-out infinite alternate}@keyframes sw{from{transform:translateX(-35%)}to{transform:translateX(35%)}}"),
("goo-field","Goo Field","Soft violet blobs that stretch and merge with a gooey liquid edge.",
 "body{background:#f5f2ff}.g{position:fixed;inset:0;filter:url(#goo)}.g i{position:absolute;border-radius:50%;animation:mv var(--t) ease-in-out infinite alternate}@keyframes mv{to{transform:translate(var(--x),var(--y))}}",
 '<svg width="0" height="0" style="position:absolute"><filter id="goo"><feGaussianBlur in="SourceGraphic" stdDeviation="18"/><feColorMatrix values="1 0 0 0 0  0 1 0 0 0  0 0 1 0 0  0 0 0 30 -12"/></filter></svg><div class="g">' + "".join(f'<i style="left:{rnd.uniform(10,75):.0f}vw;top:{rnd.uniform(10,70):.0f}vh;width:{s:.0f}vmin;height:{s:.0f}vmin;background:{c};--x:{rnd.uniform(-25,25):.0f}vmin;--y:{rnd.uniform(-25,25):.0f}vmin;--t:{rnd.uniform(7,13):.1f}s;animation-delay:-{rnd.uniform(0,10):.1f}s"></i>' for s, c in zip([26,20,24,16,18,22,14,19,17], ["#7b6cf6","#9d8df8","#6a5ae0","#b3a6ff","#8573f2","#7b6cf6","#a596ff","#6f60ea","#9182f6"])) + '</div>'),
("drifting-stars","Drifting Stars","Three layers of stars drifting upward at different speeds for quiet depth.",
 "body{background:linear-gradient(#05060d,#141a33)}.s{position:fixed;left:0;top:0;width:1px;height:1px;border-radius:50%;animation:up linear infinite}.s::after{content:'';position:absolute;left:0;top:100vh;width:1px;height:1px;border-radius:50%;box-shadow:inherit}.s1{box-shadow:" + stars(90, "1px") + ";animation-duration:160s;opacity:.5}.s2{box-shadow:" + stars(50, "1.5px") + ";animation-duration:100s;opacity:.75}.s3{box-shadow:" + stars(22, "2px") + ";animation-duration:60s;animation-name:up,tw;animation-duration:60s,7s;animation-timing-function:linear,ease-in-out}@keyframes up{to{transform:translateY(-100vh)}}@keyframes tw{0%,100%{opacity:1}50%{opacity:.5}}",
 '<i class="s s1"></i><i class="s s2"></i><i class="s s3"></i>'),
("pastel-sky","Pastel Sky","Soft white clouds drifting across a pink and blue evening sky.",
 "body{background:linear-gradient(#a8c8ec,#f3d9e4 75%,#fbe8d8)}.cl{position:fixed;width:40vmax;height:12vmax;border-radius:50%;background:#fff;filter:blur(28px);opacity:.75;animation:dr linear infinite}.cl::before{content:'';position:absolute;width:55%;height:140%;left:15%;top:-55%;border-radius:50%;background:inherit}@keyframes dr{from{transform:translateX(-50vmax)}to{transform:translateX(calc(100vw + 10vmax))}}",
 "".join(f'<i class="cl" style="top:{tp}vh;animation-duration:{du}s;animation-delay:-{de}s;transform:scale({sc})"></i>' for tp, du, de, sc in [(8,70,10,1),(28,95,60,.7),(48,80,30,1.2),(66,110,85,.8),(18,120,5,.6),(58,90,50,1)])),
("gingham","Gingham","A classic gingham check in soft red, sliding slowly on the diagonal.",
 "body{background-color:#fbf7f2;background-image:linear-gradient(90deg,#e86f6f55 50%,transparent 50%),linear-gradient(#e86f6f55 50%,transparent 50%);background-size:48px 48px;animation:gi 8s linear infinite}@keyframes gi{to{background-position:48px 48px,48px 48px}}"),
("terrazzo","Terrazzo","Chips of colored stone scattered across a warm plaster surface, turning very slowly.",
 "body{background:#efe9e1}i{position:fixed;transform:rotate(var(--r));animation:tz 30s ease-in-out infinite alternate}@keyframes tz{to{transform:rotate(calc(var(--r) + 40deg)) translate(.6vmin,.4vmin)}}",
 fleck()),
("floating-shapes","Floating Shapes","Playful rings, pills and triangles bobbing gently over a cream backdrop.",
 "body{background:#fff7ef}i{position:fixed;width:var(--s);height:var(--s);animation:fl ease-in-out infinite alternate}.ring{border:.9vmin solid var(--c);border-radius:50%;box-sizing:border-box}.dotc{background:var(--c);border-radius:50%;transform:scale(.6)}.tri{background:var(--c);clip-path:polygon(50% 0,100% 100%,0 100%)}.pill{background:var(--c);height:calc(var(--s) * .4);border-radius:99px}.sq{border:.9vmin solid var(--c);border-radius:20%;box-sizing:border-box}@keyframes fl{0%{transform:translate(0,0) rotate(0)}100%{transform:translate(3vmin,-4vmin) rotate(60deg)}}",
 shapes()),
("twisting-squares","Twisting Squares","Nested rounded squares that twist in sequence, making a soft spiral tunnel.",
 "body{background:#0c0b12}.q{position:fixed;left:50%;top:50%;width:calc(var(--i) * 7vmin);height:calc(var(--i) * 7vmin);border:1px solid hsl(calc(250 + var(--i) * 8) 70% 70% / .55);border-radius:14%;transform:translate(-50%,-50%);animation:tw 8s cubic-bezier(.65,0,.35,1) infinite;animation-delay:calc(var(--i) * -.12s)}@keyframes tw{0%,100%{transform:translate(-50%,-50%) rotate(0)}50%{transform:translate(-50%,-50%) rotate(90deg)}}",
 "".join(f'<i class="q" style="--i:{i}"></i>' for i in range(1, 17))),
("stage-lights","Stage Lights","Two warm and cool spotlights sweeping across a dark stage, crossing in the middle.",
 "body{background:#07060a}.b{position:fixed;bottom:0;width:40vmax;height:130vh;margin-left:-20vmax;clip-path:polygon(50% 100%,0 0,100% 0);transform-origin:50% 100%;filter:blur(6px);mix-blend-mode:screen;animation:sw 9s ease-in-out infinite alternate}.l{left:20%;--a:-28deg;--b:30deg;background:linear-gradient(to top,#fff6dccc,#ffe6b000 85%)}.r{left:80%;--a:28deg;--b:-30deg;animation-delay:-4.5s;background:linear-gradient(to top,#dce8ffcc,#b0c8ff00 85%)}.f{position:fixed;inset:auto 0 0;height:30vh;background:radial-gradient(ellipse at 50% 100%,#ffffff1c,transparent 70%)}@keyframes sw{from{transform:rotate(var(--a))}to{transform:rotate(var(--b))}}",
 '<i class="b l"></i><i class="b r"></i><i class="f"></i>'),
("venetian-blinds","Venetian Blinds","Window blinds that tilt open in a ripple to show a sunset gradient behind.",
 "body{background:linear-gradient(120deg,#ff9a76,#ffd36e 45%,#7ec8e3);perspective:900px;display:flex;flex-direction:column}.s{flex:1;background:linear-gradient(#f4f1ec,#d9d4cc);animation:fl 7s ease-in-out infinite;animation-delay:calc(var(--i) * .1s);box-shadow:0 1px 0 #0000001a}@keyframes fl{0%,20%,100%{transform:rotateX(0)}50%,70%{transform:rotateX(78deg)}}",
 "".join(f'<i class="s" style="--i:{i}"></i>' for i in range(14))),
("bauhaus-tiles","Bauhaus Tiles","A grid of bold geometric tiles in muted colors, one turning at a time.",
 "body{background:#f0ece2}#g{position:fixed;inset:0;display:grid}#g i{position:relative;overflow:hidden}#g i::after{content:'';position:absolute;inset:0;background:var(--b);transform:rotate(var(--r));transition:transform .9s cubic-bezier(.65,0,.35,1)}#g .q::after{border-radius:100% 0 0 0}#g .h::after{background:radial-gradient(circle at 50% 100%,var(--b) 49.5%,transparent 50%)}#g .t::after{clip-path:polygon(0 0,100% 0,0 100%)}",
 '<div id="g"></div>',
 "const g=document.getElementById('g'),C=['#e4572e','#f3a712','#29335c','#a8c686','#f0ece2'];function build(){g.innerHTML='';const s=Math.max(60,Math.min(innerWidth,innerHeight)/5),cs=Math.ceil(innerWidth/s),rs=Math.ceil(innerHeight/s);g.style.gridTemplateColumns=`repeat(${cs},${s}px)`;g.style.gridAutoRows=s+'px';for(let i=0;i<cs*rs;i++){const t=document.createElement('i'),a=C[Math.random()*5|0];let b=C[Math.random()*5|0];if(b===a)b=C[(C.indexOf(a)+2)%5];t.style.background=a;t.style.setProperty('--b',b);t.dataset.r=(Math.random()*4|0)*90;t.style.setProperty('--r',t.dataset.r+'deg');t.className=['q','h','t'][Math.random()*3|0];g.appendChild(t)}}build();addEventListener('resize',build);if(!matchMedia('(prefers-reduced-motion:reduce)').matches)setInterval(()=>{const t=g.children[Math.random()*g.children.length|0];if(!t)return;t.dataset.r=+t.dataset.r+90;t.style.setProperty('--r',t.dataset.r+'deg')},650);"),
("orbit-lines","Orbit Lines","Concentric dashed orbits turning at different speeds around a small glowing sun.",
 "body{background:radial-gradient(circle,#101528,#05060c 75%)}svg{position:fixed;inset:0;width:100%;height:100%}.o{transform-origin:0 0;transform-box:view-box;animation:sp linear infinite}@keyframes sp{to{transform:rotate(1turn)}}",
 '<svg viewBox="-100 -100 200 200" preserveAspectRatio="xMidYMid slice"><defs><radialGradient id="sun"><stop offset="0" stop-color="#fff4d6"/><stop offset=".4" stop-color="#ffcf7a"/><stop offset="1" stop-color="#ff9f4a" stop-opacity="0"/></radialGradient></defs><circle r="14" fill="url(#sun)"/>' + "".join(f'<g class="o" style="animation-duration:{18+i*9}s;animation-direction:{"reverse" if i%2 else "normal"}"><circle r="{12+i*10}" fill="none" stroke="#ffffff" stroke-opacity=".16" stroke-width=".35" stroke-dasharray="{[1,2,0.6,3,1.5,0.4,2.5,1][i]} {[2,1.5,2.5,1,3,2,1.2,2.2][i]}"/>' + (f'<circle cx="{12+i*10}" r="{1.2+(i%3)*.5}" fill="{["#8ab4ff","#ffd38a","#ff9a8a","#a8f0d0"][i%4]}"/>' if i % 2 == 0 or i == 5 else "") + '</g>' for i in range(8)) + '</svg>'),
("grid-reveal","Grid Reveal","A faint grid that lights up in a soft circle following the pointer, or wandering on its own.",
 "body{background:#0a0a0c}.g{position:fixed;inset:0;background-image:linear-gradient(#ffffff0d 1px,transparent 1px),linear-gradient(90deg,#ffffff0d 1px,transparent 1px);background-size:44px 44px}.hi{background-image:linear-gradient(#8fb4ffcc 1px,transparent 1px),linear-gradient(90deg,#8fb4ffcc 1px,transparent 1px);-webkit-mask:radial-gradient(circle 22vmin at var(--x,50%) var(--y,50%),#000,transparent);mask:radial-gradient(circle 22vmin at var(--x,50%) var(--y,50%),#000,transparent)}.glow{position:fixed;inset:0;background:radial-gradient(circle 30vmin at var(--x,50%) var(--y,50%),#5a7dff22,transparent)}",
 '<div class="g"></div><div class="g hi"></div><div class="glow"></div>', POINTER_JS),
("sunset-bands","Sunset Bands","Horizontal bands of blurred sunset color that slowly breathe and shift.",
 "body{background:#2a1838;display:flex;flex-direction:column}.b{flex:1;filter:blur(30px);transform:scaleX(1.3);animation:br 12s ease-in-out infinite alternate}@keyframes br{from{transform:scaleX(1.3) translateY(-3vh)}to{transform:scaleX(1.3) translateY(3vh);filter:blur(30px) hue-rotate(-12deg)}}",
 "".join(f'<i class="b" style="background:{c};animation-delay:-{i*1.7:.1f}s"></i>' for i, c in enumerate(["#2d1b4e","#5b2a6e","#a8436e","#e2665f","#f59b6a","#fbc98a","#fde3b4"]))),
]
for row in CSSBG:
    slug, name, summary, style = row[:4]
    html = row[4] if len(row) > 4 else ""
    js = row[5] if len(row) > 5 else ""
    fx(slug, name, "Backgrounds", summary, ["css", "background"] + (["interactive"] if "pointer" in summary else []), BG, page(style, html, js))

CVBG = [
("silk-threads","Silk Threads","Dozens of fine colored threads flowing together like a ribbon in water.",["lines","generative"],"#0a0a0f",r'''
function frame(){x.clearRect(0,0,w,h);const n=60;for(let i=0;i<n;i++){const k=i/(n-1);x.beginPath();for(let s=0;s<=60;s++){const u=s/60,X=u*w,Y=h*.5+Math.sin(u*3.2+T*.35+k*1.6)*h*.18*(.6+.4*Math.sin(T*.2+k*3))+Math.sin(u*7+T*.5-k*2)*h*.03+(k-.5)*h*.22*Math.sin(u*Math.PI);if(s)x.lineTo(X,Y);else x.moveTo(X,Y)}x.strokeStyle=`hsla(${210+k*120},70%,65%,${.12+.25*Math.sin(k*Math.PI)})`;x.lineWidth=d;x.stroke()}}
'''),
("circuit-traces","Circuit Traces","Glowing circuit traces grow across a dark board, ending in pads, then slowly fade.",["tech","generative"],"#06140f",r'''
let A=[],g=14,fr=0;const DIRS=[[1,0],[1,1],[0,1],[-1,1],[-1,0],[-1,-1],[0,-1],[1,-1]];
onsize=()=>{g=14*d;x.fillStyle='#06140f';x.fillRect(0,0,w,h);A=[]};
function frame(){if(++fr%3)return;x.fillStyle='rgba(6,20,15,.02)';x.fillRect(0,0,w,h);
 if(A.length<26&&R()<.6){const k=(R()*4|0)*2,sx=Math.round(R()*w/g)*g,sy=Math.round(R()*h/g)*g;A.push({x:sx,y:sy,k,life:20+R()*60|0});x.fillStyle='rgba(120,255,190,.8)';x.fillRect(sx-2*d,sy-2*d,4*d,4*d)}
 x.lineWidth=2*d;x.lineCap='round';x.strokeStyle='rgba(80,220,160,.75)';
 for(let i=A.length-1;i>=0;i--){const a=A[i];if(R()<.12)a.k=(a.k+(R()<.5?1:7))%8;const D=DIRS[a.k],nx=a.x+D[0]*g,ny=a.y+D[1]*g;x.beginPath();x.moveTo(a.x,a.y);x.lineTo(nx,ny);x.stroke();a.x=nx;a.y=ny;
  if(--a.life<0||nx<0||ny<0||nx>w||ny>h){x.fillStyle='#06140f';x.beginPath();x.arc(nx,ny,3.5*d,0,7);x.fill();x.strokeStyle='rgba(120,255,190,.9)';x.stroke();x.strokeStyle='rgba(80,220,160,.75)';A.splice(i,1)}}}
'''),
("oscilloscope","Oscilloscope","A glowing green trace dancing across a phosphor screen with a faint grid.",["retro","tech"],"#040a08",r'''
function frame(){x.fillStyle='rgba(4,10,8,.25)';x.fillRect(0,0,w,h);const gs=Math.min(w,h)/8;x.strokeStyle='rgba(120,255,200,.05)';x.lineWidth=d;x.beginPath();for(let X=(w/2)%gs;X<w;X+=gs){x.moveTo(X,0);x.lineTo(X,h)}for(let Y=(h/2)%gs;Y<h;Y+=gs){x.moveTo(0,Y);x.lineTo(w,Y)}x.stroke();
 x.beginPath();for(let i=0;i<=400;i++){const u=i/400,env=Math.sin(u*Math.PI),Y=h/2+env*(Math.sin(u*12+T*2.2)*.6+Math.sin(u*31-T*3.1)*.25+Math.sin(u*5+T*.7)*.4)*h*.18;if(i)x.lineTo(u*w,Y);else x.moveTo(0,Y)}x.strokeStyle='#7dffc8';x.lineWidth=2*d;x.shadowBlur=14*d;x.shadowColor='#3dffb0';x.stroke();x.shadowBlur=0}
'''),
("pixel-shimmer","Pixel Shimmer","A field of soft pixels fading in and out under a slow wave of color.",["pixel","calm"],"#08090d",r'''
let G=[],cs=16,cols=0,rows=0;onsize=()=>{cs=16*d;cols=Math.ceil(w/cs);rows=Math.ceil(h/cs);G=Array.from({length:cols*rows},()=>({a:0,t:R()*.4}))};
function frame(){x.clearRect(0,0,w,h);for(let j=0;j<rows;j++)for(let i=0;i<cols;i++){const q=G[j*cols+i];if(R()<.004)q.t=R()<.7?R()*.15:.25+R()*.45;q.a+=(q.t-q.a)*.03;const wv=.5+.5*Math.sin(i*.12+j*.08-T*.8);x.fillStyle=`hsla(${220+wv*40},70%,${55+wv*15}%,${q.a})`;x.fillRect(i*cs+d,j*cs+d,cs-2*d,cs-2*d)}}
'''),
("color-fog","Color Fog","Thick, soft fog of pink and lavender light rolling slowly across the screen.",["soft","gradient"],"#c9a0d8",r'''
const o=document.createElement('canvas'),ox=o.getContext('2d');o.width=64;o.height=40;const im=ox.createImageData(64,40);c.style.filter='blur(24px) saturate(120%)';c.style.transform='scale(1.08)';
function frame(){for(let j=0;j<40;j++)for(let i=0;i<64;i++){const v=(Math.sin(i*.13+T*.25)+Math.sin(j*.19-T*.2)+Math.sin((i+j)*.09+T*.15)+Math.sin(Math.hypot(i-32,j-20)*.18-T*.3))/4,u=Math.sin(i*.07-j*.11+T*.12),k=(j*64+i)*4;im.data[k]=200+v*55;im.data[k+1]=150+u*60-v*20;im.data[k+2]=210+u*40;im.data[k+3]=255}ox.putImageData(im,0,0);x.imageSmoothingEnabled=true;x.drawImage(o,0,0,w,h)}
'''),
("ridge-lines","Ridge Lines","Stacked white ridge lines that rise and fall in the middle, each hiding the one behind.",["minimal","data"],"#0b0b0c",r'''
function frame(){x.fillStyle='#0b0b0c';x.fillRect(0,0,w,h);const n=34,top=h*.2,gap=h*.62/n,lw=Math.min(w*.6,h*.8),x0=(w-lw)/2;x.lineWidth=1.3*d;x.strokeStyle='#f2f2f2';
 for(let j=0;j<n;j++){const by=top+j*gap,pts=[];for(let i=0;i<=120;i++){const u=i/120,cx=u-.5,env=Math.exp(-cx*cx*28),v=Math.max(0,env*(Math.sin(u*23+j*1.7+T*1.3)*.5+Math.sin(u*41-j*.9-T*1.7)*.3+Math.sin(u*9+j*.4+T*.6)*.5+1)*.5);pts.push([x0+u*lw,by-v*gap*4.5])}
  x.beginPath();pts.forEach((p,i)=>i?x.lineTo(p[0],p[1]):x.moveTo(p[0],p[1]));x.lineTo(x0+lw,by+gap*2);x.lineTo(x0,by+gap*2);x.closePath();x.fillStyle='#0b0b0c';x.fill();
  x.beginPath();pts.forEach((p,i)=>i?x.lineTo(p[0],p[1]):x.moveTo(p[0],p[1]));x.stroke()}}
'''),
]
for slug, name, summary, tags, bg, js in CVBG:
    fx(slug, name, "Backgrounds", summary, ["canvas", "background"] + tags, CV, cv(bg, js))
