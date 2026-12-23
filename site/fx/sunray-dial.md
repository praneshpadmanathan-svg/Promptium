# Sunray Dial (Shaders)

> A watch dial with a radial sunray finish: a light sweeps around and the brushed metal answers with a turning bow-tie highlight past gold hour markers. WebGL, one fragment shader.

Source: https://promptium-jet.vercel.app/fx/sunray-dial.md · Live demo: https://promptium-jet.vercel.app/fx/run.html#sunray-dial · Library: https://promptium-jet.vercel.app

Tags: webgl, shader, watch, metal, luxury, interactive

License: MIT (free for personal and commercial use). See https://promptium-jet.vercel.app/legal.html

## Instructions for the AI implementing this

1. The code below is a complete, working HTML snippet with no libraries (the Fonts effects only load Google Fonts). Recreate the same visual effect in the user's project.
2. Adapt it to the user's stack (plain HTML, React, Vue, Svelte, Next.js, etc.). In React, put the markup in JSX, the CSS in the component's stylesheet, and run the script in a `useEffect` with cleanup (cancel `requestAnimationFrame`, remove event listeners).
3. Scope it: the demo fills the whole viewport (`html, body` rules, `position: fixed`, `innerWidth`). If the user wants it inside a section, size it to that container instead (use the container's `getBoundingClientRect()` and a `ResizeObserver`), and prefix CSS class names to avoid collisions.
4. Keep the auto-demo behavior only if the user wants motion without interaction; otherwise remove it (scripts that animate on their own until a pointer event, or toggle a `.demo` class).
5. Respect `prefers-reduced-motion` and keep `devicePixelRatio` handling for sharp canvases. A canvas needs both its pixel size (`width`/`height` attributes, times devicePixelRatio) and a CSS size (for example `width:100%;height:100%`), or it will look cropped on high-density screens.
6. If the code loads Google Fonts, keep the `<link>` tags (or self-host the same font files, which are under the SIL Open Font License).

## Customize

- `vec3(.03,.07,.18)`: dial colour
- `la`: light angle (auto + pointer)
- `gold`: marker and hand colour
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
