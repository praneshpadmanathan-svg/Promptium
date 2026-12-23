# Packet Network (Particles)

> A jittered mesh of nodes and links where hundreds of glowing packets hop from node to node, each arrival making its node ping.

Source: https://promptium-jet.vercel.app/fx/packet-network.md · Live demo: https://promptium-jet.vercel.app/fx/run.html#packet-network · Library: https://promptium-jet.vercel.app

Tags: canvas, particles, network, data, tech

License: MIT (free for personal and commercial use). See https://promptium-jet.vercel.app/legal.html

## Instructions for the AI implementing this

1. The code below is a complete, working HTML snippet with no libraries (the Fonts effects only load Google Fonts). Recreate the same visual effect in the user's project.
2. Adapt it to the user's stack (plain HTML, React, Vue, Svelte, Next.js, etc.). In React, put the markup in JSX, the CSS in the component's stylesheet, and run the script in a `useEffect` with cleanup (cancel `requestAnimationFrame`, remove event listeners).
3. Scope it: the demo fills the whole viewport (`html, body` rules, `position: fixed`, `innerWidth`). If the user wants it inside a section, size it to that container instead (use the container's `getBoundingClientRect()` and a `ResizeObserver`), and prefix CSS class names to avoid collisions.
4. Keep the auto-demo behavior only if the user wants motion without interaction; otherwise remove it (scripts that animate on their own until a pointer event, or toggle a `.demo` class).
5. Respect `prefers-reduced-motion` and keep `devicePixelRatio` handling for sharp canvases. A canvas needs both its pixel size (`width`/`height` attributes, times devicePixelRatio) and a CSS size (for example `width:100%;height:100%`), or it will look cropped on high-density screens.
6. If the code loads Google Fonts, keep the `<link>` tags (or self-host the same font files, which are under the SIL Open Font License).

## Customize

- `G`: node spacing
- `.7 / .15`: chance of straight and diagonal links
- `*.35`: packets per node

## Code

```html
<canvas id="c"></canvas>
<style>html,body{margin:0;height:100%;overflow:hidden;background:#05060b}canvas{display:block;width:100vw;height:100vh}</style>
<script>
const c=document.getElementById('c'),x=c.getContext('2d'),d=Math.min(devicePixelRatio,2),R=Math.random,RM=matchMedia('(prefers-reduced-motion: reduce)').matches;
let w=0,h=0,T=0,m={x:-1e4,y:-1e4,down:false},onsize=()=>{};
function size(){w=c.width=Math.round(innerWidth*d);h=c.height=Math.round(innerHeight*d);onsize();if(RM)still()}
addEventListener('resize',size);
addEventListener('pointermove',e=>{m.x=e.clientX*d;m.y=e.clientY*d});addEventListener('pointerleave',()=>{m.x=m.y=-1e4});
addEventListener('pointerdown',()=>m.down=true);addEventListener('pointerup',()=>m.down=false);
let N=[],K=[];
function link(a,b){N[a].adj.push(b);N[b].adj.push(a)}
function go(p,f){p.a=f;p.b=N[f.adj[R()*f.adj.length|0]]??f;p.t=0;p.v=.6+R()*1.1;p.hue=R()<.75?235:185;return p}
onsize=()=>{N=[];K=[];const G=Math.max(64*d,Math.min(w,h)/7),cols=Math.ceil(w/G)+1,rows=Math.ceil(h/G)+1,at=(i,j)=>j*cols+i;
 for(let j=0;j<rows;j++)for(let i=0;i<cols;i++)N.push({x:i*G+(R()-.5)*G*.5,y:j*G+(R()-.5)*G*.5,adj:[],f:0});
 for(let j=0;j<rows;j++)for(let i=0;i<cols;i++){if(i<cols-1&&R()<.7)link(at(i,j),at(i+1,j));if(j<rows-1&&R()<.7)link(at(i,j),at(i,j+1));if(i<cols-1&&j<rows-1&&R()<.15)link(at(i,j),at(i+1,j+1))}
 const L=N.filter(n=>n.adj.length);for(let k=0;k<Math.round(N.length*.35);k++){const p=go({},L[R()*L.length|0]);p.t=R();K.push(p)}};
let lt=0;
function frame(){const dt=Math.min(.05,Math.max(0,T-lt));lt=T;x.fillStyle='#05060b';x.fillRect(0,0,w,h);
 x.strokeStyle='rgba(150,160,255,.09)';x.lineWidth=d;x.beginPath();for(const n of N)for(const b of n.adj){const o=N[b];if(o.x>n.x||(o.x===n.x&&o.y>n.y)){x.moveTo(n.x,n.y);x.lineTo(o.x,o.y)}}x.stroke();
 for(const n of N){n.f*=.94;x.fillStyle=`rgba(190,195,255,${.25+n.f*.7})`;x.beginPath();x.arc(n.x,n.y,(1.4+n.f*1.6)*d,0,7);x.fill();
  if(n.f>.05){x.strokeStyle=`rgba(140,150,255,${n.f*.6})`;x.beginPath();x.arc(n.x,n.y,(4+(1-n.f)*14)*d,0,7);x.stroke()}}
 x.globalCompositeOperation='lighter';x.lineCap='round';
 for(const p of K){p.t+=p.v*dt;if(p.t>=1){p.b.f=1;go(p,p.b)}const a=p.a,b=p.b,t0=Math.max(0,p.t-.45);
  const hx=a.x+(b.x-a.x)*p.t,hy=a.y+(b.y-a.y)*p.t,tx=a.x+(b.x-a.x)*t0,ty=a.y+(b.y-a.y)*t0;
  const g=x.createLinearGradient(tx,ty,hx,hy);g.addColorStop(0,`hsla(${p.hue},100%,70%,0)`);g.addColorStop(1,`hsla(${p.hue},100%,75%,.9)`);
  x.strokeStyle=g;x.lineWidth=1.6*d;x.beginPath();x.moveTo(tx,ty);x.lineTo(hx,hy);x.stroke();x.fillStyle=`hsl(${p.hue},100%,85%)`;x.beginPath();x.arc(hx,hy,1.6*d,0,7);x.fill()}
 x.globalCompositeOperation='source-over'}
function still(){for(let i=0;i<30;i++){T=6+i/60;frame()}}
size();if(!RM)(function L(ms){T=ms/1000;frame();requestAnimationFrame(L)})(0);
</script>
```
