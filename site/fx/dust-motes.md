# Dust in Light (Particles)

> Tiny dust motes floating through a warm beam of sunlight, bright only inside the beam.

Source: https://promptium-jet.vercel.app/fx/dust-motes.md · Live demo: https://promptium-jet.vercel.app/fx/run.html#dust-motes · Library: https://promptium-jet.vercel.app

Tags: canvas, particles, calm, warm

License: MIT (free for personal and commercial use). See https://promptium-jet.vercel.app/legal.html

## Instructions for the AI implementing this

1. The code below is a complete, working HTML snippet with no libraries (the Fonts effects only load Google Fonts). Recreate the same visual effect in the user's project.
2. Adapt it to the user's stack (plain HTML, React, Vue, Svelte, Next.js, etc.). In React, put the markup in JSX, the CSS in the component's stylesheet, and run the script in a `useEffect` with cleanup (cancel `requestAnimationFrame`, remove event listeners).
3. Scope it: the demo fills the whole viewport (`html, body` rules, `position: fixed`, `innerWidth`). If the user wants it inside a section, size it to that container instead (use the container's `getBoundingClientRect()` and a `ResizeObserver`), and prefix CSS class names to avoid collisions.
4. Keep the auto-demo behavior only if the user wants motion without interaction; otherwise remove it (scripts that animate on their own until a pointer event, or toggle a `.demo` class).
5. Respect `prefers-reduced-motion` and keep `devicePixelRatio` handling for sharp canvases. A canvas needs both its pixel size (`width`/`height` attributes, times devicePixelRatio) and a CSS size (for example `width:100%;height:100%`), or it will look cropped on high-density screens.
6. If the code loads Google Fonts, keep the `<link>` tags (or self-host the same font files, which are under the SIL Open Font License).

## Customize

- `N`: particle count
- `spawn()`: starting position, speed and look of each particle
- `loop body`: the motion rules

## Code

```html
<canvas id="c"></canvas>
<style>html,body{margin:0;height:100%;overflow:hidden;background:linear-gradient(115deg,#0e0a06 0%,#1a130b 36%,#3b2b18 50%,#1a130b 64%,#0e0a06 100%)}canvas{display:block;width:100vw;height:100vh}</style>
<script>
const c=document.getElementById('c'),x=c.getContext('2d'),d=Math.min(devicePixelRatio,2),R=Math.random;let w,h,P=[],m={x:-1e4,y:-1e4,down:false},T=0;
const N=320;
function spawn(p){p.x=R()*w;p.y=R()*h;p.z=R();p.r=(.5+p.z*1.6)*d;p.ph=R()*6;p.s=.2+R()*.5;p.c='#ffe7c2';}
function size(){w=c.width=innerWidth*d;h=c.height=innerHeight*d;P=Array.from({length:N},()=>{const p={};spawn(p);p.init=true;return p})}
addEventListener('resize',size);size();
addEventListener('pointermove',e=>{m.x=e.clientX*d;m.y=e.clientY*d});addEventListener('pointerleave',()=>{m.x=m.y=-1e4});
addEventListener('pointerdown',()=>m.down=true);addEventListener('pointerup',()=>m.down=false);

(function loop(ms){T=ms/1000;x.clearRect(0,0,w,h);
 for(const p of P){p.x+=Math.sin(T*p.s+p.ph)*.15*d+.08*d;p.y+=Math.cos(T*p.s*.7+p.ph)*.12*d-.03*d;if(p.x>w)p.x=0;if(p.y<0)p.y=h;const L=w*.906+h*.423,pr=((p.x-w/2)*.906+(p.y-h/2)*.423)/(L*.13);p.a=(.06+.94*Math.exp(-pr*pr))*(.5+.5*p.z)*(.7+.3*Math.sin(T*2*p.s+p.ph));}
 for(const p of P){x.fillStyle=p.c;x.globalAlpha=p.a??1;x.beginPath();x.arc(p.x,p.y,p.r,0,7);x.fill();x.globalAlpha=1;}
 requestAnimationFrame(loop)})(0);
</script>
```
