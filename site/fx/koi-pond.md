# Koi Pond (Shaders)

> Looking down into a still pond: orange and white koi glide over a pebbled floor while raindrop rings spread, refract the fish and catch the light, beside floating lily pads.

Source: https://promptium-jet.vercel.app/fx/koi-pond.md · Live demo: https://promptium-jet.vercel.app/fx/run.html#koi-pond · Library: https://promptium-jet.vercel.app

Tags: webgl, shader, water, ripples, fish, nature

License: MIT (free for personal and commercial use). See https://promptium-jet.vercel.app/legal.html

## Instructions for the AI implementing this

1. The code below is a complete, working HTML snippet with no libraries (the Fonts effects only load Google Fonts). Recreate the same visual effect in the user's project.
2. Adapt it to the user's stack (plain HTML, React, Vue, Svelte, Next.js, etc.). In React, put the markup in JSX, the CSS in the component's stylesheet, and run the script in a `useEffect` with cleanup (cancel `requestAnimationFrame`, remove event listeners).
3. Scope it: the demo fills the whole viewport (`html, body` rules, `position: fixed`, `innerWidth`). If the user wants it inside a section, size it to that container instead (use the container's `getBoundingClientRect()` and a `ResizeObserver`), and prefix CSS class names to avoid collisions.
4. Keep the auto-demo behavior only if the user wants motion without interaction; otherwise remove it (scripts that animate on their own until a pointer event, or toggle a `.demo` class).
5. Respect `prefers-reduced-motion` and keep `devicePixelRatio` handling for sharp canvases. A canvas needs both its pixel size (`width`/`height` attributes, times devicePixelRatio) and a CSS size (for example `width:100%;height:100%`), or it will look cropped on high-density screens.
6. If the code loads Google Fonts, keep the `<link>` tags (or self-host the same font files, which are under the SIL Open Font License).

## Customize

- `drop loop (4)`: how many raindrop rings at once
- `koi loop (3)`: number of fish and their paths
- `pad positions`: lily pad layout
- `t multiplier`: overall drift speed

## Code

```html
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
gl_FragColor=vec4(col,1.);}`;
function sh(t,s){const o=g.createShader(t);g.shaderSource(o,s);g.compileShader(o);if(!g.getShaderParameter(o,g.COMPILE_STATUS))console.error(g.getShaderInfoLog(o));return o}
const pr=g.createProgram();g.attachShader(pr,sh(g.VERTEX_SHADER,'attribute vec2 p;void main(){gl_Position=vec4(p,0,1);}'));g.attachShader(pr,sh(g.FRAGMENT_SHADER,fs));g.linkProgram(pr);g.useProgram(pr);
g.bindBuffer(g.ARRAY_BUFFER,g.createBuffer());g.bufferData(g.ARRAY_BUFFER,new Float32Array([-1,-1,3,-1,-1,3]),g.STATIC_DRAW);
const l=g.getAttribLocation(pr,'p');g.enableVertexAttribArray(l);g.vertexAttribPointer(l,2,g.FLOAT,false,0,0);
const U=k=>g.getUniformLocation(pr,k),ur=U('r'),ut=U('t'),um=U('m');
function size(){const d=Math.min(devicePixelRatio,2);c.width=innerWidth*d;c.height=innerHeight*d;g.viewport(0,0,c.width,c.height)}addEventListener('resize',size);size();
(function loop(ms){g.uniform2f(ur,c.width,c.height);g.uniform1f(ut,(ms/1000)%3600);g.uniform2f(um,mx,my);g.drawArrays(g.TRIANGLES,0,3);if(!matchMedia('(prefers-reduced-motion:reduce)').matches)requestAnimationFrame(loop)})(4000);
</script>
```
