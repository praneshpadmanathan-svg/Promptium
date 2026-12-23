# Meteor Shower (Particles)

> Shooting stars streak across a calm, softly twinkling night sky.

Source: https://promptium-jet.vercel.app/fx/meteor-shower.md · Live demo: https://promptium-jet.vercel.app/fx/run.html#meteor-shower · Library: https://promptium-jet.vercel.app

Tags: canvas, particles, space, night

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
<style>html,body{margin:0;height:100%;overflow:hidden;background:#03040a}canvas{display:block;width:100vw;height:100vh}</style>
<script>
const c=document.getElementById('c'),x=c.getContext('2d'),d=Math.min(devicePixelRatio,2),R=Math.random;let w=0,h=0,T=0,m={x:-1e4,y:-1e4,down:false},onsize=()=>{};
function size(){w=c.width=innerWidth*d;h=c.height=innerHeight*d;onsize()}addEventListener('resize',size);
addEventListener('pointermove',e=>{m.x=e.clientX*d;m.y=e.clientY*d});addEventListener('pointerleave',()=>{m.x=m.y=-1e4});
addEventListener('pointerdown',()=>m.down=true);addEventListener('pointerup',()=>m.down=false);
let st=[],me=[];onsize=()=>{st=Array.from({length:Math.floor(w*h/(5000*d*d))},()=>({x:R()*w,y:R()*h,r:(R()*1.1+.3)*d,ph:R()*6}));me=[]};
function frame(){const g=x.createLinearGradient(0,0,0,h);g.addColorStop(0,'#03040a');g.addColorStop(1,'#0b1025');x.fillStyle=g;x.fillRect(0,0,w,h);x.fillStyle='#fff';
 for(const s of st){x.globalAlpha=.35+.35*Math.sin(T*.8+s.ph);x.fillRect(s.x,s.y,s.r,s.r)}x.globalAlpha=1;
 if(R()<.03&&me.length<6)me.push({x:R()*w*1.2,y:-20*d-R()*h*.2,v:(9+R()*7)*d,l:(80+R()*140)*d,life:1});
 const dx=-.82,dy=.57;for(let i=me.length-1;i>=0;i--){const q=me[i];q.x+=dx*q.v;q.y+=dy*q.v;q.life-=.008;const k=x.createLinearGradient(q.x,q.y,q.x-dx*q.l,q.y-dy*q.l);k.addColorStop(0,`rgba(255,255,255,${q.life})`);k.addColorStop(1,'rgba(160,190,255,0)');x.strokeStyle=k;x.lineWidth=1.6*d;x.lineCap='round';x.beginPath();x.moveTo(q.x,q.y);x.lineTo(q.x-dx*q.l,q.y-dy*q.l);x.stroke();if(q.life<=0||q.y>h+q.l||q.x<-q.l)me.splice(i,1)}}
size();(function L(ms){T=ms/1000;frame();requestAnimationFrame(L)})(0);
</script>
```
