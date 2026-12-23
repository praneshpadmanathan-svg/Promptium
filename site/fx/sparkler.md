# Sparkler (Particles)

> A sparkler throws off branching golden sparks as it traces slow loops through the dark; move the pointer to write with it.

Source: https://promptium-jet.vercel.app/fx/sparkler.md · Live demo: https://promptium-jet.vercel.app/fx/run.html#sparkler · Library: https://promptium-jet.vercel.app

Tags: canvas, particles, fire, celebration, interactive

License: MIT (free for personal and commercial use). See https://promptium-jet.vercel.app/legal.html

## Instructions for the AI implementing this

1. The code below is a complete, working HTML snippet with no libraries (the Fonts effects only load Google Fonts). Recreate the same visual effect in the user's project.
2. Adapt it to the user's stack (plain HTML, React, Vue, Svelte, Next.js, etc.). In React, put the markup in JSX, the CSS in the component's stylesheet, and run the script in a `useEffect` with cleanup (cancel `requestAnimationFrame`, remove event listeners).
3. Scope it: the demo fills the whole viewport (`html, body` rules, `position: fixed`, `innerWidth`). If the user wants it inside a section, size it to that container instead (use the container's `getBoundingClientRect()` and a `ResizeObserver`), and prefix CSS class names to avoid collisions.
4. Keep the auto-demo behavior only if the user wants motion without interaction; otherwise remove it (scripts that animate on their own until a pointer event, or toggle a `.demo` class).
5. Respect `prefers-reduced-motion` and keep `devicePixelRatio` handling for sharp canvases. A canvas needs both its pixel size (`width`/`height` attributes, times devicePixelRatio) and a CSS size (for example `width:100%;height:100%`), or it will look cropped on high-density screens.
6. If the code loads Google Fonts, keep the `<link>` tags (or self-host the same font files, which are under the SIL Open Font License).

## Customize

- `18 per frame`: spark rate
- `p.br`: chance a spark splits
- `.2`: trail fade

## Code

```html
<canvas id="c"></canvas>
<style>html,body{margin:0;height:100%;overflow:hidden;background:#050405}canvas{display:block;width:100vw;height:100vh}</style>
<script>
const c=document.getElementById('c'),x=c.getContext('2d'),d=Math.min(devicePixelRatio,2),R=Math.random,RM=matchMedia('(prefers-reduced-motion: reduce)').matches;
let w=0,h=0,T=0,m={x:-1e4,y:-1e4,down:false},onsize=()=>{};
function size(){w=c.width=Math.round(innerWidth*d);h=c.height=Math.round(innerHeight*d);onsize();if(RM)still()}
addEventListener('resize',size);
addEventListener('pointermove',e=>{m.x=e.clientX*d;m.y=e.clientY*d});addEventListener('pointerleave',()=>{m.x=m.y=-1e4});
addEventListener('pointerdown',()=>m.down=true);addEventListener('pointerup',()=>m.down=false);
let S=[];onsize=()=>{x.fillStyle='#050405';x.fillRect(0,0,w,h);S=[]};
function frame(){x.fillStyle='rgba(5,4,5,.2)';x.fillRect(0,0,w,h);
 const hx=m.x>0?m.x:w/2+Math.sin(T*.5)*w*.25+Math.sin(T*1.3)*w*.05,hy=m.x>0?m.y:h/2+Math.sin(T*.8)*h*.2;
 for(let i=0;i<18;i++){const a=R()*6.283,s=(1.5+R()*4)*d;S.push({x:hx,y:hy,px:hx,py:hy,vx:Math.cos(a)*s,vy:Math.sin(a)*s,l:.4+R()*.5,br:R()<.25})}
 x.globalCompositeOperation='lighter';x.lineWidth=d;
 for(let i=S.length-1;i>=0;i--){const p=S[i];p.px=p.x;p.py=p.y;p.x+=p.vx;p.y+=p.vy;p.vy+=.03*d;p.vx*=.96;p.vy*=.96;p.l-=.02;
  if(p.br&&p.l<.25){p.br=false;for(let k=0;k<3;k++){const a=R()*6.283,s=(1+R()*2)*d;S.push({x:p.x,y:p.y,px:p.x,py:p.y,vx:Math.cos(a)*s,vy:Math.sin(a)*s,l:.18,br:false})}}
  x.strokeStyle=`rgba(255,${200+55*p.l|0},${140+100*p.l|0},${Math.min(1,p.l*2)})`;x.beginPath();x.moveTo(p.px,p.py);x.lineTo(p.x,p.y);x.stroke();if(p.l<=0)S.splice(i,1)}
 const g=x.createRadialGradient(hx,hy,0,hx,hy,16*d);g.addColorStop(0,'rgba(255,250,235,.9)');g.addColorStop(.3,'rgba(255,210,140,.4)');g.addColorStop(1,'rgba(255,170,90,0)');x.fillStyle=g;x.fillRect(hx-16*d,hy-16*d,32*d,32*d);
 x.globalCompositeOperation='source-over'}
function still(){for(let i=0;i<40;i++){T=6+i/60;frame()}}
size();if(!RM)(function L(ms){T=ms/1000;frame();requestAnimationFrame(L)})(0);
</script>
```
