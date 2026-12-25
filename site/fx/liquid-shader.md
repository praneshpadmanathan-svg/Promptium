# Liquid Gradient (Backgrounds)

> A WebGL shader of slowly folding liquid color. Smooth on any screen size, one draw call.

Source: https://promptium-jet.vercel.app/fx/liquid-shader.md · Live demo: https://promptium-jet.vercel.app/fx/run.html#liquid-shader · Library: https://promptium-jet.vercel.app

Tags: webgl, shader, gradient, hero

License: MIT (free for personal and commercial use). See https://promptium-jet.vercel.app/legal.html

## Instructions for the AI implementing this

1. The code below is a complete, working HTML snippet with no libraries (the Fonts effects only load Google Fonts). Recreate the same visual effect in the user's project.
2. Adapt it to the user's stack (plain HTML, React, Vue, Svelte, Next.js, etc.). In React, put the markup in JSX, the CSS in the component's stylesheet, and run the script in a `useEffect` with cleanup (cancel `requestAnimationFrame`, remove event listeners).
3. Scope it: the demo fills the whole viewport (`html, body` rules, `position: fixed`, `innerWidth`). If the user wants it inside a section, size it to that container instead (use the container's `getBoundingClientRect()` and a `ResizeObserver`), and prefix CSS class names to avoid collisions.
4. Keep the auto-demo behavior only if the user wants motion without interaction; otherwise remove it (scripts that animate on their own until a pointer event, or toggle a `.demo` class).
5. Respect `prefers-reduced-motion` and keep `devicePixelRatio` handling for sharp canvases. A canvas needs both its pixel size (`width`/`height` attributes, times devicePixelRatio) and a CSS size (for example `width:100%;height:100%`), or it will look cropped on high-density screens.
6. If the code loads Google Fonts, keep the `<link>` tags (or self-host the same font files, which are under the SIL Open Font License).

## Customize

- `speed (u_t multiplier)`: flow speed
- `palette vec3s`: the three colors mixed in the shader

## Code

```html
<canvas id="c"></canvas>
<style>html,body{margin:0;height:100%;overflow:hidden;background:#000}canvas{display:block;width:100vw;height:100vh}</style>
<script>
const c=document.getElementById('c'),g=c.getContext('webgl');
const vs=`attribute vec2 p;void main(){gl_Position=vec4(p,0,1);}`;
const fs=`precision highp float;uniform vec2 r;uniform float t;
void main(){vec2 uv=(gl_FragCoord.xy*2.-r)/min(r.x,r.y);float T=t*.15;
for(float i=1.;i<6.;i++){uv.x+=.6/i*cos(i*2.5*uv.y+T);uv.y+=.6/i*cos(i*1.5*uv.x+T*1.3);}
vec3 a=vec3(.05,.1,.35),b=vec3(.1,.7,.9),cc=vec3(.85,.3,.9);
float k=.5+.5*sin(uv.x+uv.y);vec3 col=mix(mix(a,b,k),cc,.5+.5*cos(uv.y*1.3-T));
gl_FragColor=vec4(col*(.75+.25*k),1.);}`;
function sh(t,s){const o=g.createShader(t);g.shaderSource(o,s);g.compileShader(o);return o}
const pr=g.createProgram();g.attachShader(pr,sh(g.VERTEX_SHADER,vs));g.attachShader(pr,sh(g.FRAGMENT_SHADER,fs));g.linkProgram(pr);g.useProgram(pr);
g.bindBuffer(g.ARRAY_BUFFER,g.createBuffer());g.bufferData(g.ARRAY_BUFFER,new Float32Array([-1,-1,3,-1,-1,3]),g.STATIC_DRAW);
const l=g.getAttribLocation(pr,'p');g.enableVertexAttribArray(l);g.vertexAttribPointer(l,2,g.FLOAT,false,0,0);
const ur=g.getUniformLocation(pr,'r'),ut=g.getUniformLocation(pr,'t');
function size(){c.width=innerWidth*Math.min(devicePixelRatio||1,2);c.height=innerHeight*Math.min(devicePixelRatio||1,2);g.viewport(0,0,c.width,c.height)}addEventListener('resize',size);size();
(function loop(ms){g.uniform2f(ur,c.width,c.height);g.uniform1f(ut,ms/1000);g.drawArrays(g.TRIANGLES,0,3);requestAnimationFrame(loop)})(0);
</script>
```
