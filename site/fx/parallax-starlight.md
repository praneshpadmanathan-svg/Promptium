# Parallax Starlight (Particles)

> Three depths of stars twinkle slowly and shift with parallax as the pointer moves; the brightest carry soft diffraction spikes.

Source: https://promptium-jet.vercel.app/fx/parallax-starlight.md · Live demo: https://promptium-jet.vercel.app/fx/run.html#parallax-starlight · Library: https://promptium-jet.vercel.app

Tags: canvas, particles, space, stars, interactive

License: MIT (free for personal and commercial use). See https://promptium-jet.vercel.app/legal.html

## Instructions for the AI implementing this

1. The code below is a complete, working HTML snippet with no libraries (the Fonts effects only load Google Fonts). Recreate the same visual effect in the user's project.
2. Adapt it to the user's stack (plain HTML, React, Vue, Svelte, Next.js, etc.). In React, put the markup in JSX, the CSS in the component's stylesheet, and run the script in a `useEffect` with cleanup (cancel `requestAnimationFrame`, remove event listeners).
3. Scope it: the demo fills the whole viewport (`html, body` rules, `position: fixed`, `innerWidth`). If the user wants it inside a section, size it to that container instead (use the container's `getBoundingClientRect()` and a `ResizeObserver`), and prefix CSS class names to avoid collisions.
4. Keep the auto-demo behavior only if the user wants motion without interaction; otherwise remove it (scripts that animate on their own until a pointer event, or toggle a `.demo` class).
5. Respect `prefers-reduced-motion` and keep `devicePixelRatio` handling for sharp canvases. A canvas needs both its pixel size (`width`/`height` attributes, times devicePixelRatio) and a CSS size (for example `width:100%;height:100%`), or it will look cropped on high-density screens.
6. If the code loads Google Fonts, keep the `<link>` tags (or self-host the same font files, which are under the SIL Open Font License).

## Customize

- `density`: stars per layer
- `parallax`: depth shift strength
- `spike threshold`: which stars get spikes

## Code

```html
<canvas id="c"></canvas>
<style>html,body{margin:0;height:100%;overflow:hidden;background:#04050b}canvas{display:block;width:100vw;height:100vh}</style>
<script>
const c=document.getElementById('c'),x=c.getContext('2d'),d=Math.min(devicePixelRatio,2),R=Math.random,RM=matchMedia('(prefers-reduced-motion: reduce)').matches;
let w=0,h=0,T=0,m={x:-1e4,y:-1e4,down:false},onsize=()=>{};
function size(){w=c.width=Math.round(innerWidth*d);h=c.height=Math.round(innerHeight*d);onsize();if(RM)still()}
addEventListener('resize',size);
addEventListener('pointermove',e=>{m.x=e.clientX*d;m.y=e.clientY*d});addEventListener('pointerleave',()=>{m.x=m.y=-1e4});
addEventListener('pointerdown',()=>m.down=true);addEventListener('pointerup',()=>m.down=false);
let L=[],ox=0,oy=0;
onsize=()=>{L=[0,1,2].map(k=>Array.from({length:Math.floor(w*h/((9000-k*2600)*d*d))},()=>({x:R()*w*1.2-w*.1,y:R()*h*1.2-h*.1,b:Math.pow(R(),3),ph:R()*6,s:.3+R()*.7,hue:R()<.2?30:(R()<.3?215:0)})))};
function frame(){const g=x.createLinearGradient(0,0,0,h);g.addColorStop(0,'#04050b');g.addColorStop(1,'#0c1022');x.fillStyle=g;x.fillRect(0,0,w,h);
 const tx=m.x>0?(m.x/w-.5):Math.sin(T*.05)*.4,ty=m.x>0?(m.y/h-.5):Math.cos(T*.04)*.3;ox+=(tx-ox)*.04;oy+=(ty-oy)*.04;
 L.forEach((layer,k)=>{const par=(k+1)*18*d;for(const s of layer){const px=s.x-ox*par,py=s.y-oy*par,tw=.55+.45*Math.sin(T*s.s+s.ph),r=(.5+s.b*(1+k*.6))*d,a=(.3+.7*s.b)*tw;
  x.fillStyle=s.hue?`hsla(${s.hue},70%,85%,${a})`:`rgba(255,255,255,${a})`;x.beginPath();x.arc(px,py,r,0,7);x.fill();
  if(s.b>.55&&k>0){const L2=r*9*tw;const gg=x.createLinearGradient(px-L2,py,px+L2,py);gg.addColorStop(0,'rgba(255,255,255,0)');gg.addColorStop(.5,`rgba(255,255,255,${a*.6})`);gg.addColorStop(1,'rgba(255,255,255,0)');x.fillStyle=gg;x.fillRect(px-L2,py-.4*d,L2*2,.8*d);
   const gv=x.createLinearGradient(px,py-L2,px,py+L2);gv.addColorStop(0,'rgba(255,255,255,0)');gv.addColorStop(.5,`rgba(255,255,255,${a*.6})`);gv.addColorStop(1,'rgba(255,255,255,0)');x.fillStyle=gv;x.fillRect(px-.4*d,py-L2,.8*d,L2*2)}}})}
function still(){for(let i=0;i<1;i++){T=6+i/60;frame()}}
size();if(!RM)(function L(ms){T=ms/1000;frame();requestAnimationFrame(L)})(0);
</script>
```
