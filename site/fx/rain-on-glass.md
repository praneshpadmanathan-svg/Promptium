# Rain on Glass (Particles)

> Raindrops slide down a misted window over blurred city lights; drag to wipe the glass.

Source: https://promptium-jet.vercel.app/fx/rain-on-glass.md · Live demo: https://promptium-jet.vercel.app/fx/run.html#rain-on-glass · Library: https://promptium-jet.vercel.app

Tags: canvas, particles, weather, interactive

License: MIT (free for personal and commercial use). See https://promptium-jet.vercel.app/legal.html

## Instructions for the AI implementing this

1. The code below is a complete, working HTML snippet with no libraries (the Fonts effects only load Google Fonts). Recreate the same visual effect in the user's project.
2. Adapt it to the user's stack (plain HTML, React, Vue, Svelte, Next.js, etc.). In React, put the markup in JSX, the CSS in the component's stylesheet, and run the script in a `useEffect` with cleanup (cancel `requestAnimationFrame`, remove event listeners).
3. Scope it: the demo fills the whole viewport (`html, body` rules, `position: fixed`, `innerWidth`). If the user wants it inside a section, size it to that container instead (use the container's `getBoundingClientRect()` and a `ResizeObserver`), and prefix CSS class names to avoid collisions.
4. Keep the auto-demo behavior only if the user wants motion without interaction; otherwise remove it (scripts that animate on their own until a pointer event, or toggle a `.demo` class).
5. Respect `prefers-reduced-motion` and keep `devicePixelRatio` handling for sharp canvases. A canvas needs both its pixel size (`width`/`height` attributes, times devicePixelRatio) and a CSS size (for example `width:100%;height:100%`), or it will look cropped on high-density screens.
6. If the code loads Google Fonts, keep the `<link>` tags (or self-host the same font files, which are under the SIL Open Font License).

## Customize

- `frame()`: drawing code that runs every frame
- `colors`: rgba / hsl values in the script
- `d`: pixel ratio, capped at 2 for speed

## Code

```html
<canvas id="c"></canvas>
<style>html,body{margin:0;height:100%;overflow:hidden;background:#0d1422}canvas{display:block;width:100vw;height:100vh}</style>
<script>
const c=document.getElementById('c'),x=c.getContext('2d'),d=Math.min(devicePixelRatio,2),R=Math.random;let w=0,h=0,T=0,m={x:-1e4,y:-1e4,down:false},onsize=()=>{};
function size(){w=c.width=innerWidth*d;h=c.height=innerHeight*d;onsize()}addEventListener('resize',size);
addEventListener('pointermove',e=>{m.x=e.clientX*d;m.y=e.clientY*d});addEventListener('pointerleave',()=>{m.x=m.y=-1e4});
addEventListener('pointerdown',()=>m.down=true);addEventListener('pointerup',()=>m.down=false);
let bgc,sc,sx,drops=[];
function drop(g,px,py,r){const k=g.createRadialGradient(px-r*.3,py-r*.4,r*.1,px,py,r);k.addColorStop(0,'rgba(255,255,255,.55)');k.addColorStop(.5,'rgba(190,200,230,.16)');k.addColorStop(1,'rgba(15,20,35,.45)');g.fillStyle=k;g.beginPath();g.arc(px,py,r,0,7);g.fill()}
function nd(init){return{x:R()*w,y:init?R()*h:R()*h*.5,r:(3+R()*4)*d,v:0,hold:R()*2}}
onsize=()=>{bgc=document.createElement('canvas');bgc.width=w;bgc.height=h;const b=bgc.getContext('2d');const g=b.createLinearGradient(0,0,0,h);g.addColorStop(0,'#0d1422');g.addColorStop(1,'#1c1a2a');b.fillStyle=g;b.fillRect(0,0,w,h);b.filter='blur('+(18*d)+'px)';for(let i=0;i<40;i++){b.fillStyle=`hsla(${[25,40,205,330][i%4]},90%,${55+R()*15}%,${.25+R()*.35})`;b.beginPath();b.arc(R()*w,h*.3+R()*h*.7,(20+R()*70)*d,0,7);b.fill()}
 sc=document.createElement('canvas');sc.width=w;sc.height=h;sx=sc.getContext('2d');for(let i=0;i<w*h/(2600*d*d);i++)drop(sx,R()*w,R()*h,(.6+R()*2)*d);drops=[];for(let i=0;i<14;i++)drops.push(nd(true))};
function frame(){x.drawImage(bgc,0,0);for(let i=0;i<3;i++)drop(sx,R()*w,R()*h,(.6+R()*1.8)*d);
 sx.globalCompositeOperation='destination-out';if(m.down&&m.x>0){sx.beginPath();sx.arc(m.x,m.y,34*d,0,7);sx.fill()}
 for(const q of drops){q.hold-=1/60;if(q.hold<=0){q.v=Math.min(q.v+.08*d,(2+q.r/d*.4)*d);if(R()<.015){q.hold=R()*.6;q.v=0}}q.y+=q.v;q.x+=Math.sin(q.y*.02/d)*.15*d;if(q.v>0){sx.beginPath();sx.arc(q.x,q.y,q.r*.85,0,7);sx.fill();q.r=Math.min(q.r+.004*d,9*d)}}
 sx.globalCompositeOperation='source-over';
 for(let i=0;i<drops.length;i++){const q=drops[i];if(q.v>0&&R()<.05)drop(sx,q.x+(R()-.5)*q.r,q.y-q.r*2,(.8+R())*d);if(q.y>h+q.r*2)drops[i]=nd(false)}
 x.drawImage(sc,0,0);for(const q of drops)drop(x,q.x,q.y,q.r)}
size();(function L(ms){T=ms/1000;frame();requestAnimationFrame(L)})(0);
</script>
```
