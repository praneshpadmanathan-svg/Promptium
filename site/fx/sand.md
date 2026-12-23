# Falling Sand (Particles)

> Grains pour from the pointer and pile up in dunes, a tiny cellular simulation.

Source: https://promptium-jet.vercel.app/fx/sand.md · Live demo: https://promptium-jet.vercel.app/fx/run.html#sand · Library: https://promptium-jet.vercel.app

Tags: canvas, particles, simulation, pixel, interactive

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
<style>html,body{margin:0;height:100%;overflow:hidden;background:#111}canvas{display:block;width:100vw;height:100vh}</style>
<script>
const c=document.getElementById('c'),x=c.getContext('2d'),d=Math.min(devicePixelRatio,2),R=Math.random;let w,h,P=[],m={x:-1e4,y:-1e4,down:false},T=0;
let size=function(){w=c.width=innerWidth*d;h=c.height=innerHeight*d};size();addEventListener('resize',()=>size());
addEventListener('pointermove',e=>{m.x=e.clientX*d;m.y=e.clientY*d});addEventListener('pointerleave',()=>{m.x=m.y=-1e4});
addEventListener('pointerdown',()=>m.down=true);addEventListener('pointerup',()=>m.down=false);
const S=4;let gw,gh,G;size=function(){w=c.width=innerWidth*d;h=c.height=innerHeight*d;gw=Math.ceil(w/(S*d));gh=Math.ceil(h/(S*d));G=new Uint16Array(gw*gh)};size();let hue=30;
(function l2(t){T=t/1000;hue=(hue+.3)%360;const px=m.x<0?(gw/2+Math.sin(T)*gw*.3)|0:(m.x/(S*d))|0,py=m.x<0?4:(m.y/(S*d))|0;for(let k=0;k<3;k++){const ix=px+((R()*5|0)-2);if(ix>=0&&ix<gw&&py<gh&&!G[py*gw+ix])G[py*gw+ix]=1+hue|0}
for(let yy=gh-2;yy>=0;yy--)for(let xx=0;xx<gw;xx++){const i=yy*gw+xx,v=G[i];if(!v)continue;const b=i+gw;if(!G[b]){G[b]=v;G[i]=0}else{const dir=R()<.5?-1:1,nx=xx+dir;if(nx>=0&&nx<gw&&!G[b+dir]){G[b+dir]=v;G[i]=0}}}
x.fillStyle='#111';x.fillRect(0,0,w,h);for(let i=0;i<G.length;i++)if(G[i]){x.fillStyle=`hsl(${G[i]-1},70%,60%)`;x.fillRect((i%gw)*S*d,((i/gw)|0)*S*d,S*d,S*d)}if(G.filter(Boolean).length>gw*gh*.5)G.fill(0);requestAnimationFrame(l2)})(0);
</script>
```
