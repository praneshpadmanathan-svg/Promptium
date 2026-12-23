# Atomiser Puff (Particles)

> A glass atomiser releases a soft puff of fine mist every few seconds; the droplets slow, spread and fade into the air.

Source: https://promptium-jet.vercel.app/fx/atomiser-puff.md · Live demo: https://promptium-jet.vercel.app/fx/run.html#atomiser-puff · Library: https://promptium-jet.vercel.app

Tags: canvas, particles, luxury, mist, soft

License: MIT (free for personal and commercial use). See https://promptium-jet.vercel.app/legal.html

## Instructions for the AI implementing this

1. The code below is a complete, working HTML snippet with no libraries (the Fonts effects only load Google Fonts). Recreate the same visual effect in the user's project.
2. Adapt it to the user's stack (plain HTML, React, Vue, Svelte, Next.js, etc.). In React, put the markup in JSX, the CSS in the component's stylesheet, and run the script in a `useEffect` with cleanup (cancel `requestAnimationFrame`, remove event listeners).
3. Scope it: the demo fills the whole viewport (`html, body` rules, `position: fixed`, `innerWidth`). If the user wants it inside a section, size it to that container instead (use the container's `getBoundingClientRect()` and a `ResizeObserver`), and prefix CSS class names to avoid collisions.
4. Keep the auto-demo behavior only if the user wants motion without interaction; otherwise remove it (scripts that animate on their own until a pointer event, or toggle a `.demo` class).
5. Respect `prefers-reduced-motion` and keep `devicePixelRatio` handling for sharp canvases. A canvas needs both its pixel size (`width`/`height` attributes, times devicePixelRatio) and a CSS size (for example `width:100%;height:100%`), or it will look cropped on high-density screens.
6. If the code loads Google Fonts, keep the `<link>` tags (or self-host the same font files, which are under the SIL Open Font License).

## Customize

- `260`: droplets per puff
- `4.5 s`: time between puffs
- `.965`: air drag

## Code

```html
<canvas id="c"></canvas>
<style>html,body{margin:0;height:100%;overflow:hidden;background:#e9e3ea}canvas{display:block;width:100vw;height:100vh}</style>
<script>
const c=document.getElementById('c'),x=c.getContext('2d'),d=Math.min(devicePixelRatio,2),R=Math.random,RM=matchMedia('(prefers-reduced-motion: reduce)').matches;
let w=0,h=0,T=0,m={x:-1e4,y:-1e4,down:false},onsize=()=>{};
function size(){w=c.width=Math.round(innerWidth*d);h=c.height=Math.round(innerHeight*d);onsize();if(RM)still()}
addEventListener('resize',size);
addEventListener('pointermove',e=>{m.x=e.clientX*d;m.y=e.clientY*d});addEventListener('pointerleave',()=>{m.x=m.y=-1e4});
addEventListener('pointerdown',()=>m.down=true);addEventListener('pointerup',()=>m.down=false);
let P=[],last=-9;
function puff(ox,oy){for(let i=0;i<260;i++){const a=(R()-.5)*.55,s=(2+R()*6)*d;P.push({x:ox,y:oy,vx:Math.cos(a)*s,vy:Math.sin(a)*s,l:1,r:(.6+R()*1.4)*d})}}
function frame(){const g=x.createLinearGradient(0,0,w,h);g.addColorStop(0,'#f2edf2');g.addColorStop(1,'#d9d0dc');x.fillStyle=g;x.fillRect(0,0,w,h);
 const bw=Math.min(w,h)*.16,bx=w*.2-bw/2,by=h*.58,bh=bw*1.25,ox=w*.2+bw*.18,oy=by-bw*.42;
 if(T-last>4.5){last=T;puff(ox+bw*.06,oy)}
 x.fillStyle='rgba(60,40,70,.08)';x.beginPath();x.ellipse(w*.2,by+bh+6*d,bw*.6,bw*.08,0,0,7);x.fill();
 const gl=x.createLinearGradient(bx,0,bx+bw,0);gl.addColorStop(0,'rgba(255,255,255,.55)');gl.addColorStop(.25,'rgba(230,215,235,.35)');gl.addColorStop(.8,'rgba(200,180,210,.4)');gl.addColorStop(1,'rgba(255,255,255,.6)');
 x.fillStyle=gl;x.strokeStyle='rgba(120,100,130,.25)';x.lineWidth=d;x.beginPath();x.roundRect(bx,by,bw,bh,bw*.12);x.fill();x.stroke();
 x.fillStyle='rgba(225,190,150,.45)';x.beginPath();x.roundRect(bx+bw*.08,by+bh*.35,bw*.84,bh*.58,bw*.08);x.fill();
 x.fillStyle='#b8925a';x.fillRect(w*.2-bw*.16,by-bw*.3,bw*.32,bw*.3);x.fillStyle='#8a6a3a';x.fillRect(w*.2-bw*.05,oy-bw*.05,bw*.24,bw*.1);
 for(const p of P){p.vx*=.965;p.vy*=.965;p.vy-=.004*d;p.x+=p.vx+Math.sin(T+p.y*.01)*.1*d;p.y+=p.vy;p.l-=.0035;p.r+=.02*d;
  x.fillStyle=`rgba(255,255,255,${.5*p.l})`;x.beginPath();x.arc(p.x,p.y,p.r,0,7);x.fill()}
 P=P.filter(p=>p.l>0)}
function still(){for(let i=0;i<70;i++){T=6+i/60;frame()}}
size();if(!RM)(function L(ms){T=ms/1000;frame();requestAnimationFrame(L)})(0);
</script>
```
