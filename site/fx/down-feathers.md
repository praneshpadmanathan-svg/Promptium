# Down Feathers (Particles)

> Soft white feathers drift down through pale light, rocking side to side the way real feathers fall.

Source: https://promptium-jet.vercel.app/fx/down-feathers.md · Live demo: https://promptium-jet.vercel.app/fx/run.html#down-feathers · Library: https://promptium-jet.vercel.app

Tags: canvas, particles, soft, falling, calm

License: MIT (free for personal and commercial use). See https://promptium-jet.vercel.app/legal.html

## Instructions for the AI implementing this

1. The code below is a complete, working HTML snippet with no libraries (the Fonts effects only load Google Fonts). Recreate the same visual effect in the user's project.
2. Adapt it to the user's stack (plain HTML, React, Vue, Svelte, Next.js, etc.). In React, put the markup in JSX, the CSS in the component's stylesheet, and run the script in a `useEffect` with cleanup (cancel `requestAnimationFrame`, remove event listeners).
3. Scope it: the demo fills the whole viewport (`html, body` rules, `position: fixed`, `innerWidth`). If the user wants it inside a section, size it to that container instead (use the container's `getBoundingClientRect()` and a `ResizeObserver`), and prefix CSS class names to avoid collisions.
4. Keep the auto-demo behavior only if the user wants motion without interaction; otherwise remove it (scripts that animate on their own until a pointer event, or toggle a `.demo` class).
5. Respect `prefers-reduced-motion` and keep `devicePixelRatio` handling for sharp canvases. A canvas needs both its pixel size (`width`/`height` attributes, times devicePixelRatio) and a CSS size (for example `width:100%;height:100%`), or it will look cropped on high-density screens.
6. If the code loads Google Fonts, keep the `<link>` tags (or self-host the same font files, which are under the SIL Open Font License).

## Customize

- `14 feathers`: feather count
- `p.L`: feather length
- `p.f`: rocking speed

## Code

```html
<canvas id="c"></canvas>
<style>html,body{margin:0;height:100%;overflow:hidden;background:#dfe3ea}canvas{display:block;width:100vw;height:100vh}</style>
<script>
const c=document.getElementById('c'),x=c.getContext('2d'),d=Math.min(devicePixelRatio,2),R=Math.random,RM=matchMedia('(prefers-reduced-motion: reduce)').matches;
let w=0,h=0,T=0,m={x:-1e4,y:-1e4,down:false},onsize=()=>{};
function size(){w=c.width=Math.round(innerWidth*d);h=c.height=Math.round(innerHeight*d);onsize();if(RM)still()}
addEventListener('resize',size);
addEventListener('pointermove',e=>{m.x=e.clientX*d;m.y=e.clientY*d});addEventListener('pointerleave',()=>{m.x=m.y=-1e4});
addEventListener('pointerdown',()=>m.down=true);addEventListener('pointerup',()=>m.down=false);
let P=[];function sp(p,init){p.L=(30+R()*40)*d;p.x=R()*w;p.y=init?R()*h:-p.L;p.f=.6+R()*.5;p.ph=R()*6;p.v=(.25+R()*.3)*d;p.bend=(R()-.5)*.4}
onsize=()=>{P=Array.from({length:14},()=>{const p={};sp(p,true);return p})};
function feather(L,bend){x.lineCap='round';x.strokeStyle='rgba(255,255,255,.85)';x.lineWidth=1.1*d;x.beginPath();x.moveTo(0,-L/2);x.quadraticCurveTo(bend*L,0,0,L/2);x.stroke();
 x.lineWidth=.7*d;x.strokeStyle='rgba(255,255,255,.4)';x.beginPath();for(let i=0;i<26;i++){const u=i/25,y=-L/2+u*L,sx=bend*L*2*u*(1-u),bl=L*.3*Math.pow(Math.sin(Math.PI*Math.min(1,u*1.1)),.6)*(u>.8?1.4:1);for(const s of [-1,1]){x.moveTo(sx,y);x.quadraticCurveTo(sx+s*bl*.6,y-bl*.15,sx+s*bl,y-bl*.45)}}x.stroke()}
function frame(){const g=x.createLinearGradient(0,0,0,h);g.addColorStop(0,'#eef0f4');g.addColorStop(1,'#cdd3de');x.fillStyle=g;x.fillRect(0,0,w,h);
 for(const p of P){const sw=Math.sin(T*p.f+p.ph);p.y+=p.v*(1+.6*Math.abs(Math.cos(T*p.f+p.ph)));p.x+=Math.cos(T*p.f+p.ph)*.9*d;if(p.y>h+p.L)sp(p,false);
  x.save();x.translate(p.x+3*d,p.y+5*d);x.rotate(sw*.55+.3);x.globalAlpha=.12;feather(p.L,p.bend);x.restore();
  x.save();x.translate(p.x,p.y);x.rotate(sw*.55+.3);x.globalAlpha=1;feather(p.L,p.bend);x.restore()}x.globalAlpha=1}
function still(){for(let i=0;i<1;i++){T=6+i/60;frame()}}
size();if(!RM)(function L(ms){T=ms/1000;frame();requestAnimationFrame(L)})(0);
</script>
```
