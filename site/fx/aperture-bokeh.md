# Aperture Bokeh (Backgrounds)

> Out-of-focus city lights rendered as six-bladed aperture bokeh, drifting slowly while the focus breathes in and out.

Source: https://promptium-jet.vercel.app/fx/aperture-bokeh.md · Live demo: https://promptium-jet.vercel.app/fx/run.html#aperture-bokeh · Library: https://promptium-jet.vercel.app

Tags: canvas, background, bokeh, lens, night

License: MIT (free for personal and commercial use). See https://promptium-jet.vercel.app/legal.html

## Instructions for the AI implementing this

1. The code below is a complete, working HTML snippet with no libraries (the Fonts effects only load Google Fonts). Recreate the same visual effect in the user's project.
2. Adapt it to the user's stack (plain HTML, React, Vue, Svelte, Next.js, etc.). In React, put the markup in JSX, the CSS in the component's stylesheet, and run the script in a `useEffect` with cleanup (cancel `requestAnimationFrame`, remove event listeners).
3. Scope it: the demo fills the whole viewport (`html, body` rules, `position: fixed`, `innerWidth`). If the user wants it inside a section, size it to that container instead (use the container's `getBoundingClientRect()` and a `ResizeObserver`), and prefix CSS class names to avoid collisions.
4. Keep the auto-demo behavior only if the user wants motion without interaction; otherwise remove it (scripts that animate on their own until a pointer event, or toggle a `.demo` class).
5. Respect `prefers-reduced-motion` and keep `devicePixelRatio` handling for sharp canvases. A canvas needs both its pixel size (`width`/`height` attributes, times devicePixelRatio) and a CSS size (for example `width:100%;height:100%`), or it will look cropped on high-density screens.
6. If the code loads Google Fonts, keep the `<link>` tags (or self-host the same font files, which are under the SIL Open Font License).

## Customize

- `42 lights`: light count
- `hue list`: light colours
- `focus`: focus breathing speed

## Code

```html
<canvas id="c"></canvas>
<style>html,body{margin:0;height:100%;overflow:hidden;background:#07070a}canvas{display:block;width:100vw;height:100vh}</style>
<script>
const c=document.getElementById('c'),x=c.getContext('2d'),d=Math.min(devicePixelRatio,2),R=Math.random,RM=matchMedia('(prefers-reduced-motion: reduce)').matches;
let w=0,h=0,T=0,m={x:-1e4,y:-1e4,down:false},onsize=()=>{};
function size(){w=c.width=Math.round(innerWidth*d);h=c.height=Math.round(innerHeight*d);onsize();if(RM)still()}
addEventListener('resize',size);
addEventListener('pointermove',e=>{m.x=e.clientX*d;m.y=e.clientY*d});addEventListener('pointerleave',()=>{m.x=m.y=-1e4});
addEventListener('pointerdown',()=>m.down=true);addEventListener('pointerup',()=>m.down=false);
let B=[];onsize=()=>{B=Array.from({length:42},()=>({x:R()*w,y:R()*h,z:R(),hue:[38,32,210,350,45][R()*5|0],ph:R()*6,s:.2+R()*.5}))};
function hex(px,py,r,a0){x.beginPath();for(let i=0;i<6;i++){const a=a0+i*Math.PI/3;x.lineTo(px+Math.cos(a)*r,py+Math.sin(a)*r)}x.closePath()}
function frame(){x.globalCompositeOperation='source-over';x.fillStyle='#07070a';x.fillRect(0,0,w,h);x.globalCompositeOperation='lighter';const focus=.5+.5*Math.sin(T*.15);
 for(const b of B){b.x+=(.06+b.z*.22)*d;b.y+=Math.sin(T*.2+b.ph)*.04*d;if(b.x>w+90*d)b.x=-90*d;
  const df=Math.abs(b.z-focus),r=(14+b.z*46)*d*(.8+.5*df),al=(.1+.25*(1-df))*(.85+.15*Math.sin(T*b.s+b.ph));
  const g=x.createRadialGradient(b.x,b.y,0,b.x,b.y,r);g.addColorStop(0,`hsla(${b.hue},80%,70%,${al*.55})`);g.addColorStop(.84,`hsla(${b.hue},85%,72%,${al})`);g.addColorStop(1,`hsla(${b.hue},85%,75%,0)`);
  x.fillStyle=g;hex(b.x,b.y,r,.3);x.fill()}
 x.globalCompositeOperation='source-over'}
function still(){for(let i=0;i<1;i++){T=6+i/60;frame()}}
size();if(!RM)(function L(ms){T=ms/1000;frame();requestAnimationFrame(L)})(0);
</script>
```
