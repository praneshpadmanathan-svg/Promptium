# Balanced Cairn (3D)

> A cairn of five smooth river stones balances on pale sand, softly lit and shadowed, while the camera circles it slowly like a quiet turntable.

Source: https://promptium-jet.vercel.app/fx/balanced-cairn.md · Live demo: https://promptium-jet.vercel.app/fx/run.html#balanced-cairn · Library: https://promptium-jet.vercel.app

Tags: webgl, shader, raymarch, stones, zen, nature

License: MIT (free for personal and commercial use). See https://promptium-jet.vercel.app/legal.html

## Instructions for the AI implementing this

1. The code below is a complete, working HTML snippet with no libraries (the Fonts effects only load Google Fonts). Recreate the same visual effect in the user's project.
2. Adapt it to the user's stack (plain HTML, React, Vue, Svelte, Next.js, etc.). In React, put the markup in JSX, the CSS in the component's stylesheet, and run the script in a `useEffect` with cleanup (cancel `requestAnimationFrame`, remove event listeners).
3. Scope it: the demo fills the whole viewport (`html, body` rules, `position: fixed`, `innerWidth`). If the user wants it inside a section, size it to that container instead (use the container's `getBoundingClientRect()` and a `ResizeObserver`), and prefix CSS class names to avoid collisions.
4. Keep the auto-demo behavior only if the user wants motion without interaction; otherwise remove it (scripts that animate on their own until a pointer event, or toggle a `.demo` class).
5. Respect `prefers-reduced-motion` and keep `devicePixelRatio` handling for sharp canvases. A canvas needs both its pixel size (`width`/`height` attributes, times devicePixelRatio) and a CSS size (for example `width:100%;height:100%`), or it will look cropped on high-density screens.
6. If the code loads Google Fonts, keep the `<link>` tags (or self-host the same font files, which are under the SIL Open Font License).

## Customize

- `rr`: radii of each stone
- `orbit speed (t*.15)`: camera turntable speed
- `L`: light direction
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
vec3 ro=vec3(sin(t*.15)*3.6,1.5,cos(t*.15)*3.6);vec3 ta=vec3(0.,.75,0.);vec3 fw=normalize(ta-ro),rt=normalize(cross(fw,vec3(0.,1.,0.))),up=cross(rt,fw);vec3 rd=normalize(fw*1.9+rt*uv.x+up*uv.y);float tt=0.;float id=-1.;bool hit=false;vec3 p=ro;for(int i=0;i<72;i++){p=ro+rd*tt;float dd=p.y;id=-1.;if(length(p-vec3(0.,1.1,0.))<1.6){float yb=0.;for(int k=0;k<5;k++){float fk=float(k);vec3 rr=vec3(.62-fk*.09,.21-fk*.014,.5-fk*.07);vec3 cc=vec3(sin(fk*2.3)*.06,yb+rr.y,cos(fk*1.7)*.05);yb+=2.*rr.y*.93;float an=fk*1.1;vec3 q=p-cc;q.xz=mat2(cos(an),-sin(an),sin(an),cos(an))*q.xz;float e=(length(q/rr)-1.)*min(rr.x,min(rr.y,rr.z));if(e<dd){dd=e;id=fk;}}}if(dd<.0015){hit=true;break;}tt+=dd*.9;if(tt>14.)break;}vec3 sky=mix(vec3(.93,.9,.84),vec3(.75,.8,.84),uv.y*.5+.5);col=sky;if(hit){vec2 e=vec2(.002,0.);vec3 pa=p+e.xyy,pb=p+e.yxy,pc=p+e.yyx;float na=pa.y;if(length(pa-vec3(0.,1.1,0.))<1.6){float yb=0.;for(int k=0;k<5;k++){float fk=float(k);vec3 rr=vec3(.62-fk*.09,.21-fk*.014,.5-fk*.07);vec3 cc=vec3(sin(fk*2.3)*.06,yb+rr.y,cos(fk*1.7)*.05);yb+=2.*rr.y*.93;float an=fk*1.1;vec3 q=pa-cc;q.xz=mat2(cos(an),-sin(an),sin(an),cos(an))*q.xz;float e=(length(q/rr)-1.)*min(rr.x,min(rr.y,rr.z));na=min(na,e);}}float nb=pb.y;if(length(pb-vec3(0.,1.1,0.))<1.6){float yb=0.;for(int k=0;k<5;k++){float fk=float(k);vec3 rr=vec3(.62-fk*.09,.21-fk*.014,.5-fk*.07);vec3 cc=vec3(sin(fk*2.3)*.06,yb+rr.y,cos(fk*1.7)*.05);yb+=2.*rr.y*.93;float an=fk*1.1;vec3 q=pb-cc;q.xz=mat2(cos(an),-sin(an),sin(an),cos(an))*q.xz;float e=(length(q/rr)-1.)*min(rr.x,min(rr.y,rr.z));nb=min(nb,e);}}float nc=pc.y;if(length(pc-vec3(0.,1.1,0.))<1.6){float yb=0.;for(int k=0;k<5;k++){float fk=float(k);vec3 rr=vec3(.62-fk*.09,.21-fk*.014,.5-fk*.07);vec3 cc=vec3(sin(fk*2.3)*.06,yb+rr.y,cos(fk*1.7)*.05);yb+=2.*rr.y*.93;float an=fk*1.1;vec3 q=pc-cc;q.xz=mat2(cos(an),-sin(an),sin(an),cos(an))*q.xz;float e=(length(q/rr)-1.)*min(rr.x,min(rr.y,rr.z));nc=min(nc,e);}}float n0=p.y;if(length(p-vec3(0.,1.1,0.))<1.6){float yb=0.;for(int k=0;k<5;k++){float fk=float(k);vec3 rr=vec3(.62-fk*.09,.21-fk*.014,.5-fk*.07);vec3 cc=vec3(sin(fk*2.3)*.06,yb+rr.y,cos(fk*1.7)*.05);yb+=2.*rr.y*.93;float an=fk*1.1;vec3 q=p-cc;q.xz=mat2(cos(an),-sin(an),sin(an),cos(an))*q.xz;float e=(length(q/rr)-1.)*min(rr.x,min(rr.y,rr.z));n0=min(n0,e);}}vec3 N=normalize(vec3(na-n0,nb-n0,nc-n0));vec3 L=normalize(vec3(.6,.9,.4));float dif=max(dot(N,L),0.);float sh=1.;float st=.03;for(int j=0;j<20;j++){vec3 sp=p+N*.004+L*st;float sd=sp.y;if(length(sp-vec3(0.,1.1,0.))<1.6){float yb=0.;for(int k=0;k<5;k++){float fk=float(k);vec3 rr=vec3(.62-fk*.09,.21-fk*.014,.5-fk*.07);vec3 cc=vec3(sin(fk*2.3)*.06,yb+rr.y,cos(fk*1.7)*.05);yb+=2.*rr.y*.93;float an=fk*1.1;vec3 q=sp-cc;q.xz=mat2(cos(an),-sin(an),sin(an),cos(an))*q.xz;float e=(length(q/rr)-1.)*min(rr.x,min(rr.y,rr.z));sd=min(sd,e);}}sh=min(sh,10.*sd/st);st+=clamp(sd,.03,.25);if(sh<.01||st>3.)break;}sh=clamp(sh,0.,1.);vec3 alb=id<0.?vec3(.86,.8,.7)*(.92+.08*n(p.xz*30.)):mix(vec3(.42,.43,.42),vec3(.64,.6,.55),h(vec2(id,3.)))*(.9+.1*n(p.xz*40.+p.y*20.));float ao=clamp(.5+.5*N.y,0.,1.);col=alb*(.28*ao+.9*dif*sh)+vec3(.05,.06,.08)*(1.-ao);col+=vec3(1.)*pow(max(dot(reflect(-L,N),-rd),0.),24.)*.15*sh*step(0.,id);col=mix(col,sky,smoothstep(5.,13.,tt));}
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
