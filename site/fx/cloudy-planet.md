# Cloudy Planet (3D)

> A small blue-green world turns in space with oceans, continents and white ice caps, while its own weather layer of clouds drifts at a different speed and a thin atmosphere glows at the edge.

Source: https://promptium-jet.vercel.app/fx/cloudy-planet.md · Live demo: https://promptium-jet.vercel.app/fx/run.html#cloudy-planet · Library: https://promptium-jet.vercel.app

Tags: webgl, shader, planet, space, sphere, procedural

License: MIT (free for personal and commercial use). See https://promptium-jet.vercel.app/legal.html

## Instructions for the AI implementing this

1. The code below is a complete, working HTML snippet with no libraries (the Fonts effects only load Google Fonts). Recreate the same visual effect in the user's project.
2. Adapt it to the user's stack (plain HTML, React, Vue, Svelte, Next.js, etc.). In React, put the markup in JSX, the CSS in the component's stylesheet, and run the script in a `useEffect` with cleanup (cancel `requestAnimationFrame`, remove event listeners).
3. Scope it: the demo fills the whole viewport (`html, body` rules, `position: fixed`, `innerWidth`). If the user wants it inside a section, size it to that container instead (use the container's `getBoundingClientRect()` and a `ResizeObserver`), and prefix CSS class names to avoid collisions.
4. Keep the auto-demo behavior only if the user wants motion without interaction; otherwise remove it (scripts that animate on their own until a pointer event, or toggle a `.demo` class).
5. Respect `prefers-reduced-motion` and keep `devicePixelRatio` handling for sharp canvases. A canvas needs both its pixel size (`width`/`height` attributes, times devicePixelRatio) and a CSS size (for example `width:100%;height:100%`), or it will look cropped on high-density screens.
6. If the code loads Google Fonts, keep the `<link>` tags (or self-host the same font files, which are under the SIL Open Font License).

## Customize

- `rot / crot`: spin of the surface and the cloud layer
- `L`: sun direction
- `land threshold .52`: ocean to land ratio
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
