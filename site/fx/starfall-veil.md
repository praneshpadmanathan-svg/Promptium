# Starfall Veil (Particles)

> A curtain of fine glittering dust falls slowly in soft folds, shading from champagne gold to rose across the dark.

Source: https://promptium-jet.vercel.app/fx/starfall-veil.md · Live demo: https://promptium-jet.vercel.app/fx/run.html#starfall-veil · Library: https://promptium-jet.vercel.app

Tags: canvas, particles, gold, falling, glow

License: MIT (free for personal and commercial use). See https://promptium-jet.vercel.app/legal.html

## Instructions for the AI implementing this

1. The code below is a complete, working HTML snippet with no libraries (the Fonts effects only load Google Fonts). Recreate the same visual effect in the user's project.
2. Adapt it to the user's stack (plain HTML, React, Vue, Svelte, Next.js, etc.). In React, put the markup in JSX, the CSS in the component's stylesheet, and run the script in a `useEffect` with cleanup (cancel `requestAnimationFrame`, remove event listeners).
3. Scope it: the demo fills the whole viewport (`html, body` rules, `position: fixed`, `innerWidth`). If the user wants it inside a section, size it to that container instead (use the container's `getBoundingClientRect()` and a `ResizeObserver`), and prefix CSS class names to avoid collisions.
4. Keep the auto-demo behavior only if the user wants motion without interaction; otherwise remove it (scripts that animate on their own until a pointer event, or toggle a `.demo` class).
5. Respect `prefers-reduced-motion` and keep `devicePixelRatio` handling for sharp canvases. A canvas needs both its pixel size (`width`/`height` attributes, times devicePixelRatio) and a CSS size (for example `width:100%;height:100%`), or it will look cropped on high-density screens.
6. If the code loads Google Fonts, keep the `<link>` tags (or self-host the same font files, which are under the SIL Open Font License).

## Customize

- `700`: particle count
- `x/w*12`: number of folds
- `hue mix`: gold-to-rose colours

## Code

```html
<canvas id="c"></canvas>
<style>html,body{margin:0;height:100%;overflow:hidden;background:#07050a}canvas{display:block;width:100vw;height:100vh}</style>
<script>
const c=document.getElementById('c'),x=c.getContext('2d'),d=Math.min(devicePixelRatio,2),R=Math.random,RM=matchMedia('(prefers-reduced-motion: reduce)').matches;
let w=0,h=0,T=0,m={x:-1e4,y:-1e4,down:false},onsize=()=>{};
function size(){w=c.width=Math.round(innerWidth*d);h=c.height=Math.round(innerHeight*d);onsize();if(RM)still()}
addEventListener('resize',size);
addEventListener('pointermove',e=>{m.x=e.clientX*d;m.y=e.clientY*d});addEventListener('pointerleave',()=>{m.x=m.y=-1e4});
addEventListener('pointerdown',()=>m.down=true);addEventListener('pointerup',()=>m.down=false);
let P=[];function px(){for(let k=0;k<20;k++){const X=R()*w,f=.5+.5*Math.sin(X/w*12+T*.05);if(R()<.25+.75*f*f)return X}return R()*w}
function sp(p,init){p.x=px();p.y=init?R()*h:-R()*40*d;p.v=(.3+R()*.6)*d;p.len=(6+R()*16)*d;p.ph=R()*6}
onsize=()=>{P=Array.from({length:700},()=>{const p={};sp(p,true);return p})};
function frame(){x.fillStyle='#07050a';x.fillRect(0,0,w,h);const g=x.createRadialGradient(w/2,h*.35,0,w/2,h*.35,Math.max(w,h)*.6);g.addColorStop(0,'rgba(80,50,60,.35)');g.addColorStop(1,'rgba(0,0,0,0)');x.fillStyle=g;x.fillRect(0,0,w,h);
 x.globalCompositeOperation='lighter';
 for(const p of P){p.y+=p.v;if(p.y-p.len>h)sp(p,false);const u=p.x/w,r=255,gg=(214-u*70)|0,b=(150+u*40)|0,a=.25+.25*Math.sin(T*.8+p.ph);
  const lg=x.createLinearGradient(0,p.y-p.len,0,p.y);lg.addColorStop(0,`rgba(${r},${gg},${b},0)`);lg.addColorStop(1,`rgba(${r},${gg},${b},${a})`);x.fillStyle=lg;x.fillRect(p.x,p.y-p.len,d,p.len);
  x.fillStyle=`rgba(255,240,220,${a+.2})`;x.fillRect(p.x-.25*d,p.y-.5*d,1.5*d,1.5*d)}
 x.globalCompositeOperation='source-over'}
function still(){for(let i=0;i<1;i++){T=6+i/60;frame()}}
size();if(!RM)(function L(ms){T=ms/1000;frame();requestAnimationFrame(L)})(0);
</script>
```
