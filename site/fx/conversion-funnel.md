# Conversion Funnel (Particles)

> Particles stream through a narrowing funnel past four stage gates, some dropping out in grey at each one, while live counts and rates tick up.

Source: https://promptium-jet.vercel.app/fx/conversion-funnel.md · Live demo: https://promptium-jet.vercel.app/fx/run.html#conversion-funnel · Library: https://promptium-jet.vercel.app

Tags: canvas, particles, data, funnel, analytics

License: MIT (free for personal and commercial use). See https://promptium-jet.vercel.app/legal.html

## Instructions for the AI implementing this

1. The code below is a complete, working HTML snippet with no libraries (the Fonts effects only load Google Fonts). Recreate the same visual effect in the user's project.
2. Adapt it to the user's stack (plain HTML, React, Vue, Svelte, Next.js, etc.). In React, put the markup in JSX, the CSS in the component's stylesheet, and run the script in a `useEffect` with cleanup (cancel `requestAnimationFrame`, remove event listeners).
3. Scope it: the demo fills the whole viewport (`html, body` rules, `position: fixed`, `innerWidth`). If the user wants it inside a section, size it to that container instead (use the container's `getBoundingClientRect()` and a `ResizeObserver`), and prefix CSS class names to avoid collisions.
4. Keep the auto-demo behavior only if the user wants motion without interaction; otherwise remove it (scripts that animate on their own until a pointer event, or toggle a `.demo` class).
5. Respect `prefers-reduced-motion` and keep `devicePixelRatio` handling for sharp canvases. A canvas needs both its pixel size (`width`/`height` attributes, times devicePixelRatio) and a CSS size (for example `width:100%;height:100%`), or it will look cropped on high-density screens.
6. If the code loads Google Fonts, keep the `<link>` tags (or self-host the same font files, which are under the SIL Open Font License).

## Customize

- `ST`: stage names
- `DROP`: share of particles lost at each later gate
- `half()`: funnel shape (half height along x)

## Code

```html
<canvas id="c"></canvas>
<style>html,body{margin:0;height:100%;overflow:hidden;background:#06060c}canvas{display:block;width:100vw;height:100vh}</style>
<script>
const c=document.getElementById('c'),x=c.getContext('2d'),d=Math.min(devicePixelRatio,2),R=Math.random,RM=matchMedia('(prefers-reduced-motion: reduce)').matches;
let w=0,h=0,T=0,m={x:-1e4,y:-1e4,down:false},onsize=()=>{};
function size(){w=c.width=Math.round(innerWidth*d);h=c.height=Math.round(innerHeight*d);onsize();if(RM)still()}
addEventListener('resize',size);
addEventListener('pointermove',e=>{m.x=e.clientX*d;m.y=e.clientY*d});addEventListener('pointerleave',()=>{m.x=m.y=-1e4});
addEventListener('pointerdown',()=>m.down=true);addEventListener('pointerup',()=>m.down=false);
const ST=['Visits','Sign-ups','Activated','Paid'],DROP=[.38,.42,.5];let P=[],cnt=[0,0,0,0],lt=0,acc=0;
const gx=i=>w*(.12+i*.25),half=X=>{const u=Math.max(0,Math.min(1,(X-w*.1)/(w*.8)));return h*(.3-.22*u)};
function spawn(){P.push({x:-8*d,y:h/2+(R()-.5)*h*.5,vx:(1.2+R()*.9)*d,vy:0,st:0,dead:0,a:1,hue:250})}
onsize=()=>{P=[];cnt=[0,0,0,0]};
function frame(){const dt=Math.min(.05,Math.max(0,T-lt));lt=T;x.fillStyle='#06060c';x.fillRect(0,0,w,h);const cy=h/2;
 const fg=x.createLinearGradient(0,0,w,0);fg.addColorStop(0,'rgba(124,108,255,.10)');fg.addColorStop(1,'rgba(34,211,238,.14)');x.fillStyle=fg;x.beginPath();
 for(let X=0;X<=w;X+=8*d)x.lineTo(X,cy-half(X));for(let X=w;X>=0;X-=8*d)x.lineTo(X,cy+half(X));x.closePath();x.fill();x.strokeStyle='rgba(165,160,255,.25)';x.lineWidth=d;x.stroke();
 x.font=`500 ${Math.round(11*d)}px ui-monospace,Menlo,monospace`;x.textAlign='center';
 for(let i=0;i<4;i++){const X=gx(i),hh=half(X);x.setLineDash([3*d,4*d]);x.strokeStyle='rgba(255,255,255,.18)';x.beginPath();x.moveTo(X,cy-hh-18*d);x.lineTo(X,cy+hh+6*d);x.stroke();x.setLineDash([]);
  x.fillStyle='rgba(200,200,220,.7)';x.fillText(ST[i].toUpperCase(),X,cy-hh-40*d);x.fillStyle='#fff';x.font=`600 ${Math.round(16*d)}px -apple-system,system-ui,sans-serif`;x.fillText(cnt[i].toLocaleString(),X,cy-hh-22*d);
  x.font=`500 ${Math.round(11*d)}px ui-monospace,Menlo,monospace`;if(i){x.fillStyle='rgba(125,211,252,.8)';x.fillText((cnt[0]?cnt[i]/cnt[0]*100:0).toFixed(1)+'%',X,cy+hh+22*d)}}
 acc+=dt*55;while(acc>1){acc--;spawn()}x.globalCompositeOperation='lighter';
 for(let j=P.length-1;j>=0;j--){const p=P[j];
  if(!p.dead){const lim=half(p.x)*.9;if(Math.abs(p.y-cy)>lim)p.vy+=(cy-p.y)*.003;p.vy*=.92;p.y+=p.vy+(R()-.5)*.6*d;p.x+=p.vx;
   if(p.st<4&&p.x>gx(p.st)){if(p.st>0&&R()<DROP[p.st-1])p.dead=1;else{cnt[p.st]++;p.st++;p.hue=250-p.st*22}}}
  else{p.vy+=.12*d;p.vx*=.97;p.x+=p.vx;p.y+=p.vy;p.a-=.015}
  if(p.a<=0||p.x>w+10*d||p.y>h+10*d){P.splice(j,1);continue}
  x.fillStyle=p.dead?`rgba(140,140,160,${p.a*.6})`:`hsla(${p.hue},95%,70%,.85)`;x.beginPath();x.arc(p.x,p.y,1.6*d,0,7);x.fill()}
 x.globalCompositeOperation='source-over'}
function still(){for(let i=0;i<240;i++){T=6+i/60;frame()}}
size();if(!RM)(function L(ms){T=ms/1000;frame();requestAnimationFrame(L)})(0);
</script>
```
