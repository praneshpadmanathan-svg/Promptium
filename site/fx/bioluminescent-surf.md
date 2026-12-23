# Bioluminescent Surf (Shaders)

> A night beach where every breaking wave lights up in electric cyan plankton, the glow racing along the crest and washing up the dark sand under a field of stars.

Source: https://promptium-jet.vercel.app/fx/bioluminescent-surf.md · Live demo: https://promptium-jet.vercel.app/fx/run.html#bioluminescent-surf · Library: https://promptium-jet.vercel.app

Tags: webgl, shader, ocean, night, glow, nature

License: MIT (free for personal and commercial use). See https://promptium-jet.vercel.app/legal.html

## Instructions for the AI implementing this

1. The code below is a complete, working HTML snippet with no libraries (the Fonts effects only load Google Fonts). Recreate the same visual effect in the user's project.
2. Adapt it to the user's stack (plain HTML, React, Vue, Svelte, Next.js, etc.). In React, put the markup in JSX, the CSS in the component's stylesheet, and run the script in a `useEffect` with cleanup (cancel `requestAnimationFrame`, remove event listeners).
3. Scope it: the demo fills the whole viewport (`html, body` rules, `position: fixed`, `innerWidth`). If the user wants it inside a section, size it to that container instead (use the container's `getBoundingClientRect()` and a `ResizeObserver`), and prefix CSS class names to avoid collisions.
4. Keep the auto-demo behavior only if the user wants motion without interaction; otherwise remove it (scripts that animate on their own until a pointer event, or toggle a `.demo` class).
5. Respect `prefers-reduced-motion` and keep `devicePixelRatio` handling for sharp canvases. A canvas needs both its pixel size (`width`/`height` attributes, times devicePixelRatio) and a CSS size (for example `width:100%;height:100%`), or it will look cropped on high-density screens.
6. If the code loads Google Fonts, keep the `<link>` tags (or self-host the same font files, which are under the SIL Open Font License).

## Customize

- `hz`: horizon height
- `vec3(.05,.75,.95)`: plankton glow colour
- `pow(…,18.)`: crest sharpness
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
float hz=.35;vec3 sky=mix(vec3(.01,.02,.05),vec3(.03,.05,.12),smoothstep(1.,hz,uv.y));col=sky;
vec2 sg=floor(uv*90.);float st=h(sg);col+=vec3(.8,.9,1.)*smoothstep(.994,1.,st)*smoothstep(hz,hz+.3,uv.y)*(.6+.4*sin(t*1.5+st*50.));
if(uv.y<hz){float z=1./(hz-uv.y+.05);vec2 sp=vec2(uv.x*z*.6,z);
 float shore=-.55+.06*sin(uv.x*2.3+t*.4)+.04*n(vec2(uv.x*3.,t*.2));
 float ph=z*1.8+fbm(sp*vec2(.8,.25))*1.2-t*.6;float cr=pow(.5+.5*sin(ph),18.);float near=smoothstep(hz,shore,uv.y);
 vec3 water=mix(vec3(.005,.015,.035),vec3(.01,.04,.07),near);float foam=cr*(.2+1.6*near*near);
 vec2 cell=floor(sp*vec2(40.,12.));float spark=smoothstep(.975,1.,h(cell))*(.5+.5*sin(t*2.+h(cell+3.)*40.))*cr*near;
 col=water+vec3(.05,.75,.95)*foam+vec3(.6,1.,1.)*spark*.7+vec3(.03,.06,.1)*fbm(sp*vec2(1.,.4)+t*.05)*.5;
 if(uv.y<shore){float wet=smoothstep(shore-.3,shore,uv.y);vec3 sand=vec3(.035,.032,.03)+vec3(.02)*n(uv*60.);
  float wash=pow(.5+.5*sin(t*.6+uv.x*1.5),6.);col=sand+vec3(.05,.5,.6)*wash*.5*wet;
  col+=vec3(.05,.65,.85)*smoothstep(.025,.0,abs(uv.y-shore+wash*.08))*.9*wash;}}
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
