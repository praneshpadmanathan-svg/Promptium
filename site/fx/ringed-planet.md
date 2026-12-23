# Ringed Planet (Shaders)

> A banded gas giant with tilted rings, lit from one side against the stars. WebGL, one fragment shader.

Source: https://promptium-jet.vercel.app/fx/ringed-planet.md · Live demo: https://promptium-jet.vercel.app/fx/run.html#ringed-planet · Library: https://promptium-jet.vercel.app

Tags: webgl, shader, space, 3d

License: MIT (free for personal and commercial use). See https://promptium-jet.vercel.app/legal.html

## Instructions for the AI implementing this

1. The code below is a complete, working HTML snippet with no libraries (the Fonts effects only load Google Fonts). Recreate the same visual effect in the user's project.
2. Adapt it to the user's stack (plain HTML, React, Vue, Svelte, Next.js, etc.). In React, put the markup in JSX, the CSS in the component's stylesheet, and run the script in a `useEffect` with cleanup (cancel `requestAnimationFrame`, remove event listeners).
3. Scope it: the demo fills the whole viewport (`html, body` rules, `position: fixed`, `innerWidth`). If the user wants it inside a section, size it to that container instead (use the container's `getBoundingClientRect()` and a `ResizeObserver`), and prefix CSS class names to avoid collisions.
4. Keep the auto-demo behavior only if the user wants motion without interaction; otherwise remove it (scripts that animate on their own until a pointer event, or toggle a `.demo` class).
5. Respect `prefers-reduced-motion` and keep `devicePixelRatio` handling for sharp canvases. A canvas needs both its pixel size (`width`/`height` attributes, times devicePixelRatio) and a CSS size (for example `width:100%;height:100%`), or it will look cropped on high-density screens.
6. If the code loads Google Fonts, keep the `<link>` tags (or self-host the same font files, which are under the SIL Open Font License).

## Customize

- `palette in pal()`: color cosine palette
- `t multiplier`: animation speed
- `m uniform`: pointer position 0..1, already wired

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
float ang=.35+.08*sin(t*.2);float ca=cos(ang),sa=sin(ang);vec2 q=vec2(ca*uv.x+sa*uv.y,-sa*uv.x+ca*uv.y);float e=length(vec2(q.x,q.y/.28));float rr=length(uv);float R0=.38;col=vec3(.01,.012,.02)+vec3(.8)*step(.9975,h(floor(gl_FragCoord.xy)));vec3 nrm=vec3(uv/R0,sqrt(max(0.,1.-rr*rr/(R0*R0))));float lt=max(dot(nrm,normalize(vec3(-.55,.45,.7))),0.);vec3 pl=mix(vec3(.86,.72,.52),vec3(.62,.46,.32),.5+.5*sin(q.y*28.+n(q*6.+vec2(t*.05,0.))*2.5))*(lt*.95+.05);float ring=smoothstep(.55,.57,e)*(1.-smoothstep(.92,.94,e));float gap=smoothstep(.74,.75,e)*(1.-smoothstep(.77,.78,e));vec3 rc=vec3(.85,.78,.65)*(.55+.45*sin(e*70.))*(.7+.3*n(vec2(e*40.,0.)))*(1.-gap*.85);col=mix(col,rc,ring*.85*step(0.,q.y));col=mix(col,pl,1.-smoothstep(R0-.004,R0,rr));col=mix(col,rc,ring*.85*(1.-step(0.,q.y)));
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
