# Watercolor Wash (Shaders)

> Layered washes of ultramarine, rose and ochre spread and recede across textured paper, darkening at their drying edges and granulating where the pigment settles.

Source: https://promptium-jet.vercel.app/fx/watercolor-wash.md · Live demo: https://promptium-jet.vercel.app/fx/run.html#watercolor-wash · Library: https://promptium-jet.vercel.app

Tags: webgl, shader, watercolor, paper, organic, art

License: MIT (free for personal and commercial use). See https://promptium-jet.vercel.app/legal.html

## Instructions for the AI implementing this

1. The code below is a complete, working HTML snippet with no libraries (the Fonts effects only load Google Fonts). Recreate the same visual effect in the user's project.
2. Adapt it to the user's stack (plain HTML, React, Vue, Svelte, Next.js, etc.). In React, put the markup in JSX, the CSS in the component's stylesheet, and run the script in a `useEffect` with cleanup (cancel `requestAnimationFrame`, remove event listeners).
3. Scope it: the demo fills the whole viewport (`html, body` rules, `position: fixed`, `innerWidth`). If the user wants it inside a section, size it to that container instead (use the container's `getBoundingClientRect()` and a `ResizeObserver`), and prefix CSS class names to avoid collisions.
4. Keep the auto-demo behavior only if the user wants motion without interaction; otherwise remove it (scripts that animate on their own until a pointer event, or toggle a `.demo` class).
5. Respect `prefers-reduced-motion` and keep `devicePixelRatio` handling for sharp canvases. A canvas needs both its pixel size (`width`/`height` attributes, times devicePixelRatio) and a CSS size (for example `width:100%;height:100%`), or it will look cropped on high-density screens.
6. If the code loads Google Fonts, keep the `<link>` tags (or self-host the same font files, which are under the SIL Open Font License).

## Customize

- `c1 / c2 / c3`: pigment colours
- `smoothstep thresholds`: how much of the sheet each wash covers
- `uv*220.`: paper grain scale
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
vec2 p=uv*.9;vec2 w1=vec2(fbm(p*1.2+t*.02),fbm(p*1.2+vec2(3.1,7.)-t*.015));
float f1=fbm(p*1.4+w1*1.5+vec2(t*.01,0.)),f2=fbm(p*1.1-w1*1.2+vec2(4.,-t*.012)),f3=fbm(p*.9+w1*.8+vec2(-2.,t*.008)+vec2(0.,uv.y*.6));
vec3 paper=vec3(.97,.95,.9);float gr=n(uv*220.)*.5+n(uv*90.)*.5;
vec3 c1=vec3(.25,.42,.68),c2=vec3(.86,.45,.42),c3=vec3(.92,.74,.38);
float a1=smoothstep(.45,.5,f1),e1=a1-smoothstep(.5,.6,f1),a2=smoothstep(.52,.56,f2),e2=a2-smoothstep(.56,.66,f2),a3=smoothstep(.5,.55,f3),e3=a3-smoothstep(.55,.64,f3);
col=paper;col*=mix(vec3(1.),mix(vec3(1.),c3,.5+.25*gr),a3*.8);col*=mix(vec3(1.),c3*.85,e3*.5);
col*=mix(vec3(1.),mix(vec3(1.),c1,.55+.25*gr),a1);col*=mix(vec3(1.),c1*.8+.1,e1*.6);
col*=mix(vec3(1.),mix(vec3(1.),c2,.5+.25*gr),a2);col*=mix(vec3(1.),c2*.8+.1,e2*.6);
col*=.95+.05*n(uv*420.);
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
