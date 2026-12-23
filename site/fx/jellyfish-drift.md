# Jellyfish Drift (Particles)

> Translucent jellyfish pulse slowly upward through dark water, trailing fine glowing tentacles past falling marine snow.

Source: https://promptium-jet.vercel.app/fx/jellyfish-drift.md · Live demo: https://promptium-jet.vercel.app/fx/run.html#jellyfish-drift · Library: https://promptium-jet.vercel.app

Tags: canvas, particles, water, glow, organic

License: MIT (free for personal and commercial use). See https://promptium-jet.vercel.app/legal.html

## Instructions for the AI implementing this

1. The code below is a complete, working HTML snippet with no libraries (the Fonts effects only load Google Fonts). Recreate the same visual effect in the user's project.
2. Adapt it to the user's stack (plain HTML, React, Vue, Svelte, Next.js, etc.). In React, put the markup in JSX, the CSS in the component's stylesheet, and run the script in a `useEffect` with cleanup (cancel `requestAnimationFrame`, remove event listeners).
3. Scope it: the demo fills the whole viewport (`html, body` rules, `position: fixed`, `innerWidth`). If the user wants it inside a section, size it to that container instead (use the container's `getBoundingClientRect()` and a `ResizeObserver`), and prefix CSS class names to avoid collisions.
4. Keep the auto-demo behavior only if the user wants motion without interaction; otherwise remove it (scripts that animate on their own until a pointer event, or toggle a `.demo` class).
5. Respect `prefers-reduced-motion` and keep `devicePixelRatio` handling for sharp canvases. A canvas needs both its pixel size (`width`/`height` attributes, times devicePixelRatio) and a CSS size (for example `width:100%;height:100%`), or it will look cropped on high-density screens.
6. If the code loads Google Fonts, keep the `<link>` tags (or self-host the same font files, which are under the SIL Open Font License).

## Customize

- `4 jellyfish`: count
- `hue list`: bell colours
- `T*1.1`: pulse rate

## Code

```html
<canvas id="c"></canvas>
<style>html,body{margin:0;height:100%;overflow:hidden;background:#02060e}canvas{display:block;width:100vw;height:100vh}</style>
<script>
const c=document.getElementById('c'),x=c.getContext('2d'),d=Math.min(devicePixelRatio,2),R=Math.random,RM=matchMedia('(prefers-reduced-motion: reduce)').matches;
let w=0,h=0,T=0,m={x:-1e4,y:-1e4,down:false},onsize=()=>{};
function size(){w=c.width=Math.round(innerWidth*d);h=c.height=Math.round(innerHeight*d);onsize();if(RM)still()}
addEventListener('resize',size);
addEventListener('pointermove',e=>{m.x=e.clientX*d;m.y=e.clientY*d});addEventListener('pointerleave',()=>{m.x=m.y=-1e4});
addEventListener('pointerdown',()=>m.down=true);addEventListener('pointerup',()=>m.down=false);
let J=[],M=[];
onsize=()=>{J=Array.from({length:4},(_,i)=>({x:w*(.2+i*.2)+(R()-.5)*w*.1,y:h*(.3+R()*.6),s:Math.min(w,h)*(.06+R()*.05),ph:R()*6,hue:[190,280,320,200][i]}));M=Array.from({length:160},()=>({x:R()*w,y:R()*h,r:(.4+R()*1.2)*d,v:(.05+R()*.15)*d}))};
function frame(){const g0=x.createLinearGradient(0,0,0,h);g0.addColorStop(0,'#06203a');g0.addColorStop(1,'#02060e');x.fillStyle=g0;x.fillRect(0,0,w,h);
 x.fillStyle='rgba(190,215,230,.35)';for(const s of M){s.y+=s.v;s.x+=Math.sin(T*.3+s.y*.01)*.05*d;if(s.y>h)s.y=0;x.fillRect(s.x,s.y,s.r,s.r)}
 x.globalCompositeOperation='lighter';
 for(const j of J){const pu=(Math.sin(T*1.1+j.ph)+1)/2;j.y-=(.12+pu*.32)*d;j.x+=Math.sin(T*.2+j.ph)*.15*d;if(j.y<-j.s*4){j.y=h+j.s*2;j.x=R()*w}
  const bw=j.s*(1-pu*.15),bh=j.s*(.75+pu*.15);
  const hg=x.createRadialGradient(j.x,j.y,0,j.x,j.y,j.s*3);hg.addColorStop(0,`hsla(${j.hue},80%,60%,.08)`);hg.addColorStop(1,`hsla(${j.hue},80%,60%,0)`);x.fillStyle=hg;x.fillRect(j.x-j.s*3,j.y-j.s*3,j.s*6,j.s*6);
  x.lineWidth=d;for(let k=0;k<7;k++){const tx=j.x+(k/6-.5)*bw*1.5;x.beginPath();x.moveTo(tx,j.y);for(let i=1;i<=20;i++){const u=i/20;x.lineTo(tx+Math.sin(T*1.5+u*6+k+j.ph)*j.s*.12*u,j.y+u*j.s*(2.2+pu*.3))}x.strokeStyle=`hsla(${j.hue},80%,75%,.14)`;x.stroke()}
  x.lineWidth=3*d;for(let k=0;k<2;k++){x.beginPath();x.moveTo(j.x+(k-.5)*bw*.3,j.y);for(let i=1;i<=14;i++){const u=i/14;x.lineTo(j.x+(k-.5)*bw*.3+Math.sin(T+u*5+k*2+j.ph)*j.s*.18*u,j.y+u*j.s*1.4)}x.strokeStyle=`hsla(${j.hue},70%,80%,.1)`;x.stroke()}
  const g=x.createRadialGradient(j.x,j.y-bh*.35,0,j.x,j.y-bh*.2,bw);g.addColorStop(0,`hsla(${j.hue},90%,82%,.38)`);g.addColorStop(.7,`hsla(${j.hue},80%,62%,.13)`);g.addColorStop(1,`hsla(${j.hue},80%,70%,0)`);x.fillStyle=g;
  x.beginPath();x.ellipse(j.x,j.y,bw,bh,0,Math.PI,0);x.quadraticCurveTo(j.x,j.y+bh*.25,j.x-bw,j.y);x.fill();
  x.strokeStyle=`hsla(${j.hue},90%,80%,.35)`;x.lineWidth=1.2*d;x.beginPath();x.ellipse(j.x,j.y,bw,bh,0,Math.PI,0);x.stroke()}
 x.globalCompositeOperation='source-over'}
function still(){for(let i=0;i<1;i++){T=6+i/60;frame()}}
size();if(!RM)(function L(ms){T=ms/1000;frame();requestAnimationFrame(L)})(0);
</script>
```
