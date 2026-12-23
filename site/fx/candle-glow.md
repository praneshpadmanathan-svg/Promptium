# Candle Glow (Shaders)

> A single candle flame sways gently and warms a plaster wall, its light breathing slowly with no harsh flicker. WebGL, one fragment shader.

Source: https://promptium-jet.vercel.app/fx/candle-glow.md · Live demo: https://promptium-jet.vercel.app/fx/run.html#candle-glow · Library: https://promptium-jet.vercel.app

Tags: webgl, shader, light, warm, calm

License: MIT (free for personal and commercial use). See https://promptium-jet.vercel.app/legal.html

## Instructions for the AI implementing this

1. The code below is a complete, working HTML snippet with no libraries (the Fonts effects only load Google Fonts). Recreate the same visual effect in the user's project.
2. Adapt it to the user's stack (plain HTML, React, Vue, Svelte, Next.js, etc.). In React, put the markup in JSX, the CSS in the component's stylesheet, and run the script in a `useEffect` with cleanup (cancel `requestAnimationFrame`, remove event listeners).
3. Scope it: the demo fills the whole viewport (`html, body` rules, `position: fixed`, `innerWidth`). If the user wants it inside a section, size it to that container instead (use the container's `getBoundingClientRect()` and a `ResizeObserver`), and prefix CSS class names to avoid collisions.
4. Keep the auto-demo behavior only if the user wants motion without interaction; otherwise remove it (scripts that animate on their own until a pointer event, or toggle a `.demo` class).
5. Respect `prefers-reduced-motion` and keep `devicePixelRatio` handling for sharp canvases. A canvas needs both its pixel size (`width`/`height` attributes, times devicePixelRatio) and a CSS size (for example `width:100%;height:100%`), or it will look cropped on high-density screens.
6. If the code loads Google Fonts, keep the `<link>` tags (or self-host the same font files, which are under the SIL Open Font License).

## Customize

- `fl`: flicker amount (kept slow)
- `fp`: flame position
- `vec3(1.,.6,.3)`: wall light colour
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
