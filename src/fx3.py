from fx1 import fx

def shader(body):
    return r'''
<canvas id="c"></canvas>
<style>html,body{margin:0;height:100%;overflow:hidden;background:#000}canvas{display:block;width:100vw;height:100vh}</style>
<script>
const c=document.getElementById('c'),g=c.getContext('webgl');let mx=.5,my=.5;
addEventListener('pointermove',e=>{mx=e.clientX/innerWidth;my=1-e.clientY/innerHeight});
const fs=`#ifdef GL_FRAGMENT_PRECISION_HIGH
precision highp float;
#else
precision mediump float;
#endif
uniform vec2 r;uniform float t;uniform vec2 m;
float h(vec2 p){return fract(sin(dot(p,vec2(127.1,311.7)))*43758.5453);}
float n(vec2 p){vec2 i=floor(p),f=fract(p);f=f*f*(3.-2.*f);return mix(mix(h(i),h(i+vec2(1,0)),f.x),mix(h(i+vec2(0,1)),h(i+1.),f.x),f.y);}
float fbm(vec2 p){float v=0.,a=.5;for(int i=0;i<5;i++){v+=a*n(p);p*=2.;a*=.5;}return v;}
vec3 pal(float x,vec3 a,vec3 b,vec3 c,vec3 d){return a+b*cos(6.28318*(c*x+d));}
void main(){vec2 uv=(gl_FragCoord.xy*2.-r)/min(r.x,r.y);vec3 col=vec3(0);
''' + body.strip() + r'''
gl_FragColor=vec4(col,1.);}`;
function sh(t,s){const o=g.createShader(t);g.shaderSource(o,s);g.compileShader(o);if(!g.getShaderParameter(o,g.COMPILE_STATUS))console.error(g.getShaderInfoLog(o));return o}
const pr=g.createProgram();g.attachShader(pr,sh(g.VERTEX_SHADER,'attribute vec2 p;void main(){gl_Position=vec4(p,0,1);}'));g.attachShader(pr,sh(g.FRAGMENT_SHADER,fs));g.linkProgram(pr);g.useProgram(pr);
g.bindBuffer(g.ARRAY_BUFFER,g.createBuffer());g.bufferData(g.ARRAY_BUFFER,new Float32Array([-1,-1,3,-1,-1,3]),g.STATIC_DRAW);
const l=g.getAttribLocation(pr,'p');g.enableVertexAttribArray(l);g.vertexAttribPointer(l,2,g.FLOAT,false,0,0);
const U=k=>g.getUniformLocation(pr,k),ur=U('r'),ut=U('t'),um=U('m');
function size(){const d=Math.min(devicePixelRatio,2);c.width=innerWidth*d;c.height=innerHeight*d;g.viewport(0,0,c.width,c.height)}addEventListener('resize',size);size();
(function loop(ms){g.uniform2f(ur,c.width,c.height);g.uniform1f(ut,(ms/1000)%3600);g.uniform2f(um,mx,my);g.drawArrays(g.TRIANGLES,0,3);if(!matchMedia('(prefers-reduced-motion:reduce)').matches)requestAnimationFrame(loop)})(4000);
</script>
'''

P = [("palette in pal()", "color cosine palette"), ("t multiplier", "animation speed"), ("m uniform", "pointer position 0..1, already wired")]

S = [
("plasma","Plasma","Classic interference plasma in saturated cosine colors.",["retro","colorful"],
 "float v=sin(uv.x*3.+t)+sin(uv.y*4.-t*1.3)+sin((uv.x+uv.y)*3.+t*.7)+sin(length(uv)*5.-t*2.);col=pal(v*.25+t*.05,vec3(.5),vec3(.5),vec3(1),vec3(0,.33,.67));"),
("voronoi","Living Cells","Voronoi cells that drift and pulse, with glowing borders.",["organic","cells"],
 "vec2 p=uv*3.;vec2 i=floor(p),f=fract(p);float d1=8.,d2=8.;for(int y=-1;y<=1;y++)for(int x=-1;x<=1;x++){vec2 o=vec2(x,y);vec2 q=vec2(h(i+o),h(i+o+7.));q=.5+.4*sin(t*.8+6.28*q);float d=length(o+q-f);if(d<d1){d2=d1;d1=d;}else if(d<d2)d2=d;}col=vec3(.1,.5,1.)*(1.-d1)+vec3(1)*smoothstep(.06,.0,d2-d1);"),
("ripples","Water Ripples","Concentric rings spreading from the pointer like a drop in a pond.",["water","interactive"],
 "vec2 mp=(m*2.-1.)*r/min(r.x,r.y);float d=length(uv-mp);float w=sin(d*22.-t*5.)*exp(-d*1.6);col=mix(vec3(.02,.1,.2),vec3(.3,.8,1.),.5+.5*w);"),
("tunnel","Infinite Tunnel","Flying forward through a striped tunnel with a bright core.",["3d","hypnotic"],
 "float a=atan(uv.y,uv.x),rr=length(uv);vec2 tu=vec2(a/3.1416,.3/rr+t*.6);float s=step(.5,fract(tu.y*4.))*.5+step(.5,fract(tu.x*6.))*.5;col=pal(tu.y*.2,vec3(.5),vec3(.5),vec3(1),vec3(.1,.2,.3))*s*rr*1.4;"),
("kaleido","Kaleidoscope","Mirrored noise folded into six-way symmetry, always turning.",["symmetry","psychedelic"],
 "float a=atan(uv.y,uv.x)+t*.1,rr=length(uv);a=mod(a,1.0472);a=abs(a-.5236);vec2 p=vec2(cos(a),sin(a))*rr;float v=fbm(p*3.+t*.2);col=pal(v+rr*.3,vec3(.5),vec3(.5),vec3(1),vec3(.8,.9,.3))*v*1.6;"),
("clouds","Drifting Clouds","Soft fractal clouds rolling across a blue sky.",["sky","calm"],
 "float v=fbm(uv*1.5+vec2(t*.05,0)+fbm(uv*2.+t*.03));col=mix(vec3(.25,.5,.9),vec3(1),smoothstep(.35,.85,v));"),
("lava","Lava Lamp","Thick blobs of orange light merging and splitting.",["warm","metaballs"],
 "float f=0.;for(int i=0;i<6;i++){float fi=float(i);vec2 c=vec2(sin(t*.4+fi*1.7)*.8,cos(t*.3+fi*2.3)*.8);f+=.12/length(uv-c);}col=mix(vec3(.15,0,.1),vec3(1.,.45,.1),smoothstep(.9,1.1,f))+vec3(1,.8,.3)*smoothstep(1.6,2.4,f);"),
("caustics","Pool Caustics","The shimmering light patterns on the floor of a swimming pool.",["water","light"],
 "vec2 p=uv*4.;float v=0.;for(int i=1;i<5;i++){float fi=float(i);p+=vec2(sin(p.y*fi*.6+t*.7),cos(p.x*fi*.6+t*.5))*.4/fi;v+=abs(sin(p.x+p.y));}col=vec3(0,.35,.55)+vec3(.6,.95,1.)*pow(1.-v/4.,6.)*3.;"),
("fire","Fire","Rising flames built from layered noise, hottest at the base.",["warm","noise"],
 "vec2 p=vec2(uv.x*1.5,uv.y-t*.9);float v=fbm(p*2.5)*(1.2-(uv.y+1.)*.55);col=vec3(1.5*v,1.5*v*v,v*v*v*v)*2.;"),
("hexgrid","Hex Pulse","A honeycomb grid with waves of light passing through it.",["tech","grid"],
 "vec2 p=uv*6.;vec2 a=mod(p,vec2(1.,1.732))-vec2(.5,.866),b=mod(p-vec2(.5,.866),vec2(1.,1.732))-vec2(.5,.866);vec2 g=dot(a,a)<dot(b,b)?a:b;vec2 id=p-g;float e=smoothstep(.42,.45,max(abs(g.x)*.866+abs(g.y)*.5,abs(g.y)));float w=.5+.5*sin(length(id)*.6-t*2.);col=vec3(0,.6,1.)*(e+w*.25)+vec3(.0,.05,.1);"),
("spiral","Spiral","A slowly winding two-color spiral that pulls the eye inward.",["hypnotic","op-art"],
 "float a=atan(uv.y,uv.x),rr=length(uv);float s=sin(a*3.+log(rr)*8.-t*2.);col=mix(vec3(.05),vec3(1.,.85,.2),smoothstep(-.1,.1,s));"),
("interference","Moire Waves","Two sets of rings overlap to make shifting interference fringes.",["op-art","minimal"],
 "vec2 a=vec2(sin(t*.5)*.5,0),b=-a;float v=sin(length(uv-a)*40.)*sin(length(uv-b)*40.);col=vec3(smoothstep(0.,.1,v));"),
("orb","Glow Orb","A single soft orb of light that breathes and leans toward the pointer.",["minimal","glow","interactive"],
 "vec2 mp=(m*2.-1.)*.3;float d=length(uv-mp);float k=.25+.03*sin(t*2.);col=vec3(.4,.6,1.)*k/d*.6+vec3(1.,.4,.8)*.08/d*k;col=1.-exp(-col);"),
("holo","Holographic Foil","Iridescent rainbow sheen that shifts like a holographic card.",["iridescent","premium"],
 "float v=fbm(uv*2.+t*.1)+uv.x*.4+m.x*.6;col=pal(v,vec3(.6),vec3(.4),vec3(1),vec3(0,.1,.2))*.95+.05;"),
("sunset-waves","Sunset Dunes","Layered hills in sunset colors, each layer scrolling at its own pace.",["landscape","warm"],
 "col=mix(vec3(1.,.5,.3),vec3(.3,.1,.4),uv.y*.5+.5);for(int i=0;i<5;i++){float fi=float(i);float y=-.2-fi*.18+sin(uv.x*(2.+fi)+t*(.2+fi*.1)+fi)*.08;if(uv.y<y)col=mix(vec3(.9,.35,.3),vec3(.15,.05,.2),fi/4.);}"),
("lattice","Neon Lattice","A glowing diagonal grid that warps as if seen through glass.",["neon","grid"],
 "vec2 p=uv*5.+vec2(sin(uv.y*2.+t),cos(uv.x*2.+t))*.3;vec2 f=abs(fract(p)-.5);float l=min(f.x,f.y);col=vec3(1.,.2,.8)*.02/l+vec3(.2,.6,1.)*.01/l;"),
("electric","Electric Arcs","Crackling bands of electric blue energy.",["energy","noise"],
 "float v=abs(fbm(uv*3.+t*.5)-.5);float w=abs(uv.y+sin(uv.x*3.+t*2.)*.3+(fbm(uv*4.-t)-.5));col=vec3(.3,.6,1.)*.02/w+vec3(.6,.8,1.)*.01/v;"),
("nebula","Nebula","Deep space gas clouds in violet and teal, with faint stars.",["space","noise"],
 "vec2 p=uv+fbm(uv*1.5+t*.02);float v=fbm(p*2.);col=mix(vec3(.05,0,.1),vec3(.5,.1,.6),v)+vec3(0,.4,.5)*pow(fbm(p*3.+5.),3.)*2.+vec3(step(.997,h(floor(gl_FragCoord.xy))));"),
("stripes-warp","Warped Stripes","Bold stripes bent by slow noise, like silk in the wind.",["op-art","flow"],
 "float v=sin((uv.x+fbm(uv*1.5+t*.15)*1.5)*14.);col=mix(vec3(.07),vec3(.95,.93,.9),smoothstep(-.2,.2,v));"),
("checker-warp","Warp Checker","A checkerboard pulled into a vortex around the center.",["op-art","hypnotic"],
 "float a=atan(uv.y,uv.x),rr=length(uv);a+=sin(t)*1.5/(rr+.3);vec2 p=vec2(cos(a),sin(a))*rr*5.;col=vec3(mod(floor(p.x)+floor(p.y),2.));"),
("aurora-shader","Aurora Curtains","Vertical ribbons of green and violet light rippling across a night sky.",["sky","glow"],
 "col=vec3(0,.02,.06);for(int i=0;i<3;i++){float fi=float(i);float y=.2+fi*.15+sin(uv.x*2.+t*.4+fi)*.15+fbm(vec2(uv.x*2.,t*.1+fi))*.3;float d=abs(uv.y-y);col+=mix(vec3(.1,1.,.5),vec3(.6,.2,1.),fi/2.)*.015/d*smoothstep(1.,-.5,uv.y-y);}"),
("starfield-shader","Twinkling Stars","A still night sky full of stars that twinkle at their own pace.",["space","calm"],
 "vec2 p=uv*25.;vec2 i=floor(p),f=fract(p)-.5;float s=h(i);float b=step(.9,s)*smoothstep(.12,.0,length(f-(vec2(h(i+1.),h(i+2.))-.5)*.6))*(.5+.5*sin(t*3.+s*40.));col=vec3(.02,.03,.08)+vec3(b);"),
("ocean","Ocean Surface","Glinting waves seen from above, deep blue with white highlights.",["water","nature"],
 "float v=0.;vec2 p=uv*3.;for(int i=0;i<4;i++){float fi=float(i)+1.;v+=sin(p.x*fi+t*fi*.5+sin(p.y*fi*.7))*.5/fi;}col=mix(vec3(0,.15,.35),vec3(.1,.5,.8),v+.5)+vec3(pow(max(v,0.),6.)*3.);"),
("gradient-noise","Grain Gradient","A smooth two-tone gradient with fine grain, the modern brand look.",["gradient","minimal","texture"],
 "float v=fbm(uv*.8+t*.05);col=mix(vec3(1.,.42,.2),vec3(.35,.2,.95),v+uv.y*.3)+(h(gl_FragCoord.xy+t)-.5)*.08;"),
("rings","Halo Rings","Thin glowing rings expanding from the center, one after another.",["minimal","glow"],
 "float d=length(uv);float v=fract(d*2.-t*.4);col=vec3(.5,.8,1.)*.008/abs(v-.5)*exp(-d*.8);"),
("pixel-rain","Pixel Storm","Blocky pixels flickering in waves of color, like a retro screen.",["retro","pixel"],
 "vec2 p=floor(uv*20.);float v=mix(h(p+floor(t*1.5)),h(p+floor(t*1.5)+1.),smoothstep(0.,1.,fract(t*1.5)));col=pal(v*.3+p.y*.02+t*.1,vec3(.5),vec3(.5),vec3(1),vec3(0,.33,.67))*step(.55,v);"),
("ink","Ink in Water","Dark ink blooming and curling through clear water.",["organic","monochrome"],
 "vec2 q=vec2(fbm(uv+t*.05),fbm(uv+vec2(5.2,1.3)));vec2 rr=vec2(fbm(uv+4.*q+t*.1),fbm(uv+4.*q+vec2(8.3,2.8)));float v=fbm(uv+4.*rr);col=mix(vec3(.96,.95,.93),vec3(.05,.07,.12),smoothstep(.4,.8,v));"),
("domain-warp","Marble","Flowing marble veins from layered domain-warped noise.",["texture","premium"],
 "vec2 q=vec2(fbm(uv*2.+t*.03),fbm(uv*2.+3.));float v=fbm(uv*2.+q*3.);col=mix(vec3(.9,.88,.85),vec3(.25,.2,.18),pow(abs(sin(v*12.)),.3)*.6);"),
("bars","Audio Bars","Rows of equalizer bars bouncing as if to music.",["music","retro"],
 "vec2 p=uv*.5+.5;float i=floor(p.x*32.);float hgt=.2+.6*abs(sin(t*2.+i*.5)*sin(t*1.3+i*.21));float on=step(p.y,hgt)*step(.2,fract(p.x*32.));col=mix(vec3(.1,1.,.6),vec3(1.,.2,.5),p.y)*on;"),
("glass-blur","Frosted Glass","Colorful shapes moving behind a pane of frosted glass.",["glass","premium","soft"],
 "vec2 p=uv+vec2(n(uv*40.),n(uv*40.+9.))*.03;col=vec3(.95);for(int i=0;i<4;i++){float fi=float(i);vec2 c=vec2(sin(t*.3+fi*2.),cos(t*.4+fi*1.5))*.6;col=mix(col,pal(fi*.25,vec3(.5),vec3(.5),vec3(1),vec3(0,.33,.67)),smoothstep(.7,.0,length(p-c))*.7);}"),
]
for slug,name,summary,tags,body in S:
    fx(slug,name,"Shaders",summary+" WebGL, one fragment shader.",["webgl","shader"]+tags,P,shader(body))
