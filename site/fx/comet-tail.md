# Comet Tail (Particles)

> A bright comet crosses the stars, shedding a curved golden dust tail and a straight blue ion tail that always points away from the sun.

Source: https://promptium-jet.vercel.app/fx/comet-tail.md · Live demo: https://promptium-jet.vercel.app/fx/run.html#comet-tail · Library: https://promptium-jet.vercel.app

Tags: canvas, particles, space, night, glow

License: MIT (free for personal and commercial use). See https://promptium-jet.vercel.app/legal.html

## Instructions for the AI implementing this

1. The code below is a complete, working HTML snippet with no libraries (the Fonts effects only load Google Fonts). Recreate the same visual effect in the user's project.
2. Adapt it to the user's stack (plain HTML, React, Vue, Svelte, Next.js, etc.). In React, put the markup in JSX, the CSS in the component's stylesheet, and run the script in a `useEffect` with cleanup (cancel `requestAnimationFrame`, remove event listeners).
3. Scope it: the demo fills the whole viewport (`html, body` rules, `position: fixed`, `innerWidth`). If the user wants it inside a section, size it to that container instead (use the container's `getBoundingClientRect()` and a `ResizeObserver`), and prefix CSS class names to avoid collisions.
4. Keep the auto-demo behavior only if the user wants motion without interaction; otherwise remove it (scripts that animate on their own until a pointer event, or toggle a `.demo` class).
5. Respect `prefers-reduced-motion` and keep `devicePixelRatio` handling for sharp canvases. A canvas needs both its pixel size (`width`/`height` attributes, times devicePixelRatio) and a CSS size (for example `width:100%;height:100%`), or it will look cropped on high-density screens.
6. If the code loads Google Fonts, keep the `<link>` tags (or self-host the same font files, which are under the SIL Open Font License).

## Customize

- `sun`: sun direction (off screen)
- `12 per frame`: dust shed rate
- `p.l`: tail length

## Code

```html
<canvas id="c"></canvas>
<style>html,body{margin:0;height:100%;overflow:hidden;background:#03040a}canvas{display:block;width:100vw;height:100vh}</style>
<script>
const c=document.getElementById('c'),x=c.getContext('2d'),d=Math.min(devicePixelRatio,2),R=Math.random,RM=matchMedia('(prefers-reduced-motion: reduce)').matches;
let w=0,h=0,T=0,m={x:-1e4,y:-1e4,down:false},onsize=()=>{};
function size(){w=c.width=Math.round(innerWidth*d);h=c.height=Math.round(innerHeight*d);onsize();if(RM)still()}
addEventListener('resize',size);
addEventListener('pointermove',e=>{m.x=e.clientX*d;m.y=e.clientY*d});addEventListener('pointerleave',()=>{m.x=m.y=-1e4});
addEventListener('pointerdown',()=>m.down=true);addEventListener('pointerup',()=>m.down=false);
let P=[],bgc;const sun=[-.25,.2];
onsize=()=>{bgc=document.createElement('canvas');bgc.width=w;bgc.height=h;const b=bgc.getContext('2d');b.fillStyle='#03040a';b.fillRect(0,0,w,h);for(let i=0;i<w*h/(1800*d*d);i++){b.fillStyle=`rgba(255,255,255,${R()*.6})`;b.fillRect(R()*w,R()*h,R()<.9?d:2*d,d)}P=[]};
function frame(){x.drawImage(bgc,0,0);const u=(T*.012)%1.3-.15,cx=w*(.15+u*.8),cy=h*(.75-Math.sin(u*2.4)*.35),sx=sun[0]*w,sy=sun[1]*h;let ax=cx-sx,ay=cy-sy;const al=Math.hypot(ax,ay);ax/=al;ay/=al;
 for(let i=0;i<12;i++){const sp=(.6+R()*1.6)*d,j=(R()-.5)*.5;P.push({x:cx,y:cy,vx:(ax+j*-ay)*sp,vy:(ay+j*ax)*sp,l:1,ion:R()<.25})}
 x.globalCompositeOperation='lighter';
 for(const p of P){if(p.ion){p.x+=ax*3*d;p.y+=ay*3*d;p.l-=.02}else{p.x+=p.vx;p.y+=p.vy;p.vx+=-ay*.01*d;p.vy+=ax*.01*d;p.l-=.008}
  x.fillStyle=p.ion?`rgba(120,170,255,${.35*p.l})`:`rgba(255,215,160,${.3*p.l})`;x.beginPath();x.arc(p.x,p.y,(p.ion?1:1.4+(1-p.l)*2.5)*d,0,7);x.fill()}
 P=P.filter(p=>p.l>0);
 const g=x.createRadialGradient(cx,cy,0,cx,cy,22*d);g.addColorStop(0,'rgba(255,255,245,1)');g.addColorStop(.25,'rgba(255,230,190,.5)');g.addColorStop(1,'rgba(255,200,150,0)');x.fillStyle=g;x.fillRect(cx-22*d,cy-22*d,44*d,44*d);
 x.globalCompositeOperation='source-over'}
function still(){for(let i=0;i<150;i++){T=6+i/60;frame()}}
size();if(!RM)(function L(ms){T=ms/1000;frame();requestAnimationFrame(L)})(0);
</script>
```
