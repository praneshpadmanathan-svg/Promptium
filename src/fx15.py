# Batch 15: lighting and atmosphere in the spirit of award-winning luxury sites
# (watchmakers, jewellers, architecture, perfume). 80 effects across Shaders,
# Backgrounds and Particles. All original work: no brands, no external libraries.
from fx1 import fx, FX
from fx3 import shader
from fx8 import page, BG

_START = len(FX)


def SH(slug, name, summary, tags, params, body, cat="Shaders"):
    """One full-screen fragment shader (fx3 template: DPR capped at 2, still frame on reduced motion)."""
    fx(slug, name, cat, summary + " WebGL, one fragment shader.", ["webgl", "shader"] + tags,
       params + [("t multiplier", "overall drift speed")], shader(body))


def cvr(bg, js, warm=1):
    """Full-screen 2D canvas. js defines frame() and may set onsize. Reduced motion renders a still."""
    return r'''
<canvas id="c"></canvas>
<style>html,body{margin:0;height:100%;overflow:hidden;background:''' + bg + r'''}canvas{display:block;width:100vw;height:100vh}</style>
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
'''


def CB(slug, name, summary, tags, params, style, html="", js=""):
    """CSS (plus optional small script) background."""
    fx(slug, name, "Backgrounds", summary, ["css", "background"] + tags, params, page(style, html, js))


def KB(slug, name, summary, tags, params, bg, js, warm=1):
    fx(slug, name, "Backgrounds", summary, ["canvas", "background"] + tags, params, cvr(bg, js, warm))


def KP(slug, name, summary, tags, params, bg, js, warm=1):
    fx(slug, name, "Particles", summary, ["canvas", "particles"] + tags, params, cvr(bg, js, warm))


# ======================================================================== SHADERS 1-20
SH("cathedral-window", "Cathedral Window",
   "Warm sunlight slants down from a high window through dusty air, its shafts slowly shifting while motes drift inside the beam.",
   ["light", "atmosphere", "warm"],
   [("L", "window position"), ("a*18. / a*41.", "shaft density"), ("vec3(1.,.86,.62)", "light colour")],
r"""
vec2 L=vec2(-.75,1.25);vec2 dv=uv-L;float a=atan(dv.x,-dv.y);float dist=length(dv);
float rays=n(vec2(a*18.,t*.05))*.6+n(vec2(a*41.+3.,t*.09))*.4;rays=smoothstep(.3,.95,rays);
float cone=exp(-pow((a-.5)*2.4,2.));float fall=exp(-dist*.5);
float fog=.55+.45*fbm(uv*2.+vec2(t*.03,-t*.02));
float beam=rays*cone*fall*fog;
vec3 base=mix(vec3(.022,.019,.017),vec3(.065,.052,.04),uv.y*.5+.5);
vec2 dp=(uv+vec2(t*.012,-t*.006))*60.;vec2 di=floor(dp),df=fract(dp)-.5;float hr=h(di);vec2 off=vec2(h(di+3.1),h(di+7.7))-.5;
float dust=step(.93,hr)*(1.-smoothstep(.02,.08,length(df-off*.6)))*(.5+.5*sin(t*.7+hr*40.));
col=base+vec3(1.,.86,.62)*beam*.8+vec3(1.,.95,.82)*dust*beam*1.6;
col+=vec3(1.,.9,.72)*.3*exp(-dist*2.2);
col*=1.-.18*dot(uv*.6,uv*.6);
""")

SH("sunlit-pool-tiles", "Sunlit Pool Tiles",
   "Pale aqua mosaic tiles at the bottom of a pool, bent by the water and crossed by a slowly crawling web of caustic light.",
   ["water", "light", "summer"],
   [("tg=w*5.", "tile size"), ("2.6+fl*1.7", "caustic cell scale"), ("vec3(.55,.82,.88)", "tile colour")],
r"""
vec2 w=uv+.035*vec2(fbm(uv*3.+t*.2),fbm(uv*3.-t*.2+4.))-.0175;
vec2 tg=w*5.;vec2 tf=abs(fract(tg)-.5);float grout=smoothstep(.46,.5,max(tf.x,tf.y));
vec3 tile=mix(vec3(.55,.82,.88),vec3(.38,.7,.82),h(floor(tg)));tile=mix(tile,vec3(.88,.95,.96),grout*.7);
float cs=0.;
for(int L=0;L<2;L++){float fl=float(L);vec2 pp=w*(2.6+fl*1.7)+fl*5.;vec2 ci=floor(pp),f=fract(pp);float d1=8.,d2=8.;
 for(int y=-1;y<=1;y++)for(int x=-1;x<=1;x++){vec2 o=vec2(float(x),float(y));vec2 rr=vec2(h(ci+o),h(ci+o+5.3));rr=.5+.45*sin(t*(.45+fl*.2)+6.2832*rr);float dd=length(o+rr-f);if(dd<d1){d2=d1;d1=dd;}else if(dd<d2)d2=dd;}
 cs+=pow(1.-smoothstep(0.,.22,d2-d1),3.)*(1.-fl*.35);}
float depth=.7+.3*(uv.y*.5+.5);
col=tile*vec3(.42,.66,.74)*depth+vec3(.92,1.,1.)*cs*.6;
col=mix(col,vec3(.03,.2,.3),.18*(1.-depth));
""")

SH("sunray-dial", "Sunray Dial",
   "A watch dial with a radial sunray finish: a light sweeps around and the brushed metal answers with a turning bow-tie highlight past gold hour markers.",
   ["watch", "metal", "luxury", "interactive"],
   [("vec3(.03,.07,.18)", "dial colour"), ("la", "light angle (auto + pointer)"), ("gold", "marker and hand colour")],
r"""
float a=atan(uv.y,uv.x),rr=length(uv);float R0=.82;
float la=t*.15+(m.x-.5)*3.;
float brush=n(vec2(a*260.,rr*3.))*.5+n(vec2(a*700.,rr*9.))*.5;
float lobe=pow(abs(cos(a-la)),18.)*.9+pow(abs(cos(a-la)),4.)*.25;
vec3 dial=vec3(.025,.06,.16)+vec3(.35,.5,.85)*lobe*(.6+.5*brush)*smoothstep(0.,.35,rr);
vec3 gold=vec3(.93,.78,.5);
float seg=6.2832/12.;float am=mod(a+seg*.5,seg)-seg*.5;
float mk=(1.-smoothstep(.012,.017,abs(am*rr)))*smoothstep(.6,.605,rr)*(1.-smoothstep(.745,.75,rr));
dial=mix(dial,gold*(.5+.7*pow(abs(cos(a-la)),6.)),mk);
float ha=1.5708-t*.008,ma=1.5708-t*.1;
vec2 e1=vec2(cos(ha),sin(ha)),e2=vec2(cos(ma),sin(ma));
float p1=dot(uv,e1),p2=dot(uv,e2),q1=abs(uv.x*e1.y-uv.y*e1.x),q2=abs(uv.x*e2.y-uv.y*e2.x);
float hh1=(1.-smoothstep(.013,.018,q1))*step(-.06,p1)*step(p1,.44);
float hh2=(1.-smoothstep(.008,.012,q2))*step(-.08,p2)*step(p2,.66);
dial*=1.-.35*(1.-smoothstep(.0,.03,q2-.01))*step(0.,p2)*step(p2,.66);
dial=mix(dial,gold*(.55+.5*pow(abs(cos(ha-la)),3.)),hh1);
dial=mix(dial,gold*(.55+.5*pow(abs(cos(ma-la)),3.)),hh2);
dial=mix(dial,gold*1.05,1.-smoothstep(.024,.03,rr));
float ins=1.-smoothstep(R0-.004,R0,rr);
float bez=smoothstep(R0-.004,R0,rr)*(1.-smoothstep(R0+.075,R0+.08,rr));
vec3 bc=mix(vec3(.22,.2,.17),vec3(1.,.9,.72),pow(.5+.5*cos(a-la+.8),3.))*(.7+.3*n(vec2(a*90.,1.)));
vec3 bg=vec3(.012,.012,.014)*(1.-.3*rr)-vec3(.01)*exp(-max(rr-R0-.08,0.)*8.);
col=mix(mix(max(bg,vec3(0.)),bc,bez),dial,ins);
""")

SH("guilloche-enamel", "Guilloché Enamel",
   "An engine-turned guilloché plate under translucent wine-red enamel; a slow travelling light makes the cut waves glint through the glaze.",
   ["metal", "pattern", "luxury", "interactive"],
   [("150.", "line density"), ("sin(a*24.)", "wave count per ring"), ("enamel", "enamel colour")],
r"""
vec2 q=uv-(m-.5)*.06;float a=atan(q.y,q.x),rr=length(q);
float ph=(rr+.018*sin(a*24.+rr*14.)+.01*sin(a*48.-rr*30.))*150.;
float lit=.5+.5*cos(ph);
float la=t*.25;vec2 ld=vec2(cos(la),sin(la));
vec2 rd=q/max(rr,.001);vec2 tg=vec2(-rd.y,rd.x);
float aniso=pow(abs(dot(tg,ld)),5.);
vec3 metal=vec3(.78,.75,.72)*(.3+.7*lit)+vec3(1.)*pow(lit,14.)*aniso;
vec3 enamel=vec3(.36,.03,.08);
col=mix(metal,enamel*(.55+.9*lit*(.4+.6*aniso)),.72)+vec3(1.,.85,.85)*aniso*pow(lit,30.)*.5;
float sw=exp(-pow(dot(uv,ld)-.2,2.)*3.);col+=vec3(.5,.2,.25)*sw*.15;
col*=1.-.12*dot(uv,uv);
""")

SH("studio-softbox", "Studio Softbox",
   "A seamless photo-studio sweep lit by a drifting softbox and a cool rim light, with an empty plinth waiting for a product.",
   ["light", "studio", "minimal"],
   [("sb", "key softbox position"), ("floorY", "where the wall curves into the floor"), ("px=uv.x/.36", "plinth width")],
r"""
vec2 sb=vec2(-.45+.25*sin(t*.12),.55+.06*sin(t*.09));
vec2 dv=(uv-sb)*vec2(1.,1.6);float box=exp(-dot(dv,dv)*1.6);
float floorY=-.32;float fl=smoothstep(floorY+.25,floorY-.25,uv.y);
vec3 wall=mix(vec3(.045,.045,.05),vec3(.24,.23,.22),box);
vec3 flo=mix(vec3(.03),vec3(.17,.16,.15),exp(-pow((uv.x-sb.x*.6)*1.3,2.)-pow((uv.y-floorY)*3.,2.)));
col=mix(wall,flo,fl);
vec2 dv2=(uv-vec2(1.15,.2+.1*sin(t*.1)))*vec2(1.5,.8);col+=vec3(.1,.12,.16)*exp(-dot(dv2,dv2)*2.);
float px=uv.x/.36;float cap=.05*sqrt(max(0.,1.-px*px));
col*=1.-.45*exp(-pow(px*.9,2.)-pow((uv.y+.52)*9.,2.));
if(abs(px)<1.&&uv.y<-.08+cap&&uv.y>-.52-cap){
 float lam=clamp(.55-.55*px+.15*sb.x,0.,1.);
 vec3 pc=vec3(.08,.078,.075)+vec3(.32,.3,.28)*lam+vec3(.5)*exp(-pow((px+.55)*6.,2.))*.35+vec3(.12,.14,.18)*pow(max(px,0.),4.);
 if(uv.y>-.08-cap)pc=vec3(.36,.35,.33)+vec3(.15)*box;
 col=pc;}
col+=(h(gl_FragCoord.xy+fract(t*7.)*100.)-.5)*.012;
""")

SH("halo-ring-light", "Halo Ring Light",
   "A floating ring light glows over a glossy black floor that holds its soft, slightly rippled reflection.",
   ["light", "studio", "reflection"],
   [("R0", "ring radius"), ("horizon", "floor line"), ("lc", "warm-to-cool ring tint")],
r"""
vec2 c0=vec2(0.,.22);float horizon=-.38;vec2 p=uv;float refl=0.;
if(uv.y<horizon){refl=1.;p.y=2.*horizon-uv.y;p.x+=.008*sin(uv.y*60.+t*1.2)*(horizon-uv.y);}
float rr=length(p-c0);float R0=.42+.01*sin(t*.6);float dd=abs(rr-R0);
float a=atan(p.y-c0.y,p.x-c0.x);
vec3 lc=mix(vec3(1.,.92,.82),vec3(.84,.9,1.),.5+.5*sin(a+t*.3));
float sharp=mix(9000.,700.,refl);
vec3 g=lc*(exp(-dd*dd*sharp)*1.1+.02/(dd+.02)*.25+exp(-dd*10.)*.08);
if(refl>.5){col=g*.32*exp(-(horizon-uv.y)*2.2)+vec3(.012,.012,.014);}
else col=g+mix(vec3(.008,.008,.01),vec3(.03,.03,.036),uv.y*.5+.5);
col+=vec3(.08)*exp(-pow((uv.y-horizon)*70.,2.))*exp(-uv.x*uv.x*1.5)*.7;
col=min(col,vec3(1.));
""")

SH("film-light-leak", "Film Light Leak",
   "Warm orange and rose light leaks bloom in from the edges of a dark film frame, drifting under fine moving grain.",
   ["film", "warm", "cinematic"],
   [("p1 / p2", "leak positions"), ("vec3(1.,.45,.15)", "leak colours"), (".035", "grain strength")],
r"""
vec3 c=vec3(.02,.015,.02);
vec2 p1=vec2(-1.3+.25*sin(t*.11),.5+.3*sin(t*.07));float l1=exp(-length((uv-p1)*vec2(.7,1.2))*1.6);
vec2 p2=vec2(1.25+.2*cos(t*.09),-.4+.35*sin(t*.13));float l2=exp(-length((uv-p2)*vec2(.8,1.))*1.9);
float streak=exp(-abs(uv.x+.85+.3*sin(t*.05)+uv.y*.4)*3.)*(.5+.5*fbm(vec2(uv.y*2.,t*.1)));
c+=vec3(1.,.45,.15)*l1*.9+vec3(1.,.25,.35)*l2*.7+vec3(1.,.75,.4)*streak*.35+vec3(1.,.9,.7)*pow(l1,4.)*.4;
c*=1.-.25*dot(uv*.6,uv*.6);
c+=(h(gl_FragCoord.xy*.73+floor(t*24.))-.5)*.035;
col=c;
""")

SH("chromatic-halo", "Chromatic Halo",
   "A softly glowing rounded frame of light whose red, green and blue edges slip apart and rejoin as they slowly circle.",
   ["light", "glow", "lens"],
   [("b", "frame half-size"), ("rd", "corner radius"), ("off", "colour split distance")],
r"""
vec2 off=vec2(cos(t*.4),sin(t*.4))*(.012+.006*sin(t*.23));
float br=1.+.02*sin(t*.5);vec2 b=vec2(.72,.24)*br;float rd=.24*br;
vec2 q1=abs(uv-off)-b+rd;float d1=length(max(q1,0.))+min(max(q1.x,q1.y),0.)-rd;
vec2 q2=abs(uv)-b+rd;float d2=length(max(q2,0.))+min(max(q2.x,q2.y),0.)-rd;
vec2 q3=abs(uv+off)-b+rd;float d3=length(max(q3,0.))+min(max(q3.x,q3.y),0.)-rd;
vec3 e=abs(vec3(d1,d2,d3));
col=vec3(.012,.014,.03)+.01/(e+.01)*.35+exp(-e*e*5000.)*.7+exp(-e*7.)*.1;
col+=vec3(.05,.06,.12)*(1.-smoothstep(-.1,0.,d2));
col=min(col,vec3(1.));
""")

SH("candle-glow", "Candle Glow",
   "A single candle flame sways gently and warms a plaster wall, its light breathing slowly with no harsh flicker.",
   ["light", "warm", "calm"],
   [("fl", "flicker amount (kept slow)"), ("fp", "flame position"), ("vec3(1.,.6,.3)", "wall light colour")],
r"""
float fl=.88+.08*n(vec2(t*.8,1.))+.04*n(vec2(t*1.9,4.));
float sway=(n(vec2(t*.5,7.))-.5)*.05;
vec2 fp=vec2(sway*.4,-.32);vec2 q=uv-fp;q.x-=sway*q.y*2.;
float fd=length(vec2(q.x/(.045*max(1.25-q.y*3.2,.05)),(q.y-.06)/.11));
float flame=1.-smoothstep(.65,1.,fd);float core=1.-smoothstep(.0,.55,fd);
vec3 wall=vec3(.5,.42,.35)*(.85+.15*fbm(uv*6.));
float lw=fl*exp(-length((uv-fp-vec2(0.,.12))*vec2(.8,1.))*1.5);
col=wall*(.025+vec3(1.,.58,.28)*lw*.95);
float body=step(abs(uv.x),.085)*step(uv.y,fp.y-.04);
vec3 wax=vec3(.95,.9,.82)*(.25+.75*fl*exp(-(fp.y-.04-uv.y)*2.5))*(1.-.4*pow(abs(uv.x)/.085,2.));
col=mix(col,wax,body);
col=mix(col,vec3(.05,.03,.02),(1.-smoothstep(.003,.006,abs(uv.x-sway*.2)))*step(fp.y-.045,uv.y)*step(uv.y,fp.y+.02));
col+=vec3(1.,.55,.18)*flame*.9+vec3(1.,.95,.8)*core*.9+vec3(.3,.4,1.)*exp(-length((uv-fp-vec2(0.,-.01))*vec2(1.,2.))*45.)*.4;
col+=vec3(1.,.6,.25)*.04/(length(uv-fp-vec2(0.,.08))+.04)*.18*fl;
col=min(col,vec3(1.));
""")

SH("moonlit-mist", "Moonlit Mist",
   "A full moon over layered tree lines while bands of mist slide between them at different speeds.",
   ["night", "atmosphere", "calm"],
   [("mp", "moon position"), ("t*(.03+fi*.02)", "mist speed per layer"), ("vec3(.45,.5,.6)", "mist colour")],
r"""
vec3 sky=mix(vec3(.02,.035,.07),vec3(.1,.13,.2),smoothstep(-1.,1.,uv.y));
vec2 mp=vec2(.45,.45);float md=length(uv-mp);
sky+=vec3(.7,.75,.9)*.05/(md+.05)*.25;
float moon=1.-smoothstep(.11,.116,md);
sky=mix(sky,vec3(.9,.92,.95)*(.82+.18*fbm((uv-mp)*14.)),moon);
for(int i=0;i<3;i++){float fi=float(i);
 float hl=-.2-fi*.2+.06*n(vec2(uv.x*(4.+fi*3.)+fi*10.,fi))+.035*n(vec2(uv.x*22.+fi*5.,fi+2.));
 vec3 tc=mix(vec3(.11,.13,.2),vec3(.015,.02,.035),fi/2.);
 sky=mix(sky,tc,step(uv.y,hl));
 float fog=fbm(vec2(uv.x*1.5+t*(.03+fi*.02)+fi*3.,uv.y*3.+fi));
 sky=mix(sky,vec3(.42,.47,.58),smoothstep(.4,.9,fog)*.38*smoothstep(hl+.28,hl-.04,uv.y));}
col=sky;
""")

SH("crushed-velvet", "Crushed Velvet",
   "Deep garnet velvet whose crushed folds glow at their grazing edges, the true velvet sheen, as the pile slowly shifts.",
   ["fabric", "luxury", "dark"],
   [("base", "velvet colour"), ("vec3(.95,.35,.45)", "sheen colour"), ("60.", "fold depth")],
r"""
vec3 hv=vec3(0.);
for(int k=0;k<3;k++){vec2 o=k==1?vec2(.004,0.):(k==2?vec2(0.,.004):vec2(0.));vec2 p=(uv+o)*1.4;
 float f=fbm(p+vec2(fbm(p*1.3+t*.04),fbm(p*1.3-t*.03+5.))*1.4);float v=sin(p.x*3.+f*7.+t*.1)*.5+f;
 if(k==0)hv.x=v;else if(k==1)hv.y=v;else hv.z=v;}
vec3 N=normalize(vec3((hv.x-hv.y)*60.,(hv.x-hv.z)*60.,1.));
float sheen=pow(1.-N.z,1.4);
vec3 base=vec3(.17,.01,.045);
col=base*(.25+.5*max(dot(N,normalize(vec3(-.4,.5,.8))),0.))+vec3(.95,.35,.45)*sheen*.9;
col*=1.-.15*dot(uv,uv)*.4;
""")

SH("molten-gold", "Molten Gold",
   "A pool of liquid gold rolls in slow waves, mirroring long studio light bars across its surface.",
   ["metal", "liquid", "luxury"],
   [("gold", "metal tint"), ("R.y-.35", "reflected light bar height"), ("50.", "wave steepness")],
r"""
vec3 hv=vec3(0.);
for(int k=0;k<3;k++){vec2 o=k==1?vec2(.004,0.):(k==2?vec2(0.,.004):vec2(0.));vec2 p=(uv+o)*1.1;
 float v=fbm(p*1.1+vec2(t*.05,-t*.03))+.5*sin(p.x*2.+p.y*1.5+t*.2)+.25*sin(p.y*3.-t*.15+p.x);
 if(k==0)hv.x=v;else if(k==1)hv.y=v;else hv.z=v;}
vec3 N=normalize(vec3((hv.x-hv.y)*50.,(hv.x-hv.z)*50.,1.));
vec2 R2=2.*N.z*N.xy;
float env=.12+.9*exp(-pow((R2.y-.35)*5.,2.))+.6*exp(-pow((R2.x+.5+.2*sin(t*.2))*6.,2.))*step(0.,R2.y)+.25*exp(-pow((R2.y+.6)*4.,2.));
vec3 gold=vec3(1.,.76,.36);
col=gold*env*mix(.45,1.,clamp(hv.x*.6,0.,1.))+vec3(1.,.96,.82)*pow(min(env,1.2),8.)*.35;
col=min(col,vec3(1.));
""")

SH("flowing-marble", "Flowing Marble",
   "Polished white marble with grey and gold veins that creep and twist slowly, while a soft reflection glides across the slab.",
   ["stone", "luxury", "light"],
   [("w", "vein warp"), ("vec3(.83,.66,.38)", "gold vein colour"), ("sw", "polish sweep")],
r"""
vec2 p=uv*1.2+vec2(t*.02,0.);
float w=fbm(p*1.5+fbm(p*2.+t*.02)*1.5);
float v=abs(sin((p.x+p.y*.6)*2.2+w*9.));
float vein=1.-smoothstep(0.,.06,v);
float fine=1.-smoothstep(0.,.02,abs(sin((p.x-p.y)*5.+w*14.+1.)));
vec3 base=mix(vec3(.94,.93,.91),vec3(.84,.83,.81),fbm(p*4.));
col=base-vec3(.36,.35,.34)*vein*(.5+.5*fbm(p*6.))-vec3(.08)*fine;
float gv=1.-smoothstep(0.,.025,abs(sin((p.x*.7+p.y)*1.3+w*6.+2.)));
col=mix(col,vec3(.83,.66,.38),gv*.8);
float sw=exp(-pow(uv.x+uv.y*.5-(mod(t*.15,7.)-3.5),2.)*3.)*.12;
col+=vec3(sw);
""")

SH("nacre-pearl", "Nacre Pearl",
   "A single pearl rests on ivory, its nacre shimmering with faint rainbow orient as the key light slowly circles it.",
   ["jewellery", "iridescent", "luxury"],
   [("R0", "pearl size"), ("L", "light orbit"), ("ir", "orient colours")],
r"""
float R0=.48;float rr=length(uv);
vec3 bg=mix(vec3(.94,.91,.87),vec3(.8,.76,.72),length(uv)*.45);
vec2 sd=(uv-vec2(.1,-.5))*vec2(1.,3.2);bg*=1.-.28*exp(-dot(sd,sd)*2.5);
col=bg;
if(rr<R0){vec3 N=vec3(uv/R0,sqrt(max(0.,1.-rr*rr/(R0*R0))));
 float la=t*.2;vec3 L=normalize(vec3(cos(la)*.6-.3,.6,.7+.2*sin(la)));
 float dif=max(dot(N,L),0.);vec3 H=normalize(L+vec3(0.,0.,1.));float sp=pow(max(dot(N,H),0.),70.);
 float th=fbm(N.xy*3.+t*.03)*.6+N.z*.9;vec3 ir=.5+.5*cos(6.2832*(th+vec3(0.,.33,.67)));
 float fres=pow(1.-N.z,2.);
 vec3 pc=vec3(.95,.91,.87)*(.32+.68*dif);
 pc=mix(pc,pc*(.7+.6*ir),.3+.4*fres);
 pc+=vec3(1.)*sp*.9+vec3(.9,.86,.96)*fres*.22+bg*.12*(1.-N.y)*.5;
 col=mix(bg,pc,1.-smoothstep(R0-.006,R0,rr));}
""")

SH("diffraction-mosaic", "Diffraction Mosaic",
   "A holographic sticker of tiny embossed tiles, each with its own grating angle, so rainbow light scatters across them as the foil tilts.",
   ["iridescent", "foil", "interactive"],
   [("uv*8.", "tile count"), ("tilt", "auto tilt + pointer"), ("phase*3.", "rainbow band width")],
r"""
vec2 tilt=vec2(sin(t*.3),cos(t*.23))*.4+(m-.5)*.8;
vec2 g=uv*8.;vec2 ci=floor(g);vec2 f=fract(g)-.5;
float ang=h(ci)*3.1416;vec2 dir=vec2(cos(ang),sin(ang));
float phase=dot(uv+tilt,dir)*3.+dot(tilt,vec2(2.,1.5))+h(ci+2.);
vec3 rb=.5+.5*cos(6.2832*(phase+vec3(0.,.33,.67)));
float emb=1.-smoothstep(.4,.46,max(abs(f.x),abs(f.y)));
float bevel=dot(f,normalize(tilt+.001))*.6;
vec3 base=vec3(.74,.76,.8)*(.75+bevel*.5);
col=mix(base,rb*(.6+.4*pow(abs(dot(dir,normalize(tilt+.001))),2.)),.6*emb+.15);
col+=vec3(1.)*pow(max(0.,1.-length(uv-tilt*.8)*.9),6.)*.45;
col=min(col,vec3(1.));
""")

SH("crystal-dispersion", "Crystal Dispersion",
   "Light passing through a cut crystal throws curved rainbow caustics across a pale stone table, fanning and drifting slowly.",
   ["light", "rainbow", "glass"],
   [("o", "crystal (light source) position"), ("disp", "colour separation"), ("4 bands", "caustic count")],
r"""
vec3 bg=mix(vec3(.8,.79,.77),vec3(.66,.65,.63),length(uv)*.35)*(.96+.04*n(uv*50.));
vec2 o=vec2(-.25,.6);vec2 dv=uv-o;float a=atan(dv.x,-dv.y);float rr=length(dv);
vec3 acc=vec3(0.);
for(int i=0;i<3;i++){float fi=float(i);float disp=(fi-1.)*.04;
 for(int k=0;k<4;k++){float fk=float(k);float ca=-.55+fk*.36+.06*sin(t*.2+fk*1.7);
  float band=a-ca-disp*rr*1.5-.08*sin(rr*3.+t*.3+fk);float wdt=.012+.025*rr;
  float v=exp(-band*band/(wdt*wdt))*smoothstep(.1,.5,rr)*exp(-rr*.8);
  if(i==0)acc.r+=v;else if(i==1)acc.g+=v;else acc.b+=v;}}
col=bg*(.9+.25*exp(-rr*1.2))+acc*.75;
col*=1.-.25*exp(-dot(dv*vec2(3.,5.),dv*vec2(3.,5.)));
col=min(col,vec3(1.));
""")

SH("afternoon-blinds", "Afternoon Blinds",
   "Late sun falls through window blinds onto a warm wall: soft slatted light, a plant's swaying shadow and a slow drift as the sun moves.",
   ["light", "interior", "warm"],
   [("56.", "slat count"), ("c0", "light patch position"), ("vec3(1.,.82,.58)", "sun colour")],
r"""
vec3 wall=vec3(.86,.77,.66)*(.95+.05*fbm(uv*8.));
vec2 c0=vec2(.25+.1*sin(t*.05),.0);vec2 q=uv-c0;q.x-=q.y*.55;
float win=smoothstep(.8,.72,abs(q.x))*smoothstep(.7,.62,abs(q.y));
float blur=.1+.25*(q.x+.8);
float s=.5+.5*sin(q.y*56.+sin(t*.35)*.4);
float slat=smoothstep(.45-blur,.6+blur,s);
float lf=smoothstep(.52,.68,fbm(uv*2.6+vec2(sin(t*.3)*.12,t*.02)))*smoothstep(-.2,.6,uv.x+uv.y);
float light=win*slat*(1.-lf*.75);
col=wall*(.26+vec3(1.,.82,.58)*light*.95)+vec3(.12,.07,.03)*exp(-length(uv-c0)*1.2);
""")

SH("dappled-shade", "Dappled Shade",
   "Round sun flecks through a tree canopy dance softly over pale linen as leaves stir overhead.",
   ["light", "nature", "calm"],
   [("uv*3.", "fleck scale"), (".15+.25*h", "fleck size range"), ("sway", "breeze strength")],
r"""
vec2 sway=vec2(sin(t*.5)+.5*sin(t*1.1+1.),cos(t*.4)*.6)*.02;
vec2 p=(uv+sway)*3.;float lt=0.;
for(int L=0;L<2;L++){float fl=float(L);vec2 pp=p*(1.+fl*.7)+fl*3.;vec2 ci=floor(pp),f=fract(pp);float best=8.;
 for(int y=-1;y<=1;y++)for(int x=-1;x<=1;x++){vec2 o=vec2(float(x),float(y));vec2 id=ci+o;
  vec2 r2=vec2(h(id),h(id+9.))+.08*vec2(sin(t*.7+h(id)*6.),cos(t*.6+h(id+2.)*6.));
  float rad=.15+.25*h(id+4.);best=min(best,length(o+r2-f)/rad);}
 lt+=(1.-smoothstep(.6,1.,best))*(1.-fl*.4);}
lt*=smoothstep(.3,.6,fbm(uv*2.+t*.03));
vec3 surf=vec3(.9,.86,.78)*(.93+.07*n(uv*60.));
col=surf*(vec3(.3,.33,.3)+vec3(1.,.9,.7)*min(lt,1.)*.85);
""")

SH("aurora-mirror", "Aurora Mirror",
   "Green and violet aurora curtains hang over a still mountain lake that mirrors them with a faint ripple.",
   ["night", "sky", "water"],
   [("hz", "horizon height"), ("au", "aurora colours"), (".008*sin", "reflection ripple")],
r"""
float hz=-.2;vec2 p=uv;float rf=0.;
if(uv.y<hz){rf=1.;p.y=2.*hz-uv.y;p.x+=.01*sin(uv.y*90.+t*1.5)*(hz-uv.y+.05);}
vec3 sky=mix(vec3(.01,.02,.05),vec3(.02,.05,.09),smoothstep(hz,1.,p.y));
float a=0.;
for(int i=0;i<3;i++){float fi=float(i);float bs=hz+.3+fi*.12+.12*sin(p.x*(1.1+fi*.4)+t*(.08+fi*.03)+fi*2.);
 float dy=p.y-bs;float cur=smoothstep(-.02,.05,dy)*exp(-max(dy,0.)*(3.5+fi));
 float st=.5+.5*n(vec2(p.x*30.+fi*11.+sin(p.y*2.)*2.,t*.15+fi));
 a+=cur*st*(1.-fi*.25);}
vec3 au=mix(vec3(.1,1.,.6),vec3(.6,.3,1.),smoothstep(hz+.4,hz+1.1,p.y));
sky+=au*a*.55;
vec2 sc=floor(gl_FragCoord.xy*.5);sky+=vec3(step(.996,h(sc))*(.5+.5*sin(t*.8+h(sc+1.)*6.28)))*.6*(1.-rf);
float ridge=.03+.16*pow(n(vec2(p.x*1.5,5.)),2.)+.03*n(vec2(p.x*8.,1.));
sky=mix(sky,vec3(.006,.01,.018),step(p.y,hz+ridge));
col=rf>.5?sky*.5+vec3(.004,.008,.014):sky;
col+=vec3(.05,.12,.12)*exp(-pow((uv.y-hz)*80.,2.))*.4;
""")

SH("eclipse-corona", "Eclipse Corona",
   "A total eclipse: pearly coronal streamers flare slowly around the black disc of the moon, with tiny rose prominences at its rim.",
   ["space", "light", "dramatic"],
   [("R0", "moon radius"), ("str", "streamer pattern"), ("vec3(1.,.3,.4)", "prominence colour")],
r"""
float a=atan(uv.y,uv.x),rr=length(uv);float R0=.32;vec2 dir=vec2(cos(a),sin(a));
float str=fbm(dir*3.+vec2(t*.03,0.))*.6+fbm(dir*9.+vec2(0.,t*.05)+rr*.5)*.4;
float cor=exp(-(rr-R0)*(3.6-str*2.2))*smoothstep(R0-.01,R0+.01,rr);
vec3 c=vec3(.004,.005,.01)+vec3(.85,.9,1.)*cor*(.4+.9*str)*.85;
c+=vec3(1.,.96,.9)*exp(-max(rr-R0,0.)*40.)*smoothstep(R0-.004,R0+.003,rr)*.8;
float pr=pow(n(dir*14.+t*.05),6.)*exp(-max(rr-R0,0.)*55.)*step(R0,rr);c+=vec3(1.,.3,.4)*pr*3.;
vec2 sc=floor(gl_FragCoord.xy*.5);c+=vec3(step(.997,h(sc)))*.35*smoothstep(R0+.4,R0+1.,rr);
c*=smoothstep(R0-.003,R0+.002,rr);
col=min(c,vec3(1.));
""")

# ======================================================================== SHADERS 21-35
SH("underwater-shafts", "Underwater Shafts",
   "Sunlight pours down through deep blue water in wavering shafts beneath a rippling bright surface, with plankton drifting through it.",
   ["water", "light", "atmosphere"],
   [("src", "where the shafts come from"), ("a*25.", "shaft density"), ("water", "shallow-to-deep colours")],
r"""
vec2 src=vec2(.2,2.2);vec2 dv=uv-src;float a=atan(dv.x,-dv.y);
float rays=n(vec2(a*25.,t*.15))*.55+n(vec2(a*60.+2.,t*.22))*.45;rays=pow(rays,3.)*2.;
float depth=smoothstep(1.,-1.,uv.y);
vec3 water=mix(vec3(0.,.25,.38),vec3(0.,.03,.08),depth);
col=water+vec3(.55,.85,.9)*rays*(1.-depth)*.45;
float surf=smoothstep(.72,1.,uv.y);float sr=fbm(vec2(uv.x*4.+t*.2,t*.1+uv.y*2.));
col+=vec3(.6,.9,1.)*surf*(.3+.7*sr*sr)*.6;
vec2 mp=(uv+vec2(0.,t*.02))*25.;vec2 mi=floor(mp),mf=fract(mp)-.5;vec2 mo=vec2(h(mi+1.3),h(mi+4.1))-.5;
col+=vec3(.6,.85,.9)*step(.9,h(mi))*(1.-smoothstep(.02,.07,length(mf-mo*.6)))*.5*(1.-depth*.7);
""")

SH("neon-on-wet-asphalt", "Neon on Wet Asphalt",
   "Rain-soaked asphalt holds long rippling reflections of pink, cyan and amber signs, bright in the puddles and dull on the dry stone.",
   ["night", "city", "reflection"],
   [("nc", "neon colours"), ("pud", "puddle mask"), ("ripple", "reflection wobble")],
r"""
vec3 asph=vec3(.03,.03,.035)*(.7+.6*n(uv*80.))+.02*n(uv*300.);
float pud=smoothstep(.45,.55,fbm(uv*1.5+3.));
vec3 refl=vec3(0.);
for(int i=0;i<4;i++){float fi=float(i);float cx=-1.+fi*.65+.05*sin(t*.2+fi);
 vec3 nc=fi==0.?vec3(1.,.2,.55):(fi==1.?vec3(.2,.85,1.):(fi==2.?vec3(1.,.6,.2):vec3(.6,.35,1.)));
 float ripple=.015*sin(uv.y*40.+t*1.5+fi)+.01*sin(uv.y*90.-t*2.+fi*2.);
 float dx=uv.x-cx+ripple;refl+=nc*exp(-dx*dx*90.)*smoothstep(-1.2,.6,uv.y);}
vec3 wet=asph*.5+refl*(.55+.45*fbm(vec2(uv.x*10.,uv.y*2.+t*.2)));
col=mix(asph+refl*.05,wet,pud)+vec3(.02,.03,.05)*(uv.y+1.)*.5;
""")

SH("orbiting-light", "Orbiting Light",
   "A small warm light circles an ivory sphere in 3D, sliding the shadow line around it and slipping out of sight behind it.",
   ["light", "3d", "minimal"],
   [("R0", "sphere radius"), ("Lp", "light orbit path"), ("vec3(1.,.85,.6)", "light colour")],
r"""
float ang=t*.4;vec3 Lp=vec3(cos(ang)*1.05,.25*sin(ang*.7)+.15,sin(ang)*1.05);
float R0=.45;float rr=length(uv);
vec3 c=vec3(.012,.012,.016)+vec3(.04,.035,.03)*(1.-length(uv)*.5);
float glow=.012/length(uv-Lp.xy);
if(rr<R0){vec3 P3=vec3(uv,sqrt(R0*R0-rr*rr));vec3 N=P3/R0;vec3 Ld=Lp-P3;float dl=length(Ld);Ld/=dl;
 float dif=max(dot(N,Ld),0.)/(dl*dl)*.35;vec3 Hh=normalize(Ld+vec3(0.,0.,1.));float sp=pow(max(dot(N,Hh),0.),40.)*.5/(dl*dl);
 vec3 scol=vec3(.9,.86,.8)*(dif+.012)+vec3(1.,.9,.75)*sp+vec3(1.,.8,.55)*pow(1.-N.z,3.)*max(dot(N,Ld),0.)*.3;
 c=mix(c,scol,1.-smoothstep(R0-.005,R0,rr));
 if(Lp.z<0.)glow=0.;}
c+=vec3(1.,.85,.6)*glow;
col=min(c,vec3(1.));
""")

SH("obsidian-glass", "Obsidian Glass",
   "A gently undulating sheet of black volcanic glass with long bars of studio light gliding over its curves.",
   ["glass", "dark", "luxury"],
   [("40.", "surface relief"), ("bar", "light bar path"), ("vec3(.9,.92,1.)", "light tint")],
r"""
vec3 hv=vec3(0.);
for(int k=0;k<3;k++){vec2 o=k==1?vec2(.004,0.):(k==2?vec2(0.,.004):vec2(0.));vec2 p=(uv+o)*1.2;
 float v=sin(p.x*1.7+t*.15)*.3+sin(p.y*2.3-t*.1+p.x)*.25+fbm(p*.8+t*.02)*.6;
 if(k==0)hv.x=v;else if(k==1)hv.y=v;else hv.z=v;}
vec3 N=normalize(vec3((hv.x-hv.y)*40.,(hv.x-hv.z)*40.,1.));vec2 R2=2.*N.z*N.xy;
float bar=exp(-pow((R2.x*1.5+R2.y*.5-sin(t*.25)*.8)*6.,2.))+.45*exp(-pow((R2.y-.5+.3*cos(t*.18))*9.,2.));
col=vec3(.008,.008,.011)+vec3(.9,.92,1.)*bar*.75+vec3(.05,.07,.12)*pow(1.-N.z,2.)*2.;
col=min(col,vec3(1.));
""")

SH("diamond-facets", "Diamond Facets",
   "The top of a brilliant-cut stone: facets catch and release light in slow waves, a few flashing soft spectral fire.",
   ["jewellery", "light", "luxury"],
   [("16.", "facet sectors"), ("rr*6.", "facet rings"), ("fire", "spectral facet colours")],
r"""
float a=atan(uv.y,uv.x)+t*.05,rr=length(uv);float R0=.75;
float seg=6.2832/16.;float ai=floor(a/seg);float af=fract(a/seg)-.5;
float sg=mod(ai,2.)*2.-1.;float rv=rr*6.+af*.8*sg;float ri=floor(rv);
float id=ai*7.+ri;
float b=pow(.5+.5*sin(t*.5+h(vec2(id,1.))*6.2832),3.);
vec3 fire=.5+.5*cos(6.2832*(h(vec2(id,3.))+vec3(0.,.33,.67)));
vec3 fc=mix(vec3(.75,.8,.9)*b,fire*b,.4*step(.6,h(vec2(id,5.))));
float fr=fract(rv);float edge=max(1.-smoothstep(0.,.04,min(fr,1.-fr)),1.-smoothstep(.46,.5,abs(af)));
float ins=1.-smoothstep(R0-.01,R0,rr);
vec3 st=fc*.9+vec3(.04,.045,.06)+vec3(.55,.6,.7)*edge*.35+vec3(1.)*pow(b,20.)*.3;
col=mix(vec3(.015,.015,.022)+vec3(.05,.06,.09)*exp(-max(rr-R0,0.)*4.),st,ins);
col+=vec3(.7,.75,.85)*exp(-pow((rr-R0)*120.,2.))*.6;
""")

SH("incense-trail", "Incense Trail",
   "A single thread of incense smoke rises from a glowing tip, curling and widening as it climbs into the dark.",
   ["smoke", "calm", "dark"],
   [("4 strands", "smoke filaments"), ("wdt", "how fast the smoke widens"), ("vec3(.75,.78,.85)", "smoke tint")],
r"""
vec3 c=vec3(.02,.02,.025);float y=max(uv.y+.85,0.);
for(int i=0;i<4;i++){float fi=float(i);
 float xc=(sin(uv.y*2.3-t*.6+fi*1.3)*.12+sin(uv.y*5.1-t*.9+fi*2.1)*.05)*y*y*.5+(fbm(vec2(uv.y*1.5-t*.2,fi*3.))-.5)*.16*y*y;
 float wdt=.004+.01*y*y;float dd=abs(uv.x-xc);
 c+=vec3(.75,.78,.85)*exp(-dd*dd/(wdt*wdt))*(1.-smoothstep(.6,2.,y))*.22*(1.+.3*fi)*smoothstep(0.,.08,y);}
c+=vec3(1.,.5,.2)*exp(-length(uv-vec2(0.,-.85))*45.)*.9;
c=mix(c,vec3(.12,.08,.05),step(uv.y,-.86)*(1.-smoothstep(.004,.007,abs(uv.x))));
col=min(c,vec3(1.));
""")

SH("cup-caustic", "Cup Caustic",
   "Light reflecting inside a round ring gathers into a glowing heart-shaped caustic, the one you see in a coffee cup, as the light slowly turns.",
   ["light", "physics", "warm"],
   [("R0", "ring radius"), ("48 rays", "ray count (smoothness)"), ("ph", "light direction")],
r"""
float R0=.62;float ph=t*.12;vec2 D=vec2(cos(ph),sin(ph));vec2 Np=vec2(-D.y,D.x);
float acc=0.;
for(int i=0;i<48;i++){float s=(float(i)+.5)/48.*2.-1.;vec2 P=R0*(D*sqrt(1.-s*s)+Np*s);vec2 nn=P/R0;vec2 Dr=D-2.*dot(D,nn)*nn;
 float Ln=2.*R0*abs(dot(Dr,nn));vec2 pa=uv-P;float tt=clamp(dot(pa,Dr),0.,Ln);float dd=length(pa-Dr*tt);acc+=exp(-dd*dd*6000.)*(1.-tt/Ln*.6);}
float rr=length(uv);float ins=1.-smoothstep(R0-.01,R0,rr);
vec3 tab=vec3(.09,.08,.07)*(1.+.12*n(uv*30.));
col=mix(tab,vec3(.13,.11,.095)+vec3(1.,.85,.6)*acc*.16,ins);
col+=vec3(.9,.75,.5)*exp(-pow((rr-R0)*90.,2.))*(.35+.65*pow(.5+.5*dot(uv/max(rr,.001),D),3.));
col=min(col,vec3(1.));
""")

SH("brushed-rose-gold", "Brushed Rose Gold",
   "A sheet of finely brushed rose gold where wide, soft highlight bands slide along the grain.",
   ["metal", "luxury", "warm"],
   [("rg", "metal colour"), ("uv.y*400.", "brush line density"), ("band", "highlight bands")],
r"""
float br=n(vec2(uv.x*2.,uv.y*400.))*.6+n(vec2(uv.x*5.,uv.y*900.))*.4;
float cv=uv.y*.8+.15*sin(uv.x*1.3+t*.1);
float band=exp(-pow(cv-sin(t*.2)*.6,2.)*6.)+.5*exp(-pow(cv+.7-sin(t*.2+1.5)*.3,2.)*14.);
vec3 rg=vec3(.72,.45,.38);
col=rg*(.32+.52*band*(.75+.35*br))+vec3(1.,.86,.78)*pow(band,6.)*.35*br+rg*.1*br;
col=min(col,vec3(1.));
""")

SH("milky-way-band", "Milky Way",
   "The band of the galaxy across a clear night sky: glowing star clouds, dark dust lanes and thousands of softly twinkling stars.",
   ["space", "night", "sky"],
   [("a", "band angle"), ("lane", "dust lane mask"), ("dens", "star density")],
r"""
float a=.5+t*.004;mat2 Rm=mat2(cos(a),-sin(a),sin(a),cos(a));vec2 p=Rm*uv;
float band=exp(-p.y*p.y*4.);
float neb=fbm(p*2.5+vec2(t*.01,0.));float lane=smoothstep(.45,.7,fbm(p*vec2(3.,8.)+3.));
vec3 c=vec3(.005,.007,.015);
c+=mix(vec3(.25,.3,.5),vec3(1.,.8,.6),exp(-p.x*p.x*.5))*band*neb*.45*(1.-lane*.85);
for(int i=0;i<2;i++){float fi=float(i);vec2 si=floor(gl_FragCoord.xy/(2.+fi*1.5)+fi*50.);float sh=h(si);
 float tw=.6+.4*sin(t*(.5+sh)+sh*30.);c+=vec3(.9,.92,1.)*step(.995-band*.02,sh)*tw*(.5+fi*.4);}
col=c;
""")

SH("silver-lining", "Silver Lining",
   "Heavy storm clouds roll past a hidden sun, their thin edges lit bright silver against a pale sky.",
   ["sky", "light", "dramatic"],
   [("sun", "sun position"), ("dens", "cloud cover"), ("edge*2.2", "lining brightness")],
r"""
vec2 sun=vec2(.3,.35);vec2 dir=normalize(sun-uv+.0001)*.04;
float c1=fbm(uv*1.4+vec2(t*.02,0.)+fbm(uv*2.+t*.01));
vec2 u2=uv+dir;float c2=fbm(u2*1.4+vec2(t*.02,0.)+fbm(u2*2.+t*.01));
float dens=smoothstep(.35,.65,c1),dens2=smoothstep(.35,.65,c2);
float edge=clamp(dens-dens2,0.,1.)+dens*(1.-dens)*.6;
float sd=length(uv-sun);
vec3 sky=mix(vec3(.5,.58,.68),vec3(.96,.93,.86),exp(-sd*1.5));
vec3 cloud=mix(vec3(.11,.12,.15),vec3(.3,.31,.34),c1);
col=mix(sky,cloud,dens)+vec3(1.,.97,.9)*edge*2.2*exp(-sd*.8);
col=min(col,vec3(1.));
""")

SH("light-painting", "Light Painting",
   "Three ribbons of light are drawn through the dark like a long-exposure photograph, each trail fading behind its bright head.",
   ["light", "long-exposure", "night"],
   [("41 points", "trail resolution"), ("u*3.", "trail length"), ("lc", "trail colours")],
r"""
vec3 c=vec3(.01,.01,.015);
for(int j=0;j<3;j++){float fj=float(j);vec3 lc=fj==0.?vec3(1.,.8,.5):(fj==1.?vec3(.5,.8,1.):vec3(1.,.55,.62));
 vec2 prev=vec2(0.);float best=1e3;float bu=0.;
 for(int i=0;i<=40;i++){float u=float(i)/40.;float s=t*.25+fj*2.1-u*3.;
  vec2 P=vec2(sin(s*1.3+fj)*1.05+.2*sin(s*3.1),sin(s*1.7+fj*.5)*.55+.15*cos(s*2.3));
  if(i>0){vec2 pa=uv-prev,ba=P-prev;float hh=clamp(dot(pa,ba)/dot(ba,ba),0.,1.);float dd=length(pa-ba*hh);if(dd<best){best=dd;bu=u;}}
  prev=P;}
 float fade=1.-bu;c+=lc*(exp(-best*best*8000.)*.9+.004/(best+.004)*.25)*fade*fade;}
col=min(c,vec3(1.));
""")

SH("snells-window", "Snell's Window",
   "Looking up from under water: a rippling circle of bright sky ringed with a faint rainbow, surrounded by deep reflected blue.",
   ["water", "light", "physics"],
   [("R0", "window radius"), (".03*fbm", "surface ripple"), ("deep", "outside colour")],
r"""
vec2 p=uv+.03*vec2(fbm(uv*3.+t*.3),fbm(uv*3.-t*.25+7.))-.015;
float rr=length(p);float R0=.6;float e=rr-R0;
vec3 sky=mix(vec3(.75,.9,1.),vec3(.35,.6,.85),rr/R0)+vec3(1.,.97,.9)*exp(-length(p-vec2(.15,.2))*6.)*.8;
vec3 deep=mix(vec3(0.,.18,.28),vec3(0.,.05,.1),smoothstep(R0,1.6,rr));
vec3 fr=vec3(1.-smoothstep(-.01,.03,e),1.-smoothstep(-.02,.02,e),1.-smoothstep(-.03,.01,e));
col=mix(deep,sky,fr);
float a=atan(p.y,p.x);
col+=vec3(.4,.7,.8)*pow(n(vec2(a*20.,t*.2)),4.)*smoothstep(R0,R0+.5,rr)*exp(-max(e,0.)*2.)*.6;
""")

SH("liquid-amber", "Liquid Amber",
   "Honey-coloured amber swirls slowly with light glowing through it, holding a few tiny suspended bubbles.",
   ["warm", "liquid", "luxury"],
   [("dark/mid/bright", "amber colours"), ("lt", "backlight position"), ("step(.85,bh)", "bubble density")],
r"""
vec2 p=uv*1.1;vec2 q=vec2(fbm(p+t*.03),fbm(p+vec2(4.,1.)-t*.025));float v=fbm(p+q*1.8+t*.01);
float lt=exp(-length(uv-vec2(.3,.4))*1.1);
col=mix(vec3(.18,.06,.01),vec3(.75,.35,.05),smoothstep(.3,.7,v)*(.4+.8*lt));
col=mix(col,vec3(1.,.8,.4),pow(smoothstep(.55,.8,v),2.)*lt);
vec2 bp=(uv+vec2(0.,t*.01))*9.;vec2 bi=floor(bp),bf=fract(bp)-.5;float bh=h(bi);float br=.05+.1*h(bi+2.);
float bd=length(bf-(vec2(h(bi+3.),h(bi+5.))-.5)*.5);
float bub=step(.85,bh)*(1.-smoothstep(br-.02,br,bd));float ring=step(.85,bh)*exp(-pow((bd-br+.015)*80.,2.));
col=mix(col,col*1.25+vec3(.08,.05,0.),bub*.5)+vec3(1.,.9,.6)*ring*.35*lt;
col=min(col,vec3(1.));
""")

SH("anamorphic-city", "Anamorphic City",
   "Out-of-focus city lights drift past a cinema lens, each one throwing a long thin blue streak across the frame.",
   ["cinematic", "night", "lens"],
   [("9 lights", "light count"), ("180.", "streak thinness"), ("tint", "warm/cool light mix")],
r"""
vec3 c=vec3(.006,.008,.014);
for(int i=0;i<9;i++){float fi=float(i);float hx=h(vec2(fi,1.)),hy=h(vec2(fi,2.));
 vec2 pp=vec2(mod(hx*4.+t*(.02+.03*hy),4.)-2.,hy*1.4-.7);
 vec3 tint=mix(vec3(1.,.75,.45),vec3(.6,.75,1.),h(vec2(fi,3.)));
 vec2 dv=uv-pp;float br=(.6+.4*sin(t*.4+fi*1.7))*smoothstep(2.,1.6,abs(pp.x));
 c+=tint*(.006/(length(dv)+.006))*br*.8+vec3(.35,.55,1.)*exp(-abs(dv.y)*180.)*exp(-abs(dv.x)*.9)*br*.35+tint*exp(-dot(dv,dv)*60.)*.08;}
col=min(c,vec3(1.));
""")

SH("black-opal", "Black Opal",
   "Patches of fiery spectral colour float in a dark opal and shift hue as the stone seems to turn; the pointer tilts it.",
   ["stone", "iridescent", "interactive"],
   [("uv*4.", "colour patch size"), ("view", "turning angle (auto + pointer)"), ("base", "body colour")],
r"""
vec2 p=uv*4.;vec2 ci=floor(p),f=fract(p);float d1=8.;vec2 id=vec2(0.);
for(int y=-1;y<=1;y++)for(int x=-1;x<=1;x++){vec2 o=vec2(float(x),float(y));vec2 q=vec2(h(ci+o),h(ci+o+13.));q=.5+.35*sin(t*.1+6.2832*q);float dd=length(o+q-f);if(dd<d1){d1=dd;id=ci+o;}}
float view=t*.15+(m.x-.5)*2.;
float hue=h(id)+view*(.5+h(id+3.))+dot(uv,vec2(.3,.2));
vec3 fire=.5+.5*cos(6.2832*(hue+vec3(0.,.33,.67)));
float inten=pow(.5+.5*sin(view*3.+h(id)*6.28),2.);
float flake=n(f*6.+id*3.)*.5+.5;
vec3 base=vec3(.04,.05,.08)*(.8+.4*fbm(uv*3.));
col=base+fire*inten*flake*(1.-smoothstep(.2,.75,d1))*.8;
col+=vec3(1.)*exp(-pow(length(uv-vec2(-.4,.35)),2.)*8.)*.08;
""")

# ======================================================================== BACKGROUNDS
import random
from urllib.parse import quote
_r = random.Random(1515)


def svg_url(svg):
    return 'url("data:image/svg+xml,' + quote(svg, safe=" =:/'.,()-") + '")'


GR = svg_url("<svg xmlns='http://www.w3.org/2000/svg' width='220' height='220'><filter id='n'><feTurbulence type='fractalNoise' baseFrequency='.85' numOctaves='3' stitchTiles='stitch'/><feColorMatrix type='saturate' values='0'/></filter><rect width='100%' height='100%' filter='url(#n)'/></svg>")
CONC = svg_url("<svg xmlns='http://www.w3.org/2000/svg' width='600' height='600'><filter id='n'><feTurbulence type='fractalNoise' baseFrequency='.007' numOctaves='5' seed='7' stitchTiles='stitch'/><feColorMatrix type='saturate' values='0'/></filter><rect width='100%' height='100%' filter='url(#n)'/></svg>")
_pet = "<path d='M60 38C76 58 76 68 60 80C44 68 44 58 60 38Z'/>"
DAMASK = svg_url("<svg xmlns='http://www.w3.org/2000/svg' width='120' height='160' viewBox='0 0 120 160'><g fill='#2c2140'>"
                 + "".join(f"<g transform='rotate({a} 60 80)'>{_pet}</g>" for a in (0, 90, 180, 270))
                 + "<circle cx='60' cy='80' r='5'/><circle cx='0' cy='0' r='11'/><circle cx='120' cy='0' r='11'/><circle cx='0' cy='160' r='11'/><circle cx='120' cy='160' r='11'/>"
                 + "</g><g fill='none' stroke='#2c2140' stroke-width='2'><path d='M60 6L114 80L60 154L6 80Z'/><circle cx='60' cy='80' r='30'/></g></svg>")

PTRJS = ("const RM=matchMedia('(prefers-reduced-motion: reduce)').matches;let auto=true;"
         "function at(a,b){document.body.style.setProperty('--x',a+'px');document.body.style.setProperty('--y',b+'px')}"
         "addEventListener('pointermove',e=>{auto=false;at(e.clientX,e.clientY)});at(innerWidth*.62,innerHeight*.38);"
         "if(!RM)(function l(t){if(auto){at(innerWidth/2+Math.sin(t/2600)*innerWidth*.3,innerHeight/2+Math.sin(t/1900)*innerHeight*.25);requestAnimationFrame(l)}})(0);")

CB("plaster-spotlight", "Plaster Spotlight",
   "A single warm gallery spotlight washes a textured plaster wall, its cone swaying a touch and its pool of light breathing slowly.",
   ["light", "gallery", "warm"],
   [("#17130f", "wall colour"), (".cone clip-path", "beam spread"), ("sw / br durations", "sway and breathing speed")],
   "body{background:radial-gradient(ellipse at 50% 60%,#241d16,#120f0c 75%)}body::before{content:'';position:fixed;inset:0;background:" + GR + ";opacity:.45;mix-blend-mode:overlay}"
   ".cone{position:fixed;left:50%;top:0;width:80vmin;height:100vh;margin-left:-40vmin;background:linear-gradient(#fff4e0aa,#f1d8b133 60%,#0000);clip-path:polygon(46% 0,54% 0,92% 100%,8% 100%);filter:blur(28px);opacity:.5;transform-origin:50% 0;animation:sw 14s ease-in-out infinite alternate}"
   ".pool{position:fixed;left:50%;top:36vh;width:92vmin;height:72vmin;margin-left:-46vmin;border-radius:50%;background:radial-gradient(closest-side,#f6e2c2 0,#e2bf8f88 40%,#b8946200 100%);filter:blur(10px);mix-blend-mode:screen;animation:br 9s ease-in-out infinite alternate,px 14s ease-in-out infinite alternate}"
   ".fix{position:fixed;left:50%;top:-1.4vmin;width:5vmin;height:2.8vmin;margin-left:-2.5vmin;border-radius:0 0 50% 50%;background:#2a241d;box-shadow:0 1vmin 3vmin #ffefd0aa}"
   "@keyframes sw{from{transform:rotate(-3deg)}to{transform:rotate(3deg)}}@keyframes br{from{opacity:.78}to{opacity:1}}@keyframes px{from{transform:translateX(5vh)}to{transform:translateX(-5vh)}}",
   '<div class="cone"></div><div class="pool"></div><div class="fix"></div>')

CB("champagne-sheen", "Champagne Sheen",
   "An ivory-to-champagne gradient with a broad satin highlight gliding across it and a soft glow drifting behind, under faint paper grain.",
   ["gradient", "luxury", "light"],
   [("linear-gradient(160deg,…)", "base colours"), ("sh duration", "highlight sweep speed"), (".glow", "drifting glow")],
   "body{background:linear-gradient(160deg,#f7f1e6,#e9dcc4 45%,#d3bc94)}"
   "body::before{content:'';position:fixed;inset:-50%;background:linear-gradient(115deg,#0000 40%,#fffaf0aa 48%,#fff 50%,#fffaf0aa 52%,#0000 60%);mix-blend-mode:soft-light;animation:sh 11s ease-in-out infinite alternate}"
   "body::after{content:'';position:fixed;inset:0;background:" + GR + ";opacity:.16;mix-blend-mode:multiply}"
   ".glow{position:fixed;width:70vmax;height:70vmax;left:-15vmax;top:-30vmax;border-radius:50%;background:radial-gradient(closest-side,#fff8ea,#fff8ea00);animation:dr 20s ease-in-out infinite alternate}"
   "@keyframes sh{from{transform:translateX(-30%)}to{transform:translateX(30%)}}@keyframes dr{to{transform:translate(40vmax,30vmax)}}",
   '<div class="glow"></div>')

CB("midnight-silk", "Midnight Silk",
   "Midnight-blue silk sheen: blurred bands of steel and navy turn slowly against each other like light moving over a draped fabric.",
   ["fabric", "dark", "luxury"],
   [("conic-gradient stops", "silk band colours"), ("r duration", "turning speed (60s / 44s)"), ("blur()", "softness")],
   "body{background:#060a16}"
   ".l{position:fixed;left:50%;top:50%;width:150vmax;height:150vmax;margin:-75vmax 0 0 -75vmax;background:conic-gradient(from 0deg,#0a1430,#1d2d5c,#0a1430 20%,#2b3f73 32%,#0b1532 45%,#16244d 60%,#33497f 72%,#0a1430 85%,#0a1430);filter:blur(40px);animation:r 60s linear infinite}"
   ".l2{background:conic-gradient(from 90deg at 40% 60%,#0000,#8fa6d826 10%,#0000 22%,#0000 50%,#c8d4f01f 58%,#0000 68%);mix-blend-mode:screen;animation-duration:44s;animation-direction:reverse;filter:blur(24px)}"
   ".v{position:fixed;inset:0;background:radial-gradient(ellipse at 50% 40%,#0000 30%,#03050cdd 100%)}@keyframes r{to{transform:rotate(1turn)}}",
   '<div class="l"></div><div class="l l2"></div><div class="v"></div>')

_scale = "radial-gradient(circle at 50% 100%,#0b0a09 0 6px,#c9a96e55 6px 7px,#0b0a09 7px 17px,#c9a96e55 17px 18px,#0b0a09 18px 29px,#c9a96e66 29px 30px,#0b0a09 30px 43px,#c9a96e99 43px 45px,#0000 45.5px)"
CB("deco-shimmer", "Deco Shimmer",
   "An Art Deco fan-scale pattern in fine gold line on black, with a slow band of light running across the metal.",
   ["pattern", "gold", "art-deco"],
   [("#c9a96e", "line gold"), ("90px 45px", "scale size"), ("s duration", "shimmer speed")],
   "body{background:#0b0a09}.p{position:fixed;inset:0;background:" + _scale + " 0 0/90px 45px," + _scale + " 45px 22.5px/90px 45px}"
   ".s{position:fixed;inset:0 -60%;background:linear-gradient(100deg,#0000 38%,#ffe9b8 50%,#0000 62%);mix-blend-mode:color-dodge;opacity:.55;animation:s 9s ease-in-out infinite alternate}"
   ".v{position:fixed;inset:0;background:radial-gradient(ellipse at center,#0000 40%,#000c)}@keyframes s{from{transform:translateX(-35%)}to{transform:translateX(35%)}}",
   '<div class="p"></div><div class="s"></div><div class="v"></div>')

CB("showroom-sweep", "Showroom Sweep",
   "A dark brushed-metal panel where a soft specular sweep passes now and then, like light crossing a car in a showroom.",
   ["metal", "light", "dark"],
   [("repeating-linear-gradient", "brush lines"), ("s duration", "time between sweeps"), ("#ffffff40", "sweep strength")],
   "body{background:repeating-linear-gradient(90deg,#ffffff06 0 1px,#0000 1px 3px),repeating-linear-gradient(90deg,#00000022 0 2px,#0000 2px 7px),linear-gradient(#1c1d21,#0b0c0e)}"
   "body::before{content:'';position:fixed;left:0;right:0;top:62%;height:1px;background:linear-gradient(90deg,#0000,#ffffff26,#0000)}"
   "body::after{content:'';position:fixed;inset:0 -60%;background:linear-gradient(100deg,#0000 42%,#ffffff10 46%,#ffffff40 50%,#ffffff10 54%,#0000 58%);transform:translateX(-60%);animation:s 8s cubic-bezier(.6,0,.3,1) infinite}"
   ".v{position:fixed;inset:0;background:radial-gradient(ellipse at 50% 45%,#0000 35%,#000b)}@keyframes s{0%{transform:translateX(-60%)}60%,100%{transform:translateX(60%)}}",
   '<div class="v"></div>')


def _ridge(seed, base, amp, n=9):
    rr = random.Random(seed)
    pts = [(i * 1000 / n, base - rr.uniform(0, amp)) for i in range(n + 1)]
    d = f"M0 300L0 {pts[0][1]:.0f}"
    for (x0, y0), (x1, y1) in zip(pts, pts[1:]):
        d += f"Q{(x0 + x1) / 2 + rr.uniform(-40, 40):.0f} {min(y0, y1) - rr.uniform(10, 50):.0f} {x1:.0f} {y1:.0f}"
    return d + "L1000 300Z"


_hills = ""
for i, (col, hgt) in enumerate([("#9aa6b6", 46), ("#7a879a", 36), ("#56627a", 26)]):
    _hills += (f'<svg class="hl" style="height:{hgt}vh" viewBox="0 0 1000 300" preserveAspectRatio="none"><path fill="{col}" d="{_ridge(40 + i, 150, 120)}"/></svg>'
               f'<i class="mi" style="bottom:{hgt - 12}vh;animation-duration:{38 - i * 9}s;animation-delay:-{i * 7}s;opacity:{.8 - i * .12:.2f}"></i>')
CB("valley-mist", "Valley Mist",
   "Dawn over layered blue hills, with long banks of mist drifting between the ridges at different speeds.",
   ["landscape", "atmosphere", "calm"],
   [("hill fills", "ridge colours"), (".mi duration", "mist speed per layer"), (".sun", "sun position")],
   "body{background:linear-gradient(#b7c6d5,#e8dbcd 58%,#f4e2cd)}"
   ".sun{position:fixed;left:62%;top:28vh;width:16vmin;height:16vmin;border-radius:50%;background:radial-gradient(closest-side,#fffaf0,#fff1dc 60%,#fff1dc00)}"
   ".hl{position:fixed;left:0;bottom:0;width:100%}"
   ".mi{position:fixed;left:-60vw;width:220vw;height:16vh;border-radius:50%;background:radial-gradient(closest-side,#fffffff0,#fff0);filter:blur(16px);animation:m linear infinite alternate}"
   "@keyframes m{to{transform:translateX(40vw)}}",
   '<i class="sun"></i>' + _hills)

CB("wall-washers", "Wall Washers",
   "Five ceiling downlights throw soft scallops of light down a dark wall, each one slowly swelling and dimming in turn.",
   ["light", "architecture", "warm"],
   [("left positions", "light spacing"), ("b duration", "dimming cycle"), ("#f5dfba", "light colour")],
   "body{background:linear-gradient(#15120f,#0c0b0a 80%,#1b1713 80.3%,#0a0908)}"
   ".w{position:fixed;top:0;height:82vh;width:26vw;margin-left:-13vw;background:radial-gradient(38% 26% at 50% 18%,#fff3dc88,#0000),radial-gradient(60% 95% at 50% 0,#f5dfba 0,#e6c48f99 18%,#b48c5a33 45%,#0000 70%);opacity:.6;animation:b 10s ease-in-out infinite alternate}"
   ".w::before{content:'';position:absolute;left:50%;top:0;width:3vmin;height:3vmin;margin:-1.5vmin 0 0 -1.5vmin;border-radius:50%;background:#fff6e6;box-shadow:0 0 3vmin 1vmin #ffe9c4}"
   "@keyframes b{from{opacity:.38}to{opacity:1}}",
   "".join(f'<i class="w" style="left:{10 + i * 20}vw;animation-delay:-{i * 2}s"></i>' for i in range(5)))

CB("window-light", "Window Light",
   "A four-pane patch of afternoon sun slides slowly across a dim room, stretching and warming in colour as it goes.",
   ["light", "interior", "warm"],
   [(".win size", "window patch size"), ("mv duration", "how slowly the sun moves"), ("#ffe3b3", "light colour")],
   "body{background:radial-gradient(ellipse at 40% 60%,#2b231b,#15110d 80%)}"
   ".win{position:fixed;left:18vw;top:14vh;width:36vw;height:66vh;background:linear-gradient(90deg,#0000 47.5%,#15110d 47.5% 52.5%,#0000 52.5%),linear-gradient(#0000 47%,#15110d 47% 53%,#0000 53%),linear-gradient(135deg,#ffe8c2,#f2c58a);filter:blur(7px);opacity:.55;mix-blend-mode:screen;transform:skewX(-22deg);animation:mv 34s ease-in-out infinite alternate}"
   ".win::after{content:'';position:absolute;inset:0;background:#ff9b4a;mix-blend-mode:multiply;opacity:0;animation:wm 34s ease-in-out infinite alternate}"
   ".hz{position:fixed;inset:0;background:radial-gradient(ellipse at 45% 50%,#ffd9a018,#0000 60%)}"
   "@keyframes mv{from{transform:skewX(-22deg) translateX(-6vw)}to{transform:skewX(-34deg) translateX(30vw) scaleY(.92)}}@keyframes wm{to{opacity:.55}}",
   '<i class="hz"></i><i class="win"></i>')

CB("pinstripe-sheen", "Pinstripe Sheen",
   "Navy twill with fine chalk pinstripes and a soft sheen of light that follows the pointer across the cloth.",
   ["fabric", "interactive", "tailoring"],
   [("22px", "pinstripe spacing"), ("#5a6f9a55", "sheen colour"), ("--x / --y", "sheen position (pointer or auto drift)")],
   "body{background:radial-gradient(40vmax 30vmax at var(--x,60%) var(--y,40%),#5a6f9a50,#0000 70%),repeating-linear-gradient(90deg,#0000 0 22px,#c8cfdc30 22px 23px),repeating-linear-gradient(45deg,#ffffff06 0 1px,#0000 1px 3px),repeating-linear-gradient(-45deg,#0000001c 0 1px,#0000 1px 3px),linear-gradient(#111b2e,#0a1120)}",
   "", PTRJS)

CB("horizon-line", "Horizon Line",
   "A minimal night hero: one thin, luminous horizon line glowing gold between a dark sky and its faint reflection.",
   ["minimal", "light", "hero"],
   [(".l gradient", "line colour"), ("b duration", "breathing speed"), (".g", "glow size")],
   "body{background:linear-gradient(#030407,#080b13 49.8%,#0d1018 50%,#050608 51%,#020203)}"
   ".l{position:fixed;left:0;right:0;top:50%;height:1px;margin-top:-.5px;background:linear-gradient(90deg,#0000,#f3e4c8 30%,#fff 50%,#f3e4c8 70%,#0000);box-shadow:0 0 12px 1px #f3e4c899,0 0 60px 6px #c9a96e33;animation:b 7s ease-in-out infinite alternate}"
   ".g{position:fixed;left:-10%;right:-10%;top:50%;height:60vh;margin-top:-30vh;background:radial-gradient(50% 18% at 50% 50%,#c9a96e2e,#0000 70%);animation:b 7s ease-in-out infinite alternate}"
   ".r{position:fixed;left:20%;right:20%;top:50%;height:30vh;background:linear-gradient(#c9a96e18,#0000);filter:blur(8px)}"
   "@keyframes b{from{opacity:.6;transform:scaleX(.85)}to{opacity:1;transform:scaleX(1)}}",
   '<i class="g"></i><i class="r"></i><i class="l"></i>')

_lan = ""
for i in range(11):
    s = _r.uniform(6, 22)
    _lan += (f'<i style="left:{_r.uniform(4, 88):.0f}vw;top:{_r.uniform(8, 70):.0f}vh;--s:{s:.1f}vmin;--b:{max(0, 14 - s) * .5:.1f}px;'
             f'--d:{_r.uniform(6, 11):.1f}s;--k:-{_r.uniform(0, 8):.1f}s;opacity:{.5 + s / 50:.2f}"></i>')
CB("lantern-glow", "Lantern Glow",
   "Paper lanterns at different depths hang in a warm dusk, bobbing slightly and breathing light, the far ones soft and out of focus.",
   ["light", "warm", "festive"],
   [("11 lanterns", "count and placement"), ("--b", "depth blur"), ("#ffc46b", "lantern colour")],
   "body{background:radial-gradient(ellipse at 50% 120%,#2c1708,#0a0605 70%)}"
   "i{position:fixed;width:var(--s);height:calc(var(--s)*1.15);border-radius:46% 46% 42% 42%;background:radial-gradient(circle at 50% 45%,#fff1d0 0,#ffc46b 30%,#e07a2a 62%,#e07a2a00 72%);filter:blur(var(--b));box-shadow:0 0 calc(var(--s)*.8) calc(var(--s)*.1) #ff9a3c30;animation:f var(--d) ease-in-out infinite alternate,g calc(var(--d)*.7) ease-in-out infinite alternate;animation-delay:var(--k)}"
   "@keyframes f{to{transform:translateY(-3vh)}}@keyframes g{from{filter:blur(var(--b)) brightness(.85)}to{filter:blur(var(--b)) brightness(1.05)}}",
   _lan)

CB("backlit-perforation", "Backlit Perforation",
   "A dark perforated metal screen with warm and cool lights moving slowly behind it, glowing through thousands of tiny holes.",
   ["architecture", "light", "pattern"],
   [("14px", "hole spacing"), ("2.4px", "hole size"), ("mv duration", "light drift speed")],
   "body{background:#0a0a0c}"
   ".l{position:fixed;inset:-10%;background:radial-gradient(35vmax 35vmax at 30% 40%,#ffd49a,#0000 70%),radial-gradient(30vmax 30vmax at 70% 62%,#8fb8ff,#0000 70%),radial-gradient(20vmax 20vmax at 55% 25%,#ff9bb0aa,#0000 70%);animation:mv 18s ease-in-out infinite alternate}"
   ".p{position:fixed;inset:0;background:linear-gradient(115deg,#ffffff0a,#0000 45%),radial-gradient(circle,#0000 0 2.4px,#151518 3px) 0 0/14px 14px}"
   ".v{position:fixed;inset:0;background:radial-gradient(ellipse at center,#0000 50%,#000a)}"
   "@keyframes mv{from{transform:translate(-8vw,-5vh)}to{transform:translate(10vw,7vh)}}",
   '<i class="l"></i><i class="p"></i><i class="v"></i>')

_blob = "".join(f'<i style="left:{l}vw;top:{t}vh;width:{s}vmax;height:{s * 1.3:.0f}vmax;background:{c};--t:{d}s;--x:{dx}vw;--y:{dy}vh;animation-delay:-{dl}s"></i>'
                for l, t, s, c, d, dx, dy, dl in [(5, 10, 30, "#ff8a6b", 14, 30, 20, 2), (55, 5, 26, "#8fb3ff", 17, -25, 30, 5), (30, 50, 28, "#9cc5a1", 19, 20, -25, 8), (70, 55, 22, "#ffd27a", 13, -30, -20, 1)])
CB("reeded-glass", "Reeded Glass",
   "Soft colour moving behind a pane of fluted, reeded glass that breaks it into gentle vertical bands.",
   ["glass", "gradient", "interior"],
   [("22px", "flute width"), ("blob colours", "light behind the glass"), ("backdrop-filter blur", "frosting amount")],
   "body{background:#ece7df}.b{position:fixed;inset:0;filter:blur(34px)}.b i{position:absolute;border-radius:50%;opacity:.85;animation:d var(--t) ease-in-out infinite alternate}"
   "@keyframes d{to{transform:translate(var(--x),var(--y))}}"
   ".g{position:fixed;inset:0;background:repeating-linear-gradient(90deg,#ffffff40 0,#ffffff00 5px,#00000016 13px,#ffffff26 19px,#ffffff40 22px);backdrop-filter:blur(7px);-webkit-backdrop-filter:blur(7px)}",
   '<div class="b">' + _blob + '</div><div class="g"></div>')

CB("raw-concrete", "Raw Concrete",
   "Board-formed architectural concrete with tie holes and faint joints, raked by low sunlight that drifts slowly across it.",
   ["architecture", "texture", "light"],
   [("#8d8a85", "concrete tone"), ("24vmin 18vmin", "tie-hole grid"), ("mv duration", "light drift speed")],
   "body{background:#8d8a85}.t{position:fixed;inset:0;background:" + CONC + " 0 0/600px 600px;opacity:.6;mix-blend-mode:multiply}"
   ".t::after{content:'';position:fixed;inset:0;background:" + GR + ";opacity:.25;mix-blend-mode:overlay}"
   ".j{position:fixed;inset:0;background:linear-gradient(#0000 calc(100% - 1px),#00000022 0) 0 0/48vmin 36vmin,linear-gradient(90deg,#0000 calc(100% - 1px),#00000022 0) 0 0/48vmin 36vmin,radial-gradient(circle,#46433f 0 .45vmin,#6b6864 .5vmin .75vmin,#0000 .8vmin) 12vmin 9vmin/24vmin 18vmin}"
   ".lt{position:fixed;inset:-20%;background:linear-gradient(100deg,#00000088,#0000 35%,#fff4e255 55%,#0000 75%,#00000066);mix-blend-mode:soft-light;animation:mv 24s ease-in-out infinite alternate}"
   "@keyframes mv{from{transform:translateX(-12%)}to{transform:translateX(12%)}}",
   '<i class="t"></i><i class="j"></i><i class="lt"></i>')

CB("damask-sheen", "Damask Sheen",
   "Tone-on-tone plum damask, the woven motif appearing only where a slow band of light rolls over the silk.",
   ["fabric", "pattern", "luxury"],
   [("#1b1426 / #2c2140", "ground and motif colours"), ("120px 160px", "motif repeat"), ("s duration", "sheen speed")],
   "body{background:" + DAMASK + " 0 0/120px 160px,#1b1426}"
   "body::before{content:'';position:fixed;inset:-50%;background:linear-gradient(120deg,#0000 35%,#d9b8ff1c 47%,#f4e6ff38 50%,#d9b8ff1c 53%,#0000 65%);animation:s 13s ease-in-out infinite alternate}"
   "body::after{content:'';position:fixed;inset:0;background:radial-gradient(ellipse at center,#0000 40%,#07040cbb)}"
   "@keyframes s{from{transform:translate(-25%,-10%)}to{transform:translate(25%,10%)}}")

_gl = "linear-gradient(90deg,#0000 45%,#ffe7b0 50%,#0000 55%) 0 0/60vmin 24vmin,linear-gradient(90deg,#0000 46%,#ffd890 50%,#0000 54%) 20vmin 12vmin/84vmin 36vmin"
_glv = "linear-gradient(#0000 45%,#ffe7b0 50%,#0000 55%) 0 0/24vmin 60vmin,linear-gradient(#0000 46%,#ffd890 50%,#0000 54%) 12vmin 20vmin/36vmin 84vmin"
CB("brass-inlay", "Brass Inlay",
   "Dark walnut set with a grid of fine brass inlay, small glints of light travelling along the metal lines.",
   ["gold", "pattern", "interior"],
   [("12vmin", "grid size"), ("#b08d57", "brass colour"), ("h / v durations", "glint speed")],
   "body{background:linear-gradient(#b08d5770 0 1px,#0000 1px) 0 0/12vmin 12vmin,linear-gradient(90deg,#b08d5770 0 1px,#0000 1px) 0 0/12vmin 12vmin,repeating-linear-gradient(91deg,#ffffff05 0 2px,#0000 2px 9px,#00000014 9px 11px,#0000 11px 17px),linear-gradient(160deg,#1c1510,#0f0b08)}"
   ".gh{position:fixed;inset:0;background:" + _gl + ";-webkit-mask:linear-gradient(#000 0 1px,#0000 1px) 0 0/12vmin 12vmin;mask:linear-gradient(#000 0 1px,#0000 1px) 0 0/12vmin 12vmin;animation:h 11s linear infinite}"
   ".gv{position:fixed;inset:0;background:" + _glv + ";-webkit-mask:linear-gradient(90deg,#000 0 1px,#0000 1px) 0 0/12vmin 12vmin;mask:linear-gradient(90deg,#000 0 1px,#0000 1px) 0 0/12vmin 12vmin;animation:v 15s linear infinite}"
   "@keyframes h{to{background-position:60vmin 0,104vmin 12vmin}}@keyframes v{to{background-position:0 60vmin,12vmin 104vmin}}",
   '<i class="gh"></i><i class="gv"></i>')

CB("mother-of-pearl", "Mother of Pearl",
   "Soft pearlescent pinks, mints and lavenders turning slowly under white highlights and the faint growth lines of nacre.",
   ["iridescent", "soft", "luxury"],
   [("conic-gradient stops", "pearl tints"), ("r duration", "colour turn speed"), ("repeating-radial-gradient", "nacre lines")],
   "body{background:#efe9e4}"
   ".a{position:fixed;inset:-25%;background:conic-gradient(from 30deg at 45% 55%,#f6d9e4,#dfe9f7,#e3f4ea,#f8efd9,#ead9f3,#f6d9e4);filter:blur(50px) saturate(115%);animation:r 40s linear infinite}"
   ".b{position:fixed;inset:-25%;background:radial-gradient(40% 30% at 30% 30%,#ffffffcc,#fff0 70%),radial-gradient(35% 25% at 70% 70%,#fffdfa99,#fff0 70%);mix-blend-mode:soft-light;animation:mv 18s ease-in-out infinite alternate}"
   ".c{position:fixed;inset:0;background:repeating-radial-gradient(circle at 40% 120%,#ffffff2a 0 2px,#0000 2px 14px);mix-blend-mode:overlay;opacity:.7}"
   "@keyframes r{to{transform:rotate(1turn)}}@keyframes mv{to{transform:translate(8%,6%)}}",
   '<i class="a"></i><i class="b"></i><i class="c"></i>')

_pil = "".join(f'<i style="left:{_r.uniform(-5, 95):.0f}vw;--w:{_r.uniform(3, 14):.1f}vw;--b:{_r.uniform(8, 26):.0f}px;--t:{_r.uniform(9, 16):.1f}s;--k:-{_r.uniform(0, 16):.1f}s"></i>' for _ in range(9))
CB("light-pillars", "Light Pillars",
   "Tall slanted beams of light hang in a hazy dark hall, each fading in and out on its own slow rhythm.",
   ["light", "atmosphere", "dark"],
   [("9 beams", "count and placement"), ("--t", "fade cycle per beam"), ("#fff6e2", "beam colour")],
   "body{background:linear-gradient(#0b0d12,#050608)}body::after{content:'';position:fixed;left:0;right:0;bottom:0;height:30vh;background:radial-gradient(60% 80% at 50% 100%,#f4e4c422,#0000)}"
   "i{position:fixed;top:-10vh;height:120vh;width:var(--w);background:linear-gradient(#fff6e2aa,#f4e4c433 55%,#0000);filter:blur(var(--b));transform:skewX(-8deg);opacity:.35;animation:p var(--t) ease-in-out infinite;animation-delay:var(--k)}"
   "@keyframes p{0%,100%{opacity:.06}50%{opacity:.6}}",
   _pil)

KB("aperture-bokeh", "Aperture Bokeh",
   "Out-of-focus city lights rendered as six-bladed aperture bokeh, drifting slowly while the focus breathes in and out.",
   ["bokeh", "lens", "night"],
   [("42 lights", "light count"), ("hue list", "light colours"), ("focus", "focus breathing speed")],
   "#07070a", r'''
let B=[];onsize=()=>{B=Array.from({length:42},()=>({x:R()*w,y:R()*h,z:R(),hue:[38,32,210,350,45][R()*5|0],ph:R()*6,s:.2+R()*.5}))};
function hex(px,py,r,a0){x.beginPath();for(let i=0;i<6;i++){const a=a0+i*Math.PI/3;x.lineTo(px+Math.cos(a)*r,py+Math.sin(a)*r)}x.closePath()}
function frame(){x.globalCompositeOperation='source-over';x.fillStyle='#07070a';x.fillRect(0,0,w,h);x.globalCompositeOperation='lighter';const focus=.5+.5*Math.sin(T*.15);
 for(const b of B){b.x+=(.06+b.z*.22)*d;b.y+=Math.sin(T*.2+b.ph)*.04*d;if(b.x>w+90*d)b.x=-90*d;
  const df=Math.abs(b.z-focus),r=(14+b.z*46)*d*(.8+.5*df),al=(.1+.25*(1-df))*(.85+.15*Math.sin(T*b.s+b.ph));
  const g=x.createRadialGradient(b.x,b.y,0,b.x,b.y,r);g.addColorStop(0,`hsla(${b.hue},80%,70%,${al*.55})`);g.addColorStop(.84,`hsla(${b.hue},85%,72%,${al})`);g.addColorStop(1,`hsla(${b.hue},85%,75%,0)`);
  x.fillStyle=g;hex(b.x,b.y,r,.3);x.fill()}
 x.globalCompositeOperation='source-over'}
''')

KB("star-chart", "Star Chart",
   "A celestial chart in navy and gold: faint coordinate rings turn slowly while invented constellations are drawn star to star, then fade.",
   ["night", "stars", "gold"],
   [("2600", "star density (lower = more)"), ("7 stars", "figure size"), (".9 s", "time per line")],
   "#050913", r'''
let S=[],fig=null;
onsize=()=>{S=Array.from({length:Math.floor(w*h/(2600*d*d))},()=>({x:R()*w,y:R()*h,r:(R()**3*1.8+.4)*d,ph:R()*6}));fig=null};
function newFig(){const cx=w*(.2+R()*.6),cy=h*(.2+R()*.6),rad=Math.min(w,h)*.22;const pool=S.filter(s=>Math.hypot(s.x-cx,s.y-cy)<rad&&s.r>.9*d);if(pool.length<5)return null;
 const pts=[pool[R()*pool.length|0]],n=Math.min(7,pool.length);while(pts.length<n){const l=pts[pts.length-1];let best=null,bd=1e9;for(const s of pool){if(pts.includes(s))continue;const dd=Math.hypot(s.x-l.x,s.y-l.y);if(dd<bd){bd=dd;best=s}}pts.push(best)}
 const segs=[];for(let i=1;i<pts.length;i++)segs.push([pts[i-1],pts[i]]);if(pts.length>4)segs.push([pts[pts.length-1],pts[pts.length-4]]);return{segs,t0:T}}
function frame(){x.fillStyle='#050913';x.fillRect(0,0,w,h);const cx=w/2,cy=h*1.1,rot=T*.01,M=Math.max(w,h);
 x.strokeStyle='rgba(201,169,110,.07)';x.lineWidth=d;x.beginPath();for(let k=1;k<9;k++){x.moveTo(cx+k*M*.16,cy);x.arc(cx,cy,k*M*.16,0,6.2832)}for(let k=0;k<24;k++){const a=rot+k*Math.PI/12;x.moveTo(cx,cy);x.lineTo(cx+Math.cos(a)*M*2,cy+Math.sin(a)*M*2)}x.stroke();
 x.fillStyle='#e9e4d8';for(const s of S){x.globalAlpha=.45+.4*Math.sin(T*.7+s.ph);x.beginPath();x.arc(s.x,s.y,s.r,0,7);x.fill()}x.globalAlpha=1;
 if(!fig||T-fig.t0>fig.segs.length*.9+6)fig=newFig();
 if(fig){if(RM)fig.t0=T-fig.segs.length*.9-1;const L=fig.segs.length*.9+6,el=T-fig.t0,fade=Math.min(1,Math.max(0,(L-el)/1.5));x.strokeStyle=`rgba(214,184,124,${.75*fade})`;x.lineWidth=1.1*d;
  fig.segs.forEach((sg,i)=>{const u=Math.min(1,Math.max(0,(el-i*.9)/.9));if(u<=0)return;const a=sg[0],b=sg[1];x.beginPath();x.moveTo(a.x,a.y);x.lineTo(a.x+(b.x-a.x)*u,a.y+(b.y-a.y)*u);x.stroke();
   x.fillStyle=`rgba(255,236,190,${fade})`;x.beginPath();x.arc(a.x,a.y,2.2*d,0,7);x.fill();if(u>=1){x.beginPath();x.arc(b.x,b.y,2.2*d,0,7);x.fill()}})}}
''')

KB("velvet-curtain", "Velvet Curtain",
   "A deep red theatre curtain with heavy folds that sway gently, picked out by a soft spotlight that wanders across it.",
   ["fabric", "theatre", "dark"],
   [("u*38", "number of folds"), ("hsl(350,70%,…)", "velvet colour"), ("spotlight gradient", "spot size and warmth")],
   "#120306", r'''
function frame(){const cw=3*d;for(let X=0;X<w;X+=cw){const u=X/w,ph=u*38+Math.sin(T*.3+u*4)*.6+Math.sin(T*.4+u*9)*.25,sh=.5+.5*Math.sin(ph);
  const L=7+Math.pow(sh,1.6)*26+Math.pow(Math.max(0,Math.cos(ph-.9)),24)*14;x.fillStyle=`hsl(350,70%,${L}%)`;x.fillRect(X,0,cw+1,h)}
 let g=x.createLinearGradient(0,0,0,h);g.addColorStop(0,'rgba(0,0,0,.7)');g.addColorStop(.22,'rgba(0,0,0,0)');g.addColorStop(.85,'rgba(0,0,0,.1)');g.addColorStop(1,'rgba(0,0,0,.6)');x.fillStyle=g;x.fillRect(0,0,w,h);
 const sx=w/2+Math.sin(T*.12)*w*.12,sy=h*.6,sr=Math.min(w,h)*.55;g=x.createRadialGradient(sx,sy,0,sx,sy,sr);g.addColorStop(0,'rgba(255,215,175,.26)');g.addColorStop(1,'rgba(255,215,175,0)');
 x.globalCompositeOperation='lighter';x.fillStyle=g;x.fillRect(0,0,w,h);x.globalCompositeOperation='source-over';
 g=x.createRadialGradient(w/2,h/2,Math.min(w,h)*.3,w/2,h/2,Math.max(w,h)*.75);g.addColorStop(0,'rgba(0,0,0,0)');g.addColorStop(1,'rgba(0,0,0,.6)');x.fillStyle=g;x.fillRect(0,0,w,h)}
''')

KB("smoke-ribbons", "Smoke Ribbons",
   "Three slow ribbons of soft smoke, one faintly warm, unfurl and overlap across a dark room.",
   ["smoke", "atmosphere", "dark"],
   [("10 strands", "strands per ribbon"), (".025", "smoke opacity"), ("T*.15", "drift speed")],
   "#08080a", r'''
onsize=()=>{x.fillStyle='#08080a';x.fillRect(0,0,w,h)};
function frame(){x.globalCompositeOperation='source-over';x.fillStyle='rgba(8,8,10,.08)';x.fillRect(0,0,w,h);x.globalCompositeOperation='lighter';
 for(let k=0;k<3;k++)for(let j=0;j<10;j++){const o=j/10;x.beginPath();
  for(let i=0;i<=60;i++){const u=i/60,X=u*w,Y=h*(.5+(k-1)*.18)+Math.sin(u*3+T*.15+k*2+o*.6)*h*.12+Math.sin(u*7-T*.22+k+o*1.4)*h*.04+(o-.5)*h*.05*Math.sin(u*4+T*.3+k);i?x.lineTo(X,Y):x.moveTo(X,Y)}
  x.strokeStyle=k==1?'rgba(225,205,170,.025)':'rgba(190,200,220,.025)';x.lineWidth=(6+o*20)*d;x.stroke()}
 x.globalCompositeOperation='source-over'}
''', warm=90)

KB("gold-mosaic", "Gold Mosaic",
   "A wall of small gold glass tiles, each set at a slightly different angle, so a slowly moving light makes them glitter unevenly.",
   ["gold", "pattern", "light"],
   [("Math.min(w,h)/40", "tile size"), ("hsl(40…)", "gold tone"), ("lx / ly", "light path")],
   "#1a140c", r'''
let G=[],cs=0,cols=0,rows=0;onsize=()=>{cs=Math.max(14,Math.min(w,h)/40)|0;cols=Math.ceil(w/cs)+1;rows=Math.ceil(h/cs)+1;G=Array.from({length:cols*rows},()=>({nx:(R()-.5)*.6,ny:(R()-.5)*.6,t:R()}))};
function frame(){x.fillStyle='#1a140c';x.fillRect(0,0,w,h);const lx=w*(.5+.4*Math.sin(T*.13)),ly=h*(.45+.35*Math.sin(T*.09+1)),R2=Math.max(w,h)*.5,gap=Math.max(1,d);
 for(let j=0;j<rows;j++)for(let i=0;i<cols;i++){const q=G[j*cols+i],px=i*cs,py=j*cs,dx=(lx-px)/R2,dy=(ly-py)/R2,dd=dx*dx+dy*dy;
  const sp=Math.max(0,1-((dx*.6-q.nx)**2+(dy*.6-q.ny)**2)*6),b=.25+.55*Math.exp(-dd*1.5)+sp*sp*.6;
  x.fillStyle=`hsl(${40+q.t*8},${60+q.t*15}%,${Math.min(18+b*55,92)}%)`;x.fillRect(px+gap,py+gap,cs-2*gap,cs-2*gap)}}
''')

KB("moonpath", "Moonpath",
   "A low moon over a calm night sea lays a long path of glints on the water, each one swelling and fading slowly.",
   ["night", "water", "light"],
   [("700 glints", "glint count"), ("hz", "horizon height"), ("q.s", "glint fade speed")],
   "#03050c", r'''
let G=[];onsize=()=>{G=Array.from({length:700},()=>({u:(R()+R()+R())/3,v:R(),ph:R()*6,s:.4+R()*.8}))};
function frame(){const hz=h*.5;let g=x.createLinearGradient(0,0,0,hz);g.addColorStop(0,'#03050c');g.addColorStop(1,'#111b31');x.fillStyle=g;x.fillRect(0,0,w,hz);
 g=x.createLinearGradient(0,hz,0,h);g.addColorStop(0,'#0c1324');g.addColorStop(1,'#03050a');x.fillStyle=g;x.fillRect(0,hz,w,h-hz);
 const mx=w*.5,my=hz-h*.16,mr=Math.min(w,h)*.055;g=x.createRadialGradient(mx,my,0,mx,my,mr*6);g.addColorStop(0,'rgba(220,225,240,.3)');g.addColorStop(1,'rgba(220,225,240,0)');x.fillStyle=g;x.fillRect(0,0,w,hz);
 x.fillStyle='#eef0f6';x.beginPath();x.arc(mx,my,mr,0,7);x.fill();
 x.globalCompositeOperation='lighter';
 for(const q of G){const k=Math.pow(q.v,1.6),yy=hz+2*d+k*(h-hz),spread=w*.025+k*w*.22,xx=mx+(q.u-.5)*2*spread,a=Math.pow(Math.max(0,Math.sin(T*q.s+q.ph)),3)*(1-Math.abs(q.u-.5)*1.6),len=(3+k*20)*d;
  x.fillStyle=`rgba(230,232,245,${a*.8})`;x.fillRect(xx-len/2,yy,len,(1+k)*d)}
 x.globalCompositeOperation='source-over';x.fillStyle='rgba(150,165,200,.12)';x.fillRect(0,hz,w,d)}
''')

SH("dusk-velour", "Dusk Velour",
   "A deep, dithered dusk gradient where three soft pools of plum, indigo and amber light drift slowly; built to sit behind a hero headline.",
   ["gradient", "soft", "hero"],
   [("lc", "pool colours"), ("*1.2", "pool size"), ("/255.*2.", "dither strength")],
r"""
vec3 c=mix(vec3(.02,.025,.05),vec3(.09,.06,.12),smoothstep(-1.,1.,uv.y));
for(int i=0;i<3;i++){float fi=float(i);vec2 cc=vec2(sin(t*.07+fi*2.1)*1.1,cos(t*.05+fi*1.7)*.6);
 vec3 lc=fi==0.?vec3(.55,.3,.45):(fi==1.?vec3(.2,.28,.55):vec3(.6,.45,.3));c+=lc*exp(-dot(uv-cc,uv-cc)*1.2)*.35;}
c+=(h(gl_FragCoord.xy+fract(t)*31.)-.5)/255.*2.;
col=c;
""", cat="Backgrounds")

# ======================================================================== PARTICLES
KP("gold-leaf-fall", "Gold Leaf Fall",
   "Flakes of beaten gold leaf tumble slowly through a dark room, flaring bright whenever a face turns to the light.",
   ["gold", "luxury", "falling"],
   [("70 flakes", "flake count"), ("p.s", "flake size"), ("p.rs", "tumble speed")],
   "#0a0806", r'''
let P=[];function sp(p,init){p.x=R()*w;p.y=init?R()*h:-30*d;p.s=(6+R()*14)*d;p.vy=(.25+R()*.5)*d;p.ph=R()*6;p.rs=.3+R()*.8;p.rot=R()*6;p.k=Array.from({length:6},()=>.6+R()*.5)}
onsize=()=>{P=Array.from({length:70},()=>{const p={};sp(p,true);return p})};
function frame(){const g=x.createRadialGradient(w*.5,-h*.1,0,w*.5,-h*.1,h*1.2);g.addColorStop(0,'#2a2116');g.addColorStop(1,'#0a0806');x.fillStyle=g;x.fillRect(0,0,w,h);
 for(const p of P){p.y+=p.vy;p.x+=Math.sin(T*.6+p.ph)*.35*d;p.rot+=.004*p.rs;if(p.y>h+30*d)sp(p,false);
  const fl=Math.cos(T*p.rs+p.ph),lit=Math.pow(Math.abs(fl),3)*(.5+.5*Math.sin(T*p.rs*.7+p.ph*2));
  x.save();x.translate(p.x,p.y);x.rotate(p.rot);x.scale(1,Math.max(.08,Math.abs(fl)));x.fillStyle=`hsl(${40+lit*6},${72-lit*15}%,${28+lit*52}%)`;
  x.beginPath();for(let i=0;i<6;i++){const a=i/6*6.283;x.lineTo(Math.cos(a)*p.s*p.k[i],Math.sin(a)*p.s*p.k[i]*.8)}x.closePath();x.fill();x.restore()}}
''')

KP("stardust-flow", "Stardust Flow",
   "Fine violet, rose and gold dust streams through slow cosmic currents, leaving soft luminous trails like a nebula forming.",
   ["space", "flow", "glow"],
   [("1400", "particle count"), ("260*d", "current scale"), (".06", "trail fade (lower = longer)")],
   "#04040a", r'''
let P=[];onsize=()=>{x.fillStyle='#04040a';x.fillRect(0,0,w,h);P=Array.from({length:1400},()=>({x:R()*w,y:R()*h,l:R()*400,c:R()}))};
function frame(){x.globalCompositeOperation='source-over';x.fillStyle='rgba(4,4,10,.06)';x.fillRect(0,0,w,h);x.globalCompositeOperation='lighter';const s=1/(260*d);
 for(const p of P){const a=Math.sin(p.x*s*2+T*.05)*1.7+Math.cos(p.y*s*2.3-T*.04)*1.7+Math.sin((p.x+p.y)*s*1.1+T*.03)*1.2;p.x+=Math.cos(a)*.6*d;p.y+=Math.sin(a)*.6*d;
  if(--p.l<0||p.x<0||p.x>w||p.y<0||p.y>h){p.x=R()*w;p.y=R()*h;p.l=200+R()*300}
  x.fillStyle=p.c<.6?'rgba(170,150,255,.18)':(p.c<.85?'rgba(255,170,210,.18)':'rgba(255,230,180,.25)');x.fillRect(p.x,p.y,1.2*d,1.2*d)}
 x.globalCompositeOperation='source-over'}
''', warm=120)

KP("sky-lanterns", "Sky Lanterns",
   "Paper sky lanterns rise slowly into a dusk sky at many depths, swaying a little, their warm glow softening with distance.",
   ["light", "warm", "festive"],
   [("46 lanterns", "lantern count"), ("p.z", "depth range"), ("rgba(255,170,80)", "glow colour")],
   "#060818", r'''
let P=[];function sp(p,init){p.z=p.z||.15+R()*.85;p.x=R()*w;p.y=init?R()*h:h+60*d;p.ph=R()*6;p.v=(.2+p.z*.6)*d}
onsize=()=>{P=Array.from({length:46},()=>{const p={};sp(p,true);return p});P.sort((a,b)=>a.z-b.z)};
function frame(){let g=x.createLinearGradient(0,0,0,h);g.addColorStop(0,'#060818');g.addColorStop(.7,'#1c1430');g.addColorStop(1,'#3a1f2a');x.fillStyle=g;x.fillRect(0,0,w,h);
 for(const p of P){p.y-=p.v;p.x+=Math.sin(T*.4+p.ph)*.25*d*p.z;if(p.y<-60*d)sp(p,false);
  const s=(6+p.z*22)*d,fl=.88+.12*Math.sin(T*1.1+p.ph);
  g=x.createRadialGradient(p.x,p.y,0,p.x,p.y,s*3);g.addColorStop(0,`rgba(255,170,80,${.35*fl*p.z})`);g.addColorStop(1,'rgba(255,140,60,0)');x.fillStyle=g;x.fillRect(p.x-s*3,p.y-s*3,s*6,s*6);
  g=x.createLinearGradient(0,p.y-s,0,p.y+s);g.addColorStop(0,`rgba(255,190,110,${.5+.35*p.z})`);g.addColorStop(1,`rgba(255,236,185,${.75+.25*p.z})`);x.fillStyle=g;
  x.beginPath();x.moveTo(p.x-s*.55,p.y-s);x.lineTo(p.x+s*.55,p.y-s);x.lineTo(p.x+s*.42,p.y+s*.8);x.lineTo(p.x-s*.42,p.y+s*.8);x.closePath();x.fill()}}
''')

KP("lamplight-snow", "Lamplight Snow",
   "Snow falls through the night, almost invisible until it drifts into the warm cone of an old street lamp.",
   ["winter", "light", "night"],
   [("380 flakes", "snow amount"), ("lx / ly", "lamp position"), ("rgba(255,214,150)", "lamp colour")],
   "#05070c", r'''
let P=[];function sp(p,init){p.x=R()*w;p.y=init?R()*h:-10*d;p.z=.3+R()*.7;p.r=(.6+p.z*2.2)*d;p.ph=R()*6}
onsize=()=>{P=Array.from({length:380},()=>{const p={};sp(p,true);return p})};
function frame(){x.fillStyle='#05070c';x.fillRect(0,0,w,h);const lx=w*.58,ly=h*.14,px=lx+Math.min(w,h)*.22,sp2=h*.45;
 let g=x.createRadialGradient(lx,ly,0,lx,ly,h*.95);g.addColorStop(0,'rgba(255,214,150,.3)');g.addColorStop(1,'rgba(255,214,150,0)');
 x.beginPath();x.moveTo(lx-8*d,ly);x.lineTo(lx+8*d,ly);x.lineTo(lx+sp2,h);x.lineTo(lx-sp2,h);x.closePath();x.fillStyle=g;x.fill();
 g=x.createRadialGradient(lx,h,0,lx,h,sp2*1.2);g.addColorStop(0,'rgba(255,220,170,.18)');g.addColorStop(1,'rgba(255,220,170,0)');x.fillStyle=g;x.fillRect(0,h*.7,w,h*.3);
 x.fillStyle='#14161c';x.fillRect(px-3*d,ly-14*d,6*d,h);x.fillRect(lx,ly-14*d,px-lx,3*d);x.fillRect(lx-9*d,ly-8*d,18*d,8*d);
 g=x.createRadialGradient(lx,ly,0,lx,ly,40*d);g.addColorStop(0,'rgba(255,238,205,.95)');g.addColorStop(1,'rgba(255,200,130,0)');x.fillStyle=g;x.fillRect(lx-40*d,ly-40*d,80*d,80*d);
 for(const p of P){p.y+=(.4+p.z*1.1)*d;p.x+=Math.sin(T*.8+p.ph)*.3*d*p.z+.15*d;if(p.y>h+5)sp(p,false);if(p.x>w)p.x-=w;
  const cy=(p.y-ly)/(h-ly),half=8*d+cy*sp2,inc=p.y>ly?Math.max(0,1-Math.abs(p.x-lx)/half):0,a=.05+.85*Math.pow(inc,.7)*Math.max(0,1-cy*.4);
  x.fillStyle=`rgba(255,240,222,${a*(.5+.5*p.z)})`;x.beginPath();x.arc(p.x,p.y,p.r,0,7);x.fill()}}
''')

KP("glint-field", "Glint Field",
   "Scattered four-point glints bloom and fade slowly across dark velvet, like light catching facets in a jeweller's tray.",
   ["jewellery", "sparkle", "dark"],
   [("40 glints", "glint count"), ("p.dur", "bloom length in seconds"), ("p.s", "glint size")],
   "#0b0a10", r'''
let P=[];function sp(p){p.x=R()*w;p.y=R()*h;p.t0=T+R()*4;p.dur=3+R()*3;p.s=(8+R()*22)*d;p.warm=R()<.7;p.a=R()*.8}
onsize=()=>{P=Array.from({length:40},()=>{const p={};sp(p);p.t0-=R()*6;return p})};
function frame(){const v=x.createRadialGradient(w/2,h/2,0,w/2,h/2,Math.max(w,h)*.7);v.addColorStop(0,'#16131d');v.addColorStop(1,'#060509');x.fillStyle=v;x.fillRect(0,0,w,h);
 x.globalCompositeOperation='lighter';
 for(const p of P){const u=(T-p.t0)/p.dur;if(u>1){sp(p);continue}if(u<0)continue;const k=Math.pow(Math.sin(u*Math.PI),2),s=p.s*k,col=p.warm?'255,236,200':'210,225,255',ca=Math.cos(p.a+u*.3),sa=Math.sin(p.a+u*.3);
  for(const [dx,dy,f] of [[ca,sa,1],[-sa,ca,.7]]){const g=x.createLinearGradient(p.x-dx*s*f,p.y-dy*s*f,p.x+dx*s*f,p.y+dy*s*f);g.addColorStop(0,`rgba(${col},0)`);g.addColorStop(.5,`rgba(${col},${.9*k})`);g.addColorStop(1,`rgba(${col},0)`);
   x.strokeStyle=g;x.lineWidth=1.2*d;x.beginPath();x.moveTo(p.x-dx*s*f,p.y-dy*s*f);x.lineTo(p.x+dx*s*f,p.y+dy*s*f);x.stroke()}
  const g=x.createRadialGradient(p.x,p.y,0,p.x,p.y,s*.45+1);g.addColorStop(0,`rgba(${col},${.8*k})`);g.addColorStop(1,`rgba(${col},0)`);x.fillStyle=g;x.fillRect(p.x-s*.45-1,p.y-s*.45-1,s*.9+2,s*.9+2)}
 x.globalCompositeOperation='source-over'}
''')

KP("hanging-pearls", "Hanging Pearls",
   "Two strands of pearls hang from gold pins and sway gently on a real rope simulation, each pearl softly lit with a rosy overtone.",
   ["jewellery", "physics", "luxury"],
   [("N=34", "pearls per strand"), ("wind", "breeze strength"), ("12 iterations", "string stiffness")],
   "#efe8df", r'''
let C=[];const N=34;
onsize=()=>{C=[];const span=Math.min(w*.7,h*1.1),y0=h*.2;for(let s=0;s<2;s++){const ax=w/2-span/2,bx=w/2+span/2,pts=[],L=span*(1.25+s*.2)/N;
 for(let i=0;i<=N;i++){const u=i/N,px=ax+(bx-ax)*u,py=y0+Math.sin(u*Math.PI)*span*(.25+s*.12);pts.push({x:px,y:py,px,py})}C.push({pts,L,r:(span/N)*.48*(s?.85:1)})}};
function frame(){const wind=(Math.sin(T*.5)*.05+Math.sin(T*1.3)*.02)*d;
 for(const ch of C){const P=ch.pts;for(let i=1;i<P.length-1;i++){const p=P[i],vx=(p.x-p.px)*.97,vy=(p.y-p.py)*.97;p.px=p.x;p.py=p.y;p.x+=vx+wind;p.y+=vy+.25*d}
  for(let it=0;it<12;it++)for(let i=0;i<P.length-1;i++){const a=P[i],b=P[i+1],dx=b.x-a.x,dy=b.y-a.y,dd=Math.hypot(dx,dy)||1,df=(dd-ch.L)/dd*.5;if(i>0){a.x+=dx*df;a.y+=dy*df}if(i+1<P.length-1){b.x-=dx*df;b.y-=dy*df}}}
 const bg=x.createLinearGradient(0,0,0,h);bg.addColorStop(0,'#f4eee6');bg.addColorStop(1,'#e2d7ca');x.fillStyle=bg;x.fillRect(0,0,w,h);
 x.fillStyle='rgba(70,45,25,.07)';for(const ch of C)for(const p of ch.pts){x.beginPath();x.ellipse(p.x+ch.r*.6,p.y+ch.r*1.1,ch.r*1.05,ch.r*.8,0,0,7);x.fill()}
 for(const ch of C)for(const p of ch.pts){const r=ch.r,g=x.createRadialGradient(p.x-r*.35,p.y-r*.4,r*.05,p.x,p.y,r);g.addColorStop(0,'#fffefb');g.addColorStop(.35,'#f1e8de');g.addColorStop(.8,'#cdbfb2');g.addColorStop(1,'#a99a8c');
  x.fillStyle=g;x.beginPath();x.arc(p.x,p.y,r,0,7);x.fill();x.fillStyle='rgba(235,195,215,.14)';x.beginPath();x.arc(p.x+r*.25,p.y+r*.3,r*.5,0,7);x.fill()}
 const e=C[0].pts;for(const p of [e[0],e[e.length-1]]){x.fillStyle='#b8925a';x.beginPath();x.arc(p.x,p.y,C[0].r*.7,0,7);x.fill();x.fillStyle='#f1d9a6';x.beginPath();x.arc(p.x-C[0].r*.2,p.y-C[0].r*.2,C[0].r*.25,0,7);x.fill()}}
''', warm=240)

KP("light-orbit", "Light Orbit",
   "Points of light circle a dark sphere on tilted 3D orbits, drawing long-exposure trails and vanishing as they pass behind it.",
   ["space", "3d", "long-exposure"],
   [("160 lights", "orbiter count"), ("p.inc / p.node", "orbit tilt range"), (".12", "trail fade")],
   "#050508", r'''
let P=[];onsize=()=>{x.fillStyle='#050508';x.fillRect(0,0,w,h);P=Array.from({length:160},()=>({a:R()*6.283,inc:(R()-.5)*1.4,node:R()*6.283,r:1.25+R()*.6,s:(.15+R()*.25)*(R()<.5?1:-1),c:R()<.7?'255,220,170':'170,200,255'}))};
function frame(){x.fillStyle='rgba(5,5,8,.12)';x.fillRect(0,0,w,h);const S=Math.min(w,h)*.2,cx=w/2,cy=h/2;
 const g=x.createRadialGradient(cx-S*.3,cy-S*.35,S*.1,cx,cy,S);g.addColorStop(0,'#1b1a20');g.addColorStop(.85,'#09090c');g.addColorStop(1,'#2a2630');x.fillStyle=g;x.beginPath();x.arc(cx,cy,S,0,7);x.fill();
 x.globalCompositeOperation='lighter';
 for(const p of P){p.a+=p.s*.02;const X=Math.cos(p.a)*p.r,Z=Math.sin(p.a)*p.r,Y1=-Z*Math.sin(p.inc),Z1=Z*Math.cos(p.inc),X2=X*Math.cos(p.node)+Z1*Math.sin(p.node),Z2=-X*Math.sin(p.node)+Z1*Math.cos(p.node);
  if(Z2<0&&Math.hypot(X2,Y1)<1)continue;const k=.55+.45*(Z2/p.r+1)/2;x.fillStyle=`rgba(${p.c},${.6*k})`;x.beginPath();x.arc(cx+X2*S,cy+Y1*S,1.3*d*k,0,7);x.fill()}
 x.globalCompositeOperation='source-over'}
''', warm=90)

KP("atomiser-puff", "Atomiser Puff",
   "A glass atomiser releases a soft puff of fine mist every few seconds; the droplets slow, spread and fade into the air.",
   ["luxury", "mist", "soft"],
   [("260", "droplets per puff"), ("4.5 s", "time between puffs"), (".965", "air drag")],
   "#e9e3ea", r'''
let P=[],last=-9;
function puff(ox,oy){for(let i=0;i<260;i++){const a=(R()-.5)*.55,s=(2+R()*6)*d;P.push({x:ox,y:oy,vx:Math.cos(a)*s,vy:Math.sin(a)*s,l:1,r:(.6+R()*1.4)*d})}}
function frame(){const g=x.createLinearGradient(0,0,w,h);g.addColorStop(0,'#f2edf2');g.addColorStop(1,'#d9d0dc');x.fillStyle=g;x.fillRect(0,0,w,h);
 const bw=Math.min(w,h)*.16,bx=w*.2-bw/2,by=h*.58,bh=bw*1.25,ox=w*.2+bw*.18,oy=by-bw*.42;
 if(T-last>4.5){last=T;puff(ox+bw*.06,oy)}
 x.fillStyle='rgba(60,40,70,.08)';x.beginPath();x.ellipse(w*.2,by+bh+6*d,bw*.6,bw*.08,0,0,7);x.fill();
 const gl=x.createLinearGradient(bx,0,bx+bw,0);gl.addColorStop(0,'rgba(255,255,255,.55)');gl.addColorStop(.25,'rgba(230,215,235,.35)');gl.addColorStop(.8,'rgba(200,180,210,.4)');gl.addColorStop(1,'rgba(255,255,255,.6)');
 x.fillStyle=gl;x.strokeStyle='rgba(120,100,130,.25)';x.lineWidth=d;x.beginPath();x.roundRect(bx,by,bw,bh,bw*.12);x.fill();x.stroke();
 x.fillStyle='rgba(225,190,150,.45)';x.beginPath();x.roundRect(bx+bw*.08,by+bh*.35,bw*.84,bh*.58,bw*.08);x.fill();
 x.fillStyle='#b8925a';x.fillRect(w*.2-bw*.16,by-bw*.3,bw*.32,bw*.3);x.fillStyle='#8a6a3a';x.fillRect(w*.2-bw*.05,oy-bw*.05,bw*.24,bw*.1);
 for(const p of P){p.vx*=.965;p.vy*=.965;p.vy-=.004*d;p.x+=p.vx+Math.sin(T+p.y*.01)*.1*d;p.y+=p.vy;p.l-=.0035;p.r+=.02*d;
  x.fillStyle=`rgba(255,255,255,${.5*p.l})`;x.beginPath();x.arc(p.x,p.y,p.r,0,7);x.fill()}
 P=P.filter(p=>p.l>0)}
''', warm=70)

KP("rose-petals", "Rose Petals",
   "Blush rose petals drift down through warm light, turning over in three dimensions as they fall.",
   ["romantic", "falling", "soft"],
   [("36 petals", "petal count"), ("p.s", "petal size"), ("p.rx / p.ry", "tumble speeds")],
   "#f4e9e3", r'''
let P=[];function sp(p,init){p.x=R()*w;p.y=init?R()*h:-40*d;p.s=(9+R()*12)*d;p.vy=(.4+R()*.5)*d;p.ph=R()*6;p.rx=.4+R()*.9;p.ry=.3+R()*.7;p.rot=R()*6}
onsize=()=>{P=Array.from({length:36},()=>{const p={};sp(p,true);return p})};
function frame(){const g=x.createRadialGradient(w*.7,h*.1,0,w*.7,h*.1,Math.max(w,h));g.addColorStop(0,'#fff7ef');g.addColorStop(1,'#ead8d0');x.fillStyle=g;x.fillRect(0,0,w,h);
 for(const p of P){p.y+=p.vy;p.x+=(Math.sin(T*.5+p.ph)*.5+.15)*d;p.rot+=.006;if(p.y>h+40*d)sp(p,false);if(p.x>w+40*d)p.x=-40*d;
  const sx=Math.cos(T*p.rx+p.ph),sy=Math.cos(T*p.ry+p.ph*2),s=p.s;x.save();x.translate(p.x,p.y);x.rotate(p.rot);x.scale(Math.max(.12,Math.abs(sx)),Math.max(.25,Math.abs(sy)));
  const pg=x.createLinearGradient(0,-s,0,s);const back=sx*sy<0;pg.addColorStop(0,back?'#e9a2b1':'#f8d1d8');pg.addColorStop(1,back?'#b85d73':'#dc8798');x.fillStyle=pg;
  x.beginPath();x.moveTo(0,-s);x.bezierCurveTo(s*.95,-s*.7,s*.75,s*.6,0,s);x.bezierCurveTo(-s*.75,s*.6,-s*.95,-s*.7,0,-s);x.fill();x.restore()}}
''')

KP("particle-halo", "Particle Halo",
   "Nine hundred golden points orbit in a breathing ring of light, its edge rippling softly like a corona.",
   ["gold", "ring", "glow"],
   [("900", "particle count"), (".3", "ring radius (share of screen)"), (".18", "trail fade")],
   "#060504", r'''
let P=[];onsize=()=>{x.fillStyle='#060504';x.fillRect(0,0,w,h);P=Array.from({length:900},()=>({a:R()*6.283,o:R()-.5,s:.6+R()*.8}))};
function frame(){x.fillStyle='rgba(6,5,4,.18)';x.fillRect(0,0,w,h);x.globalCompositeOperation='lighter';const R0=Math.min(w,h)*(.3+.015*Math.sin(T*.5));
 for(const p of P){p.a+=.0025*p.s;const nz=Math.sin(p.a*3+T*.4)*.5+Math.sin(p.a*7-T*.3)*.3,rr=R0*(1+p.o*.12+nz*.04*(1+Math.abs(p.o)*2));
  x.fillStyle=`rgba(255,${200+p.o*60|0},${140+p.o*80|0},${.35-Math.abs(p.o)*.4})`;x.fillRect(w/2+Math.cos(p.a)*rr,h/2+Math.sin(p.a)*rr,1.4*d,1.4*d)}
 const g=x.createRadialGradient(w/2,h/2,0,w/2,h/2,R0);g.addColorStop(0,'rgba(255,200,130,.012)');g.addColorStop(1,'rgba(255,200,130,0)');x.fillStyle=g;x.fillRect(0,0,w,h);
 x.globalCompositeOperation='source-over'}
''', warm=60)

KP("floating-ash", "Floating Ash",
   "Flakes of ash lift slowly from a hidden fire, a few still glowing at their edges before they cool to grey and drift away.",
   ["fire", "atmosphere", "dark"],
   [("120 flakes", "ash count"), ("p.heat", "how long flakes glow"), ("glow gradient", "fire glow at the bottom")],
   "#0a0807", r'''
let P=[];function sp(p,init){p.x=R()*w;p.y=init?R()*h:h+20*d;p.s=(2+R()*5)*d;p.vy=(.2+R()*.45)*d;p.ph=R()*6;p.rot=R()*6;p.vr=(R()-.5)*.02;p.heat=init?R()*.4:.6+R()*.4;p.k=[.7+R()*.4,.6+R()*.4,.8+R()*.3,.5+R()*.4]}
onsize=()=>{P=Array.from({length:120},()=>{const p={};sp(p,true);return p})};
function frame(){x.fillStyle='#0a0807';x.fillRect(0,0,w,h);const g=x.createRadialGradient(w/2,h*1.15,0,w/2,h*1.15,h*.8);g.addColorStop(0,`rgba(255,110,40,${.28+.04*Math.sin(T*.7)})`);g.addColorStop(1,'rgba(255,90,30,0)');x.fillStyle=g;x.fillRect(0,0,w,h);
 for(const p of P){p.y-=p.vy;p.x+=Math.sin(T*.5+p.ph)*.4*d;p.rot+=p.vr;p.heat=Math.max(0,p.heat-.0015);if(p.y<-20*d)sp(p,false);
  x.save();x.translate(p.x,p.y);x.rotate(p.rot);x.scale(1,.55+.45*Math.sin(T*.8+p.ph));const s=p.s,he=p.heat;
  x.fillStyle=`rgb(${90+he*130|0},${85+he*30|0},${82-he*40|0})`;x.globalAlpha=.55+he*.4;x.beginPath();x.moveTo(s*p.k[0],0);x.lineTo(0,s*p.k[1]);x.lineTo(-s*p.k[2],0);x.lineTo(0,-s*p.k[3]);x.closePath();x.fill();
  if(he>.2){x.strokeStyle=`rgba(255,${120+he*90|0},60,${he})`;x.lineWidth=.8*d;x.stroke()}x.restore()}x.globalAlpha=1}
''')

KP("plankton-light", "Plankton Light",
   "Tiny drifting plankton sparkle only where slanted sunbeams reach down through the dark water.",
   ["water", "light", "deep"],
   [("500 motes", "plankton count"), ("4 beams", "light shaft count"), ("rgba(150,220,235)", "light colour")],
   "#020a12", r'''
let P=[];const BM=[[.18,.22,.09],[.42,.16,.06],[.63,.2,.11],[.86,.18,.05]];
onsize=()=>{P=Array.from({length:500},()=>({x:R()*w,y:R()*h,z:.3+R()*.7,ph:R()*6}))};
function beamAt(px,py,i){const b=BM[i],bx=(b[0]+Math.sin(T*.15+i)*.03)*w+py*b[1],half=b[2]*w*(.6+py/h*.8);return Math.max(0,1-Math.abs(px-bx)/half)}
function frame(){let g=x.createLinearGradient(0,0,0,h);g.addColorStop(0,'#08304a');g.addColorStop(1,'#020a12');x.fillStyle=g;x.fillRect(0,0,w,h);
 x.globalCompositeOperation='lighter';
 BM.forEach((b,i)=>{const bx=(b[0]+Math.sin(T*.15+i)*.03)*w,hw=b[2]*w,a=.07+.03*Math.sin(T*.3+i*2);g=x.createLinearGradient(0,0,0,h);g.addColorStop(0,`rgba(150,220,235,${a*1.6})`);g.addColorStop(1,'rgba(150,220,235,0)');x.fillStyle=g;
  x.beginPath();x.moveTo(bx-hw*.6,0);x.lineTo(bx+hw*.6,0);x.lineTo(bx+h*b[1]+hw*1.4,h);x.lineTo(bx+h*b[1]-hw*1.4,h);x.closePath();x.fill()});
 for(const p of P){p.y+=Math.sin(T*.3+p.ph)*.1*d-.05*d*p.z;p.x+=Math.cos(T*.2+p.ph)*.12*d;if(p.y<0)p.y+=h;if(p.x<0)p.x+=w;if(p.x>w)p.x-=w;
  let lt=0;for(let i=0;i<4;i++)lt=Math.max(lt,beamAt(p.x,p.y,i));const a=.04+lt*.75*(1-p.y/h*.6)*(.6+.4*Math.sin(T*.9+p.ph));
  x.fillStyle=`rgba(200,240,250,${a})`;x.beginPath();x.arc(p.x,p.y,(.6+p.z)*d,0,7);x.fill()}
 x.globalCompositeOperation='source-over'}
''')

KP("comet-tail", "Comet Tail",
   "A bright comet crosses the stars, shedding a curved golden dust tail and a straight blue ion tail that always points away from the sun.",
   ["space", "night", "glow"],
   [("sun", "sun direction (off screen)"), ("12 per frame", "dust shed rate"), ("p.l", "tail length")],
   "#03040a", r'''
let P=[],bgc;const sun=[-.25,.2];
onsize=()=>{bgc=document.createElement('canvas');bgc.width=w;bgc.height=h;const b=bgc.getContext('2d');b.fillStyle='#03040a';b.fillRect(0,0,w,h);for(let i=0;i<w*h/(1800*d*d);i++){b.fillStyle=`rgba(255,255,255,${R()*.6})`;b.fillRect(R()*w,R()*h,R()<.9?d:2*d,d)}P=[]};
function frame(){x.drawImage(bgc,0,0);const u=(T*.012)%1.3-.15,cx=w*(.15+u*.8),cy=h*(.75-Math.sin(u*2.4)*.35),sx=sun[0]*w,sy=sun[1]*h;let ax=cx-sx,ay=cy-sy;const al=Math.hypot(ax,ay);ax/=al;ay/=al;
 for(let i=0;i<12;i++){const sp=(.6+R()*1.6)*d,j=(R()-.5)*.5;P.push({x:cx,y:cy,vx:(ax+j*-ay)*sp,vy:(ay+j*ax)*sp,l:1,ion:R()<.25})}
 x.globalCompositeOperation='lighter';
 for(const p of P){if(p.ion){p.x+=ax*3*d;p.y+=ay*3*d;p.l-=.02}else{p.x+=p.vx;p.y+=p.vy;p.vx+=-ay*.01*d;p.vy+=ax*.01*d;p.l-=.008}
  x.fillStyle=p.ion?`rgba(120,170,255,${.35*p.l})`:`rgba(255,215,160,${.3*p.l})`;x.beginPath();x.arc(p.x,p.y,(p.ion?1:1.4+(1-p.l)*2.5)*d,0,7);x.fill()}
 P=P.filter(p=>p.l>0);
 const g=x.createRadialGradient(cx,cy,0,cx,cy,22*d);g.addColorStop(0,'rgba(255,255,245,1)');g.addColorStop(.25,'rgba(255,230,190,.5)');g.addColorStop(1,'rgba(255,200,150,0)');x.fillStyle=g;x.fillRect(cx-22*d,cy-22*d,44*d,44*d);
 x.globalCompositeOperation='source-over'}
''', warm=150)

KP("parallax-starlight", "Parallax Starlight",
   "Three depths of stars twinkle slowly and shift with parallax as the pointer moves; the brightest carry soft diffraction spikes.",
   ["space", "stars", "interactive"],
   [("density", "stars per layer"), ("parallax", "depth shift strength"), ("spike threshold", "which stars get spikes")],
   "#04050b", r'''
let L=[],ox=0,oy=0;
onsize=()=>{L=[0,1,2].map(k=>Array.from({length:Math.floor(w*h/((9000-k*2600)*d*d))},()=>({x:R()*w*1.2-w*.1,y:R()*h*1.2-h*.1,b:Math.pow(R(),3),ph:R()*6,s:.3+R()*.7,hue:R()<.2?30:(R()<.3?215:0)})))};
function frame(){const g=x.createLinearGradient(0,0,0,h);g.addColorStop(0,'#04050b');g.addColorStop(1,'#0c1022');x.fillStyle=g;x.fillRect(0,0,w,h);
 const tx=m.x>0?(m.x/w-.5):Math.sin(T*.05)*.4,ty=m.x>0?(m.y/h-.5):Math.cos(T*.04)*.3;ox+=(tx-ox)*.04;oy+=(ty-oy)*.04;
 L.forEach((layer,k)=>{const par=(k+1)*18*d;for(const s of layer){const px=s.x-ox*par,py=s.y-oy*par,tw=.55+.45*Math.sin(T*s.s+s.ph),r=(.5+s.b*(1+k*.6))*d,a=(.3+.7*s.b)*tw;
  x.fillStyle=s.hue?`hsla(${s.hue},70%,85%,${a})`:`rgba(255,255,255,${a})`;x.beginPath();x.arc(px,py,r,0,7);x.fill();
  if(s.b>.55&&k>0){const L2=r*9*tw;const gg=x.createLinearGradient(px-L2,py,px+L2,py);gg.addColorStop(0,'rgba(255,255,255,0)');gg.addColorStop(.5,`rgba(255,255,255,${a*.6})`);gg.addColorStop(1,'rgba(255,255,255,0)');x.fillStyle=gg;x.fillRect(px-L2,py-.4*d,L2*2,.8*d);
   const gv=x.createLinearGradient(px,py-L2,px,py+L2);gv.addColorStop(0,'rgba(255,255,255,0)');gv.addColorStop(.5,`rgba(255,255,255,${a*.6})`);gv.addColorStop(1,'rgba(255,255,255,0)');x.fillStyle=gv;x.fillRect(px-.4*d,py-L2,.8*d,L2*2)}}})}
''')

KP("hourglass-sand", "Brass Hourglass",
   "Fine sand runs through the neck of a brass-framed hourglass, the lower mound slowly growing; when it empties the glass turns itself over.",
   ["time", "physics", "luxury"],
   [("C=40", "seconds per run"), ("#d8b27a", "sand colour"), ("prof()", "glass profile")],
   "#0d0b09", r'''
let G=[];
function prof(s){const nw=.06,b=Math.sin(Math.min(s/.78,1)*Math.PI/2);let v=nw+(1-nw)*Math.pow(b,.85);if(s>.86)v*=Math.sqrt(Math.max(0,1-((s-.86)/.14)**2));return v}
function glass(W,H){x.beginPath();for(let i=0;i<=40;i++){const s=1-i/40;x.lineTo(prof(s)*W,-s*H)}for(let i=1;i<=40;i++){const s=i/40;x.lineTo(prof(s)*W,s*H)}for(let i=1;i<=40;i++){const s=1-i/40;x.lineTo(-prof(s)*W,s*H)}for(let i=1;i<40;i++){const s=i/40;x.lineTo(-prof(s)*W,-s*H)}x.closePath()}
function frame(){const C=40,FL=C-3,u=T%C;let f,ang=0;if(u<FL)f=u/FL;else{f=1;G=[];const k=(u-FL)/3;ang=Math.PI*(k<.5?2*k*k:1-Math.pow(-2*k+2,2)/2)}
 const H=Math.min(h*.36,w*.5),W=H*.55,cx=w/2,cy=h/2;
 const bg=x.createRadialGradient(cx,cy*.8,0,cx,cy,Math.max(w,h)*.7);bg.addColorStop(0,'#2a241c');bg.addColorStop(1,'#0b0a08');x.fillStyle=bg;x.fillRect(0,0,w,h);
 x.fillStyle='rgba(0,0,0,.35)';x.beginPath();x.ellipse(cx,cy+H*1.12,W*1.6,H*.07,0,0,7);x.fill();
 x.save();x.translate(cx,cy);x.rotate(ang);
 x.save();glass(W*.94,H*.97);x.clip();const sg=x.createLinearGradient(-W,0,W,0);sg.addColorStop(0,'#a9844f');sg.addColorStop(.45,'#e6c48e');sg.addColorStop(1,'#9a7646');x.fillStyle=sg;
 const lv=-H*.78*Math.pow(1-f,.7);if(f<1)x.fillRect(-W,lv,2*W,-lv+2*d);
 const ph=H*.62*Math.pow(f,.7);if(ph>0){x.beginPath();x.moveTo(-W,H);x.lineTo(-W,H-ph*.55);x.quadraticCurveTo(0,H-ph*1.45,W,H-ph*.55);x.lineTo(W,H);x.closePath();x.fill()}
 const flowing=u<FL&&f<.995,top=H-ph*1.0;if(flowing){x.fillRect(-.7*d,0,1.4*d,top);for(let i=0;i<3;i++)G.push({y:R()*top*.3,v:R()*2*d,xo:(R()-.5)*2.4*d})}
 x.fillStyle='#f0d6a4';for(let i=G.length-1;i>=0;i--){const g=G[i];g.v+=.15*d;g.y+=g.v;if(g.y>top){G.splice(i,1);continue}x.fillRect(g.xo,g.y,1.2*d,1.2*d)}
 x.restore();
 glass(W,H);x.fillStyle='rgba(255,255,255,.04)';x.fill();x.strokeStyle='rgba(255,245,230,.35)';x.lineWidth=1.4*d;x.stroke();
 x.strokeStyle='rgba(255,255,255,.22)';x.lineWidth=2*d;x.beginPath();for(let i=0;i<=12;i++){const s=.25+i/12*.5;x.lineTo(-prof(s)*W*.72,-s*H)}x.stroke();
 const cg=x.createLinearGradient(0,-H*1.1,0,-H);cg.addColorStop(0,'#5a3d22');cg.addColorStop(1,'#3a2614');x.fillStyle=cg;x.fillRect(-W*1.3,-H-H*.09,W*2.6,H*.09);x.fillRect(-W*1.3,H,W*2.6,H*.09);
 x.fillStyle='#c9a96e';x.fillRect(-W*1.3,-H-1.5*d,W*2.6,1.5*d);x.fillRect(-W*1.3,H,W*2.6,1.5*d);
 const pg=x.createLinearGradient(-3*d,0,3*d,0);pg.addColorStop(0,'#8a6a3a');pg.addColorStop(.5,'#e6cf9a');pg.addColorStop(1,'#7a5a2c');x.fillStyle=pg;for(const sx of [-1,1]){x.save();x.translate(sx*W*1.15,0);x.fillRect(-3*d,-H,6*d,2*H);x.restore()}
 x.restore()}
''')

KP("jellyfish-drift", "Jellyfish Drift",
   "Translucent jellyfish pulse slowly upward through dark water, trailing fine glowing tentacles past falling marine snow.",
   ["water", "glow", "organic"],
   [("4 jellyfish", "count"), ("hue list", "bell colours"), ("T*1.1", "pulse rate")],
   "#02060e", r'''
let J=[],M=[];
onsize=()=>{J=Array.from({length:4},(_,i)=>({x:w*(.2+i*.2)+(R()-.5)*w*.1,y:h*(.3+R()*.6),s:Math.min(w,h)*(.06+R()*.05),ph:R()*6,hue:[190,280,320,200][i]}));M=Array.from({length:160},()=>({x:R()*w,y:R()*h,r:(.4+R()*1.2)*d,v:(.05+R()*.15)*d}))};
function frame(){const g0=x.createLinearGradient(0,0,0,h);g0.addColorStop(0,'#06203a');g0.addColorStop(1,'#02060e');x.fillStyle=g0;x.fillRect(0,0,w,h);
 x.fillStyle='rgba(190,215,230,.35)';for(const s of M){s.y+=s.v;s.x+=Math.sin(T*.3+s.y*.01)*.05*d;if(s.y>h)s.y=0;x.fillRect(s.x,s.y,s.r,s.r)}
 x.globalCompositeOperation='lighter';
 for(const j of J){const pu=(Math.sin(T*1.1+j.ph)+1)/2;j.y-=(.12+pu*.32)*d;j.x+=Math.sin(T*.2+j.ph)*.15*d;if(j.y<-j.s*4){j.y=h+j.s*2;j.x=R()*w}
  const bw=j.s*(1-pu*.15),bh=j.s*(.75+pu*.15);
  const hg=x.createRadialGradient(j.x,j.y,0,j.x,j.y,j.s*3);hg.addColorStop(0,`hsla(${j.hue},80%,60%,.08)`);hg.addColorStop(1,`hsla(${j.hue},80%,60%,0)`);x.fillStyle=hg;x.fillRect(j.x-j.s*3,j.y-j.s*3,j.s*6,j.s*6);
  x.lineWidth=d;for(let k=0;k<7;k++){const tx=j.x+(k/6-.5)*bw*1.5;x.beginPath();x.moveTo(tx,j.y);for(let i=1;i<=20;i++){const u=i/20;x.lineTo(tx+Math.sin(T*1.5+u*6+k+j.ph)*j.s*.12*u,j.y+u*j.s*(2.2+pu*.3))}x.strokeStyle=`hsla(${j.hue},80%,75%,.14)`;x.stroke()}
  x.lineWidth=3*d;for(let k=0;k<2;k++){x.beginPath();x.moveTo(j.x+(k-.5)*bw*.3,j.y);for(let i=1;i<=14;i++){const u=i/14;x.lineTo(j.x+(k-.5)*bw*.3+Math.sin(T+u*5+k*2+j.ph)*j.s*.18*u,j.y+u*j.s*1.4)}x.strokeStyle=`hsla(${j.hue},70%,80%,.1)`;x.stroke()}
  const g=x.createRadialGradient(j.x,j.y-bh*.35,0,j.x,j.y-bh*.2,bw);g.addColorStop(0,`hsla(${j.hue},90%,82%,.38)`);g.addColorStop(.7,`hsla(${j.hue},80%,62%,.13)`);g.addColorStop(1,`hsla(${j.hue},80%,70%,0)`);x.fillStyle=g;
  x.beginPath();x.ellipse(j.x,j.y,bw,bh,0,Math.PI,0);x.quadraticCurveTo(j.x,j.y+bh*.25,j.x-bw,j.y);x.fill();
  x.strokeStyle=`hsla(${j.hue},90%,80%,.35)`;x.lineWidth=1.2*d;x.beginPath();x.ellipse(j.x,j.y,bw,bh,0,Math.PI,0);x.stroke()}
 x.globalCompositeOperation='source-over'}
''')

KP("down-feathers", "Down Feathers",
   "Soft white feathers drift down through pale light, rocking side to side the way real feathers fall.",
   ["soft", "falling", "calm"],
   [("14 feathers", "feather count"), ("p.L", "feather length"), ("p.f", "rocking speed")],
   "#dfe3ea", r'''
let P=[];function sp(p,init){p.L=(30+R()*40)*d;p.x=R()*w;p.y=init?R()*h:-p.L;p.f=.6+R()*.5;p.ph=R()*6;p.v=(.25+R()*.3)*d;p.bend=(R()-.5)*.4}
onsize=()=>{P=Array.from({length:14},()=>{const p={};sp(p,true);return p})};
function feather(L,bend){x.lineCap='round';x.strokeStyle='rgba(255,255,255,.85)';x.lineWidth=1.1*d;x.beginPath();x.moveTo(0,-L/2);x.quadraticCurveTo(bend*L,0,0,L/2);x.stroke();
 x.lineWidth=.7*d;x.strokeStyle='rgba(255,255,255,.4)';x.beginPath();for(let i=0;i<26;i++){const u=i/25,y=-L/2+u*L,sx=bend*L*2*u*(1-u),bl=L*.3*Math.pow(Math.sin(Math.PI*Math.min(1,u*1.1)),.6)*(u>.8?1.4:1);for(const s of [-1,1]){x.moveTo(sx,y);x.quadraticCurveTo(sx+s*bl*.6,y-bl*.15,sx+s*bl,y-bl*.45)}}x.stroke()}
function frame(){const g=x.createLinearGradient(0,0,0,h);g.addColorStop(0,'#eef0f4');g.addColorStop(1,'#cdd3de');x.fillStyle=g;x.fillRect(0,0,w,h);
 for(const p of P){const sw=Math.sin(T*p.f+p.ph);p.y+=p.v*(1+.6*Math.abs(Math.cos(T*p.f+p.ph)));p.x+=Math.cos(T*p.f+p.ph)*.9*d;if(p.y>h+p.L)sp(p,false);
  x.save();x.translate(p.x+3*d,p.y+5*d);x.rotate(sw*.55+.3);x.globalAlpha=.12;feather(p.L,p.bend);x.restore();
  x.save();x.translate(p.x,p.y);x.rotate(sw*.55+.3);x.globalAlpha=1;feather(p.L,p.bend);x.restore()}x.globalAlpha=1}
''')

KP("sparkler", "Sparkler",
   "A sparkler throws off branching golden sparks as it traces slow loops through the dark; move the pointer to write with it.",
   ["fire", "celebration", "interactive"],
   [("18 per frame", "spark rate"), ("p.br", "chance a spark splits"), (".2", "trail fade")],
   "#050405", r'''
let S=[];onsize=()=>{x.fillStyle='#050405';x.fillRect(0,0,w,h);S=[]};
function frame(){x.fillStyle='rgba(5,4,5,.2)';x.fillRect(0,0,w,h);
 const hx=m.x>0?m.x:w/2+Math.sin(T*.5)*w*.25+Math.sin(T*1.3)*w*.05,hy=m.x>0?m.y:h/2+Math.sin(T*.8)*h*.2;
 for(let i=0;i<18;i++){const a=R()*6.283,s=(1.5+R()*4)*d;S.push({x:hx,y:hy,px:hx,py:hy,vx:Math.cos(a)*s,vy:Math.sin(a)*s,l:.4+R()*.5,br:R()<.25})}
 x.globalCompositeOperation='lighter';x.lineWidth=d;
 for(let i=S.length-1;i>=0;i--){const p=S[i];p.px=p.x;p.py=p.y;p.x+=p.vx;p.y+=p.vy;p.vy+=.03*d;p.vx*=.96;p.vy*=.96;p.l-=.02;
  if(p.br&&p.l<.25){p.br=false;for(let k=0;k<3;k++){const a=R()*6.283,s=(1+R()*2)*d;S.push({x:p.x,y:p.y,px:p.x,py:p.y,vx:Math.cos(a)*s,vy:Math.sin(a)*s,l:.18,br:false})}}
  x.strokeStyle=`rgba(255,${200+55*p.l|0},${140+100*p.l|0},${Math.min(1,p.l*2)})`;x.beginPath();x.moveTo(p.px,p.py);x.lineTo(p.x,p.y);x.stroke();if(p.l<=0)S.splice(i,1)}
 const g=x.createRadialGradient(hx,hy,0,hx,hy,16*d);g.addColorStop(0,'rgba(255,250,235,.9)');g.addColorStop(.3,'rgba(255,210,140,.4)');g.addColorStop(1,'rgba(255,170,90,0)');x.fillStyle=g;x.fillRect(hx-16*d,hy-16*d,32*d,32*d);
 x.globalCompositeOperation='source-over'}
''', warm=40)

KP("diamond-dust", "Diamond Dust",
   "Ice crystals hang in frozen sunlit air, glinting one by one, beneath a faint 22-degree halo ringing the sun.",
   ["winter", "sparkle", "light"],
   [("600 crystals", "crystal count"), ("Rh", "halo radius"), ("q.s", "glint timing")],
   "#9fb8d4", r'''
let Q=[];onsize=()=>{Q=Array.from({length:600},()=>({x:R()*w,y:R()*h,z:.3+R()*.7,ph:R()*6,s:.4+R()*1.1}))};
function frame(){const sx=w*.5,sy=h*.2,Rh=Math.min(w,h)*.33;let g=x.createLinearGradient(0,0,0,h);g.addColorStop(0,'#7f9fc4');g.addColorStop(1,'#dfe8f1');x.fillStyle=g;x.fillRect(0,0,w,h);
 g=x.createRadialGradient(sx,sy,0,sx,sy,Rh*.9);g.addColorStop(0,'rgba(255,255,250,1)');g.addColorStop(.08,'rgba(255,252,240,.85)');g.addColorStop(1,'rgba(255,250,240,0)');x.fillStyle=g;x.fillRect(0,0,w,h);
 x.lineWidth=Rh*.05;for(const [rr,c] of [[.97,'rgba(255,170,140,.13)'],[1,'rgba(255,255,255,.18)'],[1.04,'rgba(160,200,255,.12)']]){x.strokeStyle=c;x.beginPath();x.arc(sx,sy,Rh*rr,0,7);x.stroke()}
 for(const q of Q){q.y+=.08*d*q.z;q.x+=(Math.sin(T*.3+q.ph)*.1+.05)*d;if(q.y>h)q.y-=h;if(q.x>w)q.x-=w;
  const gl=Math.pow(Math.max(0,Math.sin(T*q.s+q.ph)),6),dd=Math.hypot(q.x-sx,q.y-sy)/Rh,hue=dd>.85&&dd<1.15?(1.15-dd)/.3*300:0,a=.15+gl*.85,r=(.5+q.z*.8+gl*1.6)*d;
  x.fillStyle=hue?`hsla(${hue|0},90%,85%,${a})`:`rgba(255,255,255,${a})`;x.fillRect(q.x-r/2,q.y-r/2,r,r);
  if(gl>.5){x.fillStyle=`rgba(255,255,255,${(gl-.5)*.8})`;x.fillRect(q.x-r*2.5,q.y-.3*d,r*5,.6*d);x.fillRect(q.x-.3*d,q.y-r*2.5,.6*d,r*5)}}}
''')

KP("starfall-veil", "Starfall Veil",
   "A curtain of fine glittering dust falls slowly in soft folds, shading from champagne gold to rose across the dark.",
   ["gold", "falling", "glow"],
   [("700", "particle count"), ("x/w*12", "number of folds"), ("hue mix", "gold-to-rose colours")],
   "#07050a", r'''
let P=[];function px(){for(let k=0;k<20;k++){const X=R()*w,f=.5+.5*Math.sin(X/w*12+T*.05);if(R()<.25+.75*f*f)return X}return R()*w}
function sp(p,init){p.x=px();p.y=init?R()*h:-R()*40*d;p.v=(.3+R()*.6)*d;p.len=(6+R()*16)*d;p.ph=R()*6}
onsize=()=>{P=Array.from({length:700},()=>{const p={};sp(p,true);return p})};
function frame(){x.fillStyle='#07050a';x.fillRect(0,0,w,h);const g=x.createRadialGradient(w/2,h*.35,0,w/2,h*.35,Math.max(w,h)*.6);g.addColorStop(0,'rgba(80,50,60,.35)');g.addColorStop(1,'rgba(0,0,0,0)');x.fillStyle=g;x.fillRect(0,0,w,h);
 x.globalCompositeOperation='lighter';
 for(const p of P){p.y+=p.v;if(p.y-p.len>h)sp(p,false);const u=p.x/w,r=255,gg=(214-u*70)|0,b=(150+u*40)|0,a=.25+.25*Math.sin(T*.8+p.ph);
  const lg=x.createLinearGradient(0,p.y-p.len,0,p.y);lg.addColorStop(0,`rgba(${r},${gg},${b},0)`);lg.addColorStop(1,`rgba(${r},${gg},${b},${a})`);x.fillStyle=lg;x.fillRect(p.x,p.y-p.len,d,p.len);
  x.fillStyle=`rgba(255,240,220,${a+.2})`;x.fillRect(p.x-.25*d,p.y-.5*d,1.5*d,1.5*d)}
 x.globalCompositeOperation='source-over'}
''')
