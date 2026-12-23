# Glow Grid Plane (Shaders)

> An endless ground grid recedes into fog beneath a violet horizon, lit by a roaming glow and streaked by cyan pulses running down its lanes. WebGL, one fragment shader.

Source: https://promptium-jet.vercel.app/fx/glow-grid-plane.md · Live demo: https://promptium-jet.vercel.app/fx/run.html#glow-grid-plane · Library: https://promptium-jet.vercel.app

Tags: webgl, shader, grid, 3d, perspective, interactive

License: MIT (free for personal and commercial use). See https://promptium-jet.vercel.app/legal.html

## Instructions for the AI implementing this

1. The code below is a complete, working HTML snippet with no libraries (the Fonts effects only load Google Fonts). Recreate the same visual effect in the user's project.
2. Adapt it to the user's stack (plain HTML, React, Vue, Svelte, Next.js, etc.). In React, put the markup in JSX, the CSS in the component's stylesheet, and run the script in a `useEffect` with cleanup (cancel `requestAnimationFrame`, remove event listeners).
3. Scope it: the demo fills the whole viewport (`html, body` rules, `position: fixed`, `innerWidth`). If the user wants it inside a section, size it to that container instead (use the container's `getBoundingClientRect()` and a `ResizeObserver`), and prefix CSS class names to avoid collisions.
4. Keep the auto-demo behavior only if the user wants motion without interaction; otherwise remove it (scripts that animate on their own until a pointer event, or toggle a `.demo` class).
5. Respect `prefers-reduced-motion` and keep `devicePixelRatio` handling for sharp canvases. A canvas needs both its pixel size (`width`/`height` attributes, times devicePixelRatio) and a CSS size (for example `width:100%;height:100%`), or it will look cropped on high-density screens.
6. If the code loads Google Fonts, keep the `<link>` tags (or self-host the same font files, which are under the SIL Open Font License).

## Customize

- `1.6 in rd`: camera field of view
- `.09 fog`: how quickly the grid fades
- `L`: glow position (follows the pointer)
- `t multiplier`: overall animation speed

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
vec3 rd=normalize(vec3(uv.x,uv.y-.25,1.6));
vec3 sky=vec3(.015,.015,.04)+vec3(.35,.3,1.)*exp(-abs(uv.y-.25)*9.)*.35;col=sky;
if(rd.y<0.){float tt=-1./rd.y;vec3 P=rd*tt;vec2 g=P.xz+vec2(0.,t*1.2);vec2 gd=abs(fract(g+.5)-.5);float wd=.012*tt+.01;
float ln=max(smoothstep(wd,0.,gd.x),smoothstep(wd,0.,gd.y));
float id=floor(g.x+.5);float pz=fract(g.y*.06-t*.25+h(vec2(id,3.)));float pulse=smoothstep(.86,1.,pz)*smoothstep(wd,0.,gd.x)*step(.55,h(vec2(id,7.)));
vec2 L=vec2((m.x-.5)*8.+sin(t*.4)*2.,4.+m.y*6.+cos(t*.3)*1.5);float gl=exp(-length(P.xz-L)*.7);float fog=exp(-tt*.09);
vec3 lc=vec3(.35,.38,1.)*ln*(.3+gl*1.6)+vec3(.3,.9,1.)*pulse*2.+vec3(.06,.05,.2)*gl;col=mix(sky,lc,fog);}
col=pow(col,vec3(.9));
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
