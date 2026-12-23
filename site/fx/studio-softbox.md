# Studio Softbox (Shaders)

> A seamless photo-studio sweep lit by a drifting softbox and a cool rim light, with an empty plinth waiting for a product. WebGL, one fragment shader.

Source: https://promptium-jet.vercel.app/fx/studio-softbox.md · Live demo: https://promptium-jet.vercel.app/fx/run.html#studio-softbox · Library: https://promptium-jet.vercel.app

Tags: webgl, shader, light, studio, minimal

License: MIT (free for personal and commercial use). See https://promptium-jet.vercel.app/legal.html

## Instructions for the AI implementing this

1. The code below is a complete, working HTML snippet with no libraries (the Fonts effects only load Google Fonts). Recreate the same visual effect in the user's project.
2. Adapt it to the user's stack (plain HTML, React, Vue, Svelte, Next.js, etc.). In React, put the markup in JSX, the CSS in the component's stylesheet, and run the script in a `useEffect` with cleanup (cancel `requestAnimationFrame`, remove event listeners).
3. Scope it: the demo fills the whole viewport (`html, body` rules, `position: fixed`, `innerWidth`). If the user wants it inside a section, size it to that container instead (use the container's `getBoundingClientRect()` and a `ResizeObserver`), and prefix CSS class names to avoid collisions.
4. Keep the auto-demo behavior only if the user wants motion without interaction; otherwise remove it (scripts that animate on their own until a pointer event, or toggle a `.demo` class).
5. Respect `prefers-reduced-motion` and keep `devicePixelRatio` handling for sharp canvases. A canvas needs both its pixel size (`width`/`height` attributes, times devicePixelRatio) and a CSS size (for example `width:100%;height:100%`), or it will look cropped on high-density screens.
6. If the code loads Google Fonts, keep the `<link>` tags (or self-host the same font files, which are under the SIL Open Font License).

## Customize

- `sb`: key softbox position
- `floorY`: where the wall curves into the floor
- `px=uv.x/.36`: plinth width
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
vec2 sb=vec2(-.45+.25*sin(t*.12),.55+.06*sin(t*.09));
vec2 dv=(uv-sb)*vec2(1.,1.6);float box=exp(-dot(dv,dv)*1.6);
float floorY=-.32;float fl=smoothstep(floorY+.25,floorY-.25,uv.y);
vec3 wall=mix(vec3(.045,.045,.05),vec3(.24,.23,.22),box);
vec3 flo=mix(vec3(.03),vec3(.17,.16,.15),exp(-pow((uv.x-sb.x*.6)*1.3,2.)-pow((uv.y-floorY)*3.,2.)));
col=mix(wall,flo,fl);
vec2 dv2=(uv-vec2(1.15,.2+.1*sin(t*.1)))*vec2(1.5,.8);col+=vec3(.1,.12,.16)*exp(-dot(dv2,dv2)*2.);
float px=uv.x/.36;float cap=.05*sqrt(max(0.,1.-px*px));
col*=1.-.45*exp(-pow(px*.9,2.)-pow((uv.y+.52)*9.,2.));
if(abs(px)<1.&&uv.y<-.08+cap&&uv.y>-.52-cap){
 float lam=clamp(.55-.55*px+.15*sb.x,0.,1.);
 vec3 pc=vec3(.08,.078,.075)+vec3(.32,.3,.28)*lam+vec3(.5)*exp(-pow((px+.55)*6.,2.))*.35+vec3(.12,.14,.18)*pow(max(px,0.),4.);
 if(uv.y>-.08-cap)pc=vec3(.36,.35,.33)+vec3(.15)*box;
 col=pc;}
col+=(h(gl_FragCoord.xy+fract(t*7.)*100.)-.5)*.012;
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
