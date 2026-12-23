# Glacier Ice (Shaders)

> Peering into a block of glacier ice: layers of fine fractures at different depths shift in parallax with the pointer, over deep blue cold light and trapped air bubbles.

Source: https://promptium-jet.vercel.app/fx/glacier-ice.md · Live demo: https://promptium-jet.vercel.app/fx/run.html#glacier-ice · Library: https://promptium-jet.vercel.app

Tags: webgl, shader, ice, parallax, crystal, interactive

License: MIT (free for personal and commercial use). See https://promptium-jet.vercel.app/legal.html

## Instructions for the AI implementing this

1. The code below is a complete, working HTML snippet with no libraries (the Fonts effects only load Google Fonts). Recreate the same visual effect in the user's project.
2. Adapt it to the user's stack (plain HTML, React, Vue, Svelte, Next.js, etc.). In React, put the markup in JSX, the CSS in the component's stylesheet, and run the script in a `useEffect` with cleanup (cancel `requestAnimationFrame`, remove event listeners).
3. Scope it: the demo fills the whole viewport (`html, body` rules, `position: fixed`, `innerWidth`). If the user wants it inside a section, size it to that container instead (use the container's `getBoundingClientRect()` and a `ResizeObserver`), and prefix CSS class names to avoid collisions.
4. Keep the auto-demo behavior only if the user wants motion without interaction; otherwise remove it (scripts that animate on their own until a pointer event, or toggle a `.demo` class).
5. Respect `prefers-reduced-motion` and keep `devicePixelRatio` handling for sharp canvases. A canvas needs both its pixel size (`width`/`height` attributes, times devicePixelRatio) and a CSS size (for example `width:100%;height:100%`), or it will look cropped on high-density screens.
6. If the code loads Google Fonts, keep the `<link>` tags (or self-host the same font files, which are under the SIL Open Font License).

## Customize

- `layer loop (4)`: number of crack layers
- `uv*(2.+fl*1.3)`: crack scale per depth
- `mp`: pointer parallax amount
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
vec2 mp=(m-.5)*.3;vec3 acc=vec3(0.);
for(int L=0;L<4;L++){float fl=float(L);vec2 q=uv*(2.+fl*1.3)+mp*(1.+fl)+fl*7.3+vec2(0.,t*.01*(fl+1.));vec2 i=floor(q),f=fract(q);float d1=8.,d2=8.;
 for(int y=-1;y<=1;y++)for(int x=-1;x<=1;x++){vec2 o=vec2(x,y);vec2 pp=o+vec2(h(i+o),h(i+o+3.7))-f;float dd=dot(pp,pp);if(dd<d1){d2=d1;d1=dd;}else if(dd<d2)d2=dd;}
 float edge=smoothstep(.05,.0,sqrt(d2)-sqrt(d1));acc+=vec3(.75,.9,1.)*edge*(.5/(1.+fl*.9));}
vec3 deep=mix(vec3(.02,.12,.25),vec3(.1,.45,.65),smoothstep(-1.,1.,uv.y+fbm(uv*2.)*.6));col=deep+acc*.6;
vec2 bq=uv*14.+mp*2.;vec2 bi=floor(bq);vec2 bf=fract(bq)-.5;float br=.06+.1*h(bi+2.);col+=vec3(.8,.95,1.)*step(.9,h(bi))*smoothstep(br,br-.03,length(bf))*.35;
col+=vec3(.4,.7,.9)*pow(max(0.,1.-abs(uv.x+uv.y*.4-.3+sin(t*.1)*.2)),6.)*.25;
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
