# Open Ocean Swell (Shaders)

> A low view across open ocean at golden hour: long swells roll toward you under a warm sky, their faces catching the sunset while a glitter path runs out to the sun.

Source: https://promptium-jet.vercel.app/fx/open-ocean-swell.md · Live demo: https://promptium-jet.vercel.app/fx/run.html#open-ocean-swell · Library: https://promptium-jet.vercel.app

Tags: webgl, shader, ocean, sunset, landscape, water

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
- `sun`: sun position
- `swell terms`: wavelengths and amplitudes of the three swells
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
float hz=.12;vec2 sun=vec2(.35,hz+.2);float sd=length(uv-sun);
vec3 sky=mix(vec3(.99,.72,.5),vec3(.3,.4,.62),smoothstep(hz,1.1,uv.y));sky+=vec3(1.,.72,.42)*exp(-sd*4.)*.45+vec3(1.,.93,.75)*smoothstep(.065,.055,sd);
sky=mix(sky,vec3(1.,.8,.68),smoothstep(.55,.8,fbm(vec2(uv.x*1.4+t*.01,uv.y*5.)))*smoothstep(hz+.05,.7,uv.y)*.45);col=sky;
if(uv.y<hz){float z=.6/(hz-uv.y);vec2 P=vec2(uv.x*z,z+t*.7);float e=.03;
 vec2 Q=P;float h0=sin(Q.y*1.1+Q.x*.3)*.5+sin(Q.y*2.3-Q.x*.9+t*.4)*.25+n(Q*vec2(1.3,.9))*.45;
 Q=P+vec2(e,0.);float hx=sin(Q.y*1.1+Q.x*.3)*.5+sin(Q.y*2.3-Q.x*.9+t*.4)*.25+n(Q*vec2(1.3,.9))*.45;
 Q=P+vec2(0.,e);float hy=sin(Q.y*1.1+Q.x*.3)*.5+sin(Q.y*2.3-Q.x*.9+t*.4)*.25+n(Q*vec2(1.3,.9))*.45;
 float fade=exp(-z*.08);float slope=(hy-h0)/e*fade,sx=(hx-h0)/e*fade;
 float fr=clamp(.35+slope*.3,0.,1.);vec3 wc=mix(vec3(.03,.11,.18),vec3(.1,.3,.36),clamp(h0*.5+.4,0.,1.)*fade);
 col=mix(wc,vec3(.95,.68,.5),fr*.75);
 float gl=exp(-abs(uv.x-sun.x+sx*.02)*(5.+z*.4))*pow(clamp(.5+.5*sin(P.x*6.+h0*5.)+slope*.25,0.,1.),6.);col+=vec3(1.,.82,.56)*gl;
 col=mix(col,sky*.95,exp(-(hz-uv.y)*12.)*.7);}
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
